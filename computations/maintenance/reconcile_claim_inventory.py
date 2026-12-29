#!/usr/bin/env python3
"""Refresh metadata on explicitly reviewed existing claim rows, never proof status.

The old registry bytes are recovered by the inventory's Git blob ID and
compared with the new bytes. New IDs, removed IDs, state changes, removed
receipt links and changes to registry policy require manual adjudication.
The tool does not infer a theorem from a receipt, recompute historical risk
labels, or mark a proof as independently verified.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
META = ("title", "state", "ledger_status", "boundary", "evidence", "verifiers", "formalization")
LINKS = ("evidence", "verifiers", "formalization")


def blob_id(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def keyed(rows: object, label: str) -> dict[str, dict]:
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise ValueError(f"{label}: expected a list of records")
    ids = [r.get("id") for r in rows]
    if any(not isinstance(i, str) or not i for i in ids) or len(set(ids)) != len(ids):
        raise ValueError(f"{label}: duplicate or invalid ID")
    return dict(zip(ids, rows))


def check_row(row: dict, claim: dict) -> None:
    if any(row.get(k) != claim.get(k) for k in META):
        raise ValueError(f"{claim['id']}: existing inventory metadata drift")
    for k in LINKS:
        v = claim.get(k)
        if (not isinstance(v, list) or any(not isinstance(p, str) or not p for p in v)
                or len(v) != len(set(v))):
            raise ValueError(f"{claim['id']}: invalid {k} links")
        if row.get("receipt_counts", {}).get(k) != len(v):
            raise ValueError(f"{claim['id']}: existing receipt count drift")
    unevidenced = claim["state"] == "open" or not any(claim[k] for k in LINKS)
    if row.get("unevidenced") is not unevidenced:
        raise ValueError(f"{claim['id']}: existing evidence flag drift")
    methods = row.get("methods")
    if not isinstance(methods, list) or any(not isinstance(x, str) for x in methods):
        raise ValueError(f"{claim['id']}: invalid existing methods")
    if unevidenced and methods != ["unevidenced"]:
        raise ValueError(f"{claim['id']}: evidence-free or open row has proof tags")
    if not unevidenced and bool(claim["formalization"]) != ("lean_formalization" in methods):
        raise ValueError(f"{claim['id']}: existing Lean tag drift")


def reconcile(inventory: dict, old_raw: bytes, new_raw: bytes,
              reviewed: set[str]) -> tuple[dict, list[str]]:
    """Return a new inventory and sorted changed IDs; inputs remain untouched."""
    if inventory.get("schema") != "bgs-claim-verification-inventory-v1":
        raise ValueError("invalid inventory schema")
    if inventory.get("source_blob_sha") != blob_id(old_raw):
        raise ValueError("old registry blob does not match the recorded anchor")
    old, new = json.loads(old_raw), json.loads(new_raw)
    if old.get("schema") != "bgs-claims-v1" or new.get("schema") != old["schema"]:
        raise ValueError("invalid registry schema")
    if {k:v for k,v in old.items() if k not in ("claims","updated")} != {
            k:v for k,v in new.items() if k not in ("claims","updated")}:
        raise ValueError("registry policy changed; manual adjudication required")
    before, after = keyed(old["claims"], "old registry"), keyed(new["claims"], "new registry")
    rows = keyed(inventory.get("claims"), "inventory")
    if set(before) != set(after) or set(before) != set(rows):
        raise ValueError("claim ID set changed; manual classification required")
    changed = {i for i in before if before[i] != after[i]}
    if changed != reviewed:
        missing, extra = sorted(changed-reviewed), sorted(reviewed-changed)
        raise ValueError(f"reviewed IDs must match full changed rows; missing={missing}, extra={extra}")
    for i, claim in before.items():
        check_row(rows[i], claim)
    out = copy.deepcopy(inventory)
    dst = keyed(out["claims"], "output")
    for i in sorted(changed):
        a,b = before[i],after[i]
        if a["state"] != b["state"]:
            raise ValueError(f"{i}: state change requires manual risk/proof classification")
        for k in LINKS:
            if not isinstance(b.get(k), list) or not all(isinstance(x,str) for x in b[k]):
                raise ValueError(f"{i}: invalid new {k} links")
            if not set(a[k]).issubset(b[k]) or len(set(b[k])) != len(b[k]):
                raise ValueError(f"{i}: removed or duplicate receipt links require manual review")
        if rows[i]["unevidenced"] != (b["state"]=="open" or not any(b[k] for k in LINKS)):
            raise ValueError(f"{i}: evidence tier changed; manual risk/proof classification required")
        d=dst[i]
        for k in META:
            d[k]=copy.deepcopy(b[k])
        for k in LINKS:
            d["receipt_counts"][k]=len(b[k])
        # Only the mechanical link tag; not a claim of complete Lean proof.
        if not d["unevidenced"] and b["formalization"] and "lean_formalization" not in d["methods"]:
            d["methods"].append("lean_formalization")
        check_row(d,b)
    out["source_blob_sha"]=blob_id(new_raw)
    if old_raw != new_raw:
        date=new.get("updated")
        if not isinstance(date,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",date):
            raise ValueError("new registry update date missing or invalid")
        out["last_reconciled"]=date
    return out,sorted(changed)


def load_old(root: Path, sha: str) -> bytes:
    if not isinstance(sha,str) or not re.fullmatch(r"[a-f0-9]{40}",sha):
        raise ValueError("invalid recorded Git blob ID")
    try:
        return subprocess.check_output(["git","-C",str(root),"cat-file","blob",sha],
                                       stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        raise ValueError("recorded registry blob is unavailable; fetch the archived baseline") from e


def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--reviewed-id",action="append",default=[])
    p.add_argument("--check",action="store_true",help="verify current metadata only, without modifying files")
    a=p.parse_args()
    root=a.root.resolve(); ip=root/"record/claim_verification_inventory.json"
    try:
        original=ip.read_bytes()
        inventory=json.loads(original)
        new=(root/"record/claims.json").read_bytes()
        if len(set(a.reviewed_id)) != len(a.reviewed_id):
            raise ValueError("duplicate --reviewed-id")
        if a.check:
            if a.reviewed_id:
                raise ValueError("--check does not accept review IDs")
            reconcile(inventory,new,new,set())
            print("claim-inventory: current metadata, no proof inference")
            return 0
        old=new if inventory.get("source_blob_sha")==blob_id(new) else load_old(root,inventory.get("source_blob_sha"))
        out,changed=reconcile(inventory,old,new,set(a.reviewed_id))
        if out==inventory:
            print("claim-inventory: no changes")
            return 0
        encoded=(json.dumps(out,ensure_ascii=False,indent=2)+"\n").encode()
        # Persist the new immutable local blob anchor so a second reviewed
        # edit before the next commit can resolve it. No branch or index move.
        new_blob=subprocess.check_output(
            ["git","-C",str(root),"hash-object","-w","--stdin"],input=new,
            stderr=subprocess.PIPE).decode().strip()
        if new_blob!=out["source_blob_sha"]:
            raise ValueError("could not save the exact new registry anchor")
        # Check for observed concurrent edits before an atomic replacement.
        with tempfile.NamedTemporaryFile(dir=ip.parent,prefix=".inventory-",delete=False) as f:
            tmp=Path(f.name);f.write(encoded)
            os.fchmod(f.fileno(),stat.S_IMODE(ip.stat().st_mode))
        try:
            if ip.read_bytes()!=original or (root/"record/claims.json").read_bytes()!=new:
                raise ValueError("inventory or registry changed concurrently")
            os.replace(tmp,ip)
        finally:
            tmp.unlink(missing_ok=True)
        print(f"claim-inventory: reconciled {len(changed)} explicitly reviewed rows; risk/proof tags preserved")
        return 0
    except (OSError,ValueError,TypeError,KeyError,subprocess.CalledProcessError) as e:
        print("claim-inventory: FAIL:",e)
        return 1


if __name__=="__main__":
    raise SystemExit(main())
