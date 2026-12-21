#!/usr/bin/env python3
"""Render manuscript/appendix_a_claim_index.tex from record/claims.json.

The appendix maps every registered claim to its mentions in the TeX inputs
reachable from manuscript/BGS_unified.tex (excluding the appendix itself).
A mention is either the full identifier (``BGS-TRACE-095``) or, for the
TRACE family only, the short form used in section prose (``TRACE-095``),
provided the full identifier exists in the registry. Explicit TRACE ranges are expanded. The claim-state figure
is drawn in TikZ from the same registry counts, so the appendix cannot drift
from the registry silently.  ``--check`` fails if the committed file differs.

The output records navigation only; it certifies nothing mathematically.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
MANUSCRIPT = ROOT / 'manuscript'
TARGET = MANUSCRIPT / 'appendix_a_claim_index.tex'
SEMANTIC = ROOT / 'record/manuscript_semantic_locators.json'
LOCATOR_EXCLUDE = {p.resolve() for p in (TARGET, MANUSCRIPT / 'appendix_c_scope_concordance.tex', MANUSCRIPT / 'registry_snapshot.tex')}
STATES = ('proved', 'verification-pending', 'conditional', 'open', 'refuted')
FULL = re.compile(r'(?<![A-Za-z0-9])BGS-[A-Z]+-(?:[0-9]{3}|[1-9][0-9]{3})(?![0-9])')
SHORT = re.compile(r'(?<![A-Za-z0-9-])([A-Z]+-(?:[0-9]{3}|[1-9][0-9]{3}))(?![0-9])')
TRACE_RANGE = re.compile(r'(?<![A-Za-z0-9])(?:BGS-)?TRACE-((?:[0-9]{3}|[1-9][0-9]{3}))(?![0-9])\s*(?:--|–|\.\.)\s*(?:(?:BGS-)?TRACE-)?((?:[0-9]{3}|[1-9][0-9]{3}))(?![0-9])')


def reachable() -> list[Path]:
    """TeX inputs in depth-first \\input order, master first, appendix excluded."""
    order: list[Path] = []
    seen: set[Path] = set()

    def visit(path: Path) -> None:
        path = path.resolve()
        if path in seen or not path.is_file():
            return
        seen.add(path)
        order.append(path)
        for line in path.read_text(encoding='utf-8').splitlines():
            code = re.split(r'(?<!\\)%', line, maxsplit=1)[0]
            for rel in re.findall(r'\\input\{([^}]+)\}', code):
                target = MANUSCRIPT / rel
                if not target.suffix:
                    target = target.with_suffix('.tex')
                visit(target)

    visit(MANUSCRIPT / 'BGS_unified.tex')
    return [p for p in order if p not in LOCATOR_EXCLUDE]


def mentions(known: set[str]) -> dict[str, list[tuple[str, int]]]:
    found: dict[str, list[tuple[str, int]]] = {}
    for path in reachable():
        rel = path.relative_to(MANUSCRIPT.resolve()).as_posix()
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            code = re.split(r'(?<!\\)%', line, maxsplit=1)[0]
            ids = set(FULL.findall(code))
            ids |= {f'BGS-{short_id}' for short_id in SHORT.findall(code)}
            for a, b in TRACE_RANGE.findall(code):
                ids.update(f'BGS-TRACE-{i:03d}' for i in range(int(a), int(b) + 1))
            for cid in ids & known:
                entry = found.setdefault(cid, [])
                if (rel, number) not in entry:
                    entry.append((rel, number))
    return found


PRIMARY_LINK = re.compile(r"\\(BgsSource|orbsource)\{([^{}]+)\}")


def primary_source_mentions(claims: list[dict]) -> dict[str, list[tuple[str, int]]]:
    """Recognize only verified, literal source-link macros used by the companion."""
    by_path: dict[str, set[str]] = {}
    for c in claims:
        by_path.setdefault(c["source"], set()).add(c["id"])
    found: dict[str, list[tuple[str, int]]] = {}
    for path in reachable():
        rel = path.relative_to(MANUSCRIPT.resolve()).as_posix()
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            code = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
            for macro, arg in PRIMARY_LINK.findall(code):
                source = arg if macro == "BgsSource" else f"mathematics/fixed-map/{arg}.md"
                if not (ROOT / source).is_file():
                    raise ValueError(f"{rel}:{number}: missing primary source link {source}")
                for cid in by_path.get(source, ()):
                    location = (rel, number)
                    group = found.setdefault(cid, [])
                    if location not in group:
                        group.append(location)
    return found


def semantic_locations(known: set[str]) -> dict[str, dict]:
    """Resolve each independently reviewed editorial breadcrumb in active TeX."""
    active = {p.relative_to(MANUSCRIPT.resolve()).as_posix(): p for p in reachable()}
    result = {}
    for entry in json.loads(SEMANTIC.read_text(encoding="utf-8"))["locators"]:
        cid = entry["id"]
        path = entry["tex"]
        if cid not in known or cid in result or path not in active:
            raise ValueError(f"{cid}: invalid, duplicate, or unreachable editorial locator {path}")
        lines = [
            i for i, line in enumerate(active[path].read_text(encoding="utf-8").splitlines(), 1)
            if entry["token"] in re.split(r"(?<!\\\\)%", line, maxsplit=1)[0]
        ]
        if len(lines) != 1:
            raise ValueError(f"{cid}: editorial locator in {path} resolved in {len(lines)} lines")
        result[cid] = {"tex": path, "line": lines[0], "scope": entry["scope"]}
    return result


def figure(counts: Counter) -> list[str]:
    total = sum(counts.values())
    scale = 9.0 / max(counts.values())
    lines = [r'\begin{figure}[htbp]', r'\centering',
             r'\begin{tikzpicture}[x=1cm,y=0.62cm]']
    for row, state in enumerate(STATES):
        y = -row
        width = counts[state] * scale
        lines.append(rf'\node[anchor=east,font=\small] at (-0.15,{y}) {{{state}}};')
        if width:
            lines.append(rf'\fill[black!{60 - 10 * row}] (0,{y - 0.3:.2f}) rectangle ({width:.3f},{y + 0.3:.2f});')
        lines.append(rf'\node[anchor=west,font=\small] at ({width + 0.1:.3f},{y}) {{{counts[state]}}};')
    lines += [r'\end{tikzpicture}',
              rf'\caption{{Registered claim states ({total} claims), drawn from \texttt{{record/claims.json}}. '
              r"``Proved'' is the registered project scope, not external refereeing.}",
              r'\label{fig:registry-status}', r'\end{figure}']
    return lines


def render() -> str:
    data = json.loads((ROOT / 'record/claims.json').read_text(encoding='utf-8'))
    claims = sorted(data['claims'], key=lambda c: (c["id"].rsplit("-",1)[0], int(c["id"].rsplit("-",1)[1])))
    known = {c['id'] for c in claims}
    counts = Counter(c['state'] for c in claims)
    unknown = set(counts) - set(STATES)
    if unknown:
        raise SystemExit(f'Unknown claim states: {sorted(unknown)}')
    where = mentions(known)
    proof_links = primary_source_mentions(claims)
    editor = semantic_locations(known)
    out = [
        r'\section*{Appendix A: Claim index}',
        r'This index is generated from \path{record/claims.json} by',
        r'\path{computations/maintenance/render_appendix_a.py}.',
        f'The registry contains {len(claims)} claims: {counts["proved"]} proved, '
        f'{counts["verification-pending"]} verification-pending,',
        f'{counts["conditional"]} conditional, {counts["open"]} open and '
        f'{counts["refuted"]} refuted. ``Proved\'\' denotes the registered project scope,',
        r"not independent external refereeing. The table maps each ID to its current",
        r"mentions in the manuscript's reachable TeX inputs, excluding the generated index, concordance and snapshot;",
        r'Short claim IDs and explicit inclusive TRACE ranges count as prose locators.',
        rf'{len(where)} entries have an explicit ID locator; a superscript $p$ marks a verified literal link to the primary source.',
        r'A superscript $e$ marks an editorially matched passage, whose scope can be a proof, summary, or open question.',
        rf'{len(set(where) | set(proof_links) | set(editor))} entries have at least one locator; all {len(claims)} have a scope entry in Appendix~C.',
        r'Rows list up to six selected locators to keep the printed table readable; the',
        r'\href{https://github.com/ChurilovMaksim/BGS/blob/main/record/manuscript_coverage.json}{coverage map} retains every detected location.',
        r'No explicit prose locator does not prove that the argument is absent. The authoritative source records',
        r'the proof, evidence, or outstanding obligation as applicable. The Lines I--N results (BGS-TRACE-211 onwards,',
        r'including the conditional Theorem R$\sharp$-mod v5, BGS-TRACE-325) are summarised',
        r'in the chapter of Section~\ref{sec:lines-I-N}; many of their ingredients are',
        r'still located by topic rather than individual prose labels. File line numbers are navigation, not proof certification.',
    ]
    out += figure(counts)
    out += [
        r'\begin{center}', r'\small', r'\renewcommand{\arraystretch}{1.13}',
        r'\begin{longtable}{>{\raggedright\arraybackslash}p{0.18\textwidth}>{\raggedright\arraybackslash}p{0.16\textwidth}>{\raggedright\arraybackslash}p{0.52\textwidth}}',
        r'Claim ID & State & Manuscript locators (TeX stem and line) \\', r'\hline', r'\endfirsthead',
        r'Claim ID & State & Manuscript locators (TeX stem and line) \\', r'\hline', r'\endhead',
    ]
    def locator(file: str, line: int, mark: str = "") -> str:
        # Keep printed locators short and link to the precise repo path/line.
        leaf = Path(file).stem
        href = rf"https://github.com/ChurilovMaksim/BGS/blob/main/manuscript/{file}\#L{line}"
        return rf"\href{{{href}}}{{\nolinkurl{{{leaf}}}:{line}}}" + (
            rf"\textsuperscript{{{mark}}}" if mark else "")

    for claim in claims:
        refs = where.get(claim['id'], [])
        literal = set(refs)
        locations = [(f, n, False) for f, n in refs]
        locations += [(f, n, True) for f, n in proof_links.get(claim['id'], [])
                      if (f, n) not in literal]
        cells = [locator(f, n, "p" if proof else "") for f, n, proof in locations]
        editorial = editor.get(claim['id'])
        if editorial:
            f, n = editorial["tex"], editorial["line"]
            if (f, n) not in {(src, line) for src, line, _ in locations}:
                cells.append(locator(f, n, "e"))
        shown = cells[:6]
        if len(cells) > len(shown):
            shown.append(rf"\emph{{{len(cells)-len(shown)} more in the coverage map}}")
        cell = '; '.join(shown) if shown else '--- (no explicit prose locator)'
        cid = claim['id']
        out.append(rf'\hyperlink{{bgs-scope-{cid}}}{{\texttt{{{cid}}}}} & {claim["state"]} & {cell} \\')
    out += [r'\end{longtable}', r'\end{center}']
    return '\n'.join(out) + '\n'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail if the committed appendix is stale')
    args = parser.parse_args()
    text = render()
    if args.check:
        current = TARGET.read_text(encoding='utf-8') if TARGET.exists() else ''
        if current != text:
            print('appendix A is stale; run computations/maintenance/render_appendix_a.py', file=sys.stderr)
            return 1
        print('appendix-a: OK')
        return 0
    TARGET.write_text(text, encoding='utf-8')
    print(f'wrote {TARGET.relative_to(ROOT)}')
    return 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
    sys.exit(main())
