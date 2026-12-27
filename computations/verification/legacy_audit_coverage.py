#!/usr/bin/env python3
"""Inventory explicitly reviewed claims; not an automatic proof certificate.

Receipt status and current registry status are separate. A changed claim
header, later correction, or theorem dependency requires renewed review.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use -O.")
import argparse
import json
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]


def coverage(root):
    registry=json.loads((root/"record/claims.json").read_text())["claims"]
    by_id={c["id"]:c for c in registry}
    if len(by_id)!=len(registry):
        raise ValueError("Duplicate registry IDs")
    batches=[]
    reviewed={}
    for path in sorted((root/"record/audits").glob("legacy_batch*/review_receipt.json")):
        b=json.loads(path.read_text())
        if b["schema"]!="bgs-legacy-proof-review-receipt-v1":
            raise ValueError(f"Unexpected receipt schema: {path}")
        ids=set()
        for row in b["claims"]:
            cid=row["id"]
            if cid in ids or cid not in by_id:
                raise ValueError(f"Duplicate or missing claim at {path}: {cid}")
            ids.add(cid)
            for field in ("audit","finite_replay","lean_constituent"):
                p=row.get(field)
                if p:
                    q=(root/p).resolve()
                    if not q.is_relative_to(root.resolve()) or not q.is_file():
                        raise ValueError(f"Missing or unsafe {field}: {p}")
            if not row.get("scope"):
                raise ValueError(f"Missing review scope: {cid}")
            reviewed[cid]=row | {"receipt":str(path.relative_to(root)), "base": b["base"]}
        batches.append({"receipt":str(path.relative_to(root)), "claim_count":len(ids)})
    # Matching status is not a claim of unchanged proof text or all
    # dependencies. The immutable audit base identifies what was reviewed.
    proportions=Counter(row["registered_state"] for row in reviewed.values())
    changed_state=sorted(c for c,r in reviewed.items() if by_id[c]["state"]!=r["registered_state"])
    pending=[c["id"] for c in registry if c["id"] not in reviewed]
    return {"scope":"explicit batch receipts only; no completeness, freshness, or proof inference from a link",
            "registry_count":len(registry),"unique_reviewed_claims":len(reviewed),
            "reviewed_registered_states":dict(proportions),"batches":batches,
            "changed_state_requires_review":changed_state,
            "unreviewed_count":len(pending),"next_unreviewed_registry_order":pending[:20]}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=ROOT)
    args=ap.parse_args()
    print(json.dumps(coverage(args.root),ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
