#!/usr/bin/env python3
"""Minimal local-first VIDE CLI. Python standard library only."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sqlite3, sys, time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlparse

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources(id TEXT PRIMARY KEY, url TEXT UNIQUE NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS assets(id TEXT PRIMARY KEY, source_url TEXT NOT NULL, title TEXT, content TEXT,
 content_sha256 TEXT, retrieved_at TEXT NOT NULL, provider TEXT NOT NULL, rights_status TEXT NOT NULL DEFAULT 'unknown');
CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY AUTOINCREMENT, asset_id TEXT, note TEXT NOT NULL,
 created_at TEXT NOT NULL, FOREIGN KEY(asset_id) REFERENCES assets(id));
"""

def connect(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    db=sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript(SCHEMA)
    return db

def valid_public_url(url):
    p=urlparse(url)
    if p.scheme not in ("http","https") or not p.hostname:
        raise ValueError("Only absolute HTTP(S) URLs are accepted")
    host=p.hostname.lower()
    if host in ("localhost",) or host.endswith(".localhost") or host.endswith(".local"):
        raise ValueError("Local/private hostnames are blocked")
    # Conservative literal-IP block; production deployment must also resolve and re-check DNS.
    import ipaddress
    try:
        ip=ipaddress.ip_address(host)
        if not ip.is_global: raise ValueError("Non-public IP targets are blocked")
    except ValueError as e:
        if "blocked" in str(e): raise
    return url

def firecrawl_request(path, payload):
    base=os.getenv("FIRECRAWL_API_URL","http://localhost:3002").rstrip("/")
    url=base+path
    headers={"Content-Type":"application/json"}
    key=os.getenv("FIRECRAWL_API_KEY")
    if key: headers["Authorization"]="Bearer "+key
    req=Request(url,data=json.dumps(payload).encode(),headers=headers,method="POST")
    with urlopen(req,timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))

def add_url(db,url):
    valid_public_url(url)
    sid=hashlib.sha256(url.encode()).hexdigest()[:24]
    db.execute("INSERT OR IGNORE INTO sources VALUES(?,?,?)",(sid,url,datetime.now(timezone.utc).isoformat()))
    db.commit()
    return sid

def save_scrape(db,url,result):
    data=result.get("data",result) if isinstance(result,dict) else {}
    md=data.get("markdown") or data.get("content") or ""
    meta=data.get("metadata") or {}
    title=meta.get("title") or ""
    aid=hashlib.sha256((url+md).encode()).hexdigest()
    digest=hashlib.sha256(md.encode()).hexdigest()
    db.execute("INSERT OR REPLACE INTO assets VALUES(?,?,?,?,?,?,?,?)",
      (aid,url,title,md,digest,datetime.now(timezone.utc).isoformat(),"firecrawl","unknown"))
    db.commit()
    return aid

def features(text):
    words=re.findall(r"[^\W_]+",text.lower(),flags=re.UNICODE)
    return {"characters":len(text),"words":len(words),"unique_terms":len(set(words)),
            "top_terms":[w for w,_ in sorted({w:words.count(w) for w in set(words)}.items(),key=lambda x:(-x[1],x[0]))[:20]]}

def main(argv=None):
    p=argparse.ArgumentParser(prog="vide",description="EKTA Visual Intelligence & Design Engineering")
    p.add_argument("--db",default=".vide/vide.sqlite")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("init")
    a=sub.add_parser("add-url"); a.add_argument("url")
    s=sub.add_parser("scrape"); s.add_argument("url")
    m=sub.add_parser("map"); m.add_argument("url"); m.add_argument("--limit",type=int,default=50)
    n=sub.add_parser("note"); n.add_argument("asset_id"); n.add_argument("text")
    f=sub.add_parser("features"); f.add_argument("asset_id")
    args=p.parse_args(argv); db=connect(args.db)
    if args.cmd=="init":
        print(json.dumps({"status":"PASS","db":args.db})); return 0
    if args.cmd=="add-url":
        print(json.dumps({"status":"PASS","source_id":add_url(db,args.url)})); return 0
    if args.cmd=="scrape":
        url=valid_public_url(args.url); add_url(db,url)
        result=firecrawl_request("/v2/scrape",{"url":url,"formats":["markdown"]})
        aid=save_scrape(db,url,result)
        print(json.dumps({"status":"PASS","asset_id":aid,"result":result.get("success",True)})); return 0
    if args.cmd=="map":
        url=valid_public_url(args.url)
        result=firecrawl_request("/v2/map",{"url":url,"limit":max(1,min(args.limit,200))})
        print(json.dumps(result,ensure_ascii=False)); return 0
    if args.cmd=="note":
        db.execute("INSERT INTO notes(asset_id,note,created_at) VALUES(?,?,?)",(args.asset_id,args.text,datetime.now(timezone.utc).isoformat()))
        db.commit(); print(json.dumps({"status":"PASS","note_id":db.execute("SELECT last_insert_rowid()").fetchone()[0]})); return 0
    if args.cmd=="features":
        row=db.execute("SELECT content FROM assets WHERE id=?",(args.asset_id,)).fetchone()
        if not row: print(json.dumps({"status":"FAIL","reason":"asset_not_found"})); return 2
        print(json.dumps(features(row[0] or ""),ensure_ascii=False)); return 0
    return 2

if __name__=="__main__":
    try: sys.exit(main())
    except (ValueError,HTTPError,URLError,TimeoutError) as exc:
        print(json.dumps({"status":"FAIL","error":str(exc)}),file=sys.stderr); sys.exit(1)
