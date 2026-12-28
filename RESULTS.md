# BGS programme: what was achieved

*Generated from [`record/claims.json`](record/claims.json) (registry updated 2026-12-28) and [`record/results_spec.json`](record/results_spec.json) by `computations/maintenance/render_results.py`. Do not edit by hand. This page is a summary for navigation. The registry decides every status; see [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md).*

## In one paragraph

This repository studies the Bohigas–Giannoni–Schmit (BGS) conjecture for one explicitly specified quantized, kicked cat map on the torus. **The BGS limit for this map is not proved.** Fixed-strength microscopic universality (BGS-BGS-001) and the model-specific signed trace estimate that would close the gap (BGS-TRACE-005) are both **open**. Around that target, the programme registers 1997 precisely scoped claims. 1926 are proved at their stated scope (project proofs, many computer-assisted, many with an internal independent referee, none externally refereed). The earlier work ran in eight phases from September to November 2026: Cayley arithmetic, Pell return laws, resonance cohomology and locality (Phase I); the structure of the fixed map, the exact trace-to-statistics bridge and noisy Dyson comparisons (Phase II); phase channels, clock laws, collision laws and obstructions (Phase III); uniform power-trace bounds for the original kick family (Phase IV); arithmetic Abel spikes and exact random-phase form factors (Phase V); the fixed diagonal kick and a computer-assisted refutation of Conjecture R at η = 2 (BGS-TRACE-179, Phase VI, Lines B–H); the corrected mean law R′ (BGS-TRACE-206, Phase VII, Lines I–N), which remains **open and is not refuted**; and five integrations on 4–5 November 2026 (Phase VIII, BGS-TRACE-337..355: the span theorem, Lemma W with an explicit H6 threshold that is conditional on squarefree h_p and an assumed normalization u = 1, the H7* scope, the arithmetic of h_p, and Lemma S with the polymer gap lemma, the Binet lattice generator and a conditional H5(b) cross-line constant). The end point of Phase VII, **Theorem R♯-mod v5 (BGS-TRACE-325), is conditional**: it reduces the failure of frozen R′ along m = 3p to explicitly listed open inputs H0, H1 and H5–H8.
The subsequent December work develops the native Heisenberg-time return, signed sector controls, coherent pairing, and noisy spectral theorems. For the current frontier see [README.md](README.md), [STATUS.md](STATUS.md), and the [complete claim registry](record/claim_registry.md).

## Status at a glance

| Registered state | Claims | Meaning |
|---|---:|---|
| proved | 1926 | Project proof at the stated scope, including computer-assisted proofs; not external refereeing |
| verification-pending | 4 | Argument or computation exists; an independent check is outstanding |
| conditional | 24 | Proved implication from stated hypotheses that are themselves open |
| open | 42 | Conjecture, hypothesis or programme obligation without a proof |
| refuted | 1 | Shown false as stated |
| **total** | **1997** | |

986 non-open claims link Lean 4 files, out of 919 modules in `formalization/Bgs`. This is a count of links, not compiled theorems or fully formalized claims. Read [the formalization scope](formalization/README.md) and exact build receipts before inferring what was checked.

## Headline results

This is a selection. The complete per-claim list is [`record/claim_registry.md`](record/claim_registry.md), and the theorem families with their limits are in [`mathematics/results.md`](mathematics/results.md).

### The target: still open

These are the questions the programme set out to answer. None of them is settled.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-BGS-001` | **open** | Fixed-strength microscopic BGS universality for the maintained frozen map | — | [fixed_map_resolvent_frontier.md](mathematics/fixed-map/fixed_map_resolvent_frontier.md) |
| `BGS-TRACE-005` | **open** | Signed full-spectrum Heisenberg-scale joint-trace estimate (the model-specific gap to BGS) | statement / constituent link | [open_questions.md](mathematics/open_questions.md) |
| `BGS-TRACE-148` | **open** | Scaling limit of the Haar diagonal-phase cat-map form factor | — | [random_phase_encounter_pairs.md](mathematics/fixed-map/random_phase_encounter_pairs.md) |

### 18 December: exact fixed-map finite and signed-sector results

The finite full-form-factor witness and the independently audited signed-sector theorems do not determine the full fixed-map limit.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-834` | **proved** | Strict finite full-form-factor separation at 41^33 | — | [physical_native_41_n33_full_four_clock_form_factor.md](mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md) |
| `BGS-TRACE-835` | **proved** | Compensation of original Weyl fold classes | — | [physical_native_signed_weyl_fold_compensation.md](mathematics/fixed-map/physical_native_signed_weyl_fold_compensation.md) |
| `BGS-TRACE-836` | **proved** | Disjoint optimized negative two-window sector | — | [physical_native_two_window_negative_boolean_sector.md](mathematics/fixed-map/physical_native_two_window_negative_boolean_sector.md) |
| `BGS-TRACE-837` | **proved** | Growing original Weyl reversals and explicit local opposite subtotal | — | [physical_native_growing_reversal_hierarchy.md](mathematics/fixed-map/physical_native_growing_reversal_hierarchy.md) |

### 18 December: actual geometric sectors and near-full weighted pressure

Each result applies to a stated geometric class of the original odd quantizer, not its complete signed trace.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-838` | **proved** | Near-full weighted absolute pressure with signed exponential suppression | — | [physical_native_fixed_tau_near_full_weighted_pressure_register.md](mathematics/fixed-map/physical_native_fixed_tau_near_full_weighted_pressure_register.md) |
| `BGS-TRACE-839` | **proved** | Unmarked alternating returns to the shrinking seam | — | [physical_native_fixed_tau_shrinking_seam_guard_union.md](mathematics/fixed-map/physical_native_fixed_tau_shrinking_seam_guard_union.md) |
| `BGS-TRACE-840` | **proved** | Unmarked true isolated nonprotected seam crossings | — | [physical_native_fixed_tau_schedule_uniform_register.md](mathematics/fixed-map/physical_native_fixed_tau_schedule_uniform_register.md) |
| `BGS-TRACE-841` | **proved** | Exact smooth physical visits below the coordinate grid | — | [physical_native_fixed_tau_smooth_physical_register_marks.md](mathematics/fixed-map/physical_native_fixed_tau_smooth_physical_register_marks.md) |
| `BGS-TRACE-842` | **proved** | Strict signed pressure drop for the sharp one-clock seam event | — | [physical_native_fixed_tau_hard_rooted_pressure_drop.md](mathematics/fixed-map/physical_native_fixed_tau_hard_rooted_pressure_drop.md) |
| `BGS-TRACE-843` | **proved** | Vanishing squared bands for two prescribed smooth Planck return marks | — | [physical_native_fixed_tau_smooth_planck_pairs.md](mathematics/fixed-map/physical_native_fixed_tau_smooth_planck_pairs.md) |

### 18 December: true Weyl dispersion at logarithmic clocks

All-time classical Fourier-coefficient decay and two logarithmic quantum comparisons; no unmarked trace estimate.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-844` | **proved** | Uniform classical Fourier dispersion and logarithmic true Weyl comparison | — | [physical_native_true_contracting_leaf_weyl_dispersion.md](mathematics/fixed-map/physical_native_true_contracting_leaf_weyl_dispersion.md) |

### 18 December: exact Planck-low scattering comparison

The unchanged canonical scalar and microscopic half-arc tests transfer with vanishing error at compact Planck rank; the remaining signed high spectrum is not evaluated.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-845` | **proved** | Actual high scattering preserves microscopic half-arc tests and the canonical form factor | — | [physical_native_fixed_tau_high_scattering_cayley.md](mathematics/fixed-map/physical_native_fixed_tau_high_scattering_cayley.md) |

### 18 December: finite local void and native unweighted Green separation

The literal N=41^33 first return yields two different exact finite CUE benchmarks; the asymptotic spectral law and signed canonical statistic remain open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-846` | **proved** | Finite spectral separation by empty windows and the original off-zero Green statistic | — | [physical_native_41_n33_local_void_and_green_cue.md](mathematics/fixed-map/physical_native_41_n33_local_void_and_green_cue.md) |

### 18 December: uncorrected physical orbit sum and spectral response

The same physical lift without its scalar correction preserves weak local laws and coherent single traces; absolute transfer of the full band needs extra occupation control.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-847` | **proved** | A unitary realization and spectral response of the uncorrected physical orbit sum | — | [physical_native_uncorrected_orbit_spectral_response.md](mathematics/fixed-map/physical_native_uncorrected_orbit_spectral_response.md) |

### 18 December: signed feedback response and raw resonance compensation

The true signed first derivative is isolated, while raw selected resonances exhibit opposite exponentially large responses. The complete comparison remains open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-848` | **proved** | Signed linearization and resonance compensation for the physical orbit phase | — | [physical_native_feedback_linear_and_raw_resonance.md](mathematics/fixed-map/physical_native_feedback_linear_and_raw_resonance.md) |

### 18 December: physical-clock diagonal of the native Schur return

