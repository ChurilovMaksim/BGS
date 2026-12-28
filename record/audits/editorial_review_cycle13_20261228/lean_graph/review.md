# Lean import reachability and lexical census

Exact baseline local commit `156c73bf763a9ef860e2a88f467b617194b23b19` (public commit `d6d34a4e57c311d5c9509fe6bd56be735fce5906`, identical tree `4f647279871de1d3636fafba8ab8de44445178ec`). The prior repository-structure regex omitted **20 actual local import edges**, chiefly `public import` headers, and could falsely count a commented import as reachable. The prior registry scanner also omitted the public forms; the results generator used an independent non-nesting comment regex. On this snapshot the redundant direct imports from the root made all 706 sources reachable despite the missed edges. No earlier proof or file link is invalidated just by this parser defect.

The three static consumers now share one restricted literal header graph and nested-comment/ordinary-string masking. It rejects missing/aliased sources and cycles, ignores commented and body-quoted imports, recognizes ordinary, public, meta and all import headers within the project's literal one-directive-per-line convention. It deliberately does not claim support for all Lean syntax, macros, or elaboration. The results count still includes 705 leaf modules and 37 lexical `native_decide` occurrences in nine files.

Independent comparison used **the actual pinned Lean 4.33.1 parser**, not the new Python parser. The script calls `Lean.Parser.parseHeader`; all 706 source headers were parsed with exit 0, no error diagnostics, and every one of the 817 local edges matched the new restricted static scanner. Exact source SHA-256 values and both parser outputs are bound in the comparison. The four regression cases, including commented-orphan, missing/cycle, and import-modifier negatives, passed under Python and Python -O; the two prior registry link tests and actual repository/registry/results gates passed. No theorem proof or native invocation is upgraded by this source-graph check.

Reproduce from repository root with the pinned compiler available as `lean`:

```bash
D=record/audits/editorial_review_cycle13_20261228/lean_graph
lean --run "$D/parse_headers.lean" formalization/Bgs.lean \
  $(find formalization/Bgs -name '*.lean' | sort) > /tmp/lean_headers.jsonl
python "$D/compare_headers.py" --headers /tmp/lean_headers.jsonl --output /tmp/lean_comparison.json
python -m unittest discover -s computations/maintenance/tests -p test_lean_source_graph.py -v
```

The recorded report is bound to the exact baseline source bytes. Later edits can legitimately change hashes or edges; rerun the actual Lean parser first instead of treating old output as current.

A fifth regression test now covers the active-source admission gate. Literal `sorry`, `admit`, `sorryAx` and `axiom` tokens in active modules fail the structure gate; comments, ordinary/raw strings and conventional character literals are masked. All 706 baseline active sources have zero such lexical tokens. This is intentionally a *source* guard, not a proof of absence of elaborator-generated axioms; a future compiled-environment trust policy remains separate. Current native-decide calls are not banned by this check.
