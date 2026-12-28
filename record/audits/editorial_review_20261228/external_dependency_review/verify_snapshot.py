#!/usr/bin/env python3
"""Verify the frozen project inputs underlying the dated external review."""
import hashlib
import json
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
REV="e64aee05132ff07b22a37e147d5c731850d3122d"
TREE="610b03216deae8167e93b95b10e27da67d2d608f"
def git(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args])
def sha(data):
    return hashlib.sha256(data).hexdigest()
def main():
    data=json.loads((HERE/"snapshot.json").read_text())
    if git("rev-parse",REV+"^{tree}").decode().strip()!=TREE:
        raise ValueError("reviewed tree identity mismatch")
    expected={**data["source_sha256"],"record/claims.json":data["registry_sha256"],
        "literature/external_dependencies.json":data["external_registry_sha256"]}
    for path,digest in expected.items():
        if sha(git("show",REV+":"+path))!=digest:
            raise ValueError("reviewed project input mismatch: "+path)
    print("PASS exact reviewed tree and",len(expected),"project source hashes; not a new theorem proof")
if __name__=="__main__":
    main()