The canonical physical-clock diagonal is four. Reverse-coordinate returns vanish; exponential compensation at equal occupation is bounded after summing hidden histories. The full signed remainder is still open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-849` | **proved** | The physical Schur-return diagonal and reverse-coordinate filtering | — | [physical_native_port_clock_diagonal_and_reversal.md](mathematics/fixed-map/physical_native_port_clock_diagonal_and_reversal.md) |
| `BGS-TRACE-850` | **proved** | Exponential compensation at fixed port occupation in physical time | — | [physical_native_port_occupation_compensation.md](mathematics/fixed-map/physical_native_port_occupation_compensation.md) |
| `BGS-TRACE-851` | **proved** | Large off-chord feedback for two near-full physical cavities | — | [physical_native_two_cavity_off_chord_feedback.md](mathematics/fixed-map/physical_native_two_cavity_off_chord_feedback.md) |
| `BGS-TRACE-852` | **proved** | Pointwise physical Schur rotations and resonant diagonal calibration | — | [physical_native_marked_rotation_resonant_difference.md](mathematics/fixed-map/physical_native_marked_rotation_resonant_difference.md) |
| `BGS-TRACE-853` | **proved** | Signed cancellation of growing near-match physical-return pairs | — | [physical_native_growing_nearmatch_cancellation.md](mathematics/fixed-map/physical_native_growing_nearmatch_cancellation.md) |
| `BGS-TRACE-854` | **proved** | Signed fixed asynchronous edits of native return words | — | [physical_native_fixed_asynchronous_surgery.md](mathematics/fixed-map/physical_native_fixed_asynchronous_surgery.md) |
| `BGS-TRACE-855` | **proved** | Native linear defect cancellation via a Schur logarithm | — | [physical_native_linear_hamming_schur_log.md](mathematics/fixed-map/physical_native_linear_hamming_schur_log.md) |
| `BGS-TRACE-856` | **proved** | Signed strict half-turn loops and collision dressing | — | [physical_native_half_turn_overlap_component.md](mathematics/fixed-map/physical_native_half_turn_overlap_component.md) |
| `BGS-TRACE-857` | **proved** | Half-weight at a native sharp port seam | — | [physical_native_sharp_port_seam_clock.md](mathematics/fixed-map/physical_native_sharp_port_seam_clock.md) |
| `BGS-TRACE-858` | **proved** | Exact signed cancellation for general fixed maximal edits | — | [physical_native_general_fixed_maximal_edits.md](mathematics/fixed-map/physical_native_general_fixed_maximal_edits.md) |
| `BGS-TRACE-859` | **proved** | Full fixed-order native two-lag overlap at half defects | — | [physical_native_exact_half_full_fixed_order_overlap.md](mathematics/fixed-map/physical_native_exact_half_full_fixed_order_overlap.md) |
| `BGS-TRACE-860` | **proved** | Native long spectator and rooted lone-pair template cancellation | — | [physical_native_lone_pair_spectator_clocks.md](mathematics/fixed-map/physical_native_lone_pair_spectator_clocks.md) |
| `BGS-TRACE-861` | **proved** | Native large-order pure-row overlap suppression at all clocks | — | [physical_native_pure_rows_large_order_overlap.md](mathematics/fixed-map/physical_native_pure_rows_large_order_overlap.md) |
| `BGS-TRACE-862` | **proved** | Nearest two-lag full exact-half cancellation at growing order | — | [physical_native_nearest_full_two_lag_half.md](mathematics/fixed-map/physical_native_nearest_full_two_lag_half.md) |
| `BGS-TRACE-863` | **proved** | Static mixed-domain cancellation for all generators | — | [physical_native_static_mixed_all_generators.md](mathematics/fixed-map/physical_native_static_mixed_all_generators.md) |
| `BGS-TRACE-864` | **proved** | Negative duration-resolved nonrotation in a tagged spectator | — | [physical_native_ward_tagged_spectator.md](mathematics/fixed-map/physical_native_ward_tagged_spectator.md) |
| `BGS-TRACE-865` | **proved** | Native three-row nearest stationary domains | — | [physical_native_three_row_nearest_static.md](mathematics/fixed-map/physical_native_three_row_nearest_static.md) |
| `BGS-TRACE-866` | **proved** | A native macro-offset packet barrier to sparse successor approximation | — | [physical_native_native_sparsification_barrier.md](mathematics/fixed-map/physical_native_native_sparsification_barrier.md) |
| `BGS-TRACE-867` | **proved** | Signed microscopic contact Gram control and positive joint clock tests | — | [physical_native_signed_gram_joint_abel.md](mathematics/fixed-map/physical_native_signed_gram_joint_abel.md) |
| `BGS-TRACE-868` | **proved** | Native separated dynamic width-one functional cancellation | — | [physical_native_separated_dynamic_strings.md](mathematics/fixed-map/physical_native_separated_dynamic_strings.md) |
| `BGS-TRACE-869` | **proved** | Strict negative duration-resolved nonrotation contact on a macroscopic physical test | — | [physical_native_negative_nonrotation_contact.md](mathematics/fixed-map/physical_native_negative_nonrotation_contact.md) |
| `BGS-TRACE-870` | **proved** | A native lower bound for the unmarked no-meeting Abel subtotal | — | [physical_native_uncut_positive_no_meet_lower.md](mathematics/fixed-map/physical_native_uncut_positive_no_meet_lower.md) |
| `BGS-TRACE-871` | **proved** | An explicit translated-triangle negative contact test | — | [physical_native_translated_triangle_contact.md](mathematics/fixed-map/physical_native_translated_triangle_contact.md) |
| `BGS-TRACE-872` | **proved** | The native functional two-lag sector at large gcd | — | [physical_native_functional_contour_large_h.md](mathematics/fixed-map/physical_native_functional_contour_large_h.md) |
| `BGS-TRACE-873` | **proved** | Coarea transport of finite-neighbor spectral gaps | — | [physical_native_coarea_return_gap_transport.md](mathematics/fixed-map/physical_native_coarea_return_gap_transport.md) |
| `BGS-TRACE-874` | **proved** | Generic short-nonresonant functional two-lag cancellation | — | [physical_native_generic_functional_lags.md](mathematics/fixed-map/physical_native_generic_functional_lags.md) |
| `BGS-TRACE-875` | **proved** | Separated nonfunctional nil and double contact gas | — | [physical_native_separated_nil_double_gas.md](mathematics/fixed-map/physical_native_separated_nil_double_gas.md) |
| `BGS-TRACE-876` | **proved** | Third physical clock split-join marked cancellation | — | [physical_native_third_clock_split_join_ward.md](mathematics/fixed-map/physical_native_third_clock_split_join_ward.md) |
| `BGS-TRACE-877` | **proved** | Guarded consecutive null runs in exact-half overlap | — | [physical_native_protected_consecutive_nil_runs.md](mathematics/fixed-map/physical_native_protected_consecutive_nil_runs.md) |
| `BGS-TRACE-878` | **proved** | A nonlinear phase-corrected local Ward threshold | — | [physical_native_corrected_local_ward.md](mathematics/fixed-map/physical_native_corrected_local_ward.md) |
| `BGS-TRACE-879` | **proved** | All-dates corrected localization of the literal squared trace | — | [physical_native_all_dates_corrected_ward.md](mathematics/fixed-map/physical_native_all_dates_corrected_ward.md) |
| `BGS-TRACE-880` | **proved** | Exact fourfold cover and true periodic-orbit tubes | — | [physical_native_cover_periodic_localization.md](mathematics/fixed-map/physical_native_cover_periodic_localization.md) |
| `BGS-TRACE-881` | **proved** | Guarded internally mixed null and double packets | — | [physical_native_guarded_mixed_nil_double_packets.md](mathematics/fixed-map/physical_native_guarded_mixed_nil_double_packets.md) |
| `BGS-TRACE-882` | **proved** | Exact twisted-orbit count and rotation-mass paucity | — | [physical_native_cover_rotation_paucity.md](mathematics/fixed-map/physical_native_cover_rotation_paucity.md) |
| `BGS-TRACE-883` | **proved** | Exponential clustering of periodic contact Green values | — | [physical_native_cover_green_locality.md](mathematics/fixed-map/physical_native_cover_green_locality.md) |
| `BGS-TRACE-884` | **proved** | Adaptive alias four-corner anti-alignment | — | [physical_native_exact_action_four_corner.md](mathematics/fixed-map/physical_native_exact_action_four_corner.md) |
| `BGS-TRACE-885` | **proved** | Unrestricted twist coefficients and Green-degenerate pair mass | — | [physical_native_cover_green_pair_absolute_mass.md](mathematics/fixed-map/physical_native_cover_green_pair_absolute_mass.md) |
| `BGS-TRACE-886` | **proved** | Low-rank exterior Green difference outside changed aliases | — | [physical_native_ranked_contact_green.md](mathematics/fixed-map/physical_native_ranked_contact_green.md) |
| `BGS-TRACE-887` | **proved** | Protected nearest translated hard-quota return stacks | — | [physical_native_nearest_two_row_stack.md](mathematics/fixed-map/physical_native_nearest_two_row_stack.md) |
| `BGS-TRACE-888` | **proved** | Reversible signed regrouping inside fixed-map orbit clusters | — | [physical_native_orbit_phase_regrouping.md](mathematics/fixed-map/physical_native_orbit_phase_regrouping.md) |
| `BGS-TRACE-889` | **proved** | Native engineered Gibbs pair cancellation at a smooth contact | — | [physical_native_gibbs_contact_orbit_pairs.md](mathematics/fixed-map/physical_native_gibbs_contact_orbit_pairs.md) |
| `BGS-TRACE-890` | **proved** | Exact seam and cutoff obstructions to scalar compression | — | [physical_native_hard_seam_obstruction.md](mathematics/fixed-map/physical_native_hard_seam_obstruction.md) |
| `BGS-TRACE-891` | **proved** | Natural long-block contact has open alias splice entropy | — | [physical_native_open_alias_contact_entropy.md](mathematics/fixed-map/physical_native_open_alias_contact_entropy.md) |
| `BGS-TRACE-892` | **proved** | Exact all-dates positive Planck test saturates the diagonal | — | [physical_native_all_date_contact_diagonal.md](mathematics/fixed-map/physical_native_all_date_contact_diagonal.md) |
| `BGS-TRACE-893` | **proved** | Natural Planck contact upper entropy and subthreshold diagonal | — | [physical_native_planck_contact_threshold.md](mathematics/fixed-map/physical_native_planck_contact_threshold.md) |
| `BGS-TRACE-894` | **proved** | Signed single winding impulse at the natural Planck free gap | — | [physical_native_critical_impulse_planck.md](mathematics/fixed-map/physical_native_critical_impulse_planck.md) |
| `BGS-TRACE-895` | **proved** | Guarded connected return patches with internal translated overlap | — | [physical_native_connected_overlap_patch.md](mathematics/fixed-map/physical_native_connected_overlap_patch.md) |
| `BGS-TRACE-896` | **proved** | Full natural critical Planck observation has the rooted diagonal limit | — | [physical_native_critical_planck_total.md](mathematics/fixed-map/physical_native_critical_planck_total.md) |
| `BGS-TRACE-897` | **proved** | Natural long-encounter union in the canonical signed sum | — | [physical_native_canonical_long_encounter.md](mathematics/fixed-map/physical_native_canonical_long_encounter.md) |
| `BGS-TRACE-898` | **proved** | Natural position-only critical contact and its canonical marked union | — | [physical_native_native_q_critical_union.md](mathematics/fixed-map/physical_native_native_q_critical_union.md) |
| `BGS-TRACE-899` | **proved** | Exact bare canonical complement contrast on the fixed 41 tower | — | [physical_native_bare_canonical_complement.md](mathematics/fixed-map/physical_native_bare_canonical_complement.md) |
| `BGS-TRACE-900` | **proved** | Literal raw Gaussian position channel dissipation | — | [physical_native_raw_gaussian_channel.md](mathematics/fixed-map/physical_native_raw_gaussian_channel.md) |
| `BGS-TRACE-901` | **proved** | Full literal raw Gaussian encounter union | — | [physical_native_raw_boolean_encounter_union.md](mathematics/fixed-map/physical_native_raw_boolean_encounter_union.md) |
| `BGS-TRACE-902` | **proved** | Sparse carrying and dressed torsion in the true orbital complement | — | [physical_native_sparse_torsion_complement.md](mathematics/fixed-map/physical_native_sparse_torsion_complement.md) |
| `BGS-TRACE-903` | **proved** | Large native relink compensations retained inside the orbital complement | — | [physical_native_relink_compensation_complement.md](mathematics/fixed-map/physical_native_relink_compensation_complement.md) |
| `BGS-TRACE-904` | **proved** | Literal raw Boolean complement localized at almost-Planck periodic tubes | — | [physical_native_masked_complement_low_cover.md](mathematics/fixed-map/physical_native_masked_complement_low_cover.md) |
| `BGS-TRACE-905` | **proved** | Wider literal raw encounter union removes a complementary slice | — | [physical_native_wider_raw_complement.md](mathematics/fixed-map/physical_native_wider_raw_complement.md) |
| `BGS-TRACE-906` | **proved** | Full literal raw encounter union on a sublinear interval | — | [physical_native_short_raw_boolean.md](mathematics/fixed-map/physical_native_short_raw_boolean.md) |
| `BGS-TRACE-907` | **proved** | Determinant barrier to rare-kick zero-atom extraction | — | [physical_native_rare_noise_norm_barrier.md](mathematics/fixed-map/physical_native_rare_noise_norm_barrier.md) |
| `BGS-TRACE-908` | **proved** | Large opposite relinks in the surviving dense nonradical region | — | [physical_native_dense_survivor_relink.md](mathematics/fixed-map/physical_native_dense_survivor_relink.md) |
| `BGS-TRACE-909` | **proved** | Sublinear raw Boolean complement localized in true cover tubes | — | [physical_native_short_raw_masked_cover.md](mathematics/fixed-map/physical_native_short_raw_masked_cover.md) |
| `BGS-TRACE-910` | **proved** | Four winding colours of the natural long-encounter complement | — | [physical_native_colour_resolved_complement.md](mathematics/fixed-map/physical_native_colour_resolved_complement.md) |
| `BGS-TRACE-911` | **proved** | Exact four-fibre contrasts in the physical canonical clock window | — | [physical_native_compact_contrast.md](mathematics/fixed-map/physical_native_compact_contrast.md) |
| `BGS-TRACE-912` | **proved** | Stable-section cancellations across separated encounter charts | — | [physical_native_stable_packing.md](mathematics/fixed-map/physical_native_stable_packing.md) |
| `BGS-TRACE-913` | **proved** | Negligible absolute coefficient mass near the exposed coupling edge | — | [physical_native_exposed_strip.md](mathematics/fixed-map/physical_native_exposed_strip.md) |
| `BGS-TRACE-914` | **proved** | Typical complete short-clock covers and exact matching quotient | — | [physical_native_short_clock_hall.md](mathematics/fixed-map/physical_native_short_clock_hall.md) |
| `BGS-TRACE-915` | **proved** | Signed far-gap Hessian on the four literal fibres | — | [physical_native_far_cotangent.md](mathematics/fixed-map/physical_native_far_cotangent.md) |
| `BGS-TRACE-916` | **proved** | Actual distinct dense itineraries with equal Hall histograms | — | [physical_native_dense_exchange.md](mathematics/fixed-map/physical_native_dense_exchange.md) |
| `BGS-TRACE-917` | **proved** | Extensive dense exchange in selected diagonal winding blocks | — | [physical_native_dense_polymer.md](mathematics/fixed-map/physical_native_dense_polymer.md) |
| `BGS-TRACE-918` | **proved** | Complex trace frame and true interior coupling-frequency saving | — | [physical_native_complex_frame.md](mathematics/fixed-map/physical_native_complex_frame.md) |
| `BGS-TRACE-919` | **proved** | Extensive dense Hall exchanges across all ordered winding colours | — | [physical_native_cross_polymer.md](mathematics/fixed-map/physical_native_cross_polymer.md) |
| `BGS-TRACE-920` | **proved** | Positive-typical dense symbolic exchange geometry without tags | — | [physical_native_typical_symbolic_geometry.md](mathematics/fixed-map/physical_native_typical_symbolic_geometry.md) |
| `BGS-TRACE-921` | **proved** | Physical conditional phase law on repeated boundary types | — | [physical_native_typical_symbolic_phase.md](mathematics/fixed-map/physical_native_typical_symbolic_phase.md) |
| `BGS-TRACE-922` | **proved** | Common microscopic generator for the true low coupling pocket | — | [physical_native_common_low_pocket.md](mathematics/fixed-map/physical_native_common_low_pocket.md) |
| `BGS-TRACE-923` | **proved** | Exact common-generator deck insertion and native zero-charge loss | — | [physical_native_zero_charge_deck.md](mathematics/fixed-map/physical_native_zero_charge_deck.md) |
| `BGS-TRACE-924` | **proved** | Exponential relative multi-way exchange on typical Hall classes | — | [physical_native_typical_multiway.md](mathematics/fixed-map/physical_native_typical_multiway.md) |
| `BGS-TRACE-925` | **proved** | Exact deck winding and relative one-step clock spectra | — | [physical_native_relative_deck_clock.md](mathematics/fixed-map/physical_native_relative_deck_clock.md) |
| `BGS-TRACE-926` | **proved** | Rooted protected-word Euler routing and exact signed local selector | — | [physical_native_euler_selector.md](mathematics/fixed-map/physical_native_euler_selector.md) |
| `BGS-TRACE-927` | **proved** | Actual block-flat transitions in the relative clock bases | — | [physical_native_relative_flat_transition.md](mathematics/fixed-map/physical_native_relative_flat_transition.md) |
| `BGS-TRACE-928` | **proved** | Exact primitive forward mixed-basis chains cannot cycle | — | [physical_native_primitive_chain.md](mathematics/fixed-map/physical_native_primitive_chain.md) |
| `BGS-TRACE-929` | **proved** | Exact unstable-phase fibre selector for dense Euler routes | — | [physical_native_phase_fibre_det2.md](mathematics/fixed-map/physical_native_phase_fibre_det2.md) |
| `BGS-TRACE-930` | **proved** | Literal W6 weights on fine protected Euler classes | — | [physical_native_fine_euler_full_weight.md](mathematics/fixed-map/physical_native_fine_euler_full_weight.md) |
| `BGS-TRACE-931` | **proved** | Centred Markov gap in the literal relative clock bases | — | [physical_native_relative_wkb_markov.md](mathematics/fixed-map/physical_native_relative_wkb_markov.md) |
| `BGS-TRACE-932` | **proved** | Exponential cancellation at fixed rooted alignment for linear Hamming masks | — | [physical_native_hamming_density.md](mathematics/fixed-map/physical_native_hamming_density.md) |
| `BGS-TRACE-933` | **proved** | Literal finite-power mixing and large rooted signed-mask sectors | — | [physical_native_fixed_power_markov.md](mathematics/fixed-map/physical_native_fixed_power_markov.md) |
| `BGS-TRACE-934` | **proved** | Exact rooted contact-shell bounds and native compression defect ranks | — | [physical_native_rooted_contact_shells.md](mathematics/fixed-map/physical_native_rooted_contact_shells.md) |
| `BGS-TRACE-935` | **proved** | Exact ground-channel reduction of the two natural canonical complements | — | [physical_native_canonical_transverse_removal.md](mathematics/fixed-map/physical_native_canonical_transverse_removal.md) |
| `BGS-TRACE-936` | **proved** | Literal finite-time relative mixing controls every positive contact density | — | [physical_native_positive_contact_density.md](mathematics/fixed-map/physical_native_positive_contact_density.md) |
| `BGS-TRACE-937` | **proved** | Exact any-lag majority-match union supplies the rooted rotation term | — | [physical_native_majority_match_union.md](mathematics/fixed-map/physical_native_majority_match_union.md) |
| `BGS-TRACE-938` | **proved** | Exact native winding Poisson representation and bulk stationary phase-space aliases | — | [physical_native_bulk_stationary_alias.md](mathematics/fixed-map/physical_native_bulk_stationary_alias.md) |
| `BGS-TRACE-939` | **proved** | Exact negative bare coupling curvature of the entire canonical 41-power band | — | [physical_native_bare_canonical_curvature.md](mathematics/fixed-map/physical_native_bare_canonical_curvature.md) |
| `BGS-TRACE-940` | **proved** | Exact cross-displacement pairing of native phase-space echo saddles | — | [physical_native_echo_pulse_pairing.md](mathematics/fixed-map/physical_native_echo_pulse_pairing.md) |
| `BGS-TRACE-941` | **proved** | Uniform growing quadratic response window for the complete bare band | — | [physical_native_growing_quadratic_window.md](mathematics/fixed-map/physical_native_growing_quadratic_window.md) |
| `BGS-TRACE-942` | **proved** | Macroscopic torsion kick Gram and exact chronological prefix collinearity | — | [physical_native_macroscopic_kick_gram.md](mathematics/fixed-map/physical_native_macroscopic_kick_gram.md) |
| `BGS-TRACE-943` | **proved** | Exact nonlinear relative cancellation in periodic ground pulse chains | — | [physical_native_pure_pulse_chain.md](mathematics/fixed-map/physical_native_pure_pulse_chain.md) |
| `BGS-TRACE-944` | **proved** | Pulse averaging and all-character Bloch control of signed displacement pressure | — | [physical_native_averaged_displacement_pressure.md](mathematics/fixed-map/physical_native_averaged_displacement_pressure.md) |
| `BGS-TRACE-945` | **proved** | Fixed-strength natural phase-space guard for leading echo pulse boxes | — | [physical_native_constant_echo_guard.md](mathematics/fixed-map/physical_native_constant_echo_guard.md) |
| `BGS-TRACE-946` | **proved** | Uniform-mode extraction ceiling for native bare long-blank support | — | [physical_native_long_blank_torsion_ceiling.md](mathematics/fixed-map/physical_native_long_blank_torsion_ceiling.md) |
| `BGS-TRACE-947` | **proved** | Nonnative balanced-cycle obstruction to common-visit-twist inference | — | [physical_native_balanced_visit_twist_countermodel.md](mathematics/fixed-map/physical_native_balanced_visit_twist_countermodel.md) |
| `BGS-TRACE-948` | **proved** | Signed minimal-blank selector bound from a cyclic cluster cutoff | — | [physical_native_signed_blank_cluster.md](mathematics/fixed-map/physical_native_signed_blank_cluster.md) |
| `BGS-TRACE-949` | **proved** | Flat cyclic chirp ambiguity of complete blank and colour observations | — | [physical_native_coprime_torsion_data_ambiguity.md](mathematics/fixed-map/physical_native_coprime_torsion_data_ambiguity.md) |
| `BGS-TRACE-950` | **proved** | Native Heisenberg coherent joining and one-coordinate diagonal criterion | — | [physical_native_native_coherent_joining.md](mathematics/fixed-map/physical_native_native_coherent_joining.md) |
| `BGS-TRACE-951` | **proved** | Pointwise suppression of low-defect native Weyl echo histories | — | [physical_native_low_defect_weyl_echo.md](mathematics/fixed-map/physical_native_low_defect_weyl_echo.md) |
| `BGS-TRACE-952` | **proved** | Top-clock native Weyl echo bulk suppression and endpoint identity | — | [physical_native_upper_echo_endpoint.md](mathematics/fixed-map/physical_native_upper_echo_endpoint.md) |
| `BGS-TRACE-953` | **proved** | Blockwise large-wrap diversity of the native Heisenberg Weyl transfer | — | [physical_native_large_wrap_diversity.md](mathematics/fixed-map/physical_native_large_wrap_diversity.md) |
| `BGS-TRACE-954` | **proved** | Signed suppression of native large wraps with a trackable center graph | — | [physical_native_native_wrap_graph_tracking.md](mathematics/fixed-map/physical_native_native_wrap_graph_tracking.md) |
| `BGS-TRACE-955` | **proved** | Native two-step Weyl phase detects physical center mismatch | — | [physical_native_weyl_local_center_phase.md](mathematics/fixed-map/physical_native_weyl_local_center_phase.md) |
| `BGS-TRACE-956` | **proved** | Native tracked two-wrap Weyl saddle and nonzero Planck annulus | — | [physical_native_tracked_weyl_stationary.md](mathematics/fixed-map/physical_native_tracked_weyl_stationary.md) |
| `BGS-TRACE-957` | **proved** | Native longer chord Jacobian factorization and classical angular law | — | [physical_native_long_chord_angle_law.md](mathematics/fixed-map/physical_native_long_chord_angle_law.md) |
| `BGS-TRACE-958` | **proved** | Exact signed Gaussian frame gluing at polynomial times with smooth native chord tags | — | [physical_native_center_frame_gluing.md](mathematics/fixed-map/physical_native_center_frame_gluing.md) |
| `BGS-TRACE-959` | **proved** | Native Gaussian-frame periodic encounter Boolean union has canonical value four | — | [physical_native_frame_encounter_union.md](mathematics/fixed-map/physical_native_frame_encounter_union.md) |
| `BGS-TRACE-960` | **proved** | Compatible-fibre bridge from native Gaussian frame roots to W6 | — | [physical_native_frame_winding_bridge.md](mathematics/fixed-map/physical_native_frame_winding_bridge.md) |
| `BGS-TRACE-961` | **proved** | Native signed disjoint frame-arc cycle contraction and maximality cancellation | — | [physical_native_frame_arc_cycle.md](mathematics/fixed-map/physical_native_frame_arc_cycle.md) |
| `BGS-TRACE-962` | **proved** | Native short-log high marker moments and complete sparse endpoint trace deletion | — | [physical_native_log_high_marker.md](mathematics/fixed-map/physical_native_log_high_marker.md) |
| `BGS-TRACE-963` | **proved** | Native signed one-shore overlap of two long frame arcs | — | [physical_native_frame_short_overlap.md](mathematics/fixed-map/physical_native_frame_short_overlap.md) |

### Post-Phase VIII (24 November): fixed-map BGS-F continuation

Finite witnesses and scoped advances on the fixed-map route. Entries pending verification do not close a programme obligation.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-356` | **proved** | Fixed-map once-counted signed alignment above half overlap | — | [README.md](mathematics/fixed-map/archive_continuation/alignment/README.md) |
| `BGS-TRACE-357` | **proved** | Sparse coherent histories and their scalar-trace limitation | — | [README.md](mathematics/fixed-map/archive_continuation/histories/README.md) |
| `BGS-TRACE-358` | **proved** | Relative single-step torsion transport and exact cross-sector leakage | — | [README.md](mathematics/fixed-map/archive_continuation/torsion_transport/README.md) |
| `BGS-TRACE-359` | **proved** | Positive-density exact phase rank on seven-power dimensions | — | [README.md](mathematics/fixed-map/archive_continuation/relation_rank/README.md) |
| `BGS-TRACE-360` | **proved** | Second-order primitive splitting and simple-phase fraction on seven powers | — | [README.md](mathematics/fixed-map/archive_continuation/exact_splitting/README.md) |
| `BGS-TRACE-361` | **proved** | Explicit nonzero-gap floor for the exact kicked family | — | [README.md](mathematics/fixed-map/archive_continuation/effective_gaps/README.md) |
| `BGS-TRACE-362` | **proved** | Strengthened finite band-two witness at the Pell dimension h207 | — | [README.md](mathematics/fixed-map/archive_continuation/pell/README.md) |
| `BGS-TRACE-363` | **proved** | Finite Pell h209 transfer and bounded-local and Abel witnesses | linked (scope only) | [README.md](mathematics/fixed-map/archive_continuation/pell/README.md) |
| `BGS-TRACE-364` | **proved** | Microscopic norm transfer for the designated weight and sharp abstract examples | — | [README.md](mathematics/fixed-map/archive_continuation/resolution_precision/README.md) |
| `BGS-TRACE-365` | **proved** | One-sided weak-law constraints and recovery of all second-order tests | — | [README.md](mathematics/fixed-map/archive_continuation/pair_implications/README.md) |

