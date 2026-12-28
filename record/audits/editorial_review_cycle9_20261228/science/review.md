# Cycle 9 independent scientific/editorial receipt

Snapshot: local commit `3c706f3d6c485b5aee8aca55baf118f49fd578be`, exact tree `2e5036e8b07761173c0be96b24e2d8d1ef15c9f0`, remote same-tree commit `47035c43f70862bf280f7f3a7c0b776f3b8a012a`. Baseline claims registry SHA-256 `0d27634aa2ab602a12724c62e3c68bf94beea7d08c52bbccf3885b43bd043743`. No shared checkout edits or full manuscript builds by this worker. Scope: §§273–275, mathematical proof/source review, exact finite arithmetic/counting receipts, local typesetting corrections, and weak-vs-fixed-strength dependency audit. Existing proved scoped statuses unchanged.

## Isolated TeX patches

Sequentially against `manuscript/unified_sections/fixed_map_frontier.tex`:

| Section/ID | input SHA256 | output SHA256 | patch filename | patch SHA256 |
|---|---|---|---|---|
| 273/TRACE1801 | 8243ae89eb568883f05fda83449f31085b0af9b5ca6d4565a26a748e7ab9505f | 337cbd0bd2ce73f943be4ba5a3d2ccb56b5e18c3c545007af816f17b62317e0c | editor-fm-cycle9.patch | 9beb30f8ad0d55a913d3883e8b7f223ec019c40fe2097eabcee150283ee442d2 |
| 274/TRACE1802 | 337cbd0bd2ce73f943be4ba5a3d2ccb56b5e18c3c545007af816f17b62317e0c | 7d14bfba6feea20f8be81501dbce6608e2fb13c9488e8cb52864d862543ae785 | editor-fm-cycle9-neighbor274.patch | c8fe7d196dc8454852a9f5abe54e5a06e173f9cb57ae715ae5f7317fad9e6f3f |
| 275/TRACE1803 | 7d14bfba6feea20f8be81501dbce6608e2fb13c9488e8cb52864d862543ae785 | feaaed558f207b5967d4da46a93337fbdc1ac9e9739eab4d7061fb3f19864079 | editor-fm-cycle9-neighbor275.patch | c9141f2b225edcac8fd47d574550ca860d5c049042db5e2454dcd3c34515e5c0 |

Each patch passed `git apply --check` against shared checkout at time of its creation. The isolated combined output retains exactly all 62 displayed formulas, 50 equation tags, 20 section labels, and heading order. No new displayed formulas or theorem labels. Raw escaped carets and underscores removed from these sections, short `BgsSource` links replace long typewriter filenames. Per-section balanced math-dollar count 178/334/400, matched `\(`/`\)` counts 165/46/46, displays 17/22/23, no mixed delimiter state errors. Strict include/citation/label check on separate manuscript mirror: 125 inputs, 126 files, 82 cited keys, 111 bibliography keys, 3657 labels, 1811 references, zero duplicate/unresolved labels/errors; output `static-audit.json`.

## Canonical source alignment

`canonical-scope-1801-1803.patch` SHA256 `80d7c6e924f55baf3b862ead099ee2d60237fa4cbf738c4975b7c7a9f5a38d92`; shared `git apply --check` PASS. Tight corrections only; displayed formulas unchanged; no status promotion.

| ID / exact source | baseline SHA256 | edited SHA256 |
|---|---|---|
| TRACE1801 `mathematics/fixed-map/native-broad-monitor-exact-logarithmic-leakage.md` | 50f80b9bf646caf562ce3481b8130fc03d22a18ccc4df5ca484f09ac78c91266 | 3eccf07bef7cd6aa7a5adcecf7f37193581d0228f53406fbaca80e3d2cbfdded |
| TRACE1802 `mathematics/fixed-map/native-harmonic-schur-all-permutation-genus.md` | 5af7657274550e9af76d947a664ceb8c608eaf26771ebd916dbc3948be8e5f98 | 4c8369fb1247e5ca4639dd448338b44aa221d58ef353d53bb8d788b9482cfbb2 |
| TRACE1803 `mathematics/fixed-map/native-harmonic-schur-repeated-diagram-companion.md` | cb0482b931bc0b1e6cd313aac6085958bd3b23caac47d65ff3823bf7d2cd7a47 | 0e0a51d72978a3a626184df408cf7c3cf1134d4747b7f84e99d75d0a67d28995 |

