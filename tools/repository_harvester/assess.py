#!/usr/bin/env python3
"""Evidence-labelled, metadata-only assessment of repositories in EKTA's source register."""
from __future__ import annotations
import argparse, csv, datetime as dt, json, math, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://api.github.com/repos/"
FIELDS = ["id","project","repository","category","role","ekta_disposition","assessment_status","size_kb","stars","forks","watchers","open_issues","language","topics","archived","disabled","created_at","updated_at","pushed_at","license_spdx","license_name","license_review","maintenance_score","ecosystem_signal_score","license_clarity_score","footprint_score","ekta_fit_score","triage_score","category_position","intended_use","value_notes","evidence_url","assessed_at"]

def request_json(url: str, token: str | None, timeout: int = 30):
    headers = {"Accept":"application/vnd.github+json","User-Agent":"EKTA-Repository-Assessment/1.0","X-GitHub-Api-Version":"2022-11-28"}
    if token: headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code in (403,429) and attempt < 4:
                retry = int(exc.headers.get("Retry-After","0") or 0)
                reset = exc.headers.get("X-RateLimit-Reset")
                if not retry and exc.headers.get("X-RateLimit-Remaining") == "0" and reset:
                    retry = max(1, int(reset) - int(time.time()))
                time.sleep(min(max(retry,5),90))
                continue
            if exc.code in (408,425,500,502,503,504) and attempt < 4:
                retry = int(exc.headers.get("Retry-After","0") or 0)
                time.sleep(min(max(retry, 2 ** attempt), 30))
                continue
            raise
        except urllib.error.URLError:
            if attempt < 4:
                time.sleep(min(2 ** attempt, 30))
                continue
            raise

def _age_days(value: str | None, now: dt.datetime) -> int | None:
    if not value: return None
    try:
        stamp = dt.datetime.fromisoformat(value.replace("Z","+00:00"))
        return max(0, (now - stamp).days)
    except (ValueError, TypeError):
        return None

def maintenance_score(repo: dict, now: dt.datetime) -> int:
    if repo.get("archived") or repo.get("disabled"): return 0
    age = _age_days(repo.get("pushed_at"), now)
    if age is None: return 1
    return 5 if age <= 90 else 4 if age <= 180 else 3 if age <= 365 else 2 if age <= 730 else 1

def ecosystem_score(stars: int | None, forks: int | None) -> int:
    if stars is None: return 0
    # Popularity is only a discovery signal, not a quality or correctness measure.
    return 1 if stars < 50 else 2 if stars < 250 else 3 if stars < 1000 else 4 if stars < 10000 else 5

def license_score(license_obj: dict | None) -> tuple[int, str, str]:
    if not license_obj: return 0, "NO_LICENSE_DETECTED", "REVIEW_REQUIRED"
    spdx = license_obj.get("spdx_id") or "NOASSERTION"
    if spdx in {"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","ISC","0BSD"}:
        return 5, spdx, "REVIEW_TERMS_AND_NOTICES"
    if spdx in {"GPL-2.0","GPL-3.0","AGPL-3.0","LGPL-2.1","LGPL-3.0","MPL-2.0","EPL-2.0","Elastic-2.0","SSPL-1.0"}:
        return 2, spdx, "COMPATIBILITY_REVIEW_REQUIRED"
    if spdx == "NOASSERTION": return 1, spdx, "MANUAL_LICENSE_REVIEW_REQUIRED"
    return 3, spdx, "MANUAL_LICENSE_REVIEW_REQUIRED"

def footprint_score(size_kb: int | None) -> int:
    if size_kb is None: return 0
    return 5 if size_kb <= 100*1024 else 4 if size_kb <= 500*1024 else 3 if size_kb <= 1024*1024 else 2 if size_kb <= 5*1024*1024 else 1

def fit_score(row: dict) -> int:
    disposition = (row.get("ekta_disposition") or "").upper()
    if any(x in disposition for x in ("CANDIDATE","SPIKE")): return 5
    if any(x in disposition for x in ("REFERENCE","DISCOVERY")): return 4
    if "LEGACY" in disposition: return 2
    if "EXCLUDE" in disposition or "UNSUITABLE" in disposition: return 0
    return 3

