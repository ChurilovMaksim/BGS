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

**Actual gap poles and complete clock transfer.** [Physically filtered gap detectors](mathematics/fixed-map/native_zero_phase_log_clock_filtered_gap_radial_defect.md) now give exact local labelled angular coupling with individual displacement $O(N^{-2})$ and no additive hard-count loss; the signed canonical transfer error is $O(\log N/N^2)$. A sparse actual Weyl panel approximates all bounded Heisenberg-clock weights simultaneously. The angular law itself remains unresolved.

The [common holonomy frame and leading-symbol analysis](mathematics/fixed-map/native_common_frame_and_fixed_winding_nonpair_joining.md) show why even exact fixed-winding constraints do not force pairing: a native classical invariant joining survives. [Centered state fluctuations](mathematics/fixed-map/native_heisenberg_centered_state_fluctuation_and_coherent_obstruction.md) are Gaussian on random Heisenberg clocks, but the full statistic still depends on deterministic coherent trace-energy tails; weak Gaussian return laws alone cannot determine it.

**[Actual exact stationary quantum norm gap](mathematics/fixed-map/native_exact_stationary_collective_root_gap_and_quantitative_near_pair_rigidity.md).** The entire degree-two exact stationary complement, not merely its classical limit, has an inverse-polylogarithmic holonomy gap. The broader fixed-order near-pair-band classical theorem is occupancy-free. Arbitrary near-total-charge clusters remain open; leading holonomy character constraints alone cannot force their pairing.

**[All fixed-degree stationary gap and independent pair clocks](mathematics/fixed-map/native_all_fixed_degree_stationary_gap_and_independent_pair_clock_rigidity.md).** The exact stationary quantum complement gap now holds in every fixed tensor degree, and selected independent opposite-sign clocks force quantitative norm pairing. The [dense actual near-zero charge clusters](mathematics/fixed-map/native_dense_near_zero_charge_cluster_transversal_and_marginal_obstruction.md) show why the exact gap and diffuse marginals alone cannot settle the complete near-charge residual.

**[Common-charge delocalization and clock certificates](mathematics/fixed-map/native_torus_overlap_clock_certificate_and_sparse_spectral_delocalization.md).** The actual near-invariant candidates cannot concentrate on linear-size spectral supports. The [operator-Schmidt delocalization theorem](mathematics/fixed-map/native_arbitrary_common_charge_operator_schmidt_delocalization.md) excludes a nonvanishing largest Schmidt coefficient in either complementary paired split under the stated polynomial defects. The complete broad signed contribution remains open.

**[Positive-power supercritical holonomy corridor](mathematics/fixed-map/native_scalar_critical_and_supercritical_holonomy_character.md).** A scalar quadratic correction exhausts the critical holonomy phase in normalized Hilbert--Schmidt norm, and the regime extends by a fixed positive power. [Hyperbolic rectangles and long-clock scrambling](mathematics/fixed-map/native_hyperbolic_rectangle_and_long_clock_noncentral_holonomy.md) give the complementary noncentral obstruction and its actual frame-weight consequence. [Exact additive collision pressure](mathematics/fixed-map/native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md) gives an actual subcubic nonlinear aperture rank bound under explicit near-invariance hypotheses. The full unmarked canonical limit is open.

**[Actual finite-transfer subcubic singular rank](mathematics/fixed-map/native_finite_future_transfer_subcubic_singular_rank_and_algebraic_count.md).** The whole finite future transfer at long clocks admits inverse-power low-rank approximation and an explicit subcubic rank/count bound at degree two. The [uniform all-twist corridor](mathematics/fixed-map/native_all_twist_supercritical_corridor_and_short_path_invisibility.md) and [universal fixed-twist readout obstruction](mathematics/fixed-map/native_actual_weyl_alias_and_word_marker_readout_obstructions.md) make the distinction from a selected native spectral statistic explicit. [Linear-memory local bounds and full-word barrier](mathematics/fixed-map/native_linear_memory_local_cylinder_trace_and_full_word_barrier.md) now control exponentially fine periodic cylinders without asserting an individual return.

**[Collision-conditioned pointwise physical packet bounds](mathematics/fixed-map/native_graph_conditioned_lyapunov_and_arbitrary_moment_packet_localization.md).** A quartically controlled graph Lyapunov gap and exact positive moving caps give pointwise, arbitrary-order hard-aperture packet control. [Superlinear holonomy centrality](mathematics/fixed-map/native_superlinear_holonomy_centrality_and_frame_scale.md) shows a complete actual one-design must place almost all weight past a strictly superlinear winding corridor. [Adaptive actual hard Green count](mathematics/fixed-map/native_adaptive_physical_green_multiplicity_and_singular_rank.md) removes the fixed derivative-margin exponent for the monitored powers. [Sharp native one-copy expander gap](mathematics/fixed-map/native_sharp_two_anchor_quantum_expander_gap_and_canonical_readout.md) also gives the matching logarithmic mixing order and a constructive fixed-map canonical readout. [Complete one-copy broad Green mixing and canonical second-trace renewal](mathematics/fixed-map/native_complete_one_copy_broad_green_mixing_and_canonical_second_trace_renewal.md) now eliminate all long consecutive inner dwells from the original signed second trace. The full outside-heavy canonical cancellation remains open.