## Mathematical review and precise corrections

**1801:** First-order surviving subspace argument, unique carrier isolated from its negative orbit, correct forward/backward exit dates in `[0,2H+1]`, composite-modulus unit determinant Lie connectivity, algebraic-entry Gram determinant and grouped Lindemann–Weierstrass specialization all consistent. The generator `𝒜` is self-adjoint (not the unitary Q(s)); logarithmic q refers to least admissible H, not arbitrary H below orbit period. Qualitative strict loss at each nonzero algebraic s, including Nτ, does not supply a loss uniform in N, half-contraction, or useful finite-time bound. Source historical digests preserved as historical, not latest source snapshot. No transfer of small-s metric to fixed physical pin.

**1802:** Casimir bands disjoint under X r³/√N→0. Schur orthogonality gives the exact dim/multiplicity factor, no forced scalar Aλ; Haar auxiliary integral degree R=r+d static and needs no actual degree-2r native hypothesis. Matched padded permutation support ≤2d, 4d total transpositions, Catalan local cost R^{32d}, final N^{49d}, all checked. Adjacent-genus ratio (needed for *individual* genus (3), not just leading-relative bound) specifically TRACE1752, not solely TRACE1730. Range floor r=N^γ requires γ≥0; γ=0 gives r=1 and only G=0. Weak triangular β→0 explicit. No proof-breaking discrepancy.

**1803:** Deterministic completion preserving multiset defect, preimage cardinality, harmonic vanishing d<D, exact row/column group multiplicity per attainable permutation, positive factorial law, and multivariate positive tilt all consistent. Correct ambiguous equation reference to primary TRACE1802 gauge corridor (1), not companion monomial equation (1); absolute normalized combination denominator must be positive in its stated representation and all monomials use the same h,m law; fixed l weak limit with r→∞; joint tail requires l≥1, positive thresholds and 0<η<1, chosen ε_N uniform error. Tail comparison is logarithmic, not probability ratio; no point-dependent phase or literal pin inference. No proof-breaking discrepancy.

## Reproducible independent finite constituents

Run `python replay1801_arithmetic.py`, `python replay1802_counting.py`, `python replay1803_counting.py`. These are standalone integer/combinatorial checks, not full native analytic proofs or Lean formalizations.

| script | SHA256 | log SHA256 | checks |
|---|---|---|---|
| replay1801_arithmetic.py | b25d35faff16f29b72c2cf114de5bb371031623b8771f528c0ac9a9c3136d510 | 2298c2a0d48216f2e254701b76213403460ebf6814f23d4622bc0c1ea2cb1ef0 | 57 support sites, exact carrier orders n=1..12 via modular exponentiation and prime-divisor tests, 33272 nonzero labels each both forward/backward exits in representative no-wrap boxes, 7 odd-modulus Lie label graphs incl composite; PASS |
| replay1802_counting.py | 7dada2b6562a4d128b18cca65a2b1dd041f16b0092eb25c93f2787bd894f2de7 | f0fa1110cba44ecb39b859b492e12799b9f346e41aef26422c70e0a3e8cf1e60 | 2231 auxiliary tuple pairs, 406 compatible permutations, 118004 directed Catalan/transposition edges degrees2–7, exact strict example gauge margins 8/175,61/350,11/350,17/200; PASS |
| replay1803_counting.py | b62b3551a23575072da41f02a01ff30d64c3192f7ff8e65bdf444be984a1ed90 | 13b1ac81f62e9359cfcaca61b076936a1148007be7b1ef50b8bc2759c68bf638 | 15548 repeated/mismatch tuple pairs, 8732 compatible cases, 2742 forced-zero cases, 1364 positive coordinate lists and 533416 row-column pairs; PASS |

No effective fixed-pin leakage estimate, full finite Haar matrix integral, or native harmonic contraction tested here; all checked only stated constituent scope.

## Downstream scope audit (baseline graph and proof sources)

