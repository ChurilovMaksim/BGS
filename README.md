# BGS: arithmetic quantum chaos and spectral universality

*A rigorous fixed-map research programme by Maksim Churilov.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23919483.svg)](https://doi.org/10.5281/zenodo.23919483)
[![Scientific verification](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml)
[![Manuscript](https://img.shields.io/badge/research-manuscript-blue)](manuscript/BGS_unified.pdf)

[Русский](README.ru.md) · [Research manuscript](manuscript/BGS_unified.pdf) · [Standalone monograph](manuscript/monograph/BGS_standalone_edition.pdf) · [Results](RESULTS.md) · [Claim registry](record/claim_registry.md) · [Open problems](mathematics/open_questions.md) · [Corpus atlas](docs/corpus_atlas.md)

## What the conjecture asks

The Bohigas–Giannoni–Schmit conjecture relates local spectral statistics of quantum chaotic systems to random matrix theory. This programme investigates one explicitly specified nonlinear perturbation of a quantized hyperbolic torus automorphism, where arithmetic returns and quantum interference can be examined within the same model.

The goal is a rigorous answer for the **unchanged deterministic map**, including its Heisenberg-time statistics, not a random-phase surrogate. Fixed-strength microscopic universality and the full signed trace comparison remain open. The repository records supporting proofs, exact finite certificates, conditional statements and counterexamples to insufficient proof strategies.

## The exact model and target

The maintained family uses the hyperbolic cat matrix and the specified midpoint Weyl-quantized Hamiltonian:

$$
S=\begin{pmatrix}3&4\\2&3\end{pmatrix},\qquad
U_N=e^{iN\tau A_N}M_N,\qquad \tau=10^{-80}.
$$

The primary tower for the current two-point test is $N=41^n$, with literal fixed coupling and zero boundary characteristic. Details and conventions are in the [canonical model](mathematics/fixed-map/fixed_map_resolvent_frontier.md). The reference is the circular unitary ensemble (CUE), whose Haar power-trace expectation is $\min(m,N)$ and whose microscopic reference process is Sine₂.

The immediate quantitative target is the complete canonical form factor

$$
w(t)=16(1-4|t-3/2|)_+^2,\qquad
V_N=\frac{1}{N^2}\sum_{m\ge1}w(m/N)|\mathrm{Tr}\,U_N^m|^2
\longrightarrow\frac{8}{3}.
$$

The selected linear contribution has limit $4$; the remaining signed subtotal would have to tend to $-4/3$. Neither the full $V_N$ limit nor the stronger all-order factorial trace comparison is proved. A weak Sine₂ law is a separate assertion, with its own uniform-integrability requirements.

![CUE ramp, plateau and the required signed correction](assets/figures/trace_ramp_plateau.svg)

*Analytic reference, not measured data. See the [canonical two-point test](mathematics/open_questions.md#canonical-two-point-test) and [trace-to-local-statistics bridge](mathematics/trace-bridge/trace_to_local_statistics_bridge.md).*

## Where the mathematical difficulty now lies

The direct orbit contribution is known. The central mathematical problem is to control the interference of the other long returns, without replacing their phases by independent random variables. Three complementary results give concrete ways to approach it:

- **Exact cancellation.** The [signed coincidence sieve](mathematics/fixed-map/native_all_start_position_mobius_sieve.md) reorganizes overlapping return constraints; [primitive insertion cancellation](mathematics/fixed-map/native_growing_short_primitive_insertion_library_shore.md) removes a growing family of short excursions together with its interactions in the full canonical window. The [full pair transfer](mathematics/fixed-map/native_full_radial_primitive_shore_pair_stability.md) extends this deletion to smoothed and sharp second products, with additive error tending to zero.
- **Spectral constraints.** The [Abel–Blaschke identity](mathematics/fixed-map/native_abel_blaschke_deficit_and_clock_rigidity.md) measures the departure from the equidistant spectral minimum, while [relative secular stability](mathematics/fixed-map/native_secular_relative_stability_and_mesoscopic_half_zero_free.md) controls a corrected determinant on a precise radial scale. Neither is by itself a Heisenberg-time trace estimate.
- **Hyperbolic escape.** The [exact dense winding estimate](mathematics/fixed-map/dense_opposite_winding_microscopic_visit_elimination.md) rules out a large class of repeatedly microscopic recentered Weyl returns by signed cancellation. [Short blank envelopes](mathematics/fixed-map/dense_opposite_winding_centered_blank_envelope.md) constrain the remaining paths, while [actual coherent chords](mathematics/fixed-map/actual_mesoscopic_low_gate_coherent_chord_obstruction.md) show why individual mesoscopic gates cannot simply be treated as contracting. The remaining signed interference is the direct obstacle to the full deterministic form factor.

These results constrain the original map, rather than establish a general universality theorem. They are derived at different scopes and cannot be added as independent bounds on the full statistic.

## Status at a glance

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**1220 registered claims; latest TRACE: BGS-TRACE-1156.**
Proved at stated scope: 1128; verification pending: 24; conditional: 25; open: 42; refuted: 1.

Central obligations: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Latest registered TRACE results

Titles and states are generated from the current checked-in registry. Each link leads to the canonical source; its exact boundary is recorded in the registry.

| ID | Result | State |
|---|---|---|
| [BGS-TRACE-1156](mathematics/fixed-map/pell_residue_resolved_high_clock_pair_increment.md) | Pell-residue-resolved complete signed high-clock pair increments and folded endpoint Gram | proved |
| [BGS-TRACE-1155](mathematics/fixed-map/translated_pair_covariance_lower_jackson_cutoff.md) | Lower translated-pair cutoff and positive secular-annulus equivalence for the native common zero-gap defect | proved |
| [BGS-TRACE-1154](mathematics/fixed-map/exceptional_template_all_clock_signed_tail_localization.md) | All-clock exceptional template removal and exact signed tail on an exponential-density complement | proved |
| [BGS-TRACE-1153](mathematics/fixed-map/fixed_window_distinct_primitive_high_clock_pair_tail.md) | Exact fixed-window signed distinct-orbit pair increment between super-Heisenberg Jackson cutoffs | proved |
| [BGS-TRACE-1152](mathematics/fixed-map/native_force_delay_soft_gate_and_exceptional_template_entropy.md) | Actual finite force-delay rigidity, multiday soft macro gates and complete exceptional-template winding removal | proved |
| [BGS-TRACE-1151](mathematics/fixed-map/dense_opposite_near_planck_blank_excess_full_removal.md) | Near-Planck blank-excess criterion removes a complete high-entropy family of actual dense winding directions | proved |
| [BGS-TRACE-1150](mathematics/fixed-map/actual_two_kick_forbidden_macro_chord_smooth_gate.md) | Actual forbidden two-kick macro chord and joint smooth gate suppression | proved |
| [BGS-TRACE-1149](mathematics/fixed-map/native_macro_bilinear_type_four_and_rail_cubic_contact.md) | Native macro-deck bilinear compression with certified fourth-order phase and protected-rail cubic obstruction | proved |
| [BGS-TRACE-1148](mathematics/fixed-map/native_full_radial_primitive_shore_pair_stability.md) | Actual full radial and sharp pair stability after growing primitive-loop deletion and reciprocal radial symmetrization | proved |
| [BGS-TRACE-1147](mathematics/fixed-map/actual_mesoscopic_low_gate_coherent_chord_obstruction.md) | Actual coherent chord obstruction to mesoscopic low-gate contraction and short-core contraction | proved |
| [BGS-TRACE-1146](mathematics/fixed-map/dense_opposite_winding_centered_blank_envelope.md) | Actual dense opposite-sign winding rare large jumps and deterministic centered short-blank envelopes | proved |
| [BGS-TRACE-1145](mathematics/fixed-map/dense_opposite_winding_microscopic_visit_elimination.md) | Actual opposite-sign dense winding aggregate eliminates all but a vanishing fraction of macro-deck microscopic Weyl visits | proved |
| [BGS-TRACE-1144](mathematics/fixed-map/native_secular_relative_stability_and_mesoscopic_half_zero_free.md) | Relative native corrected secular stability and zero-free logarithmic collar for the half determinant | proved |
| [BGS-TRACE-1143](mathematics/fixed-map/dense_winding_canonical_recentering_obstruction.md) | Native periodic-offset graph singularity and exponential obstruction to geometric canonical recentering | proved |
| [BGS-TRACE-1142](mathematics/fixed-map/opposite_sign_actual_smooth_homoclinic_mixed_differences.md) | Actual opposite-sign one-impulse primitive pairs with fixed smooth geometry dephase by mixed leaf differences | proved |
| [BGS-TRACE-1141](mathematics/fixed-map/native_growing_short_primitive_insertion_library_shore.md) | Growing loglog native and logarithmic corrected primitive insertion libraries can be removed with all full-band interactions | proved |

[All statuses and boundaries](STATUS.md) · [complete registry](record/claim_registry.md) · [dated ledger](record/claim_ledger.md).

<!-- END GENERATED: front page registry snapshot (render_status.py) -->

## Main results across the programme

The table gives representative mechanisms, not a chain of implications to BGS. The automatically updated list above and [complete theorem index](mathematics/results.md) record subsequent developments.

| Direction | Established at the stated scope | Remaining boundary |
|---|---|---|
| Native finite arithmetic | [Four-clock separation at $41^{33}$ (BGS-TRACE-834)](mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md), [strict early signed deficits (BGS-TRACE-1107)](mathematics/fixed-map/n33_early_signed_and_undressed_deficit.md) | Explicit finite dimensions, not an infinite sequence. |
| Signed orbit interference | [Direct-majority ramp (BGS-TRACE-983)](mathematics/fixed-map/native_position_direct_majority_union.md), [all-start signed sieve (BGS-TRACE-1018)](mathematics/fixed-map/native_all_start_position_mobius_sieve.md), [fine-block charge removal (BGS-TRACE-1037)](mathematics/fixed-map/native_fine_block_all_cycle_charge_removal.md) | The complete uncharged signed remainder is not evaluated. |
| Native rigidity | [Finite Hamiltonian observation exceptions (BGS-TRACE-1095)](mathematics/fixed-map/actual_hamiltonian_delay_finite_exceptions.md), [inverse-logarithmic stationary commutant gap (BGS-TRACE-1108)](mathematics/fixed-map/native_logarithmic_hamiltonian_commutant_gap.md) | Quantitative echo and exact root-lift constraints; no estimate of the literal scalar return. |
| Weighted phase differences | [Entropy forces uniform absolutely continuous gap mass (BGS-TRACE-1104)](mathematics/fixed-map/native_kinetic_gap_uniform_ac_entropy.md) | Weak limits of Hamiltonian-weighted eigenstate row laws, not unweighted microscopic spacing. |
| Weyl geometry and escape | [Sharp Weyl moments (BGS-TRACE-1027)](mathematics/fixed-map/native_vertical_caustic_weyl_moments.md), [two-sided polynomial chord escape (BGS-TRACE-1106)](mathematics/fixed-map/native_two_sided_polynomial_chord_escape.md) | Coherent mass across subpolynomial scales and the full signed return are not controlled. |
| Two-hop spectral transport | [Exact signed-to-two-hop deficit comparison (BGS-TRACE-1098)](mathematics/fixed-map/native_opposite_record_negative_gap_and_twohop_deficit.md) | The bound compares to the actual finite maximum, not the CUE statistic; early signed echo remains open. |
| Pell root reconstruction | [Exact algebraic generator rigidity (BGS-TRACE-1092)](mathematics/fixed-map/exact_algebraic_native_pell_root_lift_rigidity.md), [folded-data comparison barrier (BGS-TRACE-1089)](mathematics/fixed-map/exact_native_pell_lift_barrier_and_intertwiner.md) | Exact rigidity does not imply stability for arbitrary near-matched powered data; the comparison is nonnative. |
| Generalization beyond the initial symbol | [Open analytic kicked-cat class (BGS-TRACE-1111)](mathematics/fixed-map/open_analytic_cat_observation_entropy_weyl_class.md) | Observation, coercivity and weighted row theorems extend to an open family and all large odd dimensions; neither BGS nor Pell arithmetic transfers. |

The full programme includes finite-field and Pell arithmetic, resonance cohomology, semiclassical analysis, Weyl and Schur operators, spectral transport, factorial joint traces, and formally checked finite arithmetic. All canonical proofs are located through the [thematic corpus atlas](docs/corpus_atlas.md).

## Three reconstructed analytic results

Earlier self-contained contributions, reconstructed and checked internally: [BGS-TRACE-053](mathematics/trace-bridge/max_entry_phase_channel.md), phase memory with reused phases; [BGS-TRACE-054](mathematics/trace-bridge/sharp_inner_jet.md), optimal matrix inner-function jets; [BGS-TRACE-056](mathematics/trace-bridge/phase_channel_real_flow.md), normally absorbed scalar transport. They are separate from the deterministic fixed-map limit.

## What else is established, and what is missing

The central programme separates:

- **Analytic results:** rigorous project arguments for the exact stated hypotheses; finite or selected-sector conclusions retain their scope.
- **Finite verification:** numerical and arithmetic certificates for specified dimensions or algebraic identities. They are not asymptotic evidence by themselves.
- **Conditional reductions and comparison families:** precise descriptions of what an additional estimate would imply, or what existing assumptions fail to imply.
- **Open obligations:** [BGS-BGS-001](mathematics/fixed-map/fixed_map_resolvent_frontier.md) and [BGS-TRACE-005](mathematics/open_questions.md). The principal bottleneck is the complete signed Heisenberg-scale remainder.

The [source-of-truth policy](SOURCE_OF_TRUTH.md) governs every claim. The previous [November overview](https://github.com/ChurilovMaksim/BGS/blob/aad4845d27d581c1e3db5641aaafa08bfbd8099b/README.md) is a dated historical account, not the current research state.

## Reader paths

| Purpose | Start here |
|---|---|
| Understand the model and central question | [Mathematical reader guide](docs/reader_guide.en.md), [canonical two-point test](mathematics/open_questions.md#canonical-two-point-test) |
| Follow the actual research frontier | [Research brief](RESEARCH.md), [results](RESULTS.md), [claim registry](record/claim_registry.md) |
| Read an independent exposition | [Standalone monograph](manuscript/monograph/BGS_standalone_edition.pdf), [editions and scope](manuscript/README.md) |
| Inspect complete proofs and dependencies | [Proof atlas](docs/corpus_atlas.md), [dependency graph](record/scientific_dependency_graph.md), [theorem index](mathematics/results.md) |
| Reproduce or referee a result | [Reproduction guide](REPRODUCE_unified.md), [verification](computations/README.md), [review protocol](REVIEWING.md), [literature and priority](literature/README.md) |

## Repository map

- **[mathematics/](mathematics/README.md)** — canonical proof sources; **[record/](record/README.md)** — registry, dependencies and claim ledger.
- **[computations/](computations/README.md)** — reproducible verification and generated navigation; **[formalization/](formalization/README.md)** — Lean kernels within stated scope.
- **[manuscript/](manuscript/README.md)** — living research manuscript and separate standalone reader edition.
- **[evidence/](evidence/README.md)** — dated verification receipts; **[literature/](literature/README.md)** — primary-source and priority checks.
- **[docs/](docs/editorial_guide.md)** — scientific navigation; **[papers/](papers/README.md)** — potential focused publication scopes, not submissions.

## How to reproduce

    pip install -r requirements.txt
    python computations/verification/scientific_registry_audit.py
    python computations/verification/repository_audit.py
    python computations/maintenance/render_status.py --check
    python computations/maintenance/render_results.py --check
    python computations/maintenance/render_claim_registry.py --check
    python -m unittest discover -s computations/maintenance/tests
    (cd formalization && lake build Bgs)
    python computations/maintenance/build_unified_manuscript.py --engine auto --output-dir out

See the [reproduction guide](REPRODUCE_unified.md) and [current Actions runs](https://github.com/ChurilovMaksim/BGS/actions?query=branch%3Amain). Internal review, CI, formal kernels and precise computational receipts are distinct kinds of evidence. A successful build or proof at a stated scope is not external refereeing.

## Read, reproduce, and cite

The [research PDF](manuscript/BGS_unified.pdf) is a living record of the accumulated mathematical work. The [standalone monograph](manuscript/monograph/BGS_standalone_edition.pdf) is a separately prepared reader edition; neither is represented as a completed proof of BGS. Consult [CITATION.cff](CITATION.cff) for citation metadata and the [Zenodo concept DOI](https://doi.org/10.5281/zenodo.23919483) for archived releases; the frozen [research-2026.11.3 release](https://doi.org/10.5281/zenodo.25587325) corresponds to the verified 24 December 2026 snapshot. Cite the specific result and version where possible.

[Errata](ERRATA.md) · [Source-of-truth policy](SOURCE_OF_TRUTH.md) · [Contributing](CONTRIBUTING.md) · [Reviewing](REVIEWING.md) · [License policy](LICENSE_POLICY.md)

Code is MIT licensed; research texts, manuscript and data are CC BY 4.0, subject to the per-path [license policy](LICENSE_POLICY.md). AI tools have assisted repository work, mathematical exploration, writing and verification; registered claims are not a guarantee of external acceptance, novelty or priority.
