#!/usr/bin/env python3
"""Render the programme status page and the generated registry family tables.

STATUS.md (repository root) is rendered in full from record/claims.json,
record/errata.json and record/claim_integration_epochs.json.
mathematics/results.md keeps its hand-written analytical text; only the
closing family tables between the GENERATED markers are rendered here,
from record/claims.json, and the hand-written prose is carried through
byte-for-byte.

The two root README front-page snapshots and the root RESULTS.md registry/Lean
trust census are also rendered from the registry and active project sources.
These surfaces are navigation, not status authorities: registered status
is controlled by record/claims.json (see SOURCE_OF_TRUTH.md), and the
dated narrative of status changes lives in record/claim_ledger.md.
"""
from __future__ import annotations

import argparse
import json
import html
import hashlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAIMS = ROOT / "record" / "claims.json"
ERRATA = ROOT / "record" / "errata.json"
EPOCHS = ROOT / "record" / "claim_integration_epochs.json"
STATUS = ROOT / "STATUS.md"
RESULTS = ROOT / "mathematics" / "results.md"

STATES = ("proved", "verification-pending", "conditional", "open", "refuted")
BEGIN = "<!-- BEGIN GENERATED: registered family tables (render_status.py). Do not edit this section by hand. -->"
END = "<!-- END GENERATED: registered family tables (render_status.py) -->"

def esc(value: object) -> str:
    return str(value).replace("|", r"\|").replace("\n", " ")

def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))

def area_of(claim_id: str) -> str:
    return claim_id.split("-")[1]

def registry_rows() -> list[dict]:
    return sorted(load(CLAIMS)["claims"], key=lambda row: (row["id"].rsplit("-",1)[0], int(row["id"].rsplit("-",1)[1])))

def render_status() -> str:
    claims_data = load(CLAIMS)
    rows = sorted(claims_data["claims"], key=lambda row: (row["id"].rsplit("-",1)[0], int(row["id"].rsplit("-",1)[1])))
    by_state = Counter(row["state"] for row in rows)
    areas = sorted({area_of(row["id"]) for row in rows})
    by_area_state = {area: Counter() for area in areas}
    for row in rows:
        by_area_state[area_of(row["id"])][row["state"]] += 1
    open_rows = [row for row in rows if row["state"] == "open"]
    errata = load(ERRATA)
    epochs = load(EPOCHS)
    extension = epochs["external_dependency_extension"]
    out = [
        "# Programme status",
        "",
        "This file is generated from `record/claims.json`, `record/errata.json`",
        "and `record/claim_integration_epochs.json` by",
        "`computations/maintenance/render_status.py`. Do not edit it by hand.",
        "",
        "It is the single current-status page of the programme, and it is a",
        "navigation surface, not a status authority. Registered statuses are",
        "controlled by [`record/claims.json`](record/claims.json); see",
        "[`SOURCE_OF_TRUTH.md`](SOURCE_OF_TRUTH.md) for how disagreements",
        "between surfaces are resolved. The dated narrative of status changes",
        "and scope is [`record/claim_ledger.md`](record/claim_ledger.md).",
        "",
        "## Registered claims",
        "",
        f"Registry schema `{claims_data['schema']}`; registry updated",
        f"**{claims_data['updated']}**. **{len(rows)} registered claims.**",
        "",
        "| Registered state | Claims |",
        "|---|---:|",
    ]
    for state in STATES:
        out.append(f"| {state} | {by_state.get(state, 0)} |")
    out.append(f"| **Total** | **{len(rows)}** |")
    out += [
        "",
        "“Proved” reports the project registry at its stated scope, not",
        "external refereeing. The complete per-claim surface is the generated",
        "[`record/claim_registry.md`](record/claim_registry.md).",
        "",
        "## Claims by family and state",
        "",
        "| Family | " + " | ".join(STATES) + " | Total |",
        "|---|" + "---:|" * (len(STATES) + 1),
    ]
    for area in areas:
        counts = by_area_state[area]
        cells = " | ".join(str(counts.get(state, 0)) for state in STATES)
        out.append(f"| {area} | {cells} | {sum(counts.values())} |")
    totals = " | ".join(str(by_state.get(state, 0)) for state in STATES)
    out.append(f"| **Total** | {totals} | **{len(rows)}** |")
    out += [
        "",
        "## Open programme obligations",
        "",
        f"{len(open_rows)} registered claims are open. Their closure",
        "conditions are registered per claim in `record/claims.json` and",
        "rendered in full in the [claim registry](record/claim_registry.md).",
        "",
        "| Claim | Title | Authoritative source |",
        "|---|---|---|",
    ]
    for row in open_rows:
        out.append(
            f"| `{row['id']}` | {esc(row['title'])} | "
            f"[{row['source']}]({row['source']}) |"
        )
    out += [
        "",
        "## Corrections",
        "",
        f"Errata registry schema `{errata['schema']}`; updated",
        f"**{errata['updated']}**; **{len(errata['entries'])} registered entries**.",
        "The status authority for corrections is",
        f"`{errata['status_authority']}`; the generated reader-facing index",
        "is [`ERRATA.md`](ERRATA.md).",
        "",
        "## Registry integration record",
        "",
        f"Epoch record schema `{epochs['schema']}`, base epoch",
        f"`{epochs['base_epoch']}`, reviewed **{epochs['reviewed_on']}**.",
        f"It records {len(epochs['after_wave3'])} follow-on claims adopted after",
        f"wave 3 and {len(epochs['historical_claim_amendments'])} historical claim",
        "amendments admitted through the epoch amendment channel, and an",
        f"external-dependency extension of {len(extension['added_ids'])} external IDs.",
        "",
        "## Reading the status surfaces",
        "",
        "- [Source of truth](SOURCE_OF_TRUTH.md) — the authority order for",
        "  resolving disagreements between surfaces.",
        "- [Claim ledger](record/claim_ledger.md) — dated narrative of",
        "  status changes and evidentiary scope.",
        "- [Claim registry](record/claim_registry.md) — the complete",
        "  generated per-claim view of the registry.",
        "- [Theorem families and their limits](mathematics/results.md) —",
        "  analytical index of the theorem families, with generated",
        "  registry family tables.",
        "- [Open questions](mathematics/open_questions.md) — the maintained",
        "  open-problem surface.",
        "- [Corpus atlas](docs/corpus_atlas.md) — generated navigation",
        "  over the whole corpus.",
        "",
    ]
    return "\n".join(out)

