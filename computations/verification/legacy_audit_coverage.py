#!/usr/bin/env python3
"""Inventory explicitly reviewed claims; not an automatic proof certificate.

Receipt status and current registry status are separate. A changed claim
header, later correction, or theorem dependency requires renewed review.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse
import hashlib
import json
import re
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
    def receipt_order(path):
        number=re.match(r"legacy_batch(\d+)(?:_|$)",path.parent.name)
        if not number:
            raise ValueError("Malformed legacy batch number: "+path.parent.name)
        return int(number.group(1)),str(path)
    for path in sorted((root/"record/audits").glob("legacy_batch*/review_receipt.json"),key=receipt_order):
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
                    # Older sealed packets record multiple Lean constituents
                    # as semicolon-space separated paths. Validate each member
                    # individually; never treat the raw string as one path.
                    paths=p.split("; ") if field=="lean_constituent" else [p]
                    if field=="lean_constituent" and len(paths)>1 and any(not x.startswith("formalization/Bgs/") or not x.endswith(".lean") for x in paths):
                        raise ValueError(f"Malformed {field}: {p}")
                    for member in paths:
                        q=(root/member).resolve()
                        if not q.is_relative_to(root.resolve()) or not q.is_file():
                            raise ValueError(f"Missing or unsafe {field}: {member}")
            for field in ("supplemental_audits","supplemental_replays"):
                for p in row.get(field,[]):
                    q=(root/p).resolve()
                    if not q.is_relative_to(root.resolve()) or not q.is_file():
                        raise ValueError(f"Missing or unsafe {field}: {p}")
            # For numbered TRACE batch packets, enforce the claim-to-packet
            # mapping rather than merely checking that a file exists. This
            # prevents a wrong neighboring audit/replay from passing coverage.
            if cid.startswith("BGS-TRACE-"):
                claim_number=int(cid.rsplit("-",1)[-1])
                for field, pattern in (("audit", r"trace(\d{8})\.md"),
                                       ("finite_replay", r"replay_legacy_trace(\d{8})_[^/]+\.py")):
                    value=row.get(field)
                    if value:
                        match=re.fullmatch(pattern,Path(value).name)
                        if match:
                            digits=match.group(1)
                            if not int(digits[:4])<=claim_number<=int(digits[4:]):
                                raise ValueError(f"Wrong {field} packet for {cid}: {value}")
            if not row.get("scope"):
                raise ValueError(f"Missing review scope: {cid}")
            reviewed[cid]=row | {"receipt":str(path.relative_to(root)), "base": b["base"]}
        batches.append({"receipt":str(path.relative_to(root)), "claim_count":len(ids)})
    # Matching status is not a claim of unchanged proof text or all
    # dependencies. The immutable audit base identifies what was reviewed.
    proportions=Counter(row["registered_state"] for row in reviewed.values())
    verdicts=Counter(row.get("independent_analytic_review","unspecified") for row in reviewed.values())
    changed_state=sorted(c for c,r in reviewed.items() if by_id[c]["state"]!=r["registered_state"])
    pending=[c["id"] for c in registry if c["id"] not in reviewed]
    snapshot_file=root/"record/audits/legacy_review_source_snapshots.json"
    snapshots=json.loads(snapshot_file.read_text()) if snapshot_file.is_file() else {"claims":{}}
    contract_fields=("id","title","state","source","boundary","dependencies","proof_dependencies","external_dependencies")
    if snapshot_file.is_file() and (snapshots.get("schema")!="bgs-legacy-review-source-snapshots-v1" or tuple(snapshots.get("contract_fields",[]))!=contract_fields):
        raise ValueError("Unexpected direct-source snapshot schema or fields")
    direct_changes={}
    missing=[]
    for cid,row in reviewed.items():
        prior=snapshots["claims"].get(cid)
        if prior is None or prior["receipt"]!=row["receipt"]:
            missing.append(cid);continue
        contract={k:by_id[cid].get(k) for k in contract_fields}
        contract_hash=hashlib.sha256(json.dumps(contract,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
        changed=[]
        if contract_hash!=prior["contract_sha256"]:
            changed.append("claim contract")
        required_sources={by_id[cid]["source"], *(by_id[cid].get("proof_dependencies") or [])}
        for rel in sorted(required_sources-set(prior["direct_source_sha256"])):
            changed.append(f"missing reviewed source digest: {rel}")
        for rel,expected in prior["direct_source_sha256"].items():
            path=(root/rel).resolve()
            if not path.is_relative_to(root.resolve()) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
                changed.append(rel)
        if changed:
            direct_changes[cid]=changed
    return {"scope":"explicit batch receipts only; no completeness, freshness, or proof inference from a link",
            "registry_count":len(registry),"unique_reviewed_claims":len(reviewed),
            "reviewed_registered_states":dict(proportions),"review_verdict_counts":dict(verdicts),
            "complete_scoped_proof_reviews":sum(v for k,v in verdicts.items() if k.startswith("PASS")),
            "partial_proof_reviews":sum(v for k,v in verdicts.items() if k.startswith("PARTIAL")),
            "partial_review_claims":{cid:{"verdict":row["independent_analytic_review"], "receipt":row["receipt"]}
                                     for cid,row in sorted(reviewed.items())
                                     if row.get("independent_analytic_review", "").startswith("PARTIAL")},
            "status_only_reviews":sum(v for k,v in verdicts.items() if k.startswith("STATUS_ONLY")),
            "batches":batches,
            "changed_state_requires_review":changed_state,
            "changed_direct_source_or_contract_requires_review":direct_changes,
            "missing_current_source_snapshot":sorted(missing),
            "unreviewed_count":len(pending),"next_unreviewed_registry_order":pending[:20]}


def reviewed_snapshot_issues(result):
    """Existing audited claims must have complete, current direct receipts.

    A newer unreviewed ID is reported separately, not silently marked PASS.
    """
    return {
        "changed_state_requires_review": result["changed_state_requires_review"],
        "changed_direct_source_or_contract_requires_review": result["changed_direct_source_or_contract_requires_review"],
        "missing_current_source_snapshot": result["missing_current_source_snapshot"],
    }


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=ROOT)
    ap.add_argument("--check-reviewed",action="store_true",help="fail on missing or drifted receipts for already audited IDs")
    args=ap.parse_args()
    result=coverage(args.root)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if args.check_reviewed and any(reviewed_snapshot_issues(result).values()):
        raise SystemExit(1)


if __name__=="__main__":
    main()
