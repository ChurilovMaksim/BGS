# BGS: arithmetic quantum chaos and spectral universality

*A rigorous fixed-map research programme by Maksim Churilov.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23919483.svg)](https://doi.org/10.5281/zenodo.23919483)
[![Scientific verification](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ChurilovMaksim/BGS/actions/workflows/ci.yml)
[![Manuscript](https://img.shields.io/badge/research-manuscript-blue)](manuscript/BGS_unified.pdf)

[Русский](README.ru.md) · [Research manuscript](manuscript/BGS_unified.pdf) · [Standalone monograph](manuscript/monograph/BGS_standalone_edition.pdf) · [Results](RESULTS.md) · [Claim registry](record/claim_registry.md) · [Open problems](mathematics/open_questions.md) · [Corpus atlas](docs/corpus_atlas.md)

## What the conjecture asks

The Bohigas–Giannoni–Schmit conjecture relates local spectral statistics of quantum chaotic systems to random matrix theory. This programme investigates one explicitly specified nonlinear perturbation of a quantized hyperbolic torus automorphism, where arithmetic returns and quantum interference can be examined within the same model.

The goal is a rigorous answer for the **unchanged deterministic map**, including its Heisenberg-time statistics, not a random-phase surrogate. Fixed-strength microscopic universality and the full signed trace comparison remain open. The repository records supporting proofs, exact finite certificates, conditional statements and counterexamples to insufficient proof strategies.

## Recent complete theorem: simultaneous quantum noise and classical resonances

For sufficiently small fixed analytic Hamiltonian kicks of hyperbolic symplectic integer torus maps, the complete noisy quantum spectrum converges to the intrinsic classical correlation resonances when $\epsilon_N\to0$ and $N\epsilon_N/\sqrt{\log N}\to\infty$. This includes the logarithmic inverse-dimension regime discussed by [Nonnenmacher (2003)](https://arxiv.org/abs/nlin/0301014). The scale is sharp as a universal guarantee over the stated class, including bare arithmetic subsequences.

- [Full spectral limit and sharp universal scale](mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md)
- [Quantitative full noisy determinant and relaxation](mathematics/fixed-map/general_full_noisy_fredholm_determinant_quantitative_trace_and_poisson_relaxation.md)
- [Actual unmarked wrap sector and remaining interference](mathematics/fixed-map/native_full_chart_net_deck_and_sparse_nonlinear_jump_signed_deletion.md)

The literal fixed map is explicitly covered **with added noise**. The unchanged unmarked canonical limit below is a separate open problem; neither priority over earlier work nor universality for arbitrary large perturbations is asserted.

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

## Exact quantum transfer and the remaining fixed-twist problem

The recent results identify a complete spectral mechanism for the **all-invariant-Bloch-twist ensemble of the actual map**, without silently replacing the fixed zero-boundary operator.

| Established result | Scope |
|---|---|
| [Zero quantum modulus pressure and weighted transfer](mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md) | Exact pressure identity and uniform all-period all-twist squared-trace mean $1+O(e^{-cm})$; a common adjoint-transfer spectral-radius bound, not a dimension-uniform twisted resolvent norm. |
| [Complete corrected homoclinic Haar law](mathematics/fixed-map/native_full_quantum_corrected_joint_homoclinic_exact_haar_phase.md) and [exact spectral multiplicity](mathematics/fixed-map/native_dual_bloch_holonomy_cross_spectral_multiplicity.md) | Bare, nonlinear and subprincipal phases retained; full lattice joint Haar spectral type of multiplicity $N^2$. An exponential selected family of finite physical displacements is controlled, not the whole fine grid. |
| [Uniform local Weyl covariance](mathematics/fixed-map/native_near_balanced_local_weyl_covariance_and_polynomial_holonomy_frame.md) and [holonomy spectral transform](mathematics/fixed-map/native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md) | On $m\asymp N$, a positive near-balanced local average is uniformly isotropic; explicit polynomial-size, well-conditioned holonomy readouts exist at twist zero. Individual fixed-twist trace asymptotics are not supplied by that average. |
| [Special-unitary holonomy and all fixed-dimensional moments](mathematics/fixed-map/native_full_SU_dual_holonomy_all_fixed_dimension_moments.md) | At each sufficiently large fixed $N=41^n$, the actual dual holonomy contains $SU(N)$; all-projective-twist return moments approach Haar, in particular $k!$ for $k\leq N$. This is a fixed-dimension limit $m\to\infty$, not a uniform Heisenberg-time moment estimate. |

The distinction is essential: Haar-like statistics of the actual twist ensemble do not by themselves decide BGS for the distinguished deterministic zero twist. A dimension-uniform higher-tensor estimate would bring the two settings closer, but the additional relative-label channels in the tensor return are not controlled by the zero-deck scalar contraction. See the [current open frontier](mathematics/open_questions.md#december-24-current-fixed-twist-frontier).

## The native higher-tensor boundary: diagonal pressure, critical pairings and complete Green count

- [Negative diagonal pressure and signed deletion](mathematics/fixed-map/native_full_diagonal_monitored_pressure_contraction.md): the actual positive smooth full-diagonal monitor contracts in logarithmic time; exact high-density coherent marked histories have norm $O(e^{-cm})$ at $m\asymp N$. This is not arbitrary projector monotonicity.
- **[Complete critical and logarithmically supercritical coherent pairing union](mathematics/fixed-map/native_full_critical_coherent_pairing_union_trace_two.md):** at all $r\le c_a\sqrt{N\log N}$ with sufficiently small fixed $c_a$, the literal hard union has precisely two algebraic eigenvalues in $|z|\ge1-N^{-a}$; its entire monitored Heisenberg trace is $2+O(N^4e^{-cN^{1-a}})$ including every coherent switch inside the union. [True subcritical norm contraction](mathematics/fixed-map/native_critical_pairing_hard_chord_monitors_exact_trace.md) remains a distinct norm result. [Exponential Gram conditioning](mathematics/fixed-map/native_full_critical_coherent_pairing_union_trace_two.md#7-actual-exponential-ill-conditioning-beyond-the-logarithmic-critical-scale) limits the present method at polynomially larger radii, not the truth of trace two.
- [Uniform mesoscopic annular escape](mathematics/fixed-map/native_full_microscopic_annulus_all_center_contraction.md) and [polynomial local-density uncertainty](mathematics/fixed-map/native_polynomial_total_band_macro_escape_local_sublevel.md): constant block gap on one entire relative annulus, including every center difference, with polynomially growing microscopic total bandwidth; high-density marked histories are exponentially removable. Radial migration and the wide aperture are not included. [Polynomial radial slab and free block escape](mathematics/fixed-map/native_polynomial_radial_slab_collective_free_escape.md) and [signed radial flux](mathematics/fixed-map/native_microscopic_radial_mourre_flux.md) now control broader radial migration with endpoints and boundary feeding explicit.
- [Collective free nonstationary gates](mathematics/fixed-map/native_nonstationary_free_collective_trapped_gate.md) and [complete Green spectral count](mathematics/fixed-map/native_complete_green_nearunit_count_trapped_tube_egorov.md): positive trapped Gibbs measure of free endpoint escape, true common-time coherent selected rank almost $N^3$, and an unconditional near-unit eigenvalue count for the complete hard Green compression. Its signed Heisenberg trace is $O(N^{3.001})$, not order one.

- **[Complete microscopic total-only norm mixing](mathematics/fixed-map/native_complete_micro_total_soft_pairing_residence.md):** for sufficiently small fixed $a>0$, any sequence of exact total-label projections containing total zero and supported within $R\le N^a$ has actual complement norm $O(e^{-cm/\log^6N})$, so the full microscopic monitored trace is $2+o(1)$. No relative or pairing observations occur in the word. [Intrinsic classical difference gap and total-zero quantum spectrum](mathematics/fixed-map/native_classical_difference_markov_strict_gap.md) give intrinsic classical gaps and an independent alternative quantum total-zero spectral proof (the earlier uniform one-step total-zero gap is stronger).
- [Polynomial soft pairing OR](mathematics/fixed-map/native_polynomial_positive_pairing_union_trace_two.md): a distinct exact positive monitor avoiding the ill-conditioned hard synthesis has trace two through radius $C_0 N^{0.53}$. This is not a hard orthogonal union claim.

- [Fixed nonzero-band uniform block mixing](mathematics/fixed-map/native_fixed_total_uniform_gap_direct_localization.md): every fixed total bandwidth admits a dimension-independent exponential complement bound, even for arbitrarily time-varying masks containing zero. [Exact full fourth-moment renewal](mathematics/fixed-map/native_full_trace_micro_excursion_memory_truncation.md) removes every excessively long completed microscopic excursion from the entire signed unmarked fourth trace by an analytic determinant estimate, not by dropping selected positive histories.
- [Exact conservative scattering and quadratic far memory](mathematics/fixed-map/native_micro_elimination_exact_wide_scattering_dwell_budget.md): all distinct-quartet phases are cyclically visible through native two-transitive Floquet monodromy and the exact boundary return operator cannot be uniformly approximated by a polynomial of Heisenberg degree. [Explicit native separated broad quasimodes and a nonnative revival comparison](mathematics/fixed-map/native_broad_green_nonpair_period4_micro_avoiding_pseudospectrum.md) independently explain why microscopic mixing does not imply unmarked cancellation.
- [Translated fixed-power macro-band escape](mathematics/fixed-map/native_translated_outer_total_band_uniform_escape.md): arbitrary sparse separated macro-band transfers are inverse-power small; true broad near-peripheral spectral mass vanishes on any fixed finite translated narrow list. This does not control unrestricted coherent sums or growing free powers.

The remaining issue is the distinct signed far-phase contribution of the full unmarked statistic: the microscopic renewal is controlled, but true exterior return phases and residues on the Heisenberg radial scale are not. None of these monitored theorems alone implies the distinguished unmarked fixed-twist limit.

## General mathematical mechanisms

- **[Exact finite-dimensional primitive-matched form factor](mathematics/fixed-map/native_w6_projected_matched_full_canonical_plateau.md).** The actual physical primitive Fredholm product and exact triangular self-inversive representation yield a matched contribution min(m,N)+O(1) uniformly m≤BN and canonical 8/3+O(1/N). The exact unmatched signed primitive products are still open; this is not the full physical limit. [Rank-small pure-high reduction](mathematics/fixed-map/native_full_canonical_rank_aperture_pure_high_reduction.md) preserves the entire canonical statistic to o(1) and removes the low-mode obstruction to one-step innovation marking.
- **[Complete local Poisson spectrum in one fixed four-dimensional Anosov family](mathematics/fixed-map/fixed_t4_multiquadratic_allorder_poisson.md).** A multiquadratic norm amplifier and exact depth-by-depth alias elimination give every factorial order and the full local point process for almost every fixed analytic potential along N=11²ⁿ. This strengthens the earlier pair and prescribed-order theorems below; the known cotangent skew construction is due to Kelmer. The [inert-tower extension](mathematics/fixed-map/inert_primitive_tower_joint_parity_poisson_prevalence.md) gives joint independent Poisson limits in the two parity sectors and prevalence in the smooth-potential space of this special family. Neither is CUE nor the original literal map. On [every odd nonramified tower](mathematics/fixed-map/all_nonramified_towers_weak_poisson_prevalence.md) the weak process is Poisson for a common prevalent potential. Remarkably, [all split-tower factorial moments positive near zero gaps diverge](mathematics/fixed-map/split_prime_universal_factorial_divergence.md) for every fixed smooth potential at sharp logarithmic exponent r−1 in q. The [general inert result](mathematics/fixed-map/all_inert_orders_full_poisson_prevalence.md) removes both primitive-order and first-lift restrictions, simultaneously for all integral hyperbolic bases and odd inert primes.
- **[Asymptotic split-basis mixing of the literal map](mathematics/fixed-map/native_split_asymptotic_rank_one_cohomological_gram.md).** The squared-modulus transition tends to the rank-one uniform transition in operator norm by cohomological phase rigidity and sparse-grid Gram cancellation. Its [dense rotational contribution](mathematics/fixed-map/native_split_singular_gap_and_dense_rotational_ramp.md) to the canonical statistic is 4. [All fixed quantum powers](mathematics/fixed-map/native_all_fixed_powers_split_mixing_and_renewal.md) now mix in the same norm, with [quantitative translated high-lag bounds](mathematics/fixed-map/native_quantitative_translated_all_fixed_lag_polynomial_twirl.md) and polynomially vanishing innovation threshold on every fixed lag. The [unified arithmetic recurrence theorem](mathematics/fixed-map/native_all_fixed_lag_joint_arithmetic_subset_marginal_growth.md) removes all jointly recurrent affine displacement statistics, including low and high innovations at every fixed lag and time-dependent prescribed patterns, with exact mixed intersections. The [growing-clock relative flatness](mathematics/fixed-map/native_growing_clock_displacement_l2_flatness.md) holds on a specified slowly growing corridor. The [full eigenbasis mixing](mathematics/fixed-map/native_affine_spectral_projector_and_eigenbasis_mixing.md) controls normalized color masses at all clocks. The remaining signed diffuse interference is open.
- **[Complete factorial Poisson laws through arbitrary prescribed finite order](mathematics/fixed-map/highdim_fixed_nonlinear_prescribed_factorial_poisson.md).** For every fixed finite target order r, an explicit finite-dimensional family of fixed analytic nonlinear Anosov skew maps has all microscopic factorial correlations through r converging to Lebesgue product for almost every fixed potential along its prime tower. The sufficiently large dimension depends on r, so this is not a single-map all-order result. All clusters are included through arithmetic alias recovery and a weighted collision estimate.
- **[Complete Poisson pair law for an explicit fixed nonlinear family](mathematics/fixed-map/fixed_even_skew_full_poisson_pair_limit.md).** For Lebesgue-almost every fixed coefficient vector in an explicitly specified even analytic potential family on a four-dimensional symplectic Anosov skew map, the full averaged form factor converges to the flat law and the microscopic factorial pair measure to Lebesgue, separately also in both inversion symmetry sectors. The canonical high-window limit is 8/3, but the law differs from CUE below Heisenberg time. This is a separate invariant-fibration family, not the literal mixed-kick problem. The stronger full-process result is above.
- [Dense free native kick group and fixed-count order statistics](mathematics/fixed-map/native_dense_free_consecutive_kicks_order_sensitivity.md): two consecutive literal kicks generate a dense free subgroup of SU(N) throughout the 41-power tower. At suitably chosen lengths, uniform random order with fixed multiplicities gives the canonical CUE value in probability, whereas packed order with identical counts has an extensive statistic. There is no Heisenberg-time mixing rate or prescribed-order limit.
- [Fixed nonlinear arithmetic coboundaries](mathematics/fixed-map/fixed_nonlinear_odd_skew_exact_isospectral.md): exact quantum isospectrality for an invariant-fibration class of fixed symplectic mixing Anosov maps, including an open dense odd-potential subclass without a C¹ affine conjugacy. The complete canonical form factor grows as (400/171)√N along N=7²ⁿ. This is a distinct class, not the original kick or generic universality.
- [Prime-power arithmetic pair law and inverse recovery](mathematics/fixed-map/general_prime_tower_full_pair_comb.md): a complete spectral pair formula for exact symplectic quantizations, including higher-dimensional degeneration and a separate fixed nonlinear conjugacy class. The arithmetic nonuniversality phenomenon is classical; the explicit Smith-invariant formulation distinguishes the class from the literal nonlinear kick.
- [Complete critical signed profile](mathematics/fixed-map/complete_critical_clock_profile.md): an exact link from ultra-small gaps to all signed super-Heisenberg bands, with whole-band negativity beyond the unit critical clock. The unresolved mass is not inferred to vanish.

## Status at a glance

### Current scientific frontier

- **Original fixed map, critical marks.** [Complete critical modular mark removal](mathematics/fixed-map/native_complete_critical_modular_mark_removal_common_caustic_joining.md) proves the compensated critical marked and unmarked canonical statistics agree to o(1), without a local gap-count hypothesis. [Sharp finite quantum caustic threshold](mathematics/fixed-map/native_sharp_quantum_innovation_schatten_threshold_and_portable_collapse.md) determines the Schatten transition at p=3; the [explicit caustic and thin echo proof](mathematics/fixed-map/native_explicit_caustic_fibres_and_all_clock_thin_echo_transfer.md) independently explains first-mark cancellation. No readout of the surviving unmarked term is yet known.
- **Original fixed map, trajectory interference.** Exact [matched and cyclic-near modular innovations](mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md), [complete full-chart wrap deletion](mathematics/fixed-map/native_full_chart_net_deck_and_sparse_nonlinear_jump_signed_deletion.md), and [strict subcubic hard Green rank](mathematics/fixed-map/native_strict_subcubic_actual_hard_green_density_uniformization.md) eliminate or control large specified sectors. The signed dense unmatched interference remains open.
- **Class-wide noisy spectrum.** The [simultaneous Gaussian-noise theorem](mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md) and [full quantitative determinant](mathematics/fixed-map/general_full_noisy_fredholm_determinant_quantitative_trace_and_poisson_relaxation.md) describe all nonzero classical resonance multiplicities under the stated vanishing-noise scale. This is a separate theorem, not an unmarked result.
- **Precision barrier.** [Critical spectral geometry](mathematics/fixed-map/native_critical_modular_mark_spectral_geometry_and_occupancy_abel_transfer.md) controls radial and relative local angular displacement, not the absolute microscopic pair count. The [two-way spectral comparison](mathematics/fixed-map/native_two_way_canonical_spectral_jitter_rounding_obstruction.md) shows that the same eigenvectors and leading short-time correspondence can coexist with different complete canonical values; these comparisons are explicitly nonnative.

- **Original kick-generator basis.** The [exact mesoscopic energy susceptibility](mathematics/fixed-map/native_transverse_generator_flow_mixing_exact_mesoscopic_susceptibility.md) has the classical limit. [Microscopic generator-window uncertainty](mathematics/fixed-map/native_microscopic_energy_window_quantum_uncertainty.md) includes critical energies, and [full-aperture phase exclusion](mathematics/fixed-map/native_full_aperture_planck_commutator_adjacent_phase_exclusion.md) gives a uniform gap on every fixed Planck commutator band. [Exact Floquet pair and triple nonresonance](mathematics/fixed-map/native_actual_floquet_pair_triple_product_nonresonance.md) yields clock-first moments through order six, not Heisenberg gap bounds. [Full-aperture nonstationary monitors](mathematics/fixed-map/native_full_planck_energy_difference_hard_soft_monitor_near_alignment.md) then give exponential hard-band trace decay and a quantified vanishing-noise corridor, not an unmarked result. [Complete microscopic Gaussian noisy trace](mathematics/fixed-map/native_logarithmic_block_energy_observability_quantum_union_gaussian_noise.md) converges at $N^3\sigma^2/\log^2N\to\infty$; removing that physical noise is unresolved. [Weak-noise bulk radial and angular transfer](mathematics/fixed-map/native_weak_gaussian_bulk_spectral_matching_radial_large_deviation_count.md) gives a matched full-population spectral law and polynomial exceptional radial count; it is not a microscopic count. [Annealed principal minors](mathematics/fixed-map/native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md) are subexponential even with rare masks; [localized critical transfer](mathematics/fixed-map/native_critical_weak_noise_localized_trace_transfer_balanced_pairs.md) includes actual adjacent-angle matching, not the complete unmarked law. [Phase-only comparison](mathematics/fixed-map/native_structural_gap_near_actual_simple_cluster_obstruction.md) shows that qualitative eigenvector laws and small operator-norm errors cannot decide the unmarked value; the perturbation is not the literal map.
- **Constructive coherent compensation.** [Eulerian equal-edge rewirings](mathematics/fixed-map/native_eulerian_equal_edge_exponential_forced_coherent_compensation.md) force opposite contributions of exponential magnitude even inside equal occupations. [Global chord switching](mathematics/fixed-map/native_global_chord_switch_extensive_long_rewire_compensation.md) identifies opposite magnitudes at least $\exp(cN/\log^2 N)$ within a concrete once-counted relation with negligible complete signed sum. The [integral chord determinant](mathematics/fixed-map/native_integer_chord_determinant_dense_fixed_system_compensation.md) gives exact dense fixed-system cancellation for arbitrarily short segments; [arbitrary permutation certificates](mathematics/fixed-map/native_general_permutation_short_segment_hamiltonian_copy_network_decay.md) and [fully changed low-winding queues](mathematics/fixed-map/native_fully_changed_forward_low_winding_queue_canonical_cancellation.md) extend coverage beyond involutions. The unrestricted compensated statistic remains open. [Finite temporal generation](mathematics/fixed-map/native_arbitrary_nonreverse_fully_changed_finite_order_scalar_network_decay.md) removes any positional width cost for fully changed nonreverse certificates, while [mixed signed low-mean queues](mathematics/fixed-map/native_fully_changed_mixed_signed_earliest_generation_queue.md) control a complete structured dense collection. [Uniform individual certificate cancellation](mathematics/fixed-map/native_uniform_all_nonidentity_genuine_permutation_certificate_exponential_decay.md) now holds for every genuine changed permutation, while an [exact fractional occupation partition](mathematics/fixed-map/native_exact_occupation_positional_weighted_partition_volterra_contraction.md) removes positional multiplicity ambiguity for large structured families. Collective compensation over the remaining factorial family is still open.
- **Phase projection boundary.** [Exact independent-phase averaging](mathematics/fixed-map/native_independent_phase_equal_occupation_factorial_spectral_bound.md) selects the equal-occupation subtotal and bounds its weighted intensity; it does not replace the fixed physical phase.

- **Actual kick-basis dynamics.** The [uniform one-step singular gap](mathematics/fixed-map/native_uniform_kick_basis_markov_singular_gap_normalized_commutators.md) gives dimension-independent centered contraction and logarithmic mixing of the true transition matrix. [Polynomial overlaps](mathematics/fixed-map/native_uniform_polynomial_kick_eigenbasis_overlap_critical_rails.md) control every entry, including critical energies. Its [microscopic incoherent Gaussian energy law](mathematics/fixed-map/native_incoherent_closed_path_gaussian_and_microscopic_energy_local_limit.md) includes open bridges and energy-localized coherent shared blocks; the full incoherent Heisenberg trace tends to one.
- **Complete coherent cancellations within specified classes.** The ordinary cyclic-rotation contribution is exactly 4 in the canonical normalization. [Reversed cycles](mathematics/fixed-map/native_kick_basis_irreversibility_and_complete_reversed_cycle_cancellation.md), [genuine long segment rewirings](mathematics/fixed-map/native_long_oriented_segment_rewiring_signed_cancellation.md), [positive-density near rotations](mathematics/fixed-map/native_uniform_polynomial_kick_eigenbasis_overlap_critical_rails.md) and [dense modular rearrangements](mathematics/fixed-map/native_higher_tensor_synchronized_multiset_and_dense_modular_rewiring_union.md) have vanishing complete distinct-sector contributions on their stated ranges. Higher synchronized coherent moments have exact permutation invariant plateaux. The [overlap loop hierarchy](mathematics/fixed-map/native_kick_basis_cross_alignment_overlap_rank_loop_hierarchy.md) retains actual shortened spectral traces; the unrestricted signed remainder would need to tend to $-4/3$ for the CUE prediction. [All-clock staggered dense rearrangements](mathematics/fixed-map/native_all_clock_growing_order_staggered_dense_column_union.md) now cover growing row degree without a divisibility restriction, with a fixed positive fraction of exceptions. The [coverage boundary](mathematics/fixed-map/native_global_occupation_modular_coverage_combinatorial_barrier.md) proves by cardinality why this still cannot capture arbitrary global equal occupations.
- **Arithmetic and phase resolution.** [Exact degree-two and degree-three rigidity](mathematics/fixed-map/native_generator_all_41_power_two_occupation_rigidity.md) holds throughout the 41-power tower, while [arbitrary-degree base congruences](mathematics/fixed-map/native_generator_arbitrary_degree_base_histogram_congruences.md) constrain every linear relation at higher levels. The [finite Galois result at 1681](mathematics/fixed-map/native_finite_1681_galois_projective_torus.md) extends the qualitative infinite-time torus law. [Cross-coupling observation](mathematics/fixed-map/native_cross_coupling_hamiltonian_observation_gap_twisted_markov_dephasing.md) and [critical conditional dephasing](mathematics/fixed-map/native_kick_basis_spectral_arc_escape_and_complete_critical_dephasing_removal.md) are rigorous phase-sensitive mechanisms, not an evaluation of the fixed unmarked value.

The full [research chronology](RESEARCH.md), [results index](RESULTS.md), and [claim registry](record/claim_registry.md) retain the earlier scoped results and proofs.

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**1482 registered claims; latest TRACE: BGS-TRACE-1418.**
Proved at stated scope: 1390; verification pending: 24; conditional: 25; open: 42; refuted: 1.

Central obligations: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Latest registered TRACE results

Titles and states are generated from the current checked-in registry. Each link leads to the canonical source; its exact boundary is recorded in the registry.

| ID | Result | State |
|---|---|---|
| [BGS-TRACE-1418](mathematics/fixed-map/native_quantitative_weak_gaussian_relative_poisson_corridor.md) | Quantitative relative Poisson corridor at growing weak noise | proved |
| [BGS-TRACE-1417](mathematics/fixed-map/native_fractional_inverse_determinant_annealed_radial_bound.md) | Fractional inverse determinant moment and the radial annealed bound | proved |
| [BGS-TRACE-1416](mathematics/fixed-map/native_structural_gap_near_actual_simple_cluster_obstruction.md) | Sparse-mask norm control and a near-actual eigenphase cluster obstruction | proved |
| [BGS-TRACE-1415](mathematics/fixed-map/native_weak_gaussian_positive_poisson_relative_good_pair_transport.md) | Positive relative Poisson transport at the weak physical noise width | proved |
| [BGS-TRACE-1414](mathematics/fixed-map/native_critical_weak_noise_localized_trace_transfer_balanced_pairs.md) | Critical weak-noise localized trace transfer on balanced actual Floquet pair relations | proved |
| [BGS-TRACE-1413](mathematics/fixed-map/native_physical_rotation_fractional_positional_distribution.md) | Positional distribution of the physical cyclic rotations | proved |
| [BGS-TRACE-1412](mathematics/fixed-map/native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md) | Annealed principal minors and a zero-free Eulerian cluster bound | proved |
| [BGS-TRACE-1411](mathematics/fixed-map/native_eulerian_graph_contraction_same_mask_free_projection_principal_minors.md) | Eulerian graph contractions and common-mask free principal compressions | proved |
| [BGS-TRACE-1410](mathematics/fixed-map/native_weak_gaussian_bulk_spectral_matching_radial_large_deviation_count.md) | Weak Gaussian whole-spectrum angular matching and polynomial radial concentration | proved |
| [BGS-TRACE-1409](mathematics/fixed-map/native_logarithmic_block_energy_observability_quantum_union_gaussian_noise.md) | Squared logarithmic block energy observability and sharper microscopic Gaussian trace threshold | proved |
| [BGS-TRACE-1408](mathematics/fixed-map/native_exact_occupation_positional_weighted_partition_volterra_contraction.md) | Exact global occupation positional fractional partition and controlled inverse-factorial cancellation weight | proved |
| [BGS-TRACE-1407](mathematics/fixed-map/native_uniform_all_nonidentity_genuine_permutation_certificate_exponential_decay.md) | Uniform exponential cancellation of every genuine nonidentity positional permutation certificate | proved |
| [BGS-TRACE-1406](mathematics/fixed-map/native_regular_planck_energy_count_hybrid_near_rotation_union.md) | Regular microscopic energy-bin count and complete once-counted hybrid near-rotation union | proved |
| [BGS-TRACE-1405](mathematics/fixed-map/native_gaussian_hamiltonian_noise_complete_trace_microscopic_threshold.md) | Complete microscopic Gaussian Hamiltonian noisy trace and qualitative enhanced mixing | proved |
| [BGS-TRACE-1404](mathematics/fixed-map/native_arbitrary_nonreverse_fully_changed_finite_order_scalar_network_decay.md) | Fully changed arbitrary nonreverse finite temporal scalar network cancellation | proved |
| [BGS-TRACE-1403](mathematics/fixed-map/native_fully_changed_mixed_signed_earliest_generation_queue.md) | Fully changed mixed signed low-mean-displacement temporal queue cancellation | proved |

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
