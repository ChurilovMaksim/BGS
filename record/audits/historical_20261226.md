# Historical proof review, 26 December 2026

[Reproduction](../../evidence/executions/20261226/historical/README.md)
· [Before](../../evidence/executions/20261226/historical/before.tsv)
· [After](../../evidence/executions/20261226/historical/after.tsv)
· [Lean declarations](../../formalization/Bgs/HistoricalProofKernels.lean)

## Decision rule

Start with all 1,589 entries through TRACE-1525 at c608951d77b3bfdc82133adc748bc0b515b8d03f.
Prioritize every verification-pending entry, then proved items with many
downstream citations or only their own proof as evidence. A project
proof is accepted only for the registered hypotheses and conclusion.
A Lean or program link may cover just one step. Selection for further
checking does not imply a counterexample. No external refereeing is claimed.

| State | Starting checkout | After review |
|---|---:|---:|
| proved within project scope | 1497 | 1508 |
| verification-pending | 24 | 14 |
| conditional | 25 | 24 |
| open | 42 | 42 |
| refuted | 1 | 1 |

Ten pending entries and one conditional entry were resolved in this review.
The following tables use TRACE numbers unless a family is given.

## Ten scoped resolutions of pending entries

| ID | Reason for the decision | Limit |
|---|---|---|
| [CAYLEY-003](../../mathematics/cayley-arithmetic/cayley_direct_energy.md) | Checked Theorem 2 in the pinned v2. Negation identifies the exceptional nonzero fiber with the good linear one. Removing the extra pair (1,1) before summation improves 34 to 32 and 136 to 128. Lean checks the summation. | Requires the published theorem and the strict range in the note. No almost-quadratic bound. |
| [RES-022](../../evidence/executions/20261226/historical/res.json) | Independent Python and C++ reconstructions and deduction replays agree on 1,475 equations, 5,704 deductions and elimination of 144 complex variables. Six corruptions were rejected. | Radius eight only. |
| [096](../../mathematics/trace-bridge/phase_ensemble_continuation.md) | Averaging the coordinate spectral measure removes a potential simplicity assumption. Polynomial density for the weighted transmission measure and normalization recover the entire law, including the atom at zero. | Criterion only. No actual transmission limit. |
| [098](../../mathematics/trace-bridge/phase_ensemble_continuation.md) | Skew-rank count with explicit occupancy error, short-trace dependence, moment determinacy and coefficient tails. The finite controls check signs and counts separately. | Fixed moments of the specified odd-characteristic ensemble. The elementary finite-size tightness argument uses the interior disk of radius exp(-1/2). |
| [104](../../mathematics/trace-bridge/phase_cayley_cauchy_transfer.md) | Monotone ordered eigenvalue crossings, scalar spectral averaging and the explicit Lipschitz bound for the local test. | Involutive seed and local comparison only. |
| [105](../../mathematics/trace-bridge/cauchy_positive_source_boundary.md) | Common positive regularization justifies taking the boundary after contour integration. An indefinite rank-two source separates the laws. | Positive-source data cannot reconstruct the matrix law. |
| [142](../../mathematics/fixed-map/momentum_phase_cue.md) | The omitted contribution of repeated positions is bounded using centered entry moments and Hölder before expanding the momentum sums. A changed edge gives rank at least two. The error is uniform in the iid unit momentum law. | Fixed m at least 3, standing units, lambda different from -1 and lambda^m different from 1. No uniformity in m. |
| [147](../../mathematics/fixed-map/random_phase_encounter_pairs.md) | Fresh independent symbolic tables match the raw deposit. Exact signed square-class comparison and complete odd-prime field scan through 257 for m=3 to 8 supplement the 171-prime comparison. | Full orders through m=10, only through p^(-5/2) for 11 and 12. The large-prime range and small exceptions are distinct. |
| [153](../../mathematics/fixed-map/band_limited_kick_bridge.md) | Periodic recurrence, determinant count, exact support, prime reduction for separation, antipodal pairs for zeros and reduction modulo the cyclotomic polynomial for every unit residue. | m=3 to 7, strong-kick limits. Decimal separations remain diagnostics. |
| [363](../../mathematics/fixed-map/archive_continuation/pell/README.md) | Reviewed the half-lattice identity, compression, phase loss and transfer of the kick error. Rebuilt all inputs, checked each edge in reverse and reproduced all four diagonals byte for byte with guarded integer products. | Only h209 and the stated finite local and Abel tests. No band-two claim there. |

