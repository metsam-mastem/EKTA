import hashlib
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ORG = "ganjoor"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ganjoor_direct_zips"
MANIFEST = OUT / "download_manifest.json"
EXTRA_REPOS = ["srazi/Saaghar"]
HEADERS = {"User-Agent": "EKTA-Ganjoor-Direct-Zip-Downloader/1.1",
           "Accept": "application/vnd.github+json"}


def fetch_json(url):
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def metadata(item):
    return {
        "full_name": item["full_name"],
        "name": item["name"],
        "default_branch": item.get("default_branch") or "master",
        "html_url": item.get("html_url"),
        "description": item.get("description") or "",
        "language": item.get("language") or "",
        "license": (item.get("license") or {}).get("spdx_id") or "",
        "updated_at": item.get("updated_at") or "",
    }


def list_org_repositories():
    result, page = [], 1
    while True:
        batch = fetch_json(
            f"https://api.github.com/orgs/{ORG}/repos?type=public&per_page=100&page={page}"
        )
        if not batch:
            break
        result.extend(metadata(item) for item in batch)
        if len(batch) < 100:
            break
        page += 1
    return result


def download(repo, branch, destination):
    url = f"https://codeload.github.com/{repo}/zip/refs/heads/{branch}"
    request = urllib.request.Request(url, headers={"User-Agent": HEADERS["User-Agent"]})
    digest, size = hashlib.sha256(), 0
    partial = destination.with_suffix(destination.suffix + ".part")
    try:
        with urllib.request.urlopen(request, timeout=180) as response, partial.open("wb") as out:
            while True:
                chunk = response.read(262144)
                if not chunk:
                    break
                out.write(chunk)
                digest.update(chunk)
                size += len(chunk)
        partial.replace(destination)
    except Exception:
        partial.unlink(missing_ok=True)
        raise
    return {"zip_url": url, "zip_file": str(destination), "size_bytes": size,
            "sha256": digest.hexdigest(), "status": "downloaded"}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    repos = list_org_repositories()
    known = {item["full_name"].lower() for item in repos}
    for full_name in EXTRA_REPOS:
        if full_name.lower() not in known:
            try:
                repos.append(metadata(fetch_json(f"https://api.github.com/repos/{full_name}")))
            except Exception as exc:
                repos.append({"full_name": full_name, "name": full_name.split("/")[-1],
                              "default_branch": "", "status": "metadata_failed",
                              "error": str(exc)})
    manifest = []
    for index, item in enumerate(repos, 1):
        full_name = item["full_name"]
        branch = item.get("default_branch") or "master"
        destination = OUT / f"{full_name.replace('/', '__')}__{branch}.zip"
        print(f"[{index}/{len(repos)}] {full_name} ({branch})")
        try:
            manifest.append({**item, **download(full_name, branch, destination)})
        except Exception as exc:
            manifest.append({**item, "status": "failed", "error": str(exc),
                             "zip_url": f"https://codeload.github.com/{full_name}/zip/refs/heads/{branch}"})
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Completed at {datetime.now(timezone.utc).isoformat()}: "
          f"{sum(x.get('status') == 'downloaded' for x in manifest)}/{len(manifest)}")


if __name__ == "__main__":
    main()
