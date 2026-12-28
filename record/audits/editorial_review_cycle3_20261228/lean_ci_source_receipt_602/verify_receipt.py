#!/usr/bin/env python3
"""Check historical exact-source Lean CI evidence, not proof completeness."""
import gzip, hashlib, json, re, subprocess
from pathlib import Path
import argparse

def verify(here, root):
    d=json.loads((here/"receipt.json").read_text())
    def git(*args):
        return subprocess.check_output(["git","-C",str(root),*args])
    def need(cond,msg):
        if not cond:
            raise ValueError(msg)
    def digest(b):
        return hashlib.sha256(b).hexdigest()
    need(git("rev-parse",d["head"]+"^{tree}").decode().strip()==d["tree"],"tested head tree")
    # The transient PR merge object need not remain reachable on GitHub.
    raw_merge=gzip.decompress((here/"tested_merge.commit.gz").read_bytes())
    obj=hashlib.sha1(b"commit "+str(len(raw_merge)).encode()+b"\0"+raw_merge).hexdigest()
    need(obj==d["tested_merge"],"exact tested merge object")
    need(raw_merge.startswith(("tree "+d["tree"]+"\n").encode()),"tested merge tree")
    log=gzip.decompress((here/"github_lean_job.log.gz").read_bytes())
    need(len(log)==d["log_bytes"] and digest(log)==d["log_utf8_sha256"],"log digest")
    s=log.decode("utf-8")
    need(f"Build completed successfully ({d['lake_jobs']} jobs)." in s,"build outcome")
    built=set(re.findall(r"\bBuilt (Bgs(?:\.[A-Za-z0-9_]+)*)(?:\s|$)",s))
    mods={p.removeprefix("formalization/").removesuffix(".lean").replace("/",".") for p in d["module_sha256"]}
    need(built==mods and len(built)==d["built_project_modules"],"module roster")
    for p,want in {**d["module_sha256"],**d["config_sha256"]}.items():
        need(digest(git("show",d["head"]+":"+p))==want,"source digest: "+p)
    raw=git("show",d["head"]+":record/claims.json")
    need(digest(raw)==d["claim_registry_sha256"],"registry digest")
    links=[{"id":c["id"],"file":f} for c in json.loads(raw)["claims"] for f in c["formalization"]]
    need(links==d["claim_file_links"] and len({l["id"] for l in links})==d["distinct_linked_claims"],"claim file links")
    need(all(x["file"] in d["module_sha256"] for x in links),"unbuilt claim file")
    print(f"PASS historical exact-head CI: {len(built)} built project modules; {len(links)} linked sources across {d['distinct_linked_claims']} claims. No entire-claim proof inference.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[4])
    a=p.parse_args()
    verify(Path(__file__).resolve().parent,a.root)