## Conditional dependency discharged

[RES-014](../../mathematics/resonance-cohomology/phase_regularized_resonance.md)
had one explicit outstanding hypothesis, four-atom separation. The
revised proof constructs an invariant lattice with norm floor D^(-2)
and excludes whole-pair cancellation for paired representatives.
A second argument bounds the translation by the stable endpoint and
uses injectivity of that coordinate on the lattice. Neither argument
requires a threshold uniform over Fourier truncations. The synthesis
bound then permits the M1 limit. For RES-015 only one opposite pair
of representatives occurs. Comparing the largest exponent already
separates every positive gap because 2/lambda+1/lambda^2 < 1.
The Wiener replay checks only finite consequences.

## Fourteen obligations retained

Each row names what still has to be justified to certify the whole entry.
A pending audit is compatible with a correct argument in the packet.

| ID | Evidence available | Remaining obligation |
|---|---|---|
| 055 | 057, 059 and conditional controls in 060 and 073 | Recover the full physical deep-source hierarchy, including all-time flatness, the typical complete cavity hypotheses and the scalar microscopic reference. These do not follow from fixed clock moments. |
| 099 | October generic, polynomial-window and rank-completion runs | Check the uniform multiplicity bounds, rank losses and summability for growing powers in both seed families. Fixed moments alone do not suffice. |
| 100 | Signed-rank, rank-two core and second-order replays | Certify completeness of the rank-four and collapsed configurations and stabilization for every m at least 17, including the small characteristics. |
| 101 | Lean size implication and finite reconstruction tests | Prove that the actual peeling, incidence counts and inverse decoration map obey the hypotheses with the stated multiplicities at every defect. |
| 102 | Gluing and finite polynomial checks | Audit exhaustion of four-port channels and cancellations in every odd characteristic and the subsequent all-count limit. |
| 103 | Positive majorant and uniform error for the five-index series through 1/9, with convergence up to any fixed cutoff below 3/26. Two expansions agree through degree 12. | Verify the actual channel norms, exhaustion and gluing identity including arbitrary neutral additions. The series estimate assumes these inputs. |
| 320 | Strict rate interval and exact margin for the 1.588 budget | Supply a uniform subgroup-window argument with the omitted constants and thresholds. The divisor calculation for 31 only checks arithmetic. |
| 324 | Abstract parity-swap lemma | Derive the evenness hypothesis for actual excursions, verify the class certificates and justify absorption of the E family with the stated error. |
| 356 | November alignment controls | Audit the fixed-power semiclassical and compression inputs of Contacts (4) and (7). No extrapolation across the half-overlap boundary. |
| 357 | Finite coherent-history tests | Verify the analytic word bound for the full sparse range with the sector divisibility hypotheses. Scalar traces require additional information. |
| 358 | Sector and leakage tests | Justify the uniform relative error over all declared scales and the nonintersection argument for all character pairs. |
| 359 | Finite ranks at k=4,5,6 | Complete the all-k rank transfer and multiplicative independence modulo algebraic numbers. |
| 360 | Finite first- and second-order splitting checks | Verify specialization and the count through deeper clusters for arbitrary k, including the claimed lower density. |
| 361 | Interval tests at N=49 | Check the height, denominator and effective transcendence constants for all odd N with multiplicity. The simple-spectrum FM-011 argument alone does not apply. |

## Other results exposed by the inventory

