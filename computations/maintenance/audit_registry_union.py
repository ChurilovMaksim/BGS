#!/usr/bin/env python3
"""Read-only three-way claim-row comparison; never merges files or proves claims.

A differing row is a scientific review obligation, not a textual conflict to
resolve automatically. Deletion of a published claim ID is always rejected.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

CLAIM_ID = re.compile(r"BGS-[A-Z]+-(?:[0-9]{3}|[1-9][0-9]{3})\Z")


def strict_object(pairs):
    value = {}
    for key, entry in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON key {key!r}")
        value[key] = entry
    return value


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=strict_object)


def digest(row):
    if row is None:
        return None
    encoded = json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                         allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def rows(document):
    if not isinstance(document, dict) or document.get("schema") != "bgs-claims-v1":
        raise ValueError("unexpected claim registry schema")
    values = document.get("claims")
    if not isinstance(values, list):
        raise ValueError("missing claim rows")
    result = {}
    for row in values:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise ValueError("malformed claim row")
        cid = row["id"]
        if not CLAIM_ID.fullmatch(cid) or cid in result:
            raise ValueError(f"duplicate or malformed claim id {cid!r}")
        result[cid] = row
    return result


def plan(base, left, right, reviews=None):
    b, l, r = (rows(document) for document in (base, left, right))
    if set(b) - set(l) or set(b) - set(r):
        raise ValueError("published claim deletion in an input branch")
    if reviews is None:
        reviews = {}
    if not isinstance(reviews, dict):
        raise ValueError("reviews must be an object keyed by claim ID")
    decisions, conflicts, applied, counts = [], [], set(), {}
    for cid in sorted(set(l) | set(r)):
        old, a, z = b.get(cid), l.get(cid), r.get(cid)
        bh, lh, rh = map(digest, (old, a, z))
        if lh == rh:
            choice = "both"
        elif lh == bh:
            choice = "right"
        elif rh == bh:
            choice = "left"
        else:
            review = reviews.get(cid)
            if review is None:
                conflicts.append({"id": cid, "base": bh, "left": lh, "right": rh})
                continue
            if (not isinstance(review, dict) or
                    set(review) != {"base", "left", "right", "choose", "rationale"} or
                    (review["base"], review["left"], review["right"]) != (bh, lh, rh) or
                    review["choose"] not in {"left", "right"} or
                    not isinstance(review["rationale"], str) or not review["rationale"].strip()):
                raise ValueError(f"review does not match exact conflict hashes: {cid}")
            choice = review["choose"]
            applied.add(cid)
        counts[choice] = counts.get(choice, 0) + 1
        selected = rh if choice == "right" else lh
        decisions.append({"id": cid, "choice": choice, "sha256": selected})
    if set(reviews) != applied:
        raise ValueError("review supplied for unknown or nonconflicting row")
    return {"scope": "claim rows only; no file merge, source or theorem validation",
            "counts": {"base": len(b), "left": len(l), "right": len(r),
                       "union": len(set(l) | set(r)), "unresolved": len(conflicts)},
            "selection_counts": counts, "conflicts": conflicts,
            "decisions": decisions}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("base", "left", "right"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--reviews", type=Path)
    parser.add_argument("--summary-only", action="store_true")
    args = parser.parse_args()
    try:
        result = plan(*(read_json(path) for path in (args.base, args.left, args.right)),
                      reviews=read_json(args.reviews) if args.reviews else None)
    except (OSError, ValueError, TypeError) as exc:
        print(f"registry-union: {exc}", file=sys.stderr)
        return 2
    if args.summary_only:
        del result["decisions"]
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["conflicts"] else 0


if __name__ == "__main__":
    sys.exit(main())