Run `python downstream_census.py` in a checkout with baseline commit. It reads `git show` at the exact baseline, traverses the registry reverse graph and hashes exact sources. Script SHA `820372022b838100d724c7a8da8d8fb54ef39eb5920ef8748e2dcaf31af24707`; reproducible JSON SHA `869fec8df19105550993a236790b58977ac6610fd658e21e33b01f3a1c9f7d83` (byte-identical replay).

- TRACE1801: no registered descendants at baseline. Qualitative fixed-algebraic monitored leakage does not discharge TRACE1800's quantitative hypothesis.
- TRACE1802: direct 1803,1805,1808; transitive 1803,1805,1808,1815. TRACE1803: direct 1805,1808; transitive 1805,1808,1815. TRACE1787 direct 1788,1789,1790,1791,1802,1803,1805,1808; transitive also 1815. Full manifest records source paths/SHA/dependencies.
- The raw gauge corridor entails M_N(H_N)≥√N r and (X/N) r² M_N(H_N)→0, hence Xr³/√N→0. Therefore β²=X/N=o(N^{-1/2}r^{-3}), β=o(N^{-1/4}r^{-3/2}). Actual β=Nτ at fixed τ>0 gives X=τ²N³ and Xr³/√N=τ²N^{5/2}r³→∞ for any r≥1. These are asymptotically disjoint regimes. Exact common compatible law/cover representation may be used at all strengths, but harmonic decay/factorial/entry/phase laws from this corridor may not.
- TRACE1805 `native-harmonic-joint-matrix-entry-cdf.md` SHA 1e6df1b657f8ad35331557f4ae6c05a763fa906d2e411858e9ccf34aa3fd9489, §1 explicitly inherits X/logN→∞ and raw gauge, r→∞. Joint rectangle estimates use weak actual repeated Schur moments; no literal fixed-strength law. Its attached `native-harmonic-projective-complex-entry-clt.md` SHA 2cd5d837647eb87f24e43e8160094ef3e0af6b6f0daf301e10d955d8c582abbb explicitly retains weak corridor and marks independent common scalar; no raw angle or fixed-strength conclusion.
- TRACE1808 `native-unbalanced-harmonic-chosen-gauge-complex-law.md` SHA b984c595539f66e2f82791356038185fe0bd6a34be9527dea7afc509c518b7fa, exact ordinary chosen gauge prescribed independently of β; its complex Gaussian laws rely on explicit weak (2), β Taylor/gauge, and balanced moment results. §Gauge boundary excludes fixed τ and selected pin. No hidden fallback to fixed physical.
- TRACE1815 `native-compatible-exact-scalar-deck-symmetry-revised.md` SHA e9e8c320e4d73fc94a115d46ecdabb665c60a00f1392db69a4d38801c04414a3, genuinely all-strength theorem. Opening and §1 use TRACE1808 only for the explicit matrix representative, not its weak Gaussian laws. Exact ordinary integer-Weyl covariance, finite scalar Gauss averages and qualitative LW at algebraic β are independent of weak decay. §4's actual fixed-strength tightness invokes TRACE1613(1) only, exact source `native_literal_heisenberg_uniform_deck_conditional_energy.md` SHA b9ecc0f81b7c027da68cc682d8b462efb9d989d64104d81a42081f8f5ac03713; that theorem assumes β=Nτ and proves uniform *conditional average* second energy 1+inverse-power, not selected pin. 1815 explicitly excludes limiting radius/UI and selected h=0/x=0. Thus all-strength descendant is legitimate, not a weak-corridor promotion.
- Reviewed registry claim boundaries and prose uses via source filename/TRACE ID search. No actual proof-level misuse of weak corridor found. One concrete reader-facing scope ambiguity: `mathematics/results.md:42`, table rows ~2948–2954, the terse titles for TRACE1802/1803/1805/1808 omit “weak triangular” beside fixed-strength entries, although abstract ledger and `RESEARCH.md:42` body distinguish weak laws. Recommend labeling four titles or explicit scope note in the index; no further edits by this worker pending parent approval. The registry's γ<1/6 shorthand also benefits from γ≥0/nonzero genus condition, but full proof/scope already corrected in supplied canonical patches.

No new mathematical result on the literal fixed physical pin. No fatal downstream breakdown identified. Parent retains responsibility for applying patches, updating exact source hashes in registry/evidence, compilation/CI and exact-head merge.
