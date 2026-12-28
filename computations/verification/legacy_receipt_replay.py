#!/usr/bin/env python3
"""Re-run independently recorded historical finite checks by claim or batch.

A zero exit code certifies execution of the selected finite replay only.
It never promotes a claim to a full proof or a compiled Lean theorem.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]


def select_replays(root, batches, claims, all_replays):
    selected = {}
    matched_batches, matched_claims = set(), set()
    for receipt in sorted((root / "record/audits").glob("legacy_batch*/review_receipt.json")):
        match = re.fullmatch(r"legacy_batch(\d+)(?:_.*)?", receipt.parent.name)
        if match is None:
            raise ValueError(f"Malformed batch path: {receipt}")
        batch = int(match.group(1))
        for row in json.loads(receipt.read_text())["claims"]:
            if not (all_replays or batch in batches or row["id"] in claims):
                continue
            paths = [row.get("finite_replay")] + (row.get("supplemental_replays") or [])
            for name in filter(None, paths):
                path = (root / name).resolve()
                if not path.is_relative_to(root.resolve()) or path.suffix != ".py" or not path.is_file():
                    raise ValueError(f"Unsafe or missing Python replay: {name}")
                entry = selected.setdefault(name, {"path": path, "claims": set(), "batches": set()})
                entry["claims"].add(row["id"])
                entry["batches"].add(batch)
                matched_batches.add(batch)
                matched_claims.add(row["id"])
    missing_batches = batches - matched_batches
    missing_claims = claims - matched_claims
    if missing_batches or missing_claims:
        raise ValueError(f"Explicit selectors without finite replay: batches={sorted(missing_batches)}, claims={sorted(missing_claims)}")
    return selected


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--batch", type=int, action="append", default=[])
    ap.add_argument("--claim", action="append", default=[])
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true", help="List selected replays without executing.")
    ap.add_argument("--timeout", type=int, default=600, help="Per-replay timeout in seconds.")
    args = ap.parse_args()
    if not (args.batch or args.claim or args.all):
        ap.print_help()
        return 0
    if args.timeout <= 0:
        ap.error("timeout must be positive")
    try:
        files = select_replays(ROOT, set(args.batch), set(args.claim), args.all)
    except ValueError as error:
        ap.error(str(error))
    if not files:
        ap.error("No finite replay matches; review the claim receipt for status-only entries.")
    result = {"scope": "finite replays, not complete analytic proof or Lean compilation",
              "python": sys.version, "replays": []}
    failed = False
    for name, e in sorted(files.items()):
        r = {"file": name, "sha256": hashlib.sha256(e["path"].read_bytes()).hexdigest(),
             "claims": sorted(e["claims"]), "batches": sorted(e["batches"])}
        if not args.list:
            start = time.monotonic()
            try:
                p = subprocess.run([sys.executable, str(e["path"])], cwd=ROOT,
                                   env=os.environ.copy(), capture_output=True, timeout=args.timeout)
                r.update(return_code=p.returncode, stdout_sha256=hashlib.sha256(p.stdout).hexdigest(),
                         stderr_sha256=hashlib.sha256(p.stderr).hexdigest(),
                         stdout=p.stdout.decode("utf8", errors="replace"),
                         stderr=p.stderr.decode("utf8", errors="replace"))
                failed |= p.returncode != 0
            except subprocess.TimeoutExpired:
                r.update(return_code=None, status="timeout")
                failed = True
            r["elapsed_seconds"] = round(time.monotonic()-start, 3)
        result["replays"].append(r)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