### Phase I (September 2026): Cayley arithmetic, Pell returns, resonance, locality

The earliest corpus: arithmetic and dynamical side programmes that fix the vocabulary used later.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-CAYLEY-002` | **proved** | Cayley additive-energy reduction | linked (scope only) | [cayley_additive_energy.md](mathematics/cayley-arithmetic/cayley_additive_energy.md) |
| `BGS-CAYLEY-006` | **proved** | Gaussian limits of the full Cayley–Jacobi trace | — | [cayley_trace_gaussian_limit.md](mathematics/cayley-arithmetic/cayley_trace_gaussian_limit.md) |
| `BGS-CAYLEY-005` | **open** | Sharp centered pointwise Cayley energy target | — | [open_questions.md](mathematics/open_questions.md) |
| `BGS-RET-001` | **proved** | Harmonic return law for the kicked Pell propagator | — | [pell_harmonic_returns.md](mathematics/pell/pell_harmonic_returns.md) |
| `BGS-FLOW-022` | **proved** | Critical resonance law for the kicked Pell propagator | linked (scope only) | [pell_floquet_normal_form.md](mathematics/pell/pell_floquet_normal_form.md) |
| `BGS-RET-003` | **conditional** | All-orders quantum conjugacy for noncommuting return words | — | [noncommuting_return_words.md](mathematics/returns/noncommuting_return_words.md) |
| `BGS-RES-005` | **proved** | Full-lag classical Riesz gap for the frozen symbol | linked (scope only) | [frozen_full_lag_resonance.md](mathematics/resonance-cohomology/frozen_full_lag_resonance.md) |
| `BGS-RES-003` | **open** | All-members analytic resonance nondegeneracy | — | [open_questions.md](mathematics/open_questions.md) |
| `BGS-FM-034` | **proved** | Fixed-strength all-orders comparison for a coboundary kick | linked (scope only) | [fixed_strength_locality.md](mathematics/locality/fixed_strength_locality.md) |
| `BGS-INFO-001` | **open** | Full vanishing-noise tomography transition | — | [open_questions.md](mathematics/open_questions.md) |

### Phase II (20 September – 7 October 2026): the fixed map, the trace bridge and noisy comparisons

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-003` | **proved** | Weighted Heisenberg-scale joint-trace comparison suffices for band-limited RMT correlations | linked (scope only) | [trace_to_local_statistics_bridge.md](mathematics/trace-bridge/trace_to_local_statistics_bridge.md) |
| `BGS-TRACE-004` | **proved** | Every-compact-bandwidth comparison extends to Schwartz tests | — | [bandlimited_correlation_extension.md](mathematics/trace-bridge/bandlimited_correlation_extension.md) |
| `BGS-LOOP-001` | **conditional** | Full mixed loop hierarchy implies the target compact correlations | linked (scope only) | [fixed_map_resolvent_frontier.md](mathematics/fixed-map/fixed_map_resolvent_frontier.md) |
| `BGS-FM-001` | **proved** | Classical symmetry exclusions for the frozen model | linked (scope only) | [fixed_model_symmetry_theorem.md](mathematics/fixed-map/fixed_model_symmetry_theorem.md) |
| `BGS-FM-010` | **proved** | Every power trace is nonzero; scalar returns classified | linked (scope only) | [frozen_arithmetic_trace_rigidity.md](mathematics/fixed-map/frozen_arithmetic_trace_rigidity.md) |
| `BGS-FM-021` | **proved** | Position-chain mixing and cyclic ramp for the actual map | — | [position_chain_mixing.md](mathematics/fixed-map/position_chain_mixing.md) |
| `BGS-TRACE-017` | **proved** | Fixed-order WKB reduction of the factorial trace hierarchy | — | [factorial_wkb_reduction.md](mathematics/fixed-map/factorial_wkb_reduction.md) |
| `BGS-TRACE-010` | **proved** | Absolute all-order comparison against CUE is impossible (obstruction) | linked (scope only) | [signed_heisenberg_comparison.md](mathematics/trace-bridge/signed_heisenberg_comparison.md) |
| `BGS-FLOW-014` | **proved** | Circular Dyson relaxation and original-chain Sine2 from the actual start | — | [circular_dyson_actual_start.md](mathematics/fixed-map/circular_dyson_actual_start.md) |

