#!/usr/bin/env python3
"""Compare the source-bound actual Lean parser output with shared static graph."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "computations" / "maintenance"))
from lean_source_graph import active_lean_paths, local_imports, require_all_project_modules
from render_results import lean_stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--headers", type=Path,
                        default=Path(__file__).with_name("official_headers.jsonl.gz"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    file = args.headers
    lines = (gzip.decompress(file.read_bytes()) if file.suffix == ".gz" else file.read_bytes())
    all_headers = [json.loads(line) for line in lines.splitlines()]
    names = [name for name, _ in all_headers]
    if len(set(names)) != len(names):
        raise SystemExit("duplicate header receipt")
    active = active_lean_paths(ROOT)
    require_all_project_modules(ROOT, active)
    expected = {p.relative_to(ROOT).as_posix() for p in active}
    if set(names) != expected:
        raise SystemExit("Lean receipt has missing or extra source paths")
    counts = {}
    mismatches = {}
    for rel, imports in all_headers:
        p = ROOT / rel
        actual = set(imports)
        static = local_imports(p.read_text(encoding="utf-8"))
        counts[rel] = {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                       "direct_local_imports": sorted(actual)}
        if actual != static:
            mismatches[rel] = {"official_only": sorted(actual - static),
                               "static_only": sorted(static - actual)}
    if mismatches:
        raise SystemExit(json.dumps(mismatches, indent=2))
    ans = {"scope": "literal project import headers; not compiler elaboration, proof validity, or an axiom census",
           "source_count": len(expected), "direct_local_edges": sum(len(x[1]) for x in all_headers),
           "official_headers_sha256": hashlib.sha256(lines).hexdigest(),
           "static_matches_official": True, "native_lexical_census": lean_stats(ROOT),
           "source_headers": counts}
    payload = json.dumps(ans, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()
