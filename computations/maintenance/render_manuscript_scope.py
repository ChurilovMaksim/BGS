#!/usr/bin/env python3
"""Render the unified manuscript's registry snapshot and source concordance.

The concordance is navigation to current primary claims, not a second set of
theorem statements. A short exact excerpt is deliberately not allowed to
override the full proof or the full registered boundary. CI checks both
generated TeX files against the entire registry.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import sys

from render_appendix_a import mentions, primary_source_mentions, reachable, semantic_locations

ROOT = Path(__file__).resolve().parents[2]
MANUSCRIPT = ROOT / "manuscript"
REGISTRY = ROOT / "record/claims.json"
SNAPSHOT = MANUSCRIPT / "registry_snapshot.tex"
CONCORDANCE = MANUSCRIPT / "appendix_c_scope_concordance.tex"
COVERAGE = ROOT / "record/manuscript_coverage.json"
TOPICS = ROOT / "record/mathematics_topics.json"
GROUPS = {
    "BGS": "The fixed-map universality question",
    "CAYLEY": "Cayley and finite-field arithmetic",
    "CUE": "Reference processes and finite-matrix limits",
    "FLOW": "Flows, noise, and cohomological comparisons",
    "FM": "The fixed physical model",
    "FORMAL": "Formalized kernels and their trust boundaries",
    "FUP": "Uncertainty and spectral obstructions",
    "INFO": "Tomography and information",
    "LOOP": "Conditional loop-equation routes",
    "RES": "Resonance and regularity",
    "RET": "Return laws",
}
ESCAPES = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$",
    "#": r"\#", "%": r"\%", "&": r"\&", "_": r"\_\allowbreak{}",
    "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
    "–": "--", "—": "---", "−": r"\ensuremath{-}", "≤": r"\ensuremath{\le}",
    "≥": r"\ensuremath{\ge}", "≫": r"\ensuremath{\gg}", "≪": r"\ensuremath{\ll}", "⊗": r"\ensuremath{\otimes}", "Σ": r"\ensuremath{\sum}", "≳": r"\ensuremath{\gtrsim}",
    "→": r"\ensuremath{\to}", "∞": r"\ensuremath{\infty}",
    "∈": r"\ensuremath{\in}", "∤": r"\ensuremath{\nmid}",
    "≈": r"\ensuremath{\approx}", "∼": r"\ensuremath{\sim}",
    "⊂": r"\ensuremath{\subset}", "∪": r"\ensuremath{\cup}", "Δ": r"\ensuremath{\Delta}",
    "×": r"\ensuremath{\times}", "±": r"\ensuremath{\pm}", "√": r"\ensuremath{\surd}",
    "¹": r"\textsuperscript{1}", "²": r"\textsuperscript{2}",
    "³": r"\textsuperscript{3}", "⁴": r"\textsuperscript{4}", "⁶": r"\textsuperscript{6}", "⁸": r"\textsuperscript{8}",
    "₀": r"\ensuremath{{}_0}", "₂": r"\ensuremath{{}_2}", "ℓ": r"\ensuremath{\ell}",
    "⁺": r"\ensuremath{{}^{+}}",
    "Ś": r"\'{S}", "š": r"\v{s}", "′": r"\ensuremath{\prime}",
}
# Latin accents are available in the text font. Use math glyphs for
# symbols whose raw Unicode forms are not present in the PDF text font.
for _symbol, _command in {
    "α": "alpha", "β": "beta", "ζ": "zeta", "δ": "delta", "ε": "varepsilon", "γ": "gamma", "η": "eta",
    "θ": "theta", "κ": "kappa", "λ": "lambda", "μ": "mu", "ν": "nu",
    "ξ": "xi", "ρ": "rho", "π": "pi", "σ": "sigma", "τ": "tau", "φ": "varphi",
    "χ": "chi", "ψ": "psi", "ω": "omega", "≠": "ne",
    "Λ": "Lambda", "Θ": "Theta", "Ψ": "Psi", "∑": "sum", "∫": "int",
}.items():
    ESCAPES[_symbol] = r"\ensuremath{" + chr(92) + _command + "}"

CUE_BREAK = re.compile(
    r"(?<![A-Za-z])(?:Finite[- ]certificate coverage|Formalization coverage|"
    r"Executable evidence|Repository evidence|Execution receipt)\s*:",
    re.I,
)
MD_LINK = re.compile(r"\[([^][\n]+)\]\([^()\n]+\)")
TRACE_GROUPS = (
    (1, 150, "Trace foundations and initial deterministic reductions"),
    (151, 365, "Return models, arithmetic tests and the conditional gas branch"),
    (366, 619, "Fixed-map estimates, arithmetic contrasts and signed reductions"),
    (620, 799, "Native long-time transport, phase masks and trace diagnostics"),
    (800, 937, "Actual Heisenberg-time sectors, countermodels and local bridges"),
    (938, 9999, "Current native continuation and signed encounter structure"),
)


def tex(s: str) -> str:
    return "".join(ESCAPES.get(c, c) for c in s)


def clean(s: str) -> str:
    return " ".join(MD_LINK.sub(r"\1", s).replace("`", "").split())


def short_cue(boundary: str, limit: int = 470) -> tuple[str, bool]:
    original = clean(boundary)
    if not original:
        raise ValueError("empty claim boundary")
    scientific = CUE_BREAK.split(original, maxsplit=1)[0].strip()
    if not scientific:
        scientific = original
    if len(scientific) <= limit:
        return scientific, scientific != original
    # Prefer a complete sentence, but not a decimal point or a fragment of
    # the previous line. Indicate the excerpt even when a sentence ends.
    stops = [m.end() for m in re.finditer(r"(?<!\d)[.!?](?=\s+[A-Z])", scientific)
             if 90 <= m.end() <= limit]
    end = stops[-1] if stops else scientific.rfind(" ", 0, limit)
    if end <= 0:
        end = limit
    return scientific[:end].rstrip(" ;,:"), True


def sort_group(cid: str) -> tuple[int, str]:
    kind = cid.split("-")[1]
    if kind == "TRACE":
        n = int(cid.rsplit("-", 1)[1])
        for i, (start, stop, label) in enumerate(TRACE_GROUPS):
            if start <= n <= stop:
                return i, label
    return len(TRACE_GROUPS), GROUPS.get(kind, kind)


def snapshot(rows: list[dict], updated: str) -> str:
    registry_date = date.fromisoformat(updated)
    months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
    display_date = f"{registry_date.day} {months[registry_date.month - 1]} {registry_date.year}"
    c = Counter(x["state"] for x in rows)
    last = max(int(x['id'].rsplit('-', 1)[-1]) for x in rows if x['id'].startswith('BGS-TRACE-'))
    return "\n".join([
        "% Generated by computations/maintenance/render_manuscript_scope.py.",
        rf"\newcommand{{\BgsRegistryDate}}{{{display_date}}}",
        rf"\newcommand{{\BgsRegistryTotal}}{{{len(rows)}}}",
        rf"\newcommand{{\BgsRegistryProved}}{{{c['proved']}}}",
        rf"\newcommand{{\BgsRegistryPending}}{{{c['verification-pending']}}}",
        rf"\newcommand{{\BgsRegistryConditional}}{{{c['conditional']}}}",
        rf"\newcommand{{\BgsRegistryOpen}}{{{c['open']}}}",
        rf"\newcommand{{\BgsRegistryRefuted}}{{{c['refuted']}}}",
        rf"\newcommand{{\BgsLatestTrace}}{{BGS-TRACE-{last:03d}}}",
    ]) + "\n"


def concordance(rows: list[dict]) -> str:
    lines = [
        "% Generated by computations/maintenance/render_manuscript_scope.py.",
        r"\section*{Appendix C: Claim scopes and primary sources}",
        r"\phantomsection\addcontentsline{toc}{section}{Appendix C: Claim scopes and primary sources}",
        r"\label{sec:claim-scope-concordance}",
        r"This concordance covers every registered claim at the source cut of",
        r"the volume. The title, status and opening scope cue are taken from the",
        r"registry; a cue ending in an ellipsis is only an excerpt. Read the",
        r"complete registered boundary, assumptions and evidence before using a",
        r"claim. The source path names the primary proof or obligation, not a",
        r"claim of external refereeing. Appendix~A gives the prose locators.",
        r"\begingroup\small\raggedright\sloppy",
    ]
    last = None
    for claim in sorted(rows, key=lambda x: (sort_group(x["id"]), (x["id"].rsplit("-",1)[0], int(x["id"].rsplit("-",1)[1])))):
        cid = claim["id"]
        group = sort_group(cid)
        if group != last:
            lines += [rf"\subsection*{{{tex(group[1])}}}"]
            last = group
        limit = 470 if claim["state"] == "proved" else 1600
        text, excerpt = short_cue(claim["boundary"], limit)
        cue = tex(text) + (r"\ldots{}" if excerpt else "")
        lines += [
            r"\Needspace{4\baselineskip}",
            rf"\noindent\hypertarget{{bgs-scope-{cid}}}{{\texttt{{{cid}}}}} "
            rf"\textbf{{{tex(clean(claim['title']))}}} \emph{{({claim['state']})}}\par",
            rf"\noindent {cue}\par",
        ]
        condition = claim.get("closure_condition")
        if condition and clean(condition) not in text:
            lines.append(rf"\noindent\emph{{Closure condition:}} {tex(clean(condition))}\par")
        lines += [
            rf"\noindent\emph{{Primary source:}} \path{{{claim['source']}}}.\par\smallskip",
        ]
    lines += [r"\endgroup"]
    return "\n".join(lines)+"\n"


def coverage(rows: list[dict]) -> str:
    """Full machine-auditable source/statement map, beyond the printed cues."""
    known = {c["id"] for c in rows}
    explicit = mentions(known)
    source_links = primary_source_mentions(rows)
    editor = semantic_locations(known)
    any_locator = set(explicit) | set(source_links) | set(editor)
    topic_rows = json.loads(TOPICS.read_text(encoding="utf-8"))["topics"]
    topics_by_path: dict[str, list[str]] = {}
    for topic, paths in sorted(topic_rows.items()):
        for path in paths:
            if not (ROOT / path).is_file():
                raise ValueError(f"missing topical proof source: {path}")
            topics_by_path.setdefault(path, []).append(topic)
    sources: dict[str, list[str]] = {}
    for c in sorted(rows, key=lambda x: (x["id"].rsplit("-",1)[0], int(x["id"].rsplit("-",1)[1]))):
        sources.setdefault(c["source"], []).append(c["id"])
    audited = {
        "schema": "bgs-manuscript-coverage-v1",
        "scope": (
            "Current registered claims and maintained topical proof paths. A prose "
            "locator is a textual locator, not evidence that the full theorem is restated. "
            "No locator does not prove that the argument is absent. Supporting notes "
            "without a claim ID are not promoted to independent theorems."
        ),
        "root": "manuscript/BGS_unified.tex",
        "registry": "record/claims.json",
        "registry_sha256": hashlib.sha256(REGISTRY.read_bytes()).hexdigest(),
        "reachable_non_generated_tex": [p.relative_to(ROOT).as_posix() for p in reachable()],
        "counts": {
            "claims": len(rows),
            "claim_sources": len(sources),
            "claims_with_prose_locator": len(explicit),
            "claims_with_primary_source_breadcrumb": len(source_links),
            "claims_with_editorial_locator": len(editor),
            "claims_with_either_locator": len(any_locator),
            "claims_without_either_locator": len(rows) - len(any_locator),
            "maintained_topic_paths": len(topics_by_path),
            "topic_paths_without_direct_registered_claim": sum(p not in sources for p in topics_by_path),
        },
        "claims": [
            {
                "id": c["id"], "state": c["state"], "title": c["title"], "source": c["source"],
                "declared_manuscript_targets": c["manuscript"],
                "prose_locators": [
                    {"tex": name, "line": line} for name, line in explicit.get(c["id"], ())
                ],
                "primary_source_locators": [
                    {"tex": name, "line": line} for name, line in source_links.get(c["id"], ())
                ],
                "editorial_locator": editor.get(c["id"]),
                "dependencies": c["dependencies"],
                "external_dependencies": c["external_dependencies"],
                "evidence": c["evidence"], "verifiers": c["verifiers"],
                "formalization": c["formalization"],
                "registered_boundary": c["boundary"],
                "closure_condition": c.get("closure_condition"),
            }
            for c in sorted(rows, key=lambda x: (x["id"].rsplit("-",1)[0], int(x["id"].rsplit("-",1)[1])))
        ],
        "maintained_topic_paths": [
            {"source": path, "topics": groups, "claims_with_this_primary_source": sources.get(path, [])}
            for path, groups in sorted(topics_by_path.items())
        ],
    }
    return json.dumps(audited, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    rows = registry["claims"]
    outputs = {SNAPSHOT: snapshot(rows, registry["updated"]), CONCORDANCE: concordance(rows), COVERAGE: coverage(rows)}
    for path, content in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                print(f"{path.relative_to(ROOT)} stale; run render_manuscript_scope.py", file=sys.stderr)
                return 1
        else:
            path.write_text(content, encoding="utf-8")
    print(f"manuscript-scope: OK ({len(rows)} claims)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
