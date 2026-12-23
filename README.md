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

**1167 registered claims; latest TRACE: BGS-TRACE-1103.**
Proved at stated scope: 1075; verification pending: 24; conditional: 25; open: 42; refuted: 1.

Central obligations: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Latest registered TRACE results

Titles and states are generated from the current checked-in registry. Each link leads to the canonical source; its exact boundary is recorded in the registry.

| ID | Result | State |
|---|---|---|
| [BGS-TRACE-1103](mathematics/fixed-map/fixed_effective_rank_native_commutator_gap.md) | Constant native Hamiltonian gap at bounded effective spectral rank | proved |
| [BGS-TRACE-1102](mathematics/fixed-map/native_schatten_sensitive_commutant_and_pell_lift_lock.md) | Schatten-sensitive native coercivity and exact Pell root locking | proved |
| [BGS-TRACE-1101](mathematics/fixed-map/diagonal_joining_bare_arithmetic_escape_and_same_map_barrier.md) | Bare arithmetic chord escape and same-classical-map diagonal joining obstruction | proved |
| [BGS-TRACE-1100](mathematics/fixed-map/native_mesoscopic_chord_annular_escape.md) | Actual mesoscopic Weyl chord annular escape | proved |
| [BGS-TRACE-1099](mathematics/fixed-map/native_centered_weyl_low_band_escape.md) | Uniform native commutant escape from centered low Weyl bands | proved |
| [BGS-TRACE-1098](mathematics/fixed-map/native_opposite_record_negative_gap_and_twohop_deficit.md) | Uniform negative commutant gap and exact native two-hop deficit comparison | proved |
| [BGS-TRACE-1097](mathematics/fixed-map/algebraic_power_characteristic_rigidity.md) | Algebraic powered characteristic rigidity of native spectra | proved |
| [BGS-TRACE-1096](mathematics/fixed-map/native_polynomial_commutant_gap.md) | Polynomial stationary commutant coercivity for the original Hamiltonian | proved |
| [BGS-TRACE-1095](mathematics/fixed-map/actual_hamiltonian_delay_finite_exceptions.md) | Finite critical and equal-record exceptions for the literal Hamiltonian | proved |
| [BGS-TRACE-1094](mathematics/fixed-map/native_late_pell_connected_covariance_obstruction.md) | Literal late-Pell obstruction to removing matched covariance | proved |
| [BGS-TRACE-1093](mathematics/fixed-map/quantitative_finite_support_root_transversality.md) | Quantitative native generator transversality for Pell root lifting | proved |
| [BGS-TRACE-1092](mathematics/fixed-map/exact_algebraic_native_pell_root_lift_rigidity.md) | Exact Pell root-lift rigidity in the algebraic Hamiltonian class | proved |
| [BGS-TRACE-1091](mathematics/fixed-map/quantum_radius_pinned_curvature_and_affine_gauge.md) | Literal quantum-radius defect curvature and continuous pair profile | proved |
| [BGS-TRACE-1090](mathematics/fixed-map/native_undressed_twohop_signed_bound.md) | Native undressed two-hop upper bound from the signed echo | proved |
| [BGS-TRACE-1089](mathematics/fixed-map/exact_native_pell_lift_barrier_and_intertwiner.md) | Exact Pell-fold lifting obstruction and microscopic stability | proved |
| [BGS-TRACE-1088](mathematics/fixed-map/native_two_defect_temporal_factorization.md) | Actual two-translation defects at typical long separations | proved |

[All statuses and boundaries](STATUS.md) · [complete registry](record/claim_registry.md) · [dated ledger](record/claim_ledger.md).

<!-- END GENERATED: front page registry snapshot (render_status.py) -->

## Main results across the programme

The table gives representative mechanisms, not a chain of implications to BGS. The automatically updated list above and [complete theorem index](mathematics/results.md) record subsequent developments.

| Direction | Established at the stated scope | Remaining boundary |
|---|---|---|
| Arithmetic and spectrum | [Native four-clock separation at $41^{33}$ (BGS-TRACE-834)](mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md) | Explicit finite dimension, not an infinite sequence. |
| Signed orbit interference | [Direct-majority ramp (BGS-TRACE-983)](mathematics/fixed-map/native_position_direct_majority_union.md), [all-start signed sieve (BGS-TRACE-1018)](mathematics/fixed-map/native_all_start_position_mobius_sieve.md) | The full signed far remainder is not evaluated. |
| Native Weyl geometry | [Sharp Weyl moments (BGS-TRACE-1027)](mathematics/fixed-map/native_vertical_caustic_weyl_moments.md), [vertical insertion reduction (BGS-TRACE-1033)](mathematics/fixed-map/native_full_vertical_reduction.md) | Long coherent vertical correlation remains open. |
| Deterministic cycle comparison | [Fine-block charge removal (BGS-TRACE-1037)](mathematics/fixed-map/native_fine_block_all_cycle_charge_removal.md) | True uncharged and no-common complement remains open. |
| Limits of auxiliary data | [Order-preserving transport barrier (BGS-TRACE-1040)](mathematics/fixed-map/order_preserving_heisenberg_transport_barrier.md) | Nonnative comparison, not a counterexample for the literal map. |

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
