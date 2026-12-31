#!/usr/bin/env python3
"""Replay source-bound finite constituents in a private directory."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import hashlib,json,sys,tempfile,subprocess,os
ROOT=Path(__file__).resolve().parents[2]
MAN=ROOT / 'evidence/research/dirac_signed_geometry_and_positive_budget_2585_2599_20261231/program_manifest.json'
def main():
    rows=json.loads(MAN.read_text());out=[]
    with tempfile.TemporaryDirectory(prefix="bgs-dirac-secular-") as d:
        for r in rows:
            b=(ROOT/r["path"]).read_bytes();assert hashlib.sha256(b).hexdigest()==r["sha256"];(Path(d)/Path(r["path"]).name.removesuffix(".txt")).write_bytes(b)
        for r in rows:
            p=Path(d)/Path(r["path"]).name.removesuffix(".txt");run=subprocess.run([sys.executable,str(p)],cwd=d,capture_output=True,check=True,env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1"});out.append({"source":r["path"],"stdout_sha256":hashlib.sha256(run.stdout).hexdigest(),"stderr_sha256":hashlib.sha256(run.stderr).hexdigest(),"status":"PASS"})
    print(json.dumps({"scope":"Finite constituents only","runs":out},sort_keys=True))
if __name__=="__main__":main()