**[Strictly subcubic actual hard Green rank](mathematics/fixed-map/native_strict_subcubic_actual_hard_green_density_uniformization.md).** The complete native broad four-leg compression has algebraic and singular rank and nuclear norm bounded at strictly subcubic order. [Complete signed occupancy deletion](mathematics/fixed-map/native_complete_signed_broad_high_inside_occupancy_removal.md) removes almost-all-inside histories from the original canonical second trace regardless of fragmentation. [Full polynomial winding access](mathematics/fixed-map/native_bounded_real_transport_op_flatness_full_polynomial_winding_bridge.md) follows from the fixed common clock and two fixed anchors, with no prior marginal hypothesis. The remaining outside-heavy contribution is still open.

**[Complete cyclic itinerary sectors](mathematics/fixed-map/native_complete_cyclic_matched_and_near_itinerary_sector_deletion.md).** Fine matched and almost-matched cyclic histories in the complete squared trace are controlled, without a random marker. [Exterior marking and absorption](mathematics/fixed-map/native_outside_marked_rank_stationary_absorption_and_weak_mark_localization.md) localizes extremely near-unit resonances to actual narrow gaps. The [uniform broad determinant delay and static angular pencil](mathematics/fixed-map/native_uniform_broad_trace_delay_and_static_microscopic_pencil.md) now give logarithmic inside mixing and a static microscopic gap-count comparison. The unweighted outside density remains open.

**[General analytic hyperbolic resonance law](mathematics/fixed-map/general_analytic_hyperbolic_torus_hard_monitored_fredholm_resonance_limit.md).** True no-wrap hard quantum compressions converge in weighted trace norm to the classical correlation-resonance determinant. The [simultaneous Gaussian-noise spectral theorem](mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md) gives complete noisy spectral convergence for sufficiently weak analytic kicked hyperbolic torus maps at and below the logarithmic inverse-dimension regime discussed by Nonnenmacher (2003), with arithmetic threshold obstruction for the broader class. [Exact comparator](mathematics/fixed-map/gap_operator_exact_identical_scattering_delay_metric_nonidentical_canonical_laws.md) and [native soft selection](mathematics/fixed-map/native_positive_soft_aperture_stationary_excess_and_filter_barriers.md) delimit what this does and does not imply for the original unmonitored canonical statistics.

**[Full quantitative noisy determinant](mathematics/fixed-map/general_full_noisy_fredholm_determinant_quantitative_trace_and_poisson_relaxation.md).** Entire-plane determinant convergence, an explicit centered-gauge rate and signed all-clock noisy trace transfer now accompany the general spectral law. [Bare prime-power threshold and exact noise-response obstruction](mathematics/fixed-map/native_bare_prime_power_noise_threshold_and_same_tower_response_obstruction.md) distinguish noisy information from original unmarked statistics. In the actual fixed map [full-chart net-deck marking](mathematics/fixed-map/native_full_chart_net_deck_and_sparse_nonlinear_jump_signed_deletion.md) and [matched net-deck words](mathematics/fixed-map/native_complete_matched_net_deck_itinerary_identity_and_subcubic_bound.md) remove complete sparse and matched sectors. The genuinely dense unmatched residual still needs control.

**[Genuinely large-wrap signed residual](mathematics/fixed-map/native_large_wrapped_jump_complete_signed_and_deck_word_l2_deletion.md).** Uniform actual macroscopic kick coefficients and fractional dyadic contraction remove sparse large wrapped nonlinear jumps even in the full deck-amplitude squared norm. [Exact unitary deck fibres](mathematics/fixed-map/native_exact_deck_fibres_peripheral_two_and_classical_observation_entropy.md) give two fixed peripheral modes at fixed dimension and an explicit short-log survival obstruction. [Actual weak-mark radial and angular laws](mathematics/fixed-map/native_full_weak_mark_radial_area_and_angular_rms_subattenuation.md) determine global attenuation and subspacing RMS angular transport. The local unmarked N-normalized statistic remains open.

**[Exact matched modular innovation mixing](mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md).** The native matched channel has two fixed modes and a uniform logarithmic block gap. Cyclic-near innovation pairs and cross-clock primitive repeats have negligible normalized contribution; genuinely distant unmatched interference remains open. [Conditional weak-mark transfer](mathematics/fixed-map/native_conditional_local_single_coupling_weak_mark_trace_transfer.md) makes the two missing local count hypotheses explicit.

