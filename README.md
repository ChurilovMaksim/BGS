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

## Status at a glance

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**1190 registered claims; latest TRACE: BGS-TRACE-1126.**
Proved at stated scope: 1098; verification pending: 24; conditional: 25; open: 42; refuted: 1.

Central obligations: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Latest registered TRACE results

Titles and states are generated from the current checked-in registry. Each link leads to the canonical source; its exact boundary is recorded in the registry.

| ID | Result | State |
|---|---|---|
| [BGS-TRACE-1126](mathematics/fixed-map/native_critical_soft_schur_kinetic_stability.md) | Native Schur kinetic stability through the logarithmic soft regime and hard angular averages | proved |
| [BGS-TRACE-1125](mathematics/fixed-map/native_schur_positive_stationary_mass.md) | Native microscopic compressed resolvent has a positive stationary real-part floor | proved |
| [BGS-TRACE-1124](mathematics/fixed-map/cue_fourier_hard_schur_reference.md) | Hard Schur correction distinguishes assignments of identical CUE eigenvalues and Fourier color weights | proved |
| [BGS-TRACE-1123](mathematics/fixed-map/native_signed_color_hit_schur_log_bound.md) | Hard signed color-hit resummation and stronger full soft attenuation by Schur logarithm | proved |
| [BGS-TRACE-1122](mathematics/fixed-map/native_signed_and_monitored_color_collision_diagrams.md) | Suppression of coherent color-marked diagrams and monitored canonical sums | proved |
| [BGS-TRACE-1121](mathematics/fixed-map/native_log_clock_maximal_comb_flatness.md) | Uniform maximal-isotropic block flatness through logarithmic clocks | proved |
| [BGS-TRACE-1120](mathematics/fixed-map/native_growing_rank_comb_flatness_four_ninths.md) | Native one-step color block flatness at the four-ninths depth threshold | proved |
| [BGS-TRACE-1119](mathematics/fixed-map/native_same_color_poisson_square_suppression.md) | Absolute same-color microscopic Poisson square suppression by positive logarithmic clock averages | proved |
| [BGS-TRACE-1118](mathematics/fixed-map/native_maximal_comb_flatness_individual_entropy.md) | Maximal-isotropic native color block flatness and all-state entropy | proved |
| [BGS-TRACE-1117](mathematics/fixed-map/native_cross_hopping_log_joint_spectral_and_marked_frame.md) | Cross-hopping logarithmic joint spectral matrix-element laws and two-clock marked frames | proved |
| [BGS-TRACE-1116](mathematics/fixed-map/native_relative_leaf_contact_growing_conductor.md) | Relative analytic leaf-contact mixing at polynomial resolution for an open kicked-cat class | proved |
| [BGS-TRACE-1115](mathematics/fixed-map/native_two_site_full_cyclicity_no_pure_color.md) | Exact full coordinate cyclicity at two adjacent native sites for arbitrary integer clocks | proved |
| [BGS-TRACE-1114](mathematics/fixed-map/native_log_clock_torsion_color_analytic_leaf_contact.md) | Logarithmic-clock native Weyl-color mixing from analytic leaf contact | proved |
| [BGS-TRACE-1113](mathematics/fixed-map/open_kicked_cat_shifted_energy_transfer.md) | Shifted energy-transfer and eigenbasis spreading throughout an open kicked-cat class | proved |
| [BGS-TRACE-1112](mathematics/fixed-map/native_energy_transfer_shifted_windows_and_phase_plate_volume.md) | Native energy transfer in arbitrary long windows and local phase-plate volume contraction | proved |
| [BGS-TRACE-1111](mathematics/fixed-map/open_analytic_cat_observation_entropy_weyl_class.md) | Open analytic kicked-cat class with observation, coercivity and kinetic-row theorems | proved |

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

The [research PDF](manuscript/BGS_unified.pdf) is a living record of the accumulated mathematical work. The [standalone monograph](manuscript/monograph/BGS_standalone_edition.pdf) is a separately prepared reader edition; neither is represented as a completed proof of BGS. Consult [CITATION.cff](CITATION.cff) for citation metadata and the [Zenodo concept DOI](https://doi.org/10.5281/zenodo.23919483) for archived releases; cite the specific result and version where possible.

[Errata](ERRATA.md) · [Source-of-truth policy](SOURCE_OF_TRUTH.md) · [Contributing](CONTRIBUTING.md) · [Reviewing](REVIEWING.md) · [License policy](LICENSE_POLICY.md)

Code is MIT licensed; research texts, manuscript and data are CC BY 4.0, subject to the per-path [license policy](LICENSE_POLICY.md). AI tools have assisted repository work, mathematical exploration, writing and verification; registered claims are not a guarantee of external acceptance, novelty or priority.