def render_results_block(rows: list[dict]) -> str:
    by_state = Counter(row["state"] for row in rows)
    areas = sorted({area_of(row["id"]) for row in rows})
    summary = ", ".join(f"{by_state.get(state, 0)} {state}" for state in STATES)
    out = [
        BEGIN,
        "",
        "## Registered theorem families (generated)",
        "",
        "This closing section is generated from `../record/claims.json`",
        "by `../computations/maintenance/render_status.py`; the analytical",
        "text above it is hand-written and preserved. Registered status is",
        "controlled by claims.json; the complete per-claim surface, with",
        "boundaries and closure conditions, is the generated",
        "[claim registry](../record/claim_registry.md).",
        "",
        f"**{len(rows)} registered claims: {summary}.**",
    ]
    for area in areas:
        area_rows = [row for row in rows if area_of(row["id"]) == area]
        noun = "claim" if len(area_rows) == 1 else "claims"
        out += [
            "",
            f"### {area} family ({len(area_rows)} {noun})",
            "",
            "| Claim | State | Title |",
            "|---|---|---|",
        ]
        for row in area_rows:
            out.append(
                f"| `{row['id']}` | **{row['state'].upper()}** | "
                f"{esc(row['title'])} |"
            )
    out += ["", END]
    return "\n".join(out) + "\n"

def render_results() -> str:
    if not RESULTS.is_file():
        raise SystemExit("mathematics/results.md is missing; refusing to render")
    current = RESULTS.read_text(encoding="utf-8")
    if current.count(BEGIN) > 1 or current.count(END) > 1:
        raise SystemExit("mathematics/results.md: duplicated GENERATED markers")
    if BEGIN in current:
        if END not in current or current.index(END) < current.index(BEGIN):
            raise SystemExit("mathematics/results.md: malformed GENERATED markers")
        prose = current[: current.index(BEGIN)]
    else:
        prose = current
    return prose.rstrip("\n") + "\n\n" + render_results_block(registry_rows())

README_BEGIN = "<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->"
README_END = "<!-- END GENERATED: front page registry snapshot (render_status.py) -->"

