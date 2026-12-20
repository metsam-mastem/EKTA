#!/usr/bin/env python3
"""Read-only, append-only GitHub repository discovery for EKTA."""
from __future__ import annotations
import argparse, csv, datetime as dt, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

QUERIES = [
 "RAG retrieval augmented generation", "multimodal RAG document intelligence",
 "knowledge graph construction extraction", "graph RAG knowledge augmented generation",
 "vector database semantic search", "hybrid search lexical vector retrieval",
 "document parsing PDF OCR layout extraction", "web crawling scraping content extraction",
 "embedding reranking late interaction retrieval", "RAG evaluation benchmark observability",
 "MCP server knowledge retrieval", "LLM agent workflow orchestration",
 "local first AI memory knowledge base"
]
API="https://api.github.com/search/repositories"
FIELDS=["full_name","html_url","description","language","stargazers_count","forks_count","open_issues_count","archived","disabled","default_branch","created_at","updated_at","pushed_at","license","topics","size","query","duplicate_of"]

def fetch(query,page,per_page,token):
 params=urllib.parse.urlencode({"q":query,"page":page,"per_page":per_page,"sort":"updated"})
 headers={"Accept":"application/vnd.github+json","User-Agent":"EKTA-Repository-Harvester/1.0","X-GitHub-Api-Version":"2022-11-28"}
 if token: headers["Authorization"]="Bearer "+token
 req=urllib.request.Request(API+"?"+params,headers=headers)
 for attempt in range(5):
  try:
   with urllib.request.urlopen(req,timeout=30) as res: return json.load(res)
  except urllib.error.HTTPError as e:
   if e.code in (403,429) and attempt<4:
    wait=int(e.headers.get("Retry-After","0") or 0)
    reset=e.headers.get("X-RateLimit-Reset")
    if not wait and e.headers.get("X-RateLimit-Remaining")=="0" and reset: wait=max(1,int(reset)-int(time.time()))
    time.sleep(min(max(wait,5),90)); continue
   raise

def main():
 p=argparse.ArgumentParser()
 p.add_argument("--output-dir",default="artifacts/repository-harvest")
 p.add_argument("--per-page",type=int,default=50)
 p.add_argument("--max-pages",type=int,default=2)
 p.add_argument("--query",action="append",dest="extra_queries")
 p.add_argument("--delay",type=float,default=1.2)
 a=p.parse_args()
 if not 1<=a.per_page<=100 or not 1<=a.max_pages<=10: p.error("per-page 1..100; max-pages 1..10")
 queries=QUERIES+(a.extra_queries or [])
 token=os.environ.get("GITHUB_TOKEN")
 now=dt.datetime.now(dt.timezone.utc); run_id=now.strftime("%Y%m%dT%H%M%SZ")
 out=pathlib.Path(a.output_dir)/now.strftime("%Y-%m-%d")/run_id
 out.mkdir(parents=True,exist_ok=False)
 raw=[]; warnings=[]; total=0
 for q in queries:
  for page in range(1,a.max_pages+1):
   try:
    payload=fetch(q,page,a.per_page,token); total=max(total,int(payload.get("total_count",0)))
    for item in payload.get("items",[]):
     item=dict(item); item["_ekta_query"]=q; item["_ekta_page"]=page; raw.append(item)
    if page*a.per_page>=min(int(payload.get("total_count",0)),1000): break
   except Exception as exc:
    warnings.append({"query":q,"page":page,"error":str(exc)}); break
   time.sleep(max(0,a.delay))
 seen={}; normalized=[]
 for item in raw:
  full=(item.get("full_name") or "").lower(); duplicate=seen.get(full)
  if full and not duplicate: seen[full]=item.get("html_url")
  lic=item.get("license") or {}
  normalized.append({"full_name":item.get("full_name"),"html_url":item.get("html_url"),
   "description":item.get("description"),"language":item.get("language"),
   "stars":item.get("stargazers_count"),"forks":item.get("forks_count"),
   "open_issues":item.get("open_issues_count"),"archived":item.get("archived"),
   "disabled":item.get("disabled"),"default_branch":item.get("default_branch"),
   "created_at":item.get("created_at"),"updated_at":item.get("updated_at"),
   "pushed_at":item.get("pushed_at"),"license_spdx":lic.get("spdx_id"),
   "topics":item.get("topics") or [],"size_kb":item.get("size"),
   "query":item.get("_ekta_query"),"duplicate_of":duplicate,"review_status":"DISCOVERED_NOT_TESTED"})
 (out/"raw-search-results.json").write_text(json.dumps(raw,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 (out/"repositories.json").write_text(json.dumps(normalized,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 with (out/"repositories.csv").open("w",encoding="utf-8-sig",newline="") as f:
  w=csv.DictWriter(f,fieldnames=FIELDS,extrasaction="ignore"); w.writeheader(); w.writerows(normalized)
 unique=len({(x.get("full_name") or "").lower() for x in normalized if x.get("full_name")})
 manifest={"schema_version":"1.0.0","generated_at":now.isoformat(),"run_id":run_id,"queries":queries,
  "pages_per_query":a.max_pages,"per_page":a.per_page,"raw_result_count":len(raw),
  "unique_repository_count":unique,"duplicate_result_count":len(raw)-unique,
  "github_reported_max_total_count":total,"warnings":warnings,"token_used":bool(token),
  "policy":"metadata discovery only; no clone, install, execution, mirror or source redistribution"}
 (out/"run-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"output":str(out),"raw":len(raw),"unique":unique,"warnings":len(warnings)}))
 return 1 if warnings else 0
if __name__=="__main__": sys.exit(main())