### Phase III (8–19 October 2026): phase channels, clocks, collisions, obstructions

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-068` | **proved** | Frozen circular phase laws in the three symmetry classes | — | [phase_contraction.md](mathematics/trace-bridge/phase_contraction.md) |
| `BGS-TRACE-080` | **proved** | Unconditional feedback flatness and fixed-order clock laws | — | [unconditional_feedback_flatness.md](mathematics/trace-bridge/unconditional_feedback_flatness.md) |
| `BGS-TRACE-086` | **proved** | All-order signed diagonal hierarchy implies local Sine2 and moment UI (implication) | — | [all_order_process_closure.md](mathematics/trace-bridge/all_order_process_closure.md) |
| `BGS-TRACE-094` | **proved** | Heisenberg Wick collision Poisson law | — | [wick_collision_poisson.md](mathematics/trace-bridge/wick_collision_poisson.md) |
| `BGS-TRACE-081` | **proved** | Perfect intensity mixing does not identify microscopic statistics (obstruction) | linked (scope only) | [flat_spectrum_obstruction.md](mathematics/spectral-obstructions/flat_spectrum_obstruction.md) |
| `BGS-TRACE-055` | **verification-pending** | Submitted polylogarithmic deep-source hierarchy | — | [research_checkpoint_20261008.md](archive/record/research_checkpoint_20261008.md) |

### Phases IV–V (21–29 October 2026): uniform traces and arithmetic spikes

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-113` | **proved** | Uniform power-trace bound for the original fixed-kick family (strict pressure gap) | — | [fixed_kick_uniform_trace_bound.md](mathematics/fixed-map/fixed_kick_uniform_trace_bound.md) |
| `BGS-TRACE-116` | **proved** | Compact pair test transfers through an O(N^-2) matrix error | — | [microscopic_unitary_stability_20261027.md](mathematics/trace-bridge/microscopic_unitary_stability_20261027.md) |
| `BGS-TRACE-114` | **proved** | Short traces do not determine a local law for a general quantizer (barrier) | — | [balanced_rounding_research_20261027.md](mathematics/fixed-map/balanced_rounding_research_20261027.md) |
| `BGS-TRACE-117` | **proved** | Kick-blind arithmetic spikes: Abel pair statistic stays more than 1/2 from CUE at odd Pell returns | linked (scope only) | [kick_blind_arithmetic_spike.md](mathematics/fixed-map/kick_blind_arithmetic_spike.md) |
| `BGS-TRACE-124` | **proved** | Every odd modulus lies above 3/4 or below 5/7 (pure cat map) | linked (scope only) | [odd_modulus_abel.md](mathematics/fixed-map/odd_modulus_abel.md) |
| `BGS-TRACE-125` | **proved** | Quadratic trace coefficient at every odd Pell return | linked (scope only) | [uniform_orbit_overlap.md](mathematics/fixed-map/uniform_orbit_overlap.md) |

