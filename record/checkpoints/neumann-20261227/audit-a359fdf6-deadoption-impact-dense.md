# Independent impact audit of historical de-adoptions at latest main

27 December 2026. **PASS for the dependency impact of exactly TRACE639/641/658 on all 106 consolidation additions.** No proof or repository edit. Latest main `a359fdf6e9a882bb3f2b9891f8c438ad1ff5874d`; previous exact audited consolidation tree `c23d1f34c90cd4d506378a9a7086b9a8380344d4` (prior main `2730f79783de8e573d14135bdd76330615722480`). Local latest-main worktree `/tmp/bgs-consolidation-a359fdf6` read after resolver stage: 1,695 rows, all latest main 1,589 claim and verification inventory rows identical in full value, all 106 added rows identical to c23, no new-ID collisions. No inference of exact later commit head, mandatory CI or branch approvals from this local dependency audit.

## Exact registry impact

Independently recomputed every scientific prerequisite edge from actual merged `record/claims.json` and compared exact edge set to `record/scientific_dependencies.json`. Each de-adopted claim has `state=verification-pending` in actual merged rows, preserving latest main. Reverse-graph BFS from each ID, including old and new descendants, gives:

| De-adopted claim | Source | Direct descendants among all 1,695 | Transitive descendants among all 1,695 | Affected new IDs and paths |
|---|---|---:|---:|---|
| BGS-TRACE-639 | `mathematics/fixed-map/physical_native_dense_phase_two_angles_full.md` | 0 | 0 | none |
| BGS-TRACE-641 | `mathematics/fixed-map/physical_native_dense_phase_signed_palette.md` | 0 | 0 | none |
| BGS-TRACE-658 | `mathematics/fixed-map/physical_native_uncut_natural_triple_crossover.md` | 0 | 0 | none |

This is strictly stronger than no direct dependence among the 106 additions: there is no transitive path at all from these nodes to any addition. Actual main changes elsewhere include six `verification-pending`→`proved` transitions 356–361, and exactly the three de-adoptions proved→pending above. This note does not review every other changed historical statement or evidence attachment.

## Actual mathematical source use beyond graph metadata

From the 106 new claims recursively traverse every scientific prerequisite; inclusive closure size 851 claim IDs. Scan 839 distinct exact versioned source files (current a359 main bytes for inherited claims, c23 bytes for additions). Search punctuation/spacing/case variants of TRACE639/641/658, all three full source filenames, distinctive title text and the known withdrawn input mechanisms. Zero hits. Then expand the closure through every registered `proof_dependencies` Markdown path, associate companion paths with registered claim sources and repeat prerequisite recursion: still exactly 851 IDs, no withdrawn ID; 904 distinct source/companion files read, zero missing files, zero matches. Specific patterns included missing proof P `dense_phase_arbitrary_angle`, missing first-schedule tail Y `dense_phase_multiplicity_tail`, missing compound-run Q `dense_phase_compound_run_law`, plus 'within-slot relay', 'one-module shifter/arbitrary-angle', 'first-schedule bad-mark', 'full support exponent', 'near-linear incidence masks', 'same physical radius in near-linear', 'compound-run law/proof/crossover', 'Poisson onset/number/appearance of triple cycles', 'uncut triple crossover', 'perfectly matchable decoding class'.

Read actual status notices and historical review material. The withdrawn pieces are specific, not interchangeable with adjacent individually proved estimates:

- 639: finite additive basis valid; absent P §§2–3 one-module physical calibration and same-slot relay prevent unconditional simultaneous arbitrary-angle physical phase pairs at full support exponent. The 106 additions use neither that phase prescription nor the missing P.
- 641: local signed factor at same radius remains valid, but explicit disjoint near-linear incidence masks require unavailable first-schedule bad-mark Y; conditional repair does not close it. Independent natural minimum-break signs in TRACE644 not withdrawn. The new signed deletion proofs use actual narrow Weyl/winding masks and their own signed inclusion-exclusion, not a phase-sign threshold palette.
- 658: finite combinatorial ideal Poisson/dimer algebra survives; unavailable Q actual compound-run masses, unique terminal minima and growing-profile/angular laws prevent adoption of the physical uncut positive triple crossover. Not a signed unweighted trace result. No new proof invokes this compound-run law or Q; coherent winding and conditional moment proofs use other exact finite-cover/holonomy/Fourier calculations.

Thus **no new claim needs downgrade or conditionalization because of these three de-adoptions**, based on both exact reachability and expanded actual-source citation/mechanism checks. Text scans do not logically certify every old mathematical proof in 904 files; they are specific checks for these explicitly identified withdrawn statements and missing modules, in addition to prior independent scoped math reviews. Deregistered historical claims remain pending in latest main and must not be silently promoted. This audit does not override final mandatory independent CI/approvals or the unresolved literal BGS frontier.