**[Complete critical modular mark removal](mathematics/fixed-map/native_complete_critical_modular_mark_removal_common_caustic_joining.md).** Actual kick concentration and invariant joining recurrence remove every nonzero marker count in the full compensated canonical response. One critical marked readout therefore recovers the unmarked value with vanishing error; that readout remains unevaluated. [Displacement caustics](mathematics/fixed-map/native_displacement_caustics_sharp_classical_schatten_threshold.md) give the sharp classical Schatten threshold and independent quantum lower barrier.

**[Sharp finite quantum caustic threshold](mathematics/fixed-map/native_sharp_quantum_innovation_schatten_threshold_and_portable_collapse.md).** The literal zero-innovation mark has the sharp Schatten transition at p=3; the explicit caustic classification gives an independent complete first-mark deletion mechanism. [Two-way spectral perturbation comparison](mathematics/fixed-map/native_two_way_canonical_spectral_jitter_rounding_obstruction.md) proves that unchanged eigenvectors and fixed-time correspondence do not determine Heisenberg statistics; it is nonnative.

<!-- BEGIN GENERATED: front page registry snapshot (render_status.py). Do not edit by hand. -->

**1411 registered claims; latest TRACE: BGS-TRACE-1347.**
Proved at stated scope: 1319; verification pending: 24; conditional: 25; open: 42; refuted: 1.

Central obligations: BGS-BGS-001 — **open**; BGS-TRACE-005 — **open**.

### Latest registered TRACE results

Titles and states are generated from the current checked-in registry. Each link leads to the canonical source; its exact boundary is recorded in the registry.

| ID | Result | State |
|---|---|---|
| [BGS-TRACE-1347](mathematics/fixed-map/native_two_way_canonical_spectral_jitter_rounding_obstruction.md) | Two-way nonnative spectral comparison under vanishing eigenangle perturbations | proved |
| [BGS-TRACE-1346](mathematics/fixed-map/native_explicit_caustic_fibres_and_all_clock_thin_echo_transfer.md) | Exact mixed-action caustic classification and independent all-clock thin echo mechanism | proved |
| [BGS-TRACE-1345](mathematics/fixed-map/native_sharp_quantum_innovation_schatten_threshold_and_portable_collapse.md) | Sharp finite quantum Schatten threshold and portable Planck codimension collapse | proved |
| [BGS-TRACE-1344](mathematics/fixed-map/native_complete_critical_modular_mark_removal_common_caustic_joining.md) | Complete critical modular innovation mark removal by kick caustics and invariant joining geometry | proved |
| [BGS-TRACE-1343](mathematics/fixed-map/native_displacement_caustics_sharp_classical_schatten_threshold.md) | Displacement caustics and sharp classical Schatten threshold for the literal zero-innovation mark | proved |
| [BGS-TRACE-1342](mathematics/fixed-map/native_critical_modular_mark_spectral_geometry_and_occupancy_abel_transfer.md) | Critical modular weak-mark spectral geometry and exact occupancy or Abel transfer estimates | proved |
| [BGS-TRACE-1341](mathematics/fixed-map/native_modular_innovation_attenuation_and_reducing_copy_trace.md) | Actual almost-unmarked modular innovation channel attenuation and reducing-copy trace | proved |
| [BGS-TRACE-1340](mathematics/fixed-map/native_quantum_seam_diffraction_matched_deck_gate.md) | Actual centered seam diffraction and a quantitative one-step matched-deck singular gate | proved |
| [BGS-TRACE-1339](mathematics/fixed-map/native_conditional_local_single_coupling_weak_mark_trace_transfer.md) | Actual local angular and radial transfer for a weakly marked spectrum under two precise hypotheses | proved |
| [BGS-TRACE-1338](mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md) | Matched modular innovation channels: exact mixing and complete cyclic-near pairing | proved |
| [BGS-TRACE-1337](mathematics/fixed-map/native_full_weak_mark_radial_area_and_angular_rms_subattenuation.md) | Actual full weak-mark radial attenuation law and subattenuation angular transport | proved |
| [BGS-TRACE-1336](mathematics/fixed-map/native_coherent_near_gap_aperture_compression_weak_mark_rank.md) | Actual coherent near-gap compression and weak-mark rank saving | proved |
| [BGS-TRACE-1335](mathematics/fixed-map/native_exact_deck_fibres_peripheral_two_and_classical_observation_entropy.md) | Exact unitary deck fibres, two peripheral modes, and actual classical observation obstruction | proved |
| [BGS-TRACE-1334](mathematics/fixed-map/native_large_wrapped_jump_complete_signed_and_deck_word_l2_deletion.md) | Actual large wrapped nonlinear jump deletion in signed and deck-word squared norms | proved |
| [BGS-TRACE-1333](mathematics/fixed-map/native_classical_invariant_distribution_sharp_low_band_coboundary_barrier.md) | Actual logarithmic invariant distribution and sharp low-band Weyl coboundary barrier | proved |
| [BGS-TRACE-1332](mathematics/fixed-map/native_complete_matched_net_deck_itinerary_identity_and_subcubic_bound.md) | Complete matched net-deck itinerary sector and native subcubic bound | proved |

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