### Random-phase and random-kick ensembles (Phase V and Lines C, D)

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-127` | **proved** | Diagonal random-phase form factor at times one, two and three | linked (scope only) | [diagonal_phase_form_factor.md](mathematics/fixed-map/diagonal_phase_form_factor.md) |
| `BGS-TRACE-143` | **proved** | Haar diagonal-phase cat map = random-phase DFT star graph; exact encounter-pair identity | linked (scope only) | [random_phase_encounter_pairs.md](mathematics/fixed-map/random_phase_encounter_pairs.md) |
| `BGS-TRACE-147` | **proved** | Exact expansions to m = 12 and the fixed-m deviation from the COE tau^3 value | — | [random_phase_encounter_pairs.md](mathematics/fixed-map/random_phase_encounter_pairs.md) |
| `BGS-TRACE-149` | **proved** | Band-limited random kick: exact trace bridge E\|Tr U^m\|^2 = Psi_m(t_N) | linked (scope only) | [band_limited_kick_bridge.md](mathematics/fixed-map/band_limited_kick_bridge.md) |
| `BGS-TRACE-154` | **proved** | B_m^sym < 2m for every odd m | linked (scope only) | [band_limited_kick_bridge.md](mathematics/fixed-map/band_limited_kick_bridge.md) |

### Fixed diagonal kick and Conjecture R (Phase VI: Lines B, E–H)

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-163` | **proved** | Exact Pell-norm trace formula, orbit form and kernel structure | linked (scope only) | [derandomized_fixed_kick.md](mathematics/fixed-map/derandomized_fixed_kick.md) |
| `BGS-TRACE-173` | **proved** | Certified exponential decay of chi_m for eta in [1, 81.574] (computer-assisted) | linked (scope only) | [derandomized_fixed_kick.md](mathematics/fixed-map/derandomized_fixed_kick.md) |
| `BGS-TRACE-175` | **proved** | N-average reproduces the nu-average (Theorem U) | linked (scope only) | [derandomized_fixed_kick.md](mathematics/fixed-map/derandomized_fixed_kick.md) |
| `BGS-TRACE-199` | **proved** | k1-kick analogue of Conjecture R fails at eta = 2 for every odd m >= 15 (computer-assisted) | — | [lifted_transfer_lineF.md](mathematics/fixed-map/lifted_transfer_lineF.md) |
| `BGS-TRACE-209` | **proved** | Conjecture R fails for the Line B kick at eta = 2: W~rest_m/m >= 1.4e4 for odd m >= 47, 3 not dividing m | linked (scope only) | [lineH_49state_certificate.md](mathematics/fixed-map/lineH_49state_certificate.md) |
| `BGS-TRACE-179` | **refuted** | Conjecture R as stated (o(m) uniformly on compact eta-ranges) | — | [derandomized_fixed_kick.md](mathematics/fixed-map/derandomized_fixed_kick.md) |
| `BGS-TRACE-210` | **open** | Conjecture R_NSW (along m with h_m prime) | — | [derandomized_fixed_kick.md](mathematics/fixed-map/derandomized_fixed_kick.md) |

### Frozen R′ along m = 3p (Phase VII: Lines G, I–N4)