def render_readme(path: Path, russian: bool) -> str:
    """Replace only the explicitly marked registry snapshot; never edit exposition."""
    current = path.read_text(encoding="utf-8")
    if current.count(README_BEGIN) != 1 or current.count(README_END) != 1:
        raise SystemExit(f"{path.name}: missing or duplicated front page markers")
    left = current.index(README_BEGIN)
    right = current.index(README_END)
    if right <= left:
        raise SystemExit(f"{path.name}: malformed front page markers")
    rows = registry_rows()
    state = Counter(row["state"] for row in rows)
    by_id = {row["id"]: row for row in rows}
    trace = [row for row in rows if area_of(row["id"]) == "TRACE"]
    recent = trace[-16:][::-1]
    if russian:
        lines = [
            README_BEGIN, "",
            f"**{len(rows)} зарегистрированных утверждений; последний TRACE: {trace[-1]['id']}.**",
            f"Доказано в заявленном объёме: {state['proved']}; на проверке: {state['verification-pending']}; условных: {state['conditional']}; открытых: {state['open']}; опровергнутых: {state['refuted']}.",
            "",
            f"Центральные задачи: BGS-BGS-001 — **{by_id['BGS-BGS-001']['state']}**; BGS-TRACE-005 — **{by_id['BGS-TRACE-005']['state']}**.",
            "",
            "### Последние зарегистрированные TRACE",
            "",
            "Ниже — точные названия из англоязычного реестра, а не утверждение о доказанности всей программы. Ссылка ведёт на канонический источник; ограничения приведены в реестре.",
            "",
            "| ID | Результат | Статус |", "|---|---|---|",
        ]
    else:
        lines = [
            README_BEGIN, "",
            f"**{len(rows)} registered claims; latest TRACE: {trace[-1]['id']}.**",
            f"Proved at stated scope: {state['proved']}; verification pending: {state['verification-pending']}; conditional: {state['conditional']}; open: {state['open']}; refuted: {state['refuted']}.",
            "",
            f"Central obligations: BGS-BGS-001 — **{by_id['BGS-BGS-001']['state']}**; BGS-TRACE-005 — **{by_id['BGS-TRACE-005']['state']}**.",
            "",
            "### Latest registered TRACE results",
            "",
            "Titles and states are generated from the current checked-in registry. Each link leads to the canonical source; its exact boundary is recorded in the registry.",
            "",
            "| ID | Result | State |", "|---|---|---|",
        ]
    def safe_title(value: str) -> str:
        # Keep names readable; do not activate Markdown math or table delimiters.
        return html.escape(value).replace("|", "&#124;").replace("$", "&#36;").replace(chr(92), "&#92;").replace("\n", " ")
    for row in recent:
        if not (ROOT / row["source"]).is_file():
            raise SystemExit(f"missing source for {row['id']}")
        lines.append(f"| [{row['id']}]({row['source']}) | {safe_title(row['title'])} | {row['state']} |")
    lines += ["",
        "[Все статусы и границы](STATUS.md) · [полный реестр](record/claim_registry.md) · [хронология](record/claim_ledger.md)." if russian else
        "[All statuses and boundaries](STATUS.md) · [complete registry](record/claim_registry.md) · [dated ledger](record/claim_ledger.md).",
        "", README_END]
    return current[:left] + "\n".join(lines) + current[right + len(README_END):]

MANUSCRIPT_BEGIN = "<!-- BEGIN GENERATED: manuscript snapshot (render_status.py). Do not edit by hand. -->"
MANUSCRIPT_END = "<!-- END GENERATED: manuscript snapshot (render_status.py) -->"


def render_manuscript_readme(path: Path) -> str:
    """Never identify a dated build with a different PDF or changed TeX inputs."""
    current = path.read_text(encoding="utf-8")
    if current.count(MANUSCRIPT_BEGIN) != 1 or current.count(MANUSCRIPT_END) != 1:
        raise SystemExit("manuscript/README.md: invalid snapshot markers")
    left, right = current.index(MANUSCRIPT_BEGIN), current.index(MANUSCRIPT_END)
    if right <= left:
        raise SystemExit("manuscript/README.md: malformed snapshot markers")
    pdf = path.parent / "BGS_unified.pdf"
    receipt_path = path.parent / "current_snapshot.json"
    receipt = load(receipt_path)
    def digest(p: Path) -> str:
        return hashlib.sha256(p.read_bytes()).hexdigest()
    chunked = receipt.get("artifact_storage") == "exact_byte_parts_v1"
    if chunked:
        # Transport limit: the current PDF is deposited as exact byte parts;
        # verify every part and the aggregate artifact, never the older direct PDF.
        try:
            from .manuscript_pdf_parts import verify_parts
        except ImportError:
            from manuscript_pdf_parts import verify_parts
        try:
            pdf_hash, pdf_bytes = verify_parts(ROOT, receipt)
        except (ValueError, OSError, TypeError) as exc:
            raise SystemExit(f"invalid chunked manuscript artifact: {exc}") from exc
    else:
        pdf_hash, pdf_bytes = digest(pdf), pdf.stat().st_size
    matched = (receipt.get("status") == "PASS" and receipt.get("sources_unchanged") is True
               and receipt.get("forbidden_warnings") == []
               and receipt.get("pdf_sha256") == pdf_hash
               and receipt.get("pdf_bytes") == pdf_bytes
               and type(receipt.get("page_count")) is int and receipt["page_count"] > 0)
    lines = [MANUSCRIPT_BEGIN, "", "## Checked-in PDF artifact", ""]
    if chunked:
        lines += ["The full current PDF is stored as verified exact byte parts for reproducible artifact transport. The direct `BGS_unified.pdf` is a historical snapshot, not this build.", "", "Reconstruct the identical PDF with `python computations/maintenance/manuscript_pdf_parts.py --output BGS_unified_current.pdf` from the repository root.", ""]
        lines += [f"- [{Path(part['path']).name}]({Path(part['path']).relative_to('manuscript').as_posix()}) — {part['bytes']} bytes." for part in receipt['pdf_parts']]
        lines.append("")
    if matched:
        lines += [f"**{receipt['page_count']} pages**; verified typesetting build on "
                  f"{receipt['started_utc'][:10]} with {receipt['engine']}.", "",
                  f"SHA-256: `{pdf_hash}`.", ""]
        sources = receipt.get("source_sha256", {})
        try:
            from .build_unified_manuscript import inputs
        except ImportError:
            from build_unified_manuscript import inputs
        try:
            source_match = bool(sources) and inputs(ROOT)==sources
        except (ValueError,OSError):
            source_match = False
        lines.append("The recorded TeX input hashes match the checked-in source." if source_match else
                     "**The TeX inputs have changed since this build.** The PDF is a historical snapshot until rebuilt.")
    else:
        lines += ["**The checked-in PDF does not match the stored build receipt.** "
                  "Its page count and source correspondence are not certified here.", "", f"SHA-256: `{pdf_hash}`."]
    lines += ["", "[Build receipt](current_snapshot.json). Typesetting verification does not certify mathematical truth.",
              "", "To store a new verified snapshot, first archive the exact current receipt using the history procedure below; run the manuscript builder with `--publish --artifact-label NEW_LABEL`, then rerun `render_status.py`. The builder never overwrites the historical direct PDF or deletes prior byte parts.",
              "", MANUSCRIPT_END]
    return current[:left] + "\n".join(lines) + current[right + len(MANUSCRIPT_END):]


