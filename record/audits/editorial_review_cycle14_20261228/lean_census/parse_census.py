#!/usr/bin/env python3
"""Source-bound census of *printed* Lean axioms in an exact hosted build."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys
import subprocess

STAMP = re.compile(r'^\d{4}-\d{2}-\d{2}T[^ ]+Z ')
START = re.compile(r"^info: (Bgs[^:]*\.lean):(\d+):(\d+): '(.+)' (depends on axioms: \[(.*)|does not depend on any axioms)$")
NATIVE = re.compile(r'^[A-Za-z0-9_.\u0080-\uffff]+\._native\.native_decide\.ax_\d+_\d+$')
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
CHOICE_ALIAS_FILES = {"Bgs/Mathlib/TraceMobiusGeneral.lean", "Bgs/TraceBridgeFinite.lean"}


def parse(log: str, root: Path) -> dict:
    lines = log.splitlines()
    records = []
    i = 0
    source_files = {}
    while i < len(lines):
        line_no = i + 1
        line = STAMP.sub("", lines[i], count=1)
        i += 1
        phrase = "depends on axioms:" in line or "does not depend on any axioms" in line
        if not phrase:
            continue
        m = START.fullmatch(line)
        if not m:
            raise ValueError(f"unrecognised axiom-print line {line_no}: {line}")
        file, source_line, col, name, statement, rest = m.groups()
        if rest is None:
            raw = []
        else:
            body = rest
            while not body.rstrip().endswith("]"):
                if i >= len(lines):
                    raise ValueError(f"truncated multiline axiom print at {line_no}")
                nxt = STAMP.sub("", lines[i], count=1)
                if not nxt.startswith(" "):
                    raise ValueError(f"unexpected continuation at {i+1}: {nxt}")
                body += " " + nxt.strip()
                i += 1
            body = body.rstrip()[:-1]
            raw = [part.strip() for part in body.split(",") if part.strip()]
        path = root / "formalization" / file
        if file not in source_files:
            data = path.read_bytes()
            source_files[file] = (hashlib.sha256(data).hexdigest(),
                                  data.decode("utf-8").splitlines())
        sha, text = source_files[file]
        n = int(source_line)
        if not (1 <= n <= len(text) and "#print axioms" in text[n-1]):
            raise ValueError(f"printed axiom not bound to a source print at {file}:{source_line}: {name}")
        directive = re.search(r"#print\s+axioms\s+([^\s]+)", text[n-1])
        if directive is None:
            raise ValueError(f"unrecognised source print directive: {file}:{source_line}")
        target = directive[1].removeprefix("_root_.")
        if not (name == target or name.endswith("." + target)):
            raise ValueError(f"printed declaration does not match source directive: {file}:{source_line}: {name} vs {target}")
        if "choice" in raw and file in CHOICE_ALIAS_FILES:
            if "open Classical" not in "\n".join(text[:n]):
                raise ValueError(f"unverified Classical.choice abbreviation: {file}:{n}")
        effective = [("Classical.choice" if ax == "choice" and file in CHOICE_ALIAS_FILES else ax)
                     for ax in raw]
        native = [ax for ax in effective if NATIVE.fullmatch(ax)]
        unexpected = [ax for ax in effective if ax not in STANDARD and ax not in native]
        records.append({"file": file, "source_sha256": sha, "source_line": n, "column": int(col),
                        "log_line": line_no, "declaration": name, "raw_axioms": raw,
                        "normalized_axioms": effective, "native_axioms": native,
                        "unexpected_axioms": unexpected})
    by_decl = defaultdict(list)
    for rec in records:
        by_decl[rec["declaration"]].append(rec)
    conflicting = [name for name, recs in by_decl.items()
                   if len({tuple(sorted(x["normalized_axioms"])) for x in recs}) != 1]
    if conflicting:
        raise ValueError(f"conflicting axiom prints: {conflicting}")
    if any(r["unexpected_axioms"] for r in records):
        raise ValueError("unexpected axiom print: " + json.dumps(
            [r for r in records if r["unexpected_axioms"]], ensure_ascii=False))
    categories = Counter()
    for recs in by_decl.values():
        r = recs[0]
        categories["native_reported" if r["native_axioms"] else
                   "ordinary_only" if r["normalized_axioms"] else "no_axioms"] += 1
    return {"scope": "printed declarations from one exact successful hosted build, not all compiled declarations",
            "print_occurrences": len(records), "unique_declarations": len(by_decl),
            "printed_file_count": len(source_files), "categories": dict(categories),
            "native_axiom_names": sorted({a for r in records for a in r["native_axioms"]}),
            "duplicate_declaration_prints": {n: [(r["file"], r["source_line"]) for r in rs]
                                             for n, rs in by_decl.items() if len(rs) > 1},
            "choice_alias_occurrences": sum("choice" in r["raw_axioms"] for r in records),
            "records": records}



def reconcile(result: dict, root: Path, commit: str) -> dict:
    sys.path.insert(0, str(root / "computations" / "maintenance"))
    from lean_source_graph import active_lean_paths, active_lean_text, require_all_project_modules
    from render_results import lean_stats
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args])
    active = active_lean_paths(root)
    require_all_project_modules(root, active)
    sources = {}
    expected_prints = Counter()
    for path in sorted(active):
        rel = path.relative_to(root).as_posix()
        raw = path.read_bytes()
        if raw != git("show", f"{commit}:{rel}"):
            raise ValueError(f"Lean source differs from tested commit: {rel}")
        sources[rel] = hashlib.sha256(raw).hexdigest()
        text = active_lean_text(raw.decode("utf-8"))
        for m in re.finditer(r"#print\s+axioms\b", text):
            expected_prints[(path.relative_to(root / "formalization").as_posix(),
                             text.count("\n", 0, m.start()) + 1)] += 1
    committed = set(git("ls-tree", "-r", "--name-only", commit, "formalization/Bgs.lean",
                        "formalization/Bgs").decode().splitlines())
    committed = {p for p in committed if p.endswith(".lean")}
    if committed != set(sources):
        raise ValueError("tested commit vs active source roster differs")
    prints = Counter((r["file"], r["source_line"]) for r in result["records"])
    if prints != expected_prints:
        raise ValueError(f"source/hosted print roster mismatch: absent={expected_prints-prints}, extra={prints-expected_prints}")
    lexical_native = lean_stats(root)["native"]
    printed_native = dict(Counter(r["file"] for r in result["records"] if r["native_axioms"]))
    if lexical_native != printed_native:
        raise ValueError(f"native lexical/printed trust census disagreement: {lexical_native} vs {printed_native}")
    def claims(content):
        return {(row["id"], f, row["state"]) for row in json.loads(content)["claims"]
                for f in set(row["formalization"])}
    links = claims((root / "record/claims.json").read_bytes())
    if links != claims(git("show", f"{commit}:record/claims.json")):
        raise ValueError("registry claim/file scope changed since the tested head")
    by_file = defaultdict(list)
    for r in result["records"]:
        by_file["formalization/" + r["file"]].append(r)
    by_claim = defaultdict(list)
    for cid, f, state in sorted(links):
        if f not in sources:
            raise ValueError(f"linked file outside exact active sources: {cid}: {f}")
        rs = by_file[f]
        by_claim[cid].append({"file": f, "registered_state": state,
                              "printed_declarations_in_file": len({r["declaration"] for r in rs}),
                              "native_prints_in_file": len({r["declaration"] for r in rs if r["native_axioms"]}),
                              "meaning": "file has named prints; equivalence to the claim is not inferred"
                              if rs else "built/reachable file with no named print; may be statement-only"})
    result.update(tested_commit=commit, tested_tree=git("rev-parse", f"{commit}^{{tree}}").decode().strip(),
                  active_source_count=len(sources), source_sha256=sources,
                  source_print_roster_exact_match=True, lexical_native_by_file=lexical_native,
                  printed_native_by_file=printed_native,
                  linked_claims=len(by_claim), unique_claim_file_links=len(links),
                  distinct_linked_files=len({f for _,f,_ in links}),
                  claim_file_links_without_named_print=sum(not by_file[f] for _,f,_ in links),
                  linked_files_without_named_print=sorted({f for _,f,_ in links if not by_file[f]}),
                  claim_file_link_inventory=dict(by_claim))
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tested-commit", required=True)
    args = parser.parse_args()
    compressed = args.log.suffix == ".gz"
    raw = args.log.read_bytes()
    if compressed:
        import gzip
        raw = gzip.decompress(raw)
    root = args.root.resolve()
    result = reconcile(parse(raw.decode("utf-8"), root), root, args.tested_commit)
    result["log_sha256"] = hashlib.sha256(raw).hexdigest()
    payload = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(payload)
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()