R′ (BGS-TRACE-206) is a corrected mean law for the k1 kick at η = 2. Everything below either bounds a part of it or derives its failure from a stated hypothesis. R′ is neither proved nor refuted.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-206` | **open** | Conjecture R′ (corrected mean law, k1 kick, eta = 2) | — | [resonance_classification_lineG.md](mathematics/fixed-map/resonance_classification_lineG.md) |
| `BGS-TRACE-213` | **proved** | Exact reduction of R′ to (E″), (T″) and (D), none of them proved (Line I) | linked (scope only) | [lineI_rprime_reduction.md](mathematics/fixed-map/lineI_rprime_reduction.md) |
| `BGS-TRACE-225` | **proved** | Theorem J: the d = 7 contribution oscillates with growth >= 1.0184224^m (computer-assisted) | linked (scope only) | [lineJ_d7_twisted_coefficient.md](mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) |
| `BGS-TRACE-235` | **proved** | Theorem K3: S+ contains infinitely many m = 3p in every unit class mod 56 | linked (scope only) | [lineK_harg_removal.md](mathematics/fixed-map/lineK_harg_removal.md) |
| `BGS-TRACE-244` | **proved** | Operator input OP for the four families (arb certificate) | linked (scope only) | [lineK_harg_removal.md](mathematics/fixed-map/lineK_harg_removal.md) |
| `BGS-TRACE-257` | **proved** | H_mean implies frozen R′ is false along m = 3p (implication only) | — | [lineL_op_open_range.md](mathematics/fixed-map/lineL_op_open_range.md) |
| `BGS-TRACE-256` | **open** | Hypothesis H_mean | — | [lineL_op_open_range.md](mathematics/fixed-map/lineL_op_open_range.md) |
| `BGS-TRACE-280` | **proved** | Theorem W+: explicit range beyond Weil (only for p >= 10^264.5) | linked (scope only) | [lineMN_conductor_structure.md](mathematics/fixed-map/lineMN_conductor_structure.md) |
| `BGS-TRACE-283` | **proved** | Theorem N3: scarred conductors carry the slow orbit beta = 1 | linked (scope only) | [lineMN_conductor_structure.md](mathematics/fixed-map/lineMN_conductor_structure.md) |
| `BGS-TRACE-296` | **proved** | Theorem C′: unit-beta part at h_p, for p above the theorem threshold with squarefree h_p | linked (scope only) | [lineN2N4_inherited_level.md](mathematics/fixed-map/lineN2N4_inherited_level.md) |

### End point of Phase VII: Theorem R♯-mod v5 (Lines N5–N21, polymer-gas route)

This theorem is conditional. It says that if the open inputs H0, H1 and H5–H8 hold and B_p ≥ κ > 0 for infinitely many primes p ≥ p_thr, then W′_{3p}/m → ∞, so frozen R′ fails along m = 3p. H2 and H4 are met and H3 follows from H1. The inputs are open, so this is a reduction, not a refutation of R′. v5 (referee lineN22) supersedes v4 (BGS-TRACE-299): B_p now also charges the bad-cluster rate A_bad^KP, so the threshold depends on H1’s constant.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-325` | **conditional** | Theorem R♯-mod v5: conditional reduction of 'frozen R′ fails along m = 3p' to H0, H1, H5–H8 | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-336` | **open** | H1 (re-scoped by N20): bad-cluster joint (A,B) second moment + near-collision constants | — | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-303` | **open** | H5: composite h_p | — | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-304` | **open** | H6: inputs of Theorem C′ (explicit p0, squarefree h_p) | — | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-305` | **open** | H7*: levels other than h_p | — | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-306` | **open** | H8: wrap-around points at composite h_p | — | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-307` | **proved** | Interaction bound delta_int^core <= 5.14476e-7 (H2 met; computer-assisted) | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-302` | **proved** | H4 met: core-to-true conversion of the interaction constant | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-326` | **proved** | delta_true <= 5.0313e-6 for all G (computer-assisted, [CA-fp]) | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-332` | **conditional** | Prop. K: H1 implies H3 (Kotecký–Preiss weight a = a(C)) | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-333` | **conditional** | Gas vs Robin crossover with all rate budgets: first prime 3307 (C <= 0.082) / 1409 (C <= 8.8e-4) | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-329` | **proved** | Prop. F: no unrestricted carry/torus bound gives H1 (lower bound proved; ratio numerical) | — | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-299` | **conditional** | Theorem R♯-mod v4 (superseded by v5) | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |
| `BGS-TRACE-324` | **verification-pending** | Prop X′ | linked (scope only) | [lineN5N18_gas_conditional.md](mathematics/fixed-map/lineN5N18_gas_conditional.md) |

### Phase VIII (4–5 November 2026): partial results on the open inputs of Theorem R♯-mod v5

Five integrations, each after an independent internal referee audit. They narrow but do not discharge the open inputs: H5–H8 (BGS-TRACE-303..306) stay open and Theorem R♯-mod v5 stays conditional. The explicit H6 threshold needs squarefree h_p in the relevant large-prime sequence and assumes the normalization u = 1. Research notes on a structural ceiling for H5(a), Lemma U with the open decoupling step (C-U) and the 'estimate U' are unregistered research, not claims.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-337` | **proved** | Span theorem (Theorem A) for the balanced eps-digit word on Z[sqrt2] | linked (scope only) | [lineN_span_theorem.md](mathematics/fixed-map/lineN_span_theorem.md) |
| `BGS-TRACE-340` | **conditional** | Lemma BI (background interplay), conditional on (M) | linked (scope only) | [lineN_span_theorem.md](mathematics/fixed-map/lineN_span_theorem.md) |
| `BGS-TRACE-341` | **conditional** | Sharp-span Prop. K crossover rows, conditional on H1-bad | — | [lineN_span_theorem.md](mathematics/fixed-map/lineN_span_theorem.md) |
| `BGS-TRACE-342` | **proved** | Lemma W: every prime q \| h_p has q = ±1 (mod 2p) | linked (scope only) | [REPORT_P4_v2.md](computations/verification/h6_p0/REPORT_P4_v2.md) |
| `BGS-TRACE-343` | **conditional** | Explicit H6 / Theorem C′ threshold (p ≥ 28,424,695 for 8V; p ≥ 3,934 for 8E), given squarefree h_p and u = 1 | — | [REPORT_P4_v2.md](computations/verification/h6_p0/REPORT_P4_v2.md) |
| `BGS-TRACE-344` | **proved** | H7* arithmetic: 7 \| K_p = 4h_p² + 3 | linked (scope only) | [REPORT_H7_SCOPE.md](computations/verification/h7_scope/REPORT_H7_SCOPE.md) |
| `BGS-TRACE-346` | **proved** | H7* crossings above T′ on a finite vertex section only | — | [REPORT_H7_SCOPE.md](computations/verification/h7_scope/REPORT_H7_SCOPE.md) |
| `BGS-TRACE-347` | **proved** | H7* scope note: per-orbit reading not certifiable there; aggregate H7* open; v5 unaffected | — | [REPORT_H7_SCOPE.md](computations/verification/h7_scope/REPORT_H7_SCOPE.md) |
| `BGS-TRACE-348` | **proved** | Sharpened Lemma W: q = 1 (mod 2p) and q = ±1 (mod 8) | linked (scope only) | [REPORT_H5_CEILING.md](computations/verification/h5_ceiling/REPORT_H5_CEILING.md) |
| `BGS-TRACE-349` | **proved** | Coprimality of h_p for distinct odd primes | linked (scope only) | [REPORT_H5_CEILING.md](computations/verification/h5_ceiling/REPORT_H5_CEILING.md) |
| `BGS-TRACE-350` | **proved** | Sophie Germain family: 2p + 1 \| h_p for p = 3 (mod 4) with 2p + 1 prime | linked (scope only) | [REPORT_H5_CEILING.md](computations/verification/h5_ceiling/REPORT_H5_CEILING.md) |
| `BGS-TRACE-351` | **proved** | Product formula for h_n | — | [REPORT_H5_CEILING.md](computations/verification/h5_ceiling/REPORT_H5_CEILING.md) |
| `BGS-TRACE-352` | **proved** | Lemma S on the cross lines of composite h_p | linked (scope only) | [REPORT_LEMMA_S.md](computations/verification/lemma_s/REPORT_LEMMA_S.md) |
| `BGS-TRACE-353` | **proved** | Polymer gap lemma with explicit constant | linked (scope only) | [REPORT_LEMMA_S.md](computations/verification/lemma_s/REPORT_LEMMA_S.md) |
| `BGS-TRACE-354` | **proved** | Binet lattice generator eta_s with N(eta_s) = h_p | linked (scope only) | [REPORT_LEMMA_S.md](computations/verification/lemma_s/REPORT_LEMMA_S.md) |
| `BGS-TRACE-355` | **conditional** | H5(b) cross-line constant at p = 1409 and 3307 (C ≤ 1, c ≥ 0.058) | — | [REPORT_LEMMA_S.md](computations/verification/lemma_s/REPORT_LEMMA_S.md) |

### 20 December: exact sectors of the original Heisenberg band

The invariant replica sector (−4/3) and rotation-saturated smooth W6 sector (−4) belong to different exact decompositions and are not additive. The full form factor and microscopic universality are open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-964` | **proved** | Invariant projection of the native linear replica complement | — | [physical_replica_invariant_linear_complement.md](mathematics/fixed-map/physical_replica_invariant_linear_complement.md) |
| `BGS-TRACE-965` | **proved** | Native Gaussian eigenpair localization of the surviving linear complement | — | [physical_gaussian_eigenpair_complement.md](mathematics/fixed-map/physical_gaussian_eigenpair_complement.md) |
| `BGS-TRACE-966` | **proved** | Native local Hall-cube compensation and unmarked trace-energy suppression | — | [physical_native_same_cube_local_compensation.md](mathematics/fixed-map/physical_native_same_cube_local_compensation.md) |
| `BGS-TRACE-967` | **proved** | Signed rotation-saturated sector in the actual Gaussian complement | — | [physical_native_gaussian_rotation_saturation.md](mathematics/fixed-map/physical_native_gaussian_rotation_saturation.md) |

