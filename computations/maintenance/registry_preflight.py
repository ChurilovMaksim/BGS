#!/usr/bin/env python3
"""Run the exact local, read-only registry and repository CI gates.

The fixed plan is checked against the selected workflow job run blocks before
executing anything. Workflow text is never interpreted as an arbitrary shell
command. This preflight does not replace hosted computation, Lean, or the
independent manuscript workflow and does not authorize a merge.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
SCIENCE=(
    ("computations/verification/scientific_registry_audit.py",),
    ("computations/verification/bibliographic_metadata_audit.py","--self-test"),
    ("computations/maintenance/render_bibliography.py","--check"),
    ("computations/maintenance/render_claim_registry.py","--check"),
    ("computations/maintenance/render_errata.py","--check"),
    ("computations/maintenance/render_research_views.py","--check"),
    ("computations/maintenance/render_status.py","--check"),
    ("computations/maintenance/render_results.py","--check"),
    ("computations/maintenance/render_appendix_a.py","--check"),
    ("computations/maintenance/render_manuscript_scope.py","--check"),
    ("computations/maintenance/frozen_packets.py","--check"),
)
STRUCTURE=(
    ("computations/verification/repository_audit.py",),
    ("computations/verification/text_control_audit.py",),
)
PLAN={"scientific-registry":SCIENCE,"repository-structure":STRUCTURE}


def extract_commands(text: str,job: str) -> tuple[tuple[str,...],...]:
    lines=text.splitlines()
    start=[i for i,line in enumerate(lines) if line==f"  {job}:"]
    if len(start)!=1:
        raise ValueError(f"{job}: missing or duplicate job")
    i=start[0]+1
    end=len(lines)
    for k in range(i,len(lines)):
        if re.fullmatch(r"  [A-Za-z0-9_-]+:\s*",lines[k]):
            end=k;break
    commands=[]
    while i<end:
        line=lines[i]
        if not line.startswith("        run:"):
            i+=1;continue
        value=line.split("run:",1)[1].strip()
        if value=="|":
            i+=1
            while i<end and (lines[i].startswith("          ") or not lines[i].strip()):
                value=lines[i].strip()
                if value:
                    commands.append(parse_command(value))
                i+=1
        else:
            commands.append(parse_command(value))
            i+=1
    return tuple(commands)


def parse_command(line: str) -> tuple[str,...]:
    args=shlex.split(line)
    if len(args)<2 or args[0]!="python" or not args[1].startswith("computations/"):
        raise ValueError(f"unrecognized workflow command: {line}")
    return tuple(args[1:])


def validate_plan(text: str) -> None:
    for job,expected in PLAN.items():
        actual=extract_commands(text,job)
        if actual!=expected:
            raise ValueError(f"{job}: workflow plan differs from the explicit preflight plan")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run_plan(root: Path, log_dir: Path) -> int:
    workflow=(root/".github/workflows/ci.yml").read_bytes()
    validate_plan(workflow.decode())
    log_dir.mkdir(parents=True,exist_ok=False)
    def git(*args):
        return subprocess.check_output(["git","-C",str(root),*args],stderr=subprocess.PIPE)
    source_before={cmd[0]:sha((root/cmd[0]).read_bytes()) for cmd in SCIENCE+STRUCTURE}
    receipt={"scope":"offline registry and structure CI commands only; worktree status is not a content fingerprint or proof; no full CI or merge claim",
             "head":git("rev-parse","HEAD").decode().strip(),
             "status_sha256_before":sha(git("status","--porcelain=v1","-z")),
             "workflow_sha256":sha(workflow),
             "python":sys.version,
             "planned_steps":len(SCIENCE+STRUCTURE),
             "commands":[]}
    fail=False
    for cmd in SCIENCE+STRUCTURE:
        name=Path(cmd[0]).stem+".log"
        result=subprocess.run([sys.executable,*cmd],cwd=root,capture_output=True)
        log=result.stdout+result.stderr
        (log_dir/name).write_bytes(log)
        receipt["commands"].append({"args":list(cmd),"source_sha256":source_before[cmd[0]],
                                    "exit":result.returncode,"log":name,"log_sha256":sha(log)})
        print(f"{Path(cmd[0]).name}: {'PASS' if result.returncode==0 else 'FAIL'}",flush=True)
        if result.returncode:
            fail=True;break
    receipt["status_sha256_after"]=sha(git("status","--porcelain=v1","-z"))
    receipt["command_sources_unchanged"]=(source_before=={cmd[0]:sha((root/cmd[0]).read_bytes()) for cmd in SCIENCE+STRUCTURE})
    receipt["workflow_unchanged"]=(sha((root/".github/workflows/ci.yml").read_bytes())==receipt["workflow_sha256"])
    fail=fail or not receipt["command_sources_unchanged"] or not receipt["workflow_unchanged"]
    receipt["status"]="FAIL" if fail else "PASS"
    (log_dir/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    return int(fail)


def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--output-dir",type=Path)
    p.add_argument("--check-plan",action="store_true")
    a=p.parse_args()
    try:
        root=a.root.resolve()
        if a.check_plan:
            if a.output_dir is not None:
                raise ValueError("--check-plan does not write logs")
            validate_plan((root/".github/workflows/ci.yml").read_text())
            print("registry-preflight: exact read-only CI plan matches")
            return 0
        if a.output_dir is None:
            raise ValueError("specify a fresh --output-dir for the reproducible logs")
        return run_plan(root,a.output_dir.resolve())
    except (OSError,ValueError,TypeError,subprocess.CalledProcessError) as e:
        print("registry-preflight: FAIL:",e)
        return 1


if __name__=="__main__":
    raise SystemExit(main())