def assess(row: dict, repo: dict | None, now: dt.datetime) -> dict:
    base = {k: row.get(k, "") for k in ("id","project","repository","category","role","ekta_disposition")}
    base["assessed_at"] = now.isoformat()
    if repo is None:
        base.update({"assessment_status":"FETCH_FAILED","license_review":"UNKNOWN","value_notes":"Metadata request failed; no adoption or license conclusion is possible.","evidence_url":row.get("repository","")})
        return base
    lic = repo.get("license") or {}
    ls, spdx, review = license_score(lic)
    ms = maintenance_score(repo, now)
    es = ecosystem_score(repo.get("stargazers_count"), repo.get("forks_count"))
    fs = footprint_score(repo.get("size"))
    fit = fit_score(row)
    score = round((fit*.30 + ms*.25 + es*.15 + (ls/5)*5*.20 + fs*.10) * 20, 1)
    topics = repo.get("topics") or []
    intended = row.get("role") or row.get("category") or "UNCLASSIFIED"
    notes = "Heuristic triage only; stars/forks are ecosystem signals, not proof of quality, adoption, security or correctness."
    if repo.get("archived"): notes += " Upstream is archived."
    if not spdx or spdx == "NOASSERTION": notes += " License needs manual verification."
    base.update({
      "assessment_status":"METADATA_CAPTURED","size_kb":repo.get("size"),"stars":repo.get("stargazers_count"),
      "forks":repo.get("forks_count"),"watchers":repo.get("subscribers_count"),"open_issues":repo.get("open_issues_count"),
      "language":repo.get("language"),"topics":json.dumps(topics,ensure_ascii=False),"archived":repo.get("archived"),
      "disabled":repo.get("disabled"),"created_at":repo.get("created_at"),"updated_at":repo.get("updated_at"),
      "pushed_at":repo.get("pushed_at"),"license_spdx":spdx,"license_name":lic.get("name"),
      "license_review":review,"maintenance_score":ms,"ecosystem_signal_score":es,"license_clarity_score":ls,
      "footprint_score":fs,"ekta_fit_score":fit,"triage_score":score,"intended_use":intended,
      "value_notes":notes,"evidence_url":repo.get("html_url") or row.get("repository","")
    })
    return base

def load_register(path: pathlib.Path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", default="docs/RAG/SOURCE_REGISTER.csv")
    parser.add_argument("--output-dir", default="artifacts/repository-assessment")
    parser.add_argument("--delay", type=float, default=0.15)
    parser.add_argument("--limit", type=int, default=0, help="Optional test limit; 0 assesses all register rows")
    args = parser.parse_args()
    rows = load_register(pathlib.Path(args.register))
    if args.limit: rows = rows[:args.limit]
    now = dt.datetime.now(dt.timezone.utc)
    run_id = now.strftime("%Y%m%dT%H%M%SZ")
    out = pathlib.Path(args.output_dir) / now.strftime("%Y-%m-%d") / run_id
    out.mkdir(parents=True, exist_ok=False)
    token = os.environ.get("GITHUB_TOKEN")
    results, errors = [], []
    for row in rows:
        parsed = urllib.parse.urlparse(row.get("repository",""))
        parts = [p for p in parsed.path.strip("/").split("/") if p]
        if parsed.netloc.lower() not in {"github.com","www.github.com"} or len(parts) < 2:
            results.append(assess(row, None, now)); errors.append({"id":row.get("id"),"error":"unsupported or invalid GitHub URL"}); continue
        full = parts[0] + "/" + re.sub(r"\.git$","",parts[1])
        try:
            data = request_json(API + urllib.parse.quote(full, safe="/"), token)
            results.append(assess(row, data, now))
        except Exception as exc:
            results.append(assess(row, None, now)); errors.append({"id":row.get("id"),"repository":full,"error":str(exc)})
        time.sleep(max(0,args.delay))
    by_category = {}
    for item in results:
        if item.get("triage_score") is not None:
            by_category.setdefault(item.get("category") or "uncategorized", []).append(item)
    for group in by_category.values():
        group.sort(key=lambda x: (x.get("triage_score",0), x.get("stars") or 0), reverse=True)
        for position, item in enumerate(group,1): item["category_position"] = position
    with (out/"assessment.json").open("w",encoding="utf-8") as f: json.dump(results,f,ensure_ascii=False,indent=2); f.write("\n")
    with (out/"assessment.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS,extrasaction="ignore"); writer.writeheader(); writer.writerows(results)
    manifest={"schema_version":"1.0.0","generated_at":now.isoformat(),"run_id":run_id,"register_rows":len(rows),
      "metadata_captured":sum(x.get("assessment_status")=="METADATA_CAPTURED" for x in results),
      "fetch_failed":sum(x.get("assessment_status")=="FETCH_FAILED" for x in results),
      "errors":errors,"token_used":bool(token),
      "scoring_notice":"Triage score is a transparent heuristic for review prioritization, not a quality, security, license-compatibility or adoption verdict.",
      "source_policy":"GitHub repository metadata only; no source clone, install, execution or redistribution."}
    with (out/"run-manifest.json").open("w",encoding="utf-8") as f: json.dump(manifest,f,ensure_ascii=False,indent=2); f.write("\n")
    print(json.dumps({"output":str(out),"captured":manifest["metadata_captured"],"failed":manifest["fetch_failed"]}))
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