### 20 December: fixed-pin tangent and frozen exterior

Power-window stability and a finite exact tangent determine where a response must arise, not whether an order-one response persists or the canonical form factor converges.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-968` | **proved** | Native frozen-sector stability on a power window | — | [native_frozen_mask_power_window.md](mathematics/fixed-map/native_frozen_mask_power_window.md) |
| `BGS-TRACE-969` | **proved** | Finite algebraic nonstationarity of the native canonical clock sum | — | [native_canonical_kick_tangent.md](mathematics/fixed-map/native_canonical_kick_tangent.md) |
| `BGS-TRACE-970` | **proved** | Exact fixed-pin tangent of the outer frozen W6 sector | — | [native_outer_kick_response.md](mathematics/fixed-map/native_outer_kick_response.md) |
| `BGS-TRACE-971` | **proved** | A spectral crowding criterion for the native kick tangent | — | [native_kick_tangent_occupancy_criterion.md](mathematics/fixed-map/native_kick_tangent_occupancy_criterion.md) |

### 20 December: wide packet bridge and pinned late covariances

Widened packet accuracy transfers the actual exterior, and late covariances identify the remaining defect on the same matrix. Neither controls the signed canonical limit.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-972` | **proved** | Exponential wide-packet comparison on the literal native map | — | [native_wide_packet_bridge.md](mathematics/fixed-map/native_wide_packet_bridge.md) |
| `BGS-TRACE-973` | **proved** | A growing Haar aperture for the widened native linear projection | — | [native_growing_haar_aperture.md](mathematics/fixed-map/native_growing_haar_aperture.md) |
| `BGS-TRACE-974` | **proved** | Native exterior transfer through enlarged sparse protected cubes | — | [native_polylog_cube_exterior_transfer.md](mathematics/fixed-map/native_polylog_cube_exterior_transfer.md) |
| `BGS-TRACE-975` | **proved** | Native late-clock covariances and pinned Fourier energies | — | [native_late_time_covariance_energy.md](mathematics/fixed-map/native_late_time_covariance_energy.md) |
| `BGS-TRACE-976` | **proved** | Native wide eigenword isolation and a physical Boolean sector | — | [native_wide_eigenword_entropy.md](mathematics/fixed-map/native_wide_eigenword_entropy.md) |

### 20 December: native arrival moments and finite marked spectral tests

The actual ordered arrival Gram has sharp logarithmic fourth energy. The spectral masks are tested only at the previously certified finite dimension and do not determine the unmarked limit.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-977` | **proved** | Sharp native arrival Gram and logarithmic compressed-return energy | — | [native_weyl_arrival_schatten_return.md](mathematics/fixed-map/native_weyl_arrival_schatten_return.md) |
| `BGS-TRACE-978` | **proved** | Finite microscopic and Cartan-aligned signed eigenpair kernel tests | — | [native_41_marked_spectral_kernel.md](mathematics/fixed-map/native_41_marked_spectral_kernel.md) |

### 20 December: exact full rare-return symmetry restrictions

These exact obstructions do not evaluate the signed Heisenberg-band residual.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-979` | **proved** | Exact date symmetry and phase rigidity of the full actual rare return | — | [native_full_rare_trace_phase_rigidity.md](mathematics/fixed-map/native_full_rare_trace_phase_rigidity.md) |

### 20 December: finite physical erasure response

The derivative is at zero erasure depth, after removing the bare return phase. It is not the signed full-spectrum comparison.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-980` | **proved** | Finite sign of the physical coordinate-erasure response through level 29 | — | [native_finite_scalar_erasure_flux_through29.md](mathematics/fixed-map/native_finite_scalar_erasure_flux_through29.md) |

### 20 December: coordinate-erasure depth doubling

Haar expectation depth profiles and exact finite native nonidentities; no native limiting profile or sign.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-981` | **proved** | Haar erasure depth doubling and the exact native unequal-support defect | — | [native_coordinate_erasure_doubling.md](mathematics/fixed-map/native_coordinate_erasure_doubling.md) |

### 20 December: finite native angular transport

Literal finite angular transport and half-mean gaps; no tower limit.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-982` | **proved** | Finite angular transport and half-mean gaps for the literal native map | — | [native_finite_angular_transport.md](mathematics/fixed-map/native_finite_angular_transport.md) |

### 20 December: exact direct majority alignment

Canonical position basis of the un-erased original map. The strict far signed sum remains open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-983` | **proved** | Exact direct majority-alignment union in the canonical position basis | — | [native_position_direct_majority_union.md](mathematics/fixed-map/native_position_direct_majority_union.md) |

### 20 December: a fixed-alignment contact obstruction

Bounded comparison families share all fixed-alignment contact data specified in the theorem but have opposite strict far limits. No native sign follows.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-984` | **proved** | Fixed-alignment contacts do not determine the strict rotationally far sign | — | [fixed_alignment_contact_sign_obstruction.md](mathematics/fixed-map/fixed_alignment_contact_sign_obstruction.md) |

### 20 December: native disjoint-position noncancellation

The exact disjoint-position subtotal is nonzero on the registered native clocks. The quantitative modulus bound applies at zero coupling only; no native sign follows.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-985` | **proved** | Exact noncancellation of the native disjoint-position sector | — | [native_disjoint_position_nonzero.md](mathematics/fixed-map/native_disjoint_position_nonzero.md) |

### 20 December: fixed-five paired returns

The original five-step transition estimate controls a signed first-mark union at thin width. The unrestricted fourth moment is open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-986` | **proved** | Native fixed-five paired returns and the unmeasured first-mark union | — | [native_five_first_paired_return.md](mathematics/fixed-map/native_five_first_paired_return.md) |

### 20 December: critical sparse near-pair returns

The full short near-pair mark, including a change of pairing, is controlled at critical sparse return counts at each designated clock. No broad-clock fourth estimate follows.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-987` | **proved** | Complete near-pair mark at critical sparse return counts | — | [native_critical_sparse_full_switch.md](mathematics/fixed-map/native_critical_sparse_full_switch.md) |

### 21 December: terminal Hardy bounds and common-prefix removal

The argument removes all paired visits from a translated-edge covariance at a known rank cost. It leaves the entire compressed signed covariance open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-988` | **proved** | Terminally twisted paired returns and complete common-prefix removal | — | [native_twisted_paired_returns.md](mathematics/fixed-map/native_twisted_paired_returns.md) |

### 21 December: hard opening and its transverse test

The complex fixed-sensor response is controlled per phase arc. The signed long-clock cancellation itself remains open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-989` | **proved** | Complex hard-opening response and the transverse clock-band tests | — | [native_hard_transverse_response.md](mathematics/fixed-map/native_hard_transverse_response.md) |

### 21 December: center conductors and finite hard-return signs

A bare clock decomposition, a certified N=41 diagnostic, and a distinct finite sign for an unweighted restricted return. The full signed form-factor residual stays open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-990` | **proved** | Bare center conductors and a finite literal hard-opening diagnostic | — | [native_hard_pilot_and_bare_center_blocks.md](mathematics/fixed-map/native_hard_pilot_and_bare_center_blocks.md) |
| `BGS-TRACE-991` | **proved** | Signed hard return on the maximal bare center orbit | — | [native_maximal_hard_trace_sign.md](mathematics/fixed-map/native_maximal_hard_trace_sign.md) |

### 21 December: signed finite long-cut certificates

A finite full long-cut sign test with certified and contrasting aperture signs; the full signed form-factor residual stays open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-992` | **proved** | Finite signed long-cut certificates for the literal N=41 map | — | [native_finite_long_cut_certificates.md](mathematics/fixed-map/native_finite_long_cut_certificates.md) |

### 21 December: fixed-word joint moments

A fixed-word macroscopic theorem for the literal and bare pair; the full signed form-factor residual stays open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-993` | **proved** | Free Haar fixed-word limits of the literal and bare maps | — | [native_fixed_word_free_haar.md](mathematics/fixed-map/native_fixed_word_free_haar.md) |

### 21 December: finite first Pell phase witness

A quantitative one-clock witness for the original finite map; the full signed form-factor residual stays open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-994` | **proved** | A strict first-Pell-return upper bound and a macroscopic phase witness | — | [physical_native_41_n33_first_pell_upper.md](mathematics/fixed-map/physical_native_41_n33_first_pell_upper.md) |

### 21 December: finite signed central projection

A finite signed projection for the original fixed-strength map; the full signed form-factor residual stays open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-995` | **proved** | A finite negative central projected contrast on the fixed-strength tower | — | [native_projected_central_signed_tower.md](mathematics/fixed-map/native_projected_central_signed_tower.md) |

### 21 December: signed chronology tails

A sublinear-order reduction for the original fixed-strength projected chronology; the full signed form-factor residual stays open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-996` | **proved** | Sublinear-order chronology after signed short-lag summation | — | [native_bounded_lag_resolvent_tail.md](mathematics/fixed-map/native_bounded_lag_resolvent_tail.md) |

### 21 December: punctured positional hard tubes