HISTORY_BEGIN = "<!-- BEGIN GENERATED: manuscript history (render_status.py). Do not edit by hand. -->"
HISTORY_END = "<!-- END GENERATED: manuscript history (render_status.py) -->"


def render_manuscript_history(path: Path, current: str) -> str:
    """Derive newest archived receipts from the immutable index, not a stale table."""
    if current.count(HISTORY_BEGIN) != 1 or current.count(HISTORY_END) != 1:
        raise SystemExit("manuscript/README.md: invalid history markers")
    left, right = current.index(HISTORY_BEGIN), current.index(HISTORY_END)
    if right <= left:
        raise SystemExit("manuscript/README.md: malformed history markers")
    try:
        from .manuscript_pdf_parts import validate_history_index
    except ImportError:
        from manuscript_pdf_parts import validate_history_index
    rows = validate_history_index(load(path.parent / "artifact_history.json"))
    for row in rows:
        label, pages = row.get("label"), row.get("page_count")
        if (not isinstance(label, str) or not label.strip()
                or any(c in label for c in "\r\n|")
                or type(pages) is not int or pages <= 0):
            raise ValueError("invalid historical snapshot label or page count")
    lines = [HISTORY_BEGIN, "",
             f"Latest {min(len(rows), 8)} of {len(rows)} indexed archived snapshots (newest first). "
             "See the [complete immutable index](artifact_history.json) for all receipts.", "",
             "| Snapshot | Pages | Exact immutable receipt |",
             "|---|---:|---|"]
    for row in reversed(rows[-8:]):
        commit = row["commit"]
        label = html.escape(row["label"]).replace("_", " ")
        lines.append(f"| {label} | {row['page_count']} | [GitHub: {commit[:10]}]"
                     f"(https://github.com/ChurilovMaksim/BGS/blob/{commit}/manuscript/current_snapshot.json) |")
    lines.extend(["", HISTORY_END])
    return current[:left] + "\n".join(lines) + current[right + len(HISTORY_END):]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    # Keep the root research index synchronized with the status surfaces.
    # This includes the active Lean source census, which can change without
    # a registry state change. CI also checks its dedicated generator.
    import render_results as public_results
    targets = [(STATUS, render_status()), (RESULTS, render_results()),
               (ROOT / "RESULTS.md", public_results.render(ROOT)),
               (ROOT / "README.md", render_readme(ROOT / "README.md", False)),
               (ROOT / "README.ru.md", render_readme(ROOT / "README.ru.md", True)),
               (ROOT / "manuscript/README.md", render_manuscript_history(ROOT / "manuscript/README.md", render_manuscript_readme(ROOT / "manuscript/README.md")))]
    if args.check:
        stale = [
            str(path.relative_to(ROOT))
            for path, expected in targets
            if not path.is_file() or path.read_text(encoding="utf-8") != expected
        ]
        if stale:
            raise SystemExit(
                "status surfaces are stale; run render_status.py: "
                + ", ".join(stale)
            )
        print("status-render: OK")
        return 0
    for path, text in targets:
        path.write_text(text, encoding="utf-8")
        print(path.relative_to(ROOT))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
