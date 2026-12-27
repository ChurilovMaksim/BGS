#!/usr/bin/env python3
"""Read-only local template instantiation; prints one workflow, never commits or pushes."""
from __future__ import annotations
import argparse
import hashlib
import json
import posixpath
import re
import subprocess
from pathlib import Path, PurePosixPath

def require(cond, msg):
    if not cond:
        raise SystemExit(msg)

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--git-dir", required=True, type=Path)
p.add_argument("--source", required=True)
p.add_argument("--tree", required=True)
p.add_argument("--branch", required=True)
p.add_argument("--independent-typeset-receipt", required=True, type=Path)
p.add_argument("--receipt-sha256", required=True)
a = p.parse_args()
require(re.fullmatch(r"[0-9a-f]{40}", a.source) and re.fullmatch(r"[0-9a-f]{40}", a.tree), "Exact source commit and tree SHA required")
require(re.fullmatch(r"proof/[A-Za-z0-9._/-]+", a.branch), "Only a literal own proof/ branch can be supplied")
require(subprocess.run(["git", "check-ref-format", f"refs/heads/{a.branch}"], stdout=subprocess.DEVNULL).returncode == 0, "Invalid branch")
require(re.fullmatch(r"[0-9a-f]{64}", a.receipt_sha256), "Exact independent receipt digest required")
def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", "--git-dir", str(a.git_dir), *args])
require(git("cat-file", "-t", a.source).decode().strip() == "commit", "Source not a commit")
require(git("rev-parse", a.source+"^{tree}").decode().strip() == a.tree, "Reviewed tree mismatch")
require(not git("ls-tree", a.source, "--", ".github/workflows/temporary-proof-branch-pdf.yml"), "Helper already present; refuse reuse")
receipt_bytes = a.independent_typeset_receipt.read_bytes()
require(hashlib.sha256(receipt_bytes).hexdigest() == a.receipt_sha256, "Receipt digest mismatch")
receipt = json.loads(receipt_bytes)
require(receipt.get("status") == "PASS" and receipt.get("sources_unchanged") is True
        and receipt.get("forbidden_warnings") == []
        and receipt.get("engine_kind") in ("pdflatex","tectonic"), "Strict independent typeset receipt PASS required")
sources = receipt.get("source_sha256")
require(isinstance(sources, dict) and "manuscript/BGS_unified.tex" in sources, "Incomplete TeX source receipt")
# Recompute the full reachable literal source graph directly from immutable Git blobs.
# This intentionally does NOT import or execute the proof branch source.
actual = {}
def visit(path):
    require(path.startswith("manuscript/") and path == posixpath.normpath(path) and not path.startswith("/"), "Escaping TeX path")
    if path in actual: return
    line = git("ls-tree", a.source, "--", path).decode().splitlines()
    require(len(line) == 1 and line[0].startswith(("100644 blob ", "100755 blob ")), "Nonregular input: "+path)
    data = git("show", a.source+":"+path)
    actual[path] = hashlib.sha256(data).hexdigest()
    for rel in re.findall(r"\\input\{([^}]+)\}", data.decode("utf-8")):
        require(not rel.startswith("/"),"Absolute TeX input")
        target=PurePosixPath("manuscript") / rel
        if not target.suffix: target=target.with_suffix(".tex")
        visit(posixpath.normpath(str(target)))
visit("manuscript/BGS_unified.tex")
require(actual == sources, "Reviewed receipt differs from exact full Git source graph")
tex_digest = hashlib.sha256(json.dumps(actual, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()
template=Path(__file__).with_name("temporary-proof-branch-pdf-three-artifacts-exact-manifest.workflow-draft.yml").read_text()
for old,new in (("__EXACT_OWN_PROOF_BRANCH__",a.branch),("__EXACT_40_HEX_SOURCE_SHA__",a.source),("__EXACT_64_HEX_TEX_SOURCE_MANIFEST_SHA256__",tex_digest)):
    require(old in template, "Broken workflow template")
    template=template.replace(old,new)
require("__EXACT_" not in template, "Unbound workflow placeholder")
print(template,end="")