Three finite same-map comparisons against each dimension's own late mean; no full signed or asymptotic result.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-997` | **proved** | Three finite fixed-map angular transport certificates | — | [native_multicut_fixed_angular_transport_through32.md](mathematics/fixed-map/native_multicut_fixed_angular_transport_through32.md) |
| `BGS-TRACE-998` | **proved** | Punctured positional hard-tube discrepancy at three native levels | — | [native_punctured_hard_positional_tube.md](mathematics/fixed-map/native_punctured_hard_positional_tube.md) |

### 21 December: final two-factor clock layer

Finite signed estimate for all placements in one layer, not the full time or insertion-order sum.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-999` | **proved** | All placements of the final two-factor clock layer at three native levels | — | [native_full_twofactor_cosine_through32.md](mathematics/fixed-map/native_full_twofactor_cosine_through32.md) |

### 21 December: exact-weight effective hard chronology

Asymptotic reduction at the original fixed strength; the effective signed response is still unknown.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-1000` | **proved** | Effective near-phase model for the full projected hard chronology | — | [native_full_hard_chronology_fejer_near_model.md](mathematics/fixed-map/native_full_hard_chronology_fejer_near_model.md) |

### 21 December: negative projected hard contrast at levels 25 through 27

Three deep finite original-map sign certificates, not the asymptotic signed remainder.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-1001` | **proved** | Negative primitive mixed hard contrast at levels 25 through 27 | — | [native_primitive_signed_hard_fejer_n25_n27.md](mathematics/fixed-map/native_primitive_signed_hard_fejer_n25_n27.md) |

### 21 December: native primitive contrast, positional transport, and the weak-law energy defect

Finite level 28–29 comparison, asymptotic suppression of specified modes, and a deterministic conditional implication. The full fixed-map sign and weak limit are not proved.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-1002` | **proved** | True negative primitive hard response at levels 28 and 29 | — | [level28_causal_closure.md](mathematics/fixed-map/native_hard_fejer_through29/level28_causal_closure.md) |
| `BGS-TRACE-1003` | **proved** | Fixed-strength suppression of growing low position conductors at Heisenberg times | — | [native_heisenberg_low_conductor_suppression.md](mathematics/fixed-map/native_heisenberg_low_conductor_suppression.md) |
| `BGS-TRACE-1004` | **proved** | Fixed-grid energy defect under weak Sine₂ convergence | — | [weak_sine2_fixed_grid_energy_defect.md](mathematics/fixed-map/weak_sine2_fixed_grid_energy_defect.md) |

### 21 December: exact projective independence of the native eigenphases

Exact algebraic phase relations and fixed-dimension infinite Cesàro law. The full fixed-map sign and weak limit remain open.

| Claim | State | Result (short label) | Lean source link | Source |
|---|---|---|---|---|
| `BGS-TRACE-1005` | **proved** | Exact native projective phase independence without support restriction | — | [native_projective_phase_independence.md](mathematics/fixed-map/native_projective_phase_independence.md) |

## How to read this repository

* **Start here**, then go to [RESEARCH.md](RESEARCH.md) for the dated research brief, [docs/reader_guide.en.md](docs/reader_guide.en.md) (or [Russian](docs/reader_guide.ru.md)) for the mathematical introduction, and [docs/corpus_atlas.md](docs/corpus_atlas.md) for a map of every proof note.
* **Status labels.** Use only the registry state. Inside a note, [P] marks a paper proof, [CA] and [CA-fp] computer-assisted steps (interval arithmetic or floating point), [N] numerics, which are evidence and not proof, and [H] a hypothesis. A conditional theorem is exactly as strong as its weakest open input.
* **Where things live.** `mathematics/` holds proofs and their boundaries. `computations/verification/` holds reproducible checks; the `line*/` folders are frozen author and referee packets. `evidence/` holds dated receipts. `formalization/` holds the Lean 4 kernels. `record/` holds the registry, ledger and audits. `manuscript/` holds the unified PDF source.
* **Reproduce.** `python computations/verification/scientific_registry_audit.py` checks the registry. `python -m unittest discover -s computations/maintenance/tests` runs the maintenance tests. `cd formalization && lake exe cache get && lake build` builds Lean. `python computations/maintenance/build_unified_manuscript.py --output-dir out` builds the manuscript (pdflatex or tectonic). See [REPRODUCE_unified.md](REPRODUCE_unified.md).

## Known issues

* **Continuous integration before 3 November 2026.** Until then GitHub Actions runs on main did not pass reliably, and on 1 November the repository recorded that Actions was not starting jobs (account billing). Check results quoted in PRs from that period are local runs with committed logs. On main 4487e66a (5 November) the Scientific verification workflow, including a full `lake build`, and the Independent manuscript build both passed. See the [29 November computation failure](https://github.com/ChurilovMaksim/BGS/actions/runs/46251372541) and [Actions for main](https://github.com/ChurilovMaksim/BGS/actions?query=branch%3Amain) for subsequent verification history.
* **Legacy `native_decide`.** 137 uses in 42 older Lean modules (`CayleyEnergy` (2), `EdgeFunctionalCalculusArithmetic` (1), `EdgeMixedVariance` (1), `FibonacciRatioSmall` (2), `FourCutKernel` (2), `GeneralSymplecticTorusGapFinite` (1), `MagneticTraceSmall` (1), `MidpointHolonomyGuard` (1), `NativeAdjacentCoherentGuard` (3), `NativeAllDegreeTranslationGroupFinite` (1), `NativeBandDeficitGuard` (5), `NativeBareComplementTransportGuard` (2), `NativeComovingPlateauGuard` (1), `NativeCriticalShellGuard` (2), `NativeFarClockScaleGuard` (2), `NativeFarPlateauGuard` (1), `NativeGinibreMatchingGuard` (2), `NativeGridPartnerMargins` (4), `NativeIntrinsicCellGuard` (1), `NativeLiteralShellCalibrationGuard` (2), `NativeMarkedLogFrameGuard` (4), `NativeMixedOneAxisGapFinite` (3), `NativeMixedTapeCharacterGapFinite` (4), `NativeMultisetSectorGuard` (1), `NativeOpenSpectrumGuard` (1), `NativeOrderedAverageGapGuard` (2), `NativeOrderedCoarsePacketGuard` (3), `NativePinnedFineAnchoredGuard` (2), `NativePlateauLogInverseGuard` (1), `NativePlateauTransportGuard` (3), `NativeProtectedLiftDensityGuard` (5), `NativeQuadraticQuarticGuard` (6), `NativeRelativePlateauGuard` (8), `NativeSevenCotangentSignsGuard` (8), `NativeSevenProtectedTurn` (9), `NativeSplitOrbitEchoGuard` (3), `NativeTwoGeneratorGapGuard` (6), `PairKeyFourthMoment` (2), `PellCoboundary` (3), `SevenPrimary` (22), `SplitLineFejerGuard` (1), `TorusLevelSets` (3)) rely on native evaluation and therefore trust the compiler, beyond the kernel axioms. The claim boundaries disclose this. The Line B–N and Phase VIII modules use none. `Bgs/SevenPrimary.lean` is hash-pinned by `computations/verification/seven_primary_certificate.py` and is deliberately not changed.
* **Hash-pinned broken links.** 23 relative links in 10 files point to paths that later moved: `literature/arithmetic_dependency_closure_20261022.md`, `mathematics/fixed-map/fractional_hamming_cancellation.md`, `mathematics/fixed-map/onestep_charge_gap.md`, `mathematics/spectral-obstructions/flat_spectrum_obstruction.md`, `mathematics/trace-bridge/balanced_pair_schur_reduction.md`, `record/audits/20261006/README.md`, `record/charge_strengthening_promotion.md`, `record/circular_kernel_route_20261004.md`, `record/frozen_algebraic_review_20260924.md` and `supplement/fixed_map/resolvent-flow/loop_test_reductions.md` are byte-pinned by seals, manifests or receipts. They are left unedited on purpose: editing them would break the pins.
* **Frozen evidence packets.** 368 verbatim, sha256-pinned packet files under `computations/verification/line*/` are outside the assertion-entry policy and the SyntaxWarning compile step ([registry](computations/maintenance/frozen_evidence_packets.json), [rationale](computations/maintenance/ASSERTION_POLICY.md)). They are evidence of what was run, not maintained entry points.
* **Historical evidence gaps, re-audited.** The original evidence for BGS-TRACE-095/097 was thin; both now have an independent scoped audit and finite replay, without proving their open hypotheses. BGS-RES-015 now has an independent audit and replay as well as a Lean constituent; its use of conditional BGS-RES-014 remains limited to the directly recomputed symbol identity. See the [dated audit](record/audits/legacy_historical_audit_20261228.md).
* **Manuscript is a summary for Lines I–N and Phase VIII.** The unified manuscript has full sections through BGS-TRACE-210 (Line H). Lines I–N (BGS-TRACE-211..336), including Theorem R♯-mod v5, are covered by one concise chapter (`manuscript/unified_sections/lines_I_N_gas_theorem.tex`) that states the main results and their registry states; the proofs stay in the `mathematics/fixed-map/line*.md` notes and the frozen packets. The earlier claim skeleton `manuscript/unified_sections/lines_I_N_skeleton.tex` is kept unwired as history. Phase VIII (BGS-TRACE-337..355) has no manuscript section: it is summarized in the front matter, the introduction and the conclusion and listed in Appendix A, and its proofs are in `mathematics/fixed-map/lineN_span_theorem.md` and the `REPORT_*.md` files in `computations/verification/h6_p0/`, `h7_scope/`, `h5_ceiling/` and `lemma_s/`.