- The largest initially unlinked sources by downstream count included
  FM-002, 115, 116 and 002–004. The September regression recomputes
  the variance and Fourier recurrences. The new bridge replay works
  in an integral group ring before specialization, counts labelled
  configurations with multiplicities, tests exact window integrals
  against anchored lifts, and checks the Poisson square and noncommuting
  telescoping formula. It does not supply the actual joint-trace premise
  of 003 or the inherited short-trace bound of 116.
- For 004, one can sharpen the occupation step. For r below k use
  r^k ≤ (k−1)^(k−1) r. For r at least k the ratio r^k/(r)_k is
  decreasing since each factor r/(r−j) is decreasing. Its maximum
  is k^k/k!. The cube bound thus improves to
  \(2(k-1)^{k-1}+(2 k^k/k!)\mu_N([-2,2]^{k-1})\).
- For 1018 the exact tests enumerate linear run sums and two-mark
  overlap graphs. For 1422 the parallelogram identity lets one choose
  signs greedily by applying the Lean inequality to the negative energy.
- Six initially unlinked proved entries had only their own source as
  evidence. Besides 002–004 these included FM-011, RES-015 and RES-021.
  See the [centered Vandermonde estimate](../../mathematics/fixed-map/frozen_effective_gap_floor.md),
  [explicit reduced coercivity constant](../../mathematics/resonance-cohomology/two_window_resonance_crossover.md)
  and [sharper analytic transfer bound](../../manuscript/unified_sections/analytic_resonance_rigidity.tex).
  Lean verifies the squared row weight, product inequality and quadratic
  recurrence, respectively. The external arithmetic input, Fourier
  reduction and analytic rigidity argument remain outside Lean.

## Reading the dependency flags

Initially 412 proved entries lacked both a verifier and a formalization
link. The after table leaves 401. Entries with only narrative review
still need separate proof-level assessment. In particular a passing
script does not verify each claim that cites it. The table is a work
list for that review, ordered by ID and sortable by transitive dependents.

Two initially proved entries had a path to pending results. RES-023
used the finite part of RES-022, now replayed. The remaining 347 cites
the target and conditional statement for context. Its scope observation
uses the witness in 346, without assuming 320. The 70 proved entries
with paths to the refuted 179 pass through the open 180 or 206 or the
conditional 196. Reachability is a flag for inspecting the actual
implication, never permission to use a refuted premise. Six proved
entries also reach conditional material. No blanket certification of
these chains or of all prose in the monograph is made.

## Supplementary checks

- [103](../../mathematics/trace-bridge/phase_quartic_cluster_sum.md) now
  has a separate coefficient extraction by residues. The uniform error
  bound at the former endpoint follows from shifted binomial factors,
  including the missing-coefficient case. The new Lean module covers
  the full scalar quartic with arbitrary nonnegative higher coefficients,
  the contraction constants and the product loss. The earlier helper
  in HistoricalProofKernels treats only a two-term special case.
- [363](../../mathematics/fixed-map/archive_continuation/pell/README.md)
  uses the actual kick error and both components of the center.
  The trace modulus floor becomes 1.8173e-5 under the same transfer.
  An independent reverse traversal checks 1,140,038 carry edges.
- [1066](../../mathematics/fixed-map/early_pell_native_twohop_and_echo_bounds.md)
  now uses centered consecutive powers and the nonconstant convolution
  mass. The diagonal RMS is below 2e-8 through exponent 35, with no
  extension of the rare-clock trace inputs beyond exponent 33.
- [1471](../../formalization/Bgs/HistoricalWitnessBounds.lean) now has
  a proof for every positive preimage time, the nonvanishing multiplier
  count in an arbitrary additive group, the eigenprojection determinant
  identity and the complex perturbation estimate. The surviving
  determinant exceeds 1e-5 minus 2.42e-16. The Koopman, analytic and
  semiclassical inputs remain external to these lemmas.
- [1500](../../formalization/Bgs/CriticalHardBoxColor.lean) now checks
  both the count of proper colorings and the three residue counts
  by kernel reduction. The former native decision axioms no longer
  occur in either theorem.
