# Scientific dependency graph

Generated from [claims.json](claims.json) by `computations/maintenance/render_research_views.py`.
The [registry](claims.json) controls registered status; the [ledger](claim_ledger.md) explains changes. The JSON view has the same complete adjacency.

**2684 registered nodes; 10244 direct prerequisite edges.**

An edge records a scoped programme prerequisite; it does not discharge a hypothesis.
“None registered” does not mean unconditional or self-contained.
External locators and mappings are in the [external registry](../literature/external_dependencies.json).

BGS-BGS-001 and BGS-TRACE-005 remain OPEN. Auxiliary ensembles and
abstract-family obstructions retain their original models and proof boundaries.

| Claim and source | State | Direct registered prerequisites | Registered external inputs | Direct consumers |
|---|---|---|---|---:|
| [BGS-BGS-001](../mathematics/fixed-map/fixed_map_resolvent_frontier.md) | open | `BGS-FM-001`, `BGS-FM-002`, `BGS-FM-003`, `BGS-FM-004`, `BGS-LOOP-001`, `BGS-TRACE-004`, `BGS-TRACE-005` | `EXT-BH-2026` | 0 |
| [BGS-CAYLEY-001](../mathematics/cayley-arithmetic/fourth_moment_reduction.md) | proved | None registered | None registered | 1 |
| [BGS-CAYLEY-002](../mathematics/cayley-arithmetic/cayley_additive_energy.md) | proved | `BGS-CAYLEY-001` | None registered | 3 |
| [BGS-CAYLEY-003](../mathematics/cayley-arithmetic/cayley_direct_energy.md) | proved | `BGS-CAYLEY-002` | `EXT-VM-2015` | 1 |
| [BGS-CAYLEY-004](../mathematics/cayley-arithmetic/cayley_curve_uniform.md) | proved | `BGS-CAYLEY-002` | `EXT-CZ-2013` | 1 |
| [BGS-CAYLEY-005](../mathematics/open_questions.md) | open | `BGS-CAYLEY-002`, `BGS-CAYLEY-003`, `BGS-CAYLEY-004` | None registered | 0 |
| [BGS-CAYLEY-006](../mathematics/cayley-arithmetic/cayley_trace_gaussian_limit.md) | proved | None registered | `EXT-BORDA-2020`, `EXT-FI-1980`, `EXT-WANG-1982`, `EXT-ZAGIER-1997` | 0 |
| [BGS-CAYLEY-007](../mathematics/cayley-arithmetic/cayley_product_row_real_trace_ideal.md) | proved | None registered | `EXT-BT-1971` | 0 |
| [BGS-CAYLEY-008](../mathematics/cayley-arithmetic/cayley_scaling_rigidity.md) | proved | None registered | None registered | 0 |
| [BGS-CAYLEY-009](../mathematics/spectral-obstructions/magnetic_quotient_semicircle.md) | proved | None registered | None registered | 0 |
| [BGS-CAYLEY-010](../manuscript/general_spectra.tex) | proved | None registered | None registered | 0 |
| [BGS-CAYLEY-011](../mathematics/cayley-arithmetic/fibonacci_ratio_energy_proof.md) | proved | None registered | None registered | 0 |
| [BGS-CUE-001](../mathematics/spectral-obstructions/cue_singular_energy.md) | proved | None registered | `EXT-BAB-2013` | 0 |
| [BGS-CUE-002](../mathematics/trace-bridge/full_pair_cue_covariance.md) | proved | `BGS-TRACE-002` | None registered | 0 |
| [BGS-FLOW-001](../mathematics/fixed-map/coboundary_spectral_flow_bound.md) | proved | None registered | None registered | 1 |
| [BGS-FLOW-002](../mathematics/fixed-map/coboundary_spectral_flow_bound.md) | proved | None registered | None registered | 0 |
| [BGS-FLOW-003](../mathematics/fixed-map/quadratic_coboundary_noise.md) | proved | None registered | None registered | 8 |
| [BGS-FLOW-004](../mathematics/fixed-map/quadratic_noise_coupling.md) | proved | `BGS-FLOW-003` | None registered | 5 |
| [BGS-FLOW-005](../mathematics/fixed-map/quadratic_noise_reversibility.md) | proved | `BGS-FLOW-003`, `BGS-FLOW-004` | None registered | 2 |
| [BGS-FLOW-006](../mathematics/fixed-map/quadratic_noise_trace_fluctuations.md) | proved | `BGS-FLOW-003`, `BGS-FLOW-005` | None registered | 0 |
| [BGS-FLOW-007](../mathematics/fixed-map/quadratic_noise_clock_limit.md) | proved | `BGS-FLOW-004`, `BGS-FLOW-005` | `EXT-FORRESTER-1996` | 6 |
| [BGS-FLOW-008](../mathematics/fixed-map/coboundary_fourth_order_drift.md) | proved | `BGS-FLOW-003` | None registered | 2 |
| [BGS-FLOW-009](../mathematics/fixed-map/coboundary_mobius_diffusion.md) | proved | `BGS-FLOW-003`, `BGS-FLOW-004`, `BGS-FLOW-007`, `BGS-FLOW-008` | None registered | 6 |
| [BGS-FLOW-010](../mathematics/fixed-map/coboundary_joint_limit.md) | proved | `BGS-FLOW-003`, `BGS-FLOW-004`, `BGS-FLOW-007`, `BGS-FLOW-008`, `BGS-FLOW-009` | None registered | 3 |
| [BGS-FLOW-011](../mathematics/fixed-map/coboundary_polynomial_limit.md) | proved | `BGS-FLOW-003`, `BGS-FLOW-007`, `BGS-FLOW-009`, `BGS-FLOW-010` | None registered | 3 |
| [BGS-FLOW-012](../mathematics/fixed-map/coboundary_general_start.md) | proved | `BGS-FLOW-009`, `BGS-FLOW-010`, `BGS-FLOW-011`, `BGS-FM-013` | None registered | 5 |
| [BGS-FLOW-013](../mathematics/fixed-map/dyson_relaxation_obstruction.md) | proved | `BGS-FLOW-012` | `EXT-POPESCU-2023` | 1 |
| [BGS-FLOW-014](../mathematics/fixed-map/circular_dyson_actual_start.md) | proved | `BGS-FLOW-012`, `BGS-FM-017` | `EXT-KLZF-2022` | 14 |
| [BGS-FLOW-015](../mathematics/fixed-map/microscopic_noise_removal.md) | proved | `BGS-FLOW-007`, `BGS-FLOW-014`, `BGS-FM-013`, `BGS-TRACE-001` | `EXT-EHL-2018`, `EXT-LEMOINE-2025` | 4 |
| [BGS-FLOW-016](../mathematics/fixed-map/local_moment_transport.md) | proved | `BGS-FLOW-004`, `BGS-FLOW-009`, `BGS-FLOW-011`, `BGS-FLOW-012`, `BGS-FLOW-014` | `EXT-KLZF-2022` | 3 |
| [BGS-FLOW-017](../mathematics/fixed-map/coboundary_all_order_limit.md) | proved | `BGS-FLOW-010`, `BGS-FLOW-011`, `BGS-FLOW-012`, `BGS-FLOW-014`, `BGS-FLOW-016`, `BGS-FM-013`, `BGS-TRACE-001` | `EXT-SOSH-2000` | 2 |
| [BGS-FLOW-018](../mathematics/fixed-map/clock_structure_and_noise_scale.md) | proved | `BGS-FLOW-007`, `BGS-FLOW-015`, `BGS-FLOW-016`, `BGS-FLOW-017`, `BGS-TRACE-007` | `EXT-FORRESTER-1996`, `EXT-KT-2009` | 1 |
| [BGS-FLOW-019](../mathematics/fixed-map/fixed_degree_heat_projection.md) | proved | `BGS-FLOW-015`, `BGS-FLOW-017`, `BGS-FM-013` | `EXT-DE-2001` | 1 |
| [BGS-FLOW-020](../mathematics/fixed-map/growing_degree_trace_projection.md) | proved | `BGS-FLOW-015`, `BGS-FLOW-019`, `BGS-FM-007`, `BGS-FM-013` | `EXT-DE-2001`, `EXT-GHANMI-2017` | 1 |
| [BGS-FLOW-021](../mathematics/fixed-map/heisenberg_pair_heat_formula.md) | proved | `BGS-FLOW-020` | `EXT-DE-2001` | 1 |
| [BGS-FLOW-022](../mathematics/pell/pell_floquet_normal_form.md) | proved | None registered | None registered | 0 |
| [BGS-FLOW-023](../mathematics/pell/pell_coboundary_resonance.md) | proved | None registered | None registered | 0 |
| [BGS-FLOW-024](../mathematics/pell/pell_coboundary_resonance.md) | proved | None registered | None registered | 0 |
| [BGS-FLOW-025](../mathematics/pell/pell_floquet_normal_form.md) | proved | None registered | None registered | 0 |
| [BGS-FM-001](../mathematics/fixed-map/fixed_model_symmetry_theorem.md) | proved | None registered | None registered | 154 |
| [BGS-FM-002](../mathematics/fixed-map/fixed_model_pell_crossover.md) | proved | None registered | None registered | 4 |
| [BGS-FM-003](../mathematics/fixed-map/fixed_map_moment_control_and_transfer.md) | proved | None registered | None registered | 2 |
| [BGS-FM-004](../mathematics/fixed-map/three_orientation_resolvent_barrier.md) | conditional | `BGS-FM-003` | None registered | 1 |
| [BGS-FM-005](../mathematics/fixed-map/frozen_kick_rank_boundary.md) | proved | None registered | `EXT-EV-2015` | 9 |
| [BGS-FM-006](../mathematics/fixed-map/nonlinear_bracket_pressure.md) | proved | `BGS-FM-001` | `EXT-PESIN-1977`, `EXT-PP-1990`, `EXT-RUELLE-1978` | 26 |
| [BGS-FM-007](../mathematics/fixed-map/frozen_seven_cut_reduction.md) | proved | `BGS-FM-001`, `BGS-FM-005`, `BGS-TRACE-001` | None registered | 23 |
| [BGS-FM-008](../mathematics/fixed-map/frozen_algebraic_spectral_simplicity.md) | proved | `BGS-FM-005` | `EXT-POPESCU-2023` | 93 |
| [BGS-FM-009](../mathematics/fixed-map/frozen_common_antireversor_certificate.md) | proved | `BGS-FM-001` | `EXT-POPESCU-2023` | 0 |
| [BGS-FM-010](../mathematics/fixed-map/frozen_arithmetic_trace_rigidity.md) | proved | `BGS-FM-001`, `BGS-FM-008` | `EXT-POPESCU-2023` | 7 |
| [BGS-FM-011](../mathematics/fixed-map/frozen_effective_gap_floor.md) | proved | `BGS-FM-008` | `EXT-ROY-2016` | 5 |
| [BGS-FM-012](../mathematics/fixed-map/frozen_periodic_point_annihilator.md) | proved | `BGS-FM-001` | None registered | 2 |
| [BGS-FM-013](../mathematics/fixed-map/fixed_time_wavepacket_trace_bound.md) | proved | `BGS-FM-001` | None registered | 42 |
| [BGS-FM-014](../mathematics/fixed-map/frozen_phase_finite_type.md) | proved | `BGS-FM-001` | None registered | 2 |
| [BGS-FM-015](../mathematics/fixed-map/frozen_commutator_action.md) | proved | `BGS-FM-001`, `BGS-FM-014` | None registered | 0 |
| [BGS-FM-016](../mathematics/fixed-map/egorov_overlap_rigidity.md) | proved | `BGS-FLOW-003`, `BGS-FM-001` | None registered | 7 |
| [BGS-FM-017](../mathematics/fixed-map/frozen_mesoscopic_regularity.md) | proved | `BGS-FLOW-009`, `BGS-FLOW-012`, `BGS-FLOW-013`, `BGS-FM-007`, `BGS-FM-013` | None registered | 2 |
| [BGS-FM-018](../mathematics/fixed-map/frozen_operator_transfer_coercivity.md) | proved | `BGS-FM-001`, `BGS-FM-006` | `EXT-PP-1990` | 16 |
| [BGS-FM-019](../mathematics/fixed-map/collective_diffusion_gap.md) | proved | `BGS-FM-018` | None registered | 1 |
| [BGS-FM-020](../mathematics/fixed-map/original_channel_gap.md) | proved | `BGS-FM-019` | None registered | 0 |
| [BGS-FM-021](../mathematics/fixed-map/position_chain_mixing.md) | proved | `BGS-FM-001` | None registered | 43 |
| [BGS-FM-022](../mathematics/fixed-map/reversed_path_decay.md) | proved | `BGS-FM-001` | None registered | 9 |
| [BGS-FM-023](../mathematics/spectral-obstructions/arithmetic_translation_exclusion.md) | proved | `BGS-FM-001`, `BGS-FM-016`, `BGS-FM-018` | None registered | 1 |
| [BGS-FM-024](../mathematics/fixed-map/actual_seven_primary_commutant.md) | proved | `BGS-FM-001`, `BGS-FM-008` | `EXT-POPESCU-2023` | 2 |
| [BGS-FM-025](../mathematics/fixed-map/uniform_five_cluster_simplicity.md) | proved | `BGS-FM-001`, `BGS-FM-008` | `EXT-POPESCU-2023` | 1 |
| [BGS-FM-026](../mathematics/fixed-map/literal_time_multiplicity_bounds.md) | proved | `BGS-FM-001` | `EXT-POPESCU-2023` | 0 |
| [BGS-FM-027](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | `BGS-FM-021` | None registered | 4 |
| [BGS-FM-028](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | `BGS-FM-018` | None registered | 4 |
| [BGS-FM-029](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | `BGS-FM-018` | `EXT-POPESCU-2023`, `EXT-ROY-2016` | 6 |
| [BGS-FM-030](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | `BGS-FM-021` | `EXT-BHATIA-2002` | 0 |
| [BGS-FM-031](../mathematics/fixed-map/ordinary_compact_stratum_centering.md) | proved | `BGS-TRACE-023` | `EXT-ZIRN-2021` | 0 |
| [BGS-FM-032](../mathematics/fixed-map/quantum_cyclic_cohomology.md) | proved | `BGS-FM-001`, `BGS-TRACE-009` | None registered | 0 |
| [BGS-FM-033](../mathematics/fixed-map/scaled_weyl_overlap.md) | conditional | `BGS-FM-014`, `BGS-FM-023` | None registered | 0 |
| [BGS-FM-034](../mathematics/locality/fixed_strength_locality.md) | proved | None registered | None registered | 0 |
| [BGS-FM-035](../mathematics/locality/fixed_strength_locality.md) | proved | None registered | None registered | 0 |
| [BGS-FM-036](../mathematics/locality/fixed_strength_locality.md) | proved | None registered | None registered | 0 |
| [BGS-FM-037](../mathematics/foundations/earlier_foundations.md) | proved | None registered | None registered | 0 |
| [BGS-FM-038](../mathematics/fixed-map/physical_native_seven_path_exterior_visibility.md) | proved | `BGS-FM-001`, `BGS-FM-005`, `BGS-FM-008` | `EXT-POPESCU-2023` | 2 |
| [BGS-FORMAL-001](../formalization/README.md) | proved | None registered | None registered | 0 |
| [BGS-FORMAL-002](../mathematics/fixed-map/four_cut_rank_two_classification.md) | proved | None registered | None registered | 1 |
| [BGS-FORMAL-003](../formalization/seven_primary_certificate.md) | proved | None registered | None registered | 0 |
| [BGS-FUP-001](../mathematics/fixed-map/offdiagonal_digit_fup.md) | proved | None registered | `EXT-COHEN-2025` | 0 |
| [BGS-INFO-001](../mathematics/open_questions.md) | open | None registered | None registered | 0 |
| [BGS-LOOP-001](../mathematics/fixed-map/fixed_map_resolvent_frontier.md) | conditional | `BGS-FM-007`, `BGS-TRACE-002` | `EXT-BH-2026` | 1 |
| [BGS-RES-001](../mathematics/resonance-cohomology/fourier_line_resonance_coercivity.md) | proved | None registered | None registered | 1 |
| [BGS-RES-002](../mathematics/resonance-cohomology/local_jet_resonance_obstruction.md) | proved | None registered | None registered | 1 |
| [BGS-RES-003](../mathematics/open_questions.md) | open | `BGS-RES-001`, `BGS-RES-002` | None registered | 0 |
| [BGS-RES-004](../mathematics/resonance-cohomology/finite_orbit_resonance_rigidity.md) | proved | None registered | None registered | 0 |
| [BGS-RES-005](../mathematics/resonance-cohomology/frozen_full_lag_resonance.md) | proved | None registered | None registered | 0 |
| [BGS-RES-006](../mathematics/fixed-map/fixed_map_resolvent_frontier.md) | proved | None registered | None registered | 3 |
| [BGS-RES-007](../mathematics/fixed-map/fixed_map_resolvent_frontier.md) | proved | `BGS-FM-007`, `BGS-RES-006` | None registered | 0 |
| [BGS-RES-008](../mathematics/pell/pell_sharp_orbit_coercivity.md) | proved | None registered | None registered | 0 |
| [BGS-RES-009](../manuscript/unified_sections/spectral_modules.tex) | proved | None registered | None registered | 0 |
| [BGS-RES-010](../manuscript/unified_sections/spectral_modules.tex) | proved | None registered | None registered | 0 |
| [BGS-RES-011](../manuscript/unified_sections/spectral_modules.tex) | proved | None registered | None registered | 0 |
| [BGS-RES-012](../manuscript/unified_sections/spectral_modules.tex) | proved | None registered | None registered | 0 |
| [BGS-RES-013](../manuscript/unified_sections/spectral_modules.tex) | proved | None registered | None registered | 0 |
| [BGS-RES-014](../mathematics/resonance-cohomology/resonance_riesz_regularization.md) | proved | None registered | None registered | 1 |
| [BGS-RES-015](../mathematics/resonance-cohomology/two_window_resonance_crossover.md) | proved | `BGS-RES-014` | None registered | 0 |
| [BGS-RES-016](../mathematics/information-theory/multiradius_polynomial_rigidity.md) | proved | None registered | None registered | 0 |
| [BGS-RES-017](../mathematics/fixed-map/balanced_phase_controllability.md) | proved | None registered | None registered | 0 |
| [BGS-RES-018](../mathematics/resonance-cohomology/entire_temporal_gauge.md) | proved | None registered | None registered | 0 |
| [BGS-RES-019](../mathematics/resonance-cohomology/resonance_wiener_stability.md) | proved | None registered | None registered | 0 |
| [BGS-RES-020](../mathematics/resonance-cohomology/generic_wiener_resonance.md) | proved | None registered | None registered | 0 |
| [BGS-RES-021](../manuscript/unified_sections/analytic_resonance_rigidity.tex) | proved | None registered | None registered | 0 |
| [BGS-RES-022](../mathematics/resonance-cohomology/resonance_nondegeneracy_and_hessian.md) | proved | None registered | None registered | 1 |
| [BGS-RES-023](../mathematics/resonance-cohomology/resonance_nondegeneracy_and_hessian.md) | proved | `BGS-RES-022` | None registered | 0 |
| [BGS-RET-001](../mathematics/pell/pell_harmonic_returns.md) | proved | `BGS-RET-002` | `EXT-DEMNI-2016` | 0 |
| [BGS-RET-002](../mathematics/pell/pell_harmonic_transition.md) | proved | None registered | None registered | 1 |
| [BGS-RET-003](../mathematics/returns/noncommuting_return_words.md) | conditional | None registered | None registered | 0 |
| [BGS-RET-004](../mathematics/returns/noncommuting_return_words.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-001](../mathematics/trace-bridge/trace_to_local_statistics_bridge.md) | proved | None registered | None registered | 13 |
| [BGS-TRACE-002](../mathematics/trace-bridge/trace_to_local_statistics_bridge.md) | proved | `BGS-TRACE-001` | None registered | 11 |
| [BGS-TRACE-003](../mathematics/trace-bridge/trace_to_local_statistics_bridge.md) | proved | `BGS-TRACE-002` | None registered | 7 |
| [BGS-TRACE-004](../mathematics/trace-bridge/bandlimited_correlation_extension.md) | proved | `BGS-TRACE-003` | None registered | 2 |
| [BGS-TRACE-005](../mathematics/open_questions.md) | open | `BGS-FM-001`, `BGS-TRACE-003` | None registered | 1 |
| [BGS-TRACE-006](../mathematics/trace-bridge/clustered_abel_window_boundary.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-007](../mathematics/fixed-map/fixed_map_resolvent_frontier.md) | proved | None registered | `EXT-CK-2006` | 4 |
| [BGS-TRACE-008](../mathematics/trace-bridge/two_clock_gram_falsifier.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-009](../mathematics/fixed-map/prime_resonant_sector.md) | proved | `BGS-FM-001`, `BGS-FM-010`, `BGS-TRACE-003` | `EXT-RAINS-2003` | 5 |
| [BGS-TRACE-010](../mathematics/trace-bridge/signed_heisenberg_comparison.md) | proved | `BGS-TRACE-001`, `BGS-TRACE-002`, `BGS-TRACE-003` | `EXT-DE-2001` | 1 |
| [BGS-TRACE-011](../mathematics/trace-bridge/resonant_cubic_density_control.md) | proved | `BGS-TRACE-001`, `BGS-TRACE-009`, `BGS-TRACE-010` | `EXT-DE-2001` | 1 |
| [BGS-TRACE-012](../mathematics/fixed-map/folded_quadratic_resonance_control.md) | proved | `BGS-FM-001`, `BGS-TRACE-001`, `BGS-TRACE-009`, `BGS-TRACE-011` | None registered | 0 |
| [BGS-TRACE-013](../mathematics/spectral-obstructions/arithmetic_word_expansion_obstruction.md) | proved | None registered | `EXT-BG-2008`, `EXT-DIRICHLET-1837`, `EXT-GAE-2007`, `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-014](../mathematics/spectral-obstructions/isospectral_clock_moment_control.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-015](../mathematics/fixed-map/three_block_unmarking.md) | proved | `BGS-FM-021` | None registered | 0 |
| [BGS-TRACE-016](../mathematics/fixed-map/four_block_unmarking.md) | proved | `BGS-FM-021`, `BGS-FORMAL-002` | None registered | 0 |
| [BGS-TRACE-017](../mathematics/fixed-map/factorial_wkb_reduction.md) | proved | `BGS-FM-001`, `BGS-TRACE-001`, `BGS-TRACE-002` | None registered | 7 |
| [BGS-TRACE-018](../mathematics/fixed-map/winding_defect_locality.md) | proved | `BGS-FM-001`, `BGS-FM-012` | None registered | 4 |
| [BGS-TRACE-019](../mathematics/fixed-map/selected_weighted_coefficient.md) | proved | `BGS-FM-001`, `BGS-TRACE-017`, `BGS-TRACE-018` | `EXT-MANE-1981`, `EXT-PP-1990`, `EXT-RUELLE-1978` | 7 |
| [BGS-TRACE-020](../mathematics/fixed-map/factorial_ordered_diagonal.md) | proved | `BGS-FM-021`, `BGS-TRACE-002` | None registered | 2 |
| [BGS-TRACE-021](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | `BGS-FM-021`, `BGS-FM-027`, `BGS-TRACE-001`, `BGS-TRACE-020` | None registered | 1 |
| [BGS-TRACE-022](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | `BGS-FM-021` | None registered | 0 |
| [BGS-TRACE-023](../mathematics/trace-bridge/phase_trace_checkpoint.md) | proved | None registered | `EXT-ZIRN-2021` | 6 |
| [BGS-TRACE-024](../mathematics/fixed-map/actual_one_pinch_disappearance.md) | proved | `BGS-FM-021`, `BGS-FM-027`, `BGS-FM-028`, `BGS-TRACE-023` | None registered | 1 |
| [BGS-TRACE-025](../mathematics/fixed-map/rounding_simple_spectrum_endpoint_barriers.md) | proved | `BGS-FM-027`, `BGS-FM-028`, `BGS-FM-029`, `BGS-TRACE-021`, `BGS-TRACE-023` | None registered | 0 |
| [BGS-TRACE-026](../mathematics/fixed-map/hook_tree_phase_current_reduction.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-023` | None registered | 0 |
| [BGS-TRACE-027](../mathematics/fixed-map/weighted_phase_coherence_covariance.md) | proved | `BGS-FM-021`, `BGS-FM-022` | None registered | 2 |
| [BGS-TRACE-028](../mathematics/fixed-map/right_frame_unmasked_pinch_hierarchy.md) | proved | `BGS-FM-021`, `BGS-FM-028`, `BGS-TRACE-023`, `BGS-TRACE-024` | None registered | 1 |
| [BGS-TRACE-029](../mathematics/fixed-map/convex_pinch_weak_noise_and_deconvolution.md) | proved | `BGS-FM-021`, `BGS-FM-027`, `BGS-FM-028`, `BGS-TRACE-023`, `BGS-TRACE-028` | None registered | 0 |
| [BGS-TRACE-053](../mathematics/trace-bridge/max_entry_phase_channel.md) | proved | None registered | None registered | 4 |
| [BGS-TRACE-054](../mathematics/trace-bridge/sharp_inner_jet.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-055](../archive/record/research_checkpoint_20261008.md) | verification-pending | `BGS-TRACE-053` | None registered | 0 |
| [BGS-TRACE-056](../mathematics/trace-bridge/phase_channel_real_flow.md) | proved | `BGS-TRACE-053` | None registered | 2 |
| [BGS-TRACE-057](../mathematics/trace-bridge/source_covariance.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-058](../mathematics/trace-bridge/integrable_phase_absorption.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-059](../mathematics/trace-bridge/physical_source_transport.md) | proved | `BGS-TRACE-053`, `BGS-TRACE-056`, `BGS-TRACE-057` | None registered | 0 |
| [BGS-TRACE-060](../mathematics/trace-bridge/delay_bootstrap.md) | conditional | None registered | `EXT-TROPP-2011` | 2 |
| [BGS-TRACE-061](../mathematics/trace-bridge/fresh_phase_average.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-062](../mathematics/trace-bridge/flat_completion.md) | proved | `BGS-TRACE-061` | None registered | 0 |
| [BGS-TRACE-063](../mathematics/trace-bridge/nonlinear_coercivity.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-064](../mathematics/trace-bridge/torus_contraction.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-065](../mathematics/trace-bridge/coherence_form_factor.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-066](../mathematics/trace-bridge/previous_rank_results.md) | proved | `BGS-TRACE-065` | `EXT-AGG-1989` | 0 |
| [BGS-TRACE-067](../mathematics/trace-bridge/jack_coefficient_theorem.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-068](../mathematics/trace-bridge/phase_contraction.md) | proved | `BGS-TRACE-067` | `EXT-JM-2015`, `EXT-MATSUMOTO-2007`, `EXT-OO-1997`, `EXT-VV-2017` | 2 |
| [BGS-TRACE-069](../mathematics/trace-bridge/exact_cumulants.md) | proved | `BGS-TRACE-068` | `EXT-HSW-1999`, `EXT-MATSUMOTO-2007` | 1 |
| [BGS-TRACE-070](../mathematics/trace-bridge/form_factor_curve.md) | proved | `BGS-TRACE-068`, `BGS-TRACE-069` | `EXT-HSW-1999` | 0 |
| [BGS-TRACE-071](../mathematics/trace-bridge/laplace_path_transport.md) | proved | `BGS-FLOW-015`, `BGS-FM-007`, `BGS-TRACE-053`, `BGS-TRACE-056`, `BGS-TRACE-058` | None registered | 1 |
| [BGS-TRACE-072](../mathematics/trace-bridge/deterministic_path_transport.md) | proved | `BGS-FM-018`, `BGS-TRACE-071` | None registered | 0 |
| [BGS-TRACE-073](../mathematics/trace-bridge/schur_censoring_gap.md) | conditional | `BGS-FM-021`, `BGS-FM-022` | None registered | 3 |
| [BGS-TRACE-074](../mathematics/trace-bridge/unitary_two_step_obstruction.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-075](../mathematics/trace-bridge/two_step_restoring_drift.md) | proved | `BGS-TRACE-074` | None registered | 1 |
| [BGS-TRACE-076](../mathematics/trace-bridge/haar_feedback_clock_law.md) | proved | `BGS-TRACE-060` | None registered | 0 |
| [BGS-TRACE-077](../mathematics/trace-bridge/green_compression_gap.md) | proved | `BGS-FM-021`, `BGS-TRACE-073`, `BGS-TRACE-074` | None registered | 3 |
| [BGS-TRACE-078](../mathematics/trace-bridge/two_step_increment_variance.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-079](../mathematics/trace-bridge/two_step_stopped_concentration.md) | proved | `BGS-FM-021`, `BGS-TRACE-075`, `BGS-TRACE-077`, `BGS-TRACE-078` | None registered | 1 |
| [BGS-TRACE-080](../mathematics/trace-bridge/unconditional_feedback_flatness.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-060`, `BGS-TRACE-073`, `BGS-TRACE-077`, `BGS-TRACE-079` | None registered | 1 |
| [BGS-TRACE-081](../mathematics/spectral-obstructions/flat_spectrum_obstruction.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-082](../mathematics/spectral-obstructions/coherence_memory_plateau.md) | proved | `BGS-TRACE-081` | None registered | 1 |
| [BGS-TRACE-083](../mathematics/spectral-obstructions/coherent_first_return_pulse.md) | proved | `BGS-TRACE-081`, `BGS-TRACE-082` | None registered | 0 |
| [BGS-TRACE-084](../mathematics/trace-bridge/resonant_mesoscopic_criterion.md) | proved | `BGS-TRACE-009` | None registered | 0 |
| [BGS-TRACE-085](../mathematics/trace-bridge/root_lifting_sector_boundary.md) | proved | `BGS-TRACE-001`, `BGS-TRACE-002` | `EXT-DE-2001` | 0 |
| [BGS-TRACE-086](../mathematics/trace-bridge/all_order_process_closure.md) | proved | `BGS-TRACE-001`, `BGS-TRACE-002`, `BGS-TRACE-004` | None registered | 2 |
| [BGS-TRACE-087](../mathematics/trace-bridge/parameter_deaveraging.md) | proved | `BGS-TRACE-086` | `EXT-DE-2001` | 0 |
| [BGS-TRACE-088](../mathematics/trace-bridge/equal_edge_occupation.md) | proved | `BGS-FM-021` | None registered | 3 |
| [BGS-TRACE-089](../mathematics/trace-bridge/collision_crossover.md) | proved | `BGS-TRACE-088` | `EXT-PITTEL-2016` | 2 |
| [BGS-TRACE-090](../mathematics/trace-bridge/bounded_radial_ratios.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-091](../mathematics/trace-bridge/hardy_spectral_remainder.md) | proved | `BGS-FM-013`, `BGS-TRACE-007`, `BGS-TRACE-090` | None registered | 0 |
| [BGS-TRACE-092](../mathematics/trace-bridge/abel_clock_rigidity.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-093](../mathematics/trace-bridge/gaussian_equal_edge.md) | proved | None registered | `EXT-BF-2023`, `EXT-KPSS-2002` | 1 |
| [BGS-TRACE-094](../mathematics/trace-bridge/wick_collision_poisson.md) | proved | `BGS-TRACE-093` | `EXT-CS-2006` | 0 |
| [BGS-TRACE-095](../mathematics/trace-bridge/phase_ensemble_continuation.md) | conditional | `BGS-TRACE-073`, `BGS-TRACE-077`, `BGS-TRACE-080` | None registered | 0 |
| [BGS-TRACE-096](../mathematics/trace-bridge/phase_ensemble_continuation.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-097](../mathematics/trace-bridge/phase_ensemble_continuation.md) | conditional | None registered | None registered | 0 |
| [BGS-TRACE-098](../mathematics/trace-bridge/phase_ensemble_continuation.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-099](../mathematics/trace-bridge/phase_ensemble_continuation.md) | proved | `BGS-TRACE-098` | None registered | 0 |
| [BGS-TRACE-100](../mathematics/trace-bridge/phase_ensemble_continuation.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-101](../mathematics/trace-bridge/phase_neutral_primitives.md) | proved | `BGS-TRACE-100` | None registered | 2 |
| [BGS-TRACE-102](../mathematics/trace-bridge/phase_second_defect.md) | proved | `BGS-TRACE-101` | None registered | 1 |
| [BGS-TRACE-103](../mathematics/trace-bridge/phase_quartic_cluster_sum.md) | proved | `BGS-TRACE-101`, `BGS-TRACE-102` | `EXT-STANLEY-1981` | 0 |
| [BGS-TRACE-104](../mathematics/trace-bridge/phase_cayley_cauchy_transfer.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-105](../mathematics/trace-bridge/cauchy_positive_source_boundary.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-106](../mathematics/fixed-map/physical_kick_trace_decay.md) | proved | None registered | None registered | 35 |
| [BGS-TRACE-107](../mathematics/fixed-map/physical_trace_polynomial_approximation.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-108](../mathematics/fixed-map/coordinate_return_quartic.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-109](../mathematics/fixed-map/inserted_trace_coboundary.md) | proved | None registered | None registered | 4 |
| [BGS-TRACE-110](../mathematics/fixed-map/spectral_orbit_distance.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-113` | None registered | 0 |
| [BGS-TRACE-111](../mathematics/fixed-map/pell_weighted_curvature.md) | proved | `BGS-TRACE-106` | None registered | 1 |
| [BGS-TRACE-112](../mathematics/fixed-map/displacement_density_trace_bound.md) | proved | `BGS-TRACE-106` | None registered | 13 |
| [BGS-TRACE-113](../mathematics/fixed-map/fixed_kick_uniform_trace_bound.md) | proved | `BGS-TRACE-106` | `EXT-BR-1975` | 125 |
| [BGS-TRACE-114](../mathematics/fixed-map/balanced_rounding_research_20261027.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-115](../mathematics/trace-bridge/microscopic_unitary_stability_20261027.md) | proved | `BGS-RES-006` | None registered | 17 |
| [BGS-TRACE-116](../mathematics/trace-bridge/microscopic_unitary_stability_20261027.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-115` | None registered | 6 |
| [BGS-TRACE-117](../mathematics/fixed-map/kick_blind_arithmetic_spike.md) | proved | None registered | None registered | 4 |
| [BGS-TRACE-118](../mathematics/fixed-map/orbit_orthogonal_kick_spike.md) | proved | `BGS-TRACE-117` | None registered | 2 |
| [BGS-TRACE-119](../mathematics/fixed-map/positive_time_spike.md) | proved | `BGS-TRACE-118` | None registered | 0 |
| [BGS-TRACE-120](../mathematics/fixed-map/order_ladder_abel.md) | proved | `BGS-TRACE-117` | None registered | 5 |
| [BGS-TRACE-121](../mathematics/fixed-map/order_trichotomy_abel.md) | proved | `BGS-TRACE-120` | None registered | 3 |
| [BGS-TRACE-122](../mathematics/fixed-map/crt_composite_abel.md) | proved | `BGS-TRACE-120`, `BGS-TRACE-121` | None registered | 2 |
| [BGS-TRACE-123](../mathematics/fixed-map/squarefree_product_abel.md) | proved | `BGS-TRACE-120`, `BGS-TRACE-121`, `BGS-TRACE-122` | None registered | 1 |
| [BGS-TRACE-124](../mathematics/fixed-map/odd_modulus_abel.md) | proved | `BGS-TRACE-120`, `BGS-TRACE-121`, `BGS-TRACE-122`, `BGS-TRACE-123` | None registered | 0 |
| [BGS-TRACE-125](../mathematics/fixed-map/uniform_orbit_overlap.md) | proved | `BGS-TRACE-117`, `BGS-TRACE-118` | None registered | 5 |
| [BGS-TRACE-126](../mathematics/fixed-map/interaction_phase_form_factor.md) | proved | `BGS-TRACE-117` | None registered | 7 |
| [BGS-TRACE-127](../mathematics/fixed-map/diagonal_phase_form_factor.md) | proved | `BGS-TRACE-126` | None registered | 4 |
| [BGS-TRACE-128](../mathematics/fixed-map/diagonal_phase_short_time.md) | proved | `BGS-TRACE-127` | None registered | 3 |
| [BGS-TRACE-129](../mathematics/fixed-map/scalar_return_bessel.md) | proved | `BGS-TRACE-126` | None registered | 4 |
| [BGS-TRACE-130](../mathematics/fixed-map/sixteen_phase_symmetry.md) | proved | `BGS-TRACE-126`, `BGS-TRACE-129` | None registered | 3 |
| [BGS-TRACE-131](../mathematics/fixed-map/hyperbolic_diagonal_form_factor.md) | proved | `BGS-TRACE-126`, `BGS-TRACE-127`, `BGS-TRACE-130` | None registered | 8 |
| [BGS-TRACE-132](../mathematics/fixed-map/hyperbolic_short_time_limit.md) | proved | `BGS-TRACE-127`, `BGS-TRACE-128`, `BGS-TRACE-130`, `BGS-TRACE-131` | None registered | 0 |
| [BGS-TRACE-133](../mathematics/fixed-map/revival_closure_law.md) | proved | `BGS-TRACE-126`, `BGS-TRACE-129`, `BGS-TRACE-131` | None registered | 5 |
| [BGS-TRACE-134](../mathematics/fixed-map/revival_closure_law.md) | proved | `BGS-TRACE-126`, `BGS-TRACE-129`, `BGS-TRACE-133` | None registered | 1 |
| [BGS-TRACE-135](../mathematics/fixed-map/revival_closure_law.md) | proved | `BGS-TRACE-126`, `BGS-TRACE-133` | None registered | 1 |
| [BGS-TRACE-136](../mathematics/fixed-map/revival_closure_law.md) | open | `BGS-TRACE-129`, `BGS-TRACE-135` | None registered | 0 |
| [BGS-TRACE-137](../mathematics/fixed-map/revival_closure_law.md) | open | `BGS-TRACE-133`, `BGS-TRACE-134` | None registered | 0 |
| [BGS-TRACE-140](../mathematics/fixed-map/momentum_phase_cue.md) | proved | `BGS-TRACE-128`, `BGS-TRACE-131` | None registered | 2 |
| [BGS-TRACE-141](../mathematics/fixed-map/momentum_phase_cue.md) | proved | `BGS-TRACE-140` | None registered | 0 |
| [BGS-TRACE-142](../mathematics/fixed-map/momentum_phase_cue.md) | proved | `BGS-TRACE-130`, `BGS-TRACE-140` | None registered | 0 |
| [BGS-TRACE-143](../mathematics/fixed-map/random_phase_encounter_pairs.md) | proved | `BGS-TRACE-127`, `BGS-TRACE-131` | None registered | 1 |
| [BGS-TRACE-144](../mathematics/fixed-map/random_phase_encounter_pairs.md) | proved | `BGS-TRACE-143` | None registered | 3 |
| [BGS-TRACE-145](../mathematics/fixed-map/random_phase_encounter_pairs.md) | proved | `BGS-TRACE-144` | None registered | 1 |
| [BGS-TRACE-146](../mathematics/fixed-map/random_phase_encounter_pairs.md) | proved | `BGS-TRACE-128`, `BGS-TRACE-144`, `BGS-TRACE-145` | None registered | 2 |
| [BGS-TRACE-147](../mathematics/fixed-map/random_phase_encounter_pairs.md) | proved | `BGS-TRACE-144`, `BGS-TRACE-146` | None registered | 1 |
| [BGS-TRACE-148](../mathematics/fixed-map/random_phase_encounter_pairs.md) | open | `BGS-TRACE-147` | None registered | 1 |
| [BGS-TRACE-149](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-131`, `BGS-TRACE-133` | None registered | 2 |
| [BGS-TRACE-150](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-149`, `BGS-TRACE-151` | None registered | 1 |
| [BGS-TRACE-151](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-133`, `BGS-TRACE-149` | None registered | 5 |
| [BGS-TRACE-152](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-151` | None registered | 1 |
| [BGS-TRACE-153](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-152`, `BGS-TRACE-156` | None registered | 1 |
| [BGS-TRACE-154](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-151` | None registered | 1 |
| [BGS-TRACE-155](../mathematics/fixed-map/band_limited_kick_bridge.md) | open | `BGS-TRACE-154` | None registered | 0 |
| [BGS-TRACE-156](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-151` | None registered | 1 |
| [BGS-TRACE-157](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-150`, `BGS-TRACE-151` | None registered | 2 |
| [BGS-TRACE-158](../mathematics/fixed-map/band_limited_kick_bridge.md) | conditional | `BGS-TRACE-153`, `BGS-TRACE-157` | None registered | 0 |
| [BGS-TRACE-159](../mathematics/fixed-map/band_limited_kick_bridge.md) | open | `BGS-TRACE-157` | None registered | 0 |
| [BGS-TRACE-160](../mathematics/fixed-map/band_limited_kick_bridge.md) | proved | `BGS-TRACE-146` | None registered | 2 |
| [BGS-TRACE-161](../mathematics/fixed-map/band_limited_kick_bridge.md) | open | `BGS-TRACE-160` | None registered | 0 |
| [BGS-TRACE-162](../mathematics/fixed-map/band_limited_kick_bridge.md) | open | `BGS-TRACE-148`, `BGS-TRACE-160` | None registered | 0 |
| [BGS-TRACE-163](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-131` | None registered | 9 |
| [BGS-TRACE-164](../mathematics/fixed-map/derandomized_fixed_kick.md) | conditional | `BGS-TRACE-131`, `BGS-TRACE-163` | None registered | 1 |
| [BGS-TRACE-165](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-163` | None registered | 12 |
| [BGS-TRACE-166](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-167](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-166` | None registered | 0 |
| [BGS-TRACE-168](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-165`, `BGS-TRACE-166` | None registered | 2 |
| [BGS-TRACE-169](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-165` | None registered | 2 |
| [BGS-TRACE-170](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-165`, `BGS-TRACE-169` | None registered | 14 |
| [BGS-TRACE-171](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-170` | None registered | 2 |
| [BGS-TRACE-172](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-170` | None registered | 1 |
| [BGS-TRACE-173](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-171`, `BGS-TRACE-172` | None registered | 0 |
| [BGS-TRACE-174](../mathematics/fixed-map/derandomized_fixed_kick.md) | conditional | `BGS-TRACE-170`, `BGS-TRACE-171` | None registered | 0 |
| [BGS-TRACE-175](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-163` | None registered | 0 |
| [BGS-TRACE-176](../mathematics/fixed-map/derandomized_fixed_kick.md) | conditional | `BGS-TRACE-165`, `BGS-TRACE-168` | None registered | 1 |
| [BGS-TRACE-177](../mathematics/fixed-map/derandomized_fixed_kick.md) | open | `BGS-TRACE-170` | None registered | 3 |
| [BGS-TRACE-178](../mathematics/fixed-map/derandomized_fixed_kick.md) | proved | `BGS-TRACE-169` | None registered | 1 |
| [BGS-TRACE-179](../mathematics/fixed-map/derandomized_fixed_kick.md) | refuted | `BGS-TRACE-170`, `BGS-TRACE-177`, `BGS-TRACE-209` | None registered | 3 |
| [BGS-TRACE-180](../mathematics/fixed-map/derandomized_fixed_kick.md) | open | `BGS-TRACE-176`, `BGS-TRACE-179` | None registered | 0 |
| [BGS-TRACE-181](../mathematics/fixed-map/derandomized_fixed_kick.md) | open | `BGS-TRACE-164`, `BGS-TRACE-168` | None registered | 0 |
| [BGS-TRACE-182](../mathematics/fixed-map/derandomized_fixed_kick.md) | open | `BGS-TRACE-177`, `BGS-TRACE-178` | None registered | 1 |
| [BGS-TRACE-183](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-163` | None registered | 8 |
| [BGS-TRACE-184](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-183` | None registered | 8 |
| [BGS-TRACE-185](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-184` | None registered | 3 |
| [BGS-TRACE-186](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-184`, `BGS-TRACE-185` | None registered | 1 |
| [BGS-TRACE-187](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-163`, `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-186` | None registered | 1 |
| [BGS-TRACE-188](../mathematics/fixed-map/resonant_residue_lineE.md) | conditional | `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-184`, `BGS-TRACE-185` | None registered | 0 |
| [BGS-TRACE-189](../mathematics/fixed-map/resonant_residue_lineE.md) | open | `BGS-TRACE-183`, `BGS-TRACE-184` | None registered | 0 |
| [BGS-TRACE-190](../mathematics/fixed-map/resonant_residue_lineE.md) | open | `BGS-TRACE-163`, `BGS-TRACE-183` | None registered | 1 |
| [BGS-TRACE-191](../mathematics/fixed-map/resonant_residue_lineE.md) | open | `BGS-TRACE-185` | None registered | 0 |
| [BGS-TRACE-192](../mathematics/fixed-map/resonant_residue_lineE.md) | open | `BGS-TRACE-182`, `BGS-TRACE-190` | None registered | 0 |
| [BGS-TRACE-193](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-163`, `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-187` | None registered | 1 |
| [BGS-TRACE-194](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-163`, `BGS-TRACE-183`, `BGS-TRACE-184` | None registered | 3 |
| [BGS-TRACE-195](../mathematics/fixed-map/resonant_residue_lineE.md) | proved | `BGS-TRACE-163`, `BGS-TRACE-165`, `BGS-TRACE-170` | None registered | 0 |
| [BGS-TRACE-196](../mathematics/fixed-map/resonant_residue_lineE.md) | conditional | `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-179`, `BGS-TRACE-194` | None registered | 0 |
| [BGS-TRACE-197](../mathematics/fixed-map/lifted_transfer_lineF.md) | proved | `BGS-TRACE-183`, `BGS-TRACE-184` | None registered | 17 |
| [BGS-TRACE-198](../mathematics/fixed-map/lifted_transfer_lineF.md) | proved | `BGS-TRACE-197` | None registered | 19 |
| [BGS-TRACE-199](../mathematics/fixed-map/lifted_transfer_lineF.md) | proved | `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-197`, `BGS-TRACE-198` | None registered | 8 |
| [BGS-TRACE-200](../mathematics/fixed-map/lifted_transfer_lineF.md) | proved | `BGS-TRACE-193`, `BGS-TRACE-199` | None registered | 0 |
| [BGS-TRACE-201](../mathematics/fixed-map/lifted_transfer_lineF.md) | proved | `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-197`, `BGS-TRACE-198` | None registered | 0 |
| [BGS-TRACE-202](../mathematics/fixed-map/lifted_transfer_lineF.md) | open | `BGS-TRACE-197` | None registered | 0 |
| [BGS-TRACE-203](../mathematics/fixed-map/resonance_classification_lineG.md) | proved | `BGS-TRACE-183`, `BGS-TRACE-184`, `BGS-TRACE-194` | None registered | 9 |
| [BGS-TRACE-204](../mathematics/fixed-map/resonance_classification_lineG.md) | proved | `BGS-TRACE-203`, `BGS-TRACE-212` | None registered | 1 |
| [BGS-TRACE-205](../mathematics/fixed-map/resonance_classification_lineG.md) | open | `BGS-TRACE-203`, `BGS-TRACE-204` | None registered | 1 |
| [BGS-TRACE-206](../mathematics/fixed-map/resonance_classification_lineG.md) | open | `BGS-TRACE-179`, `BGS-TRACE-205` | None registered | 20 |
| [BGS-TRACE-207](../mathematics/fixed-map/lineH_49state_certificate.md) | proved | `BGS-TRACE-194`, `BGS-TRACE-197` | None registered | 3 |
| [BGS-TRACE-208](../mathematics/fixed-map/lineH_49state_certificate.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-207` | None registered | 1 |
| [BGS-TRACE-209](../mathematics/fixed-map/lineH_49state_certificate.md) | proved | `BGS-TRACE-165`, `BGS-TRACE-170`, `BGS-TRACE-207`, `BGS-TRACE-208` | None registered | 2 |
| [BGS-TRACE-210](../mathematics/fixed-map/derandomized_fixed_kick.md) | open | `BGS-TRACE-170`, `BGS-TRACE-177`, `BGS-TRACE-209` | None registered | 1 |
| [BGS-TRACE-211](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-212](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | `BGS-TRACE-183` | None registered | 15 |
| [BGS-TRACE-213](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | `BGS-TRACE-206` | None registered | 13 |
| [BGS-TRACE-214](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-215](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-203`, `BGS-TRACE-212`, `BGS-TRACE-216` | `EXT-RS-1962` | 1 |
| [BGS-TRACE-216](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | `BGS-TRACE-203` | None registered | 7 |
| [BGS-TRACE-217](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | `BGS-TRACE-183`, `BGS-TRACE-184`, `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-215`, `BGS-TRACE-216` | None registered | 0 |
| [BGS-TRACE-218](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-219](../mathematics/fixed-map/lineI_rprime_reduction.md) | proved | None registered | `EXT-BHV-2001`, `EXT-CARMICHAEL-1913` | 0 |
| [BGS-TRACE-220](../mathematics/fixed-map/lineI_rprime_reduction.md) | open | `BGS-TRACE-206`, `BGS-TRACE-213` | None registered | 0 |
| [BGS-TRACE-221](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-203`, `BGS-TRACE-212`, `BGS-TRACE-216`, `BGS-TRACE-222` | None registered | 7 |
| [BGS-TRACE-222](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-203`, `BGS-TRACE-216` | None registered | 5 |
| [BGS-TRACE-223](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-198`, `BGS-TRACE-203`, `BGS-TRACE-216`, `BGS-TRACE-222` | None registered | 5 |
| [BGS-TRACE-224](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-225](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-206`, `BGS-TRACE-212`, `BGS-TRACE-213`, `BGS-TRACE-216`, `BGS-TRACE-221`, `BGS-TRACE-222`, `BGS-TRACE-223`, `BGS-TRACE-224` | None registered | 12 |
| [BGS-TRACE-226](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-203`, `BGS-TRACE-207` | None registered | 14 |
| [BGS-TRACE-227](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-212`, `BGS-TRACE-225`, `BGS-TRACE-226`, `BGS-TRACE-228` | None registered | 12 |
| [BGS-TRACE-228](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-212` | None registered | 15 |
| [BGS-TRACE-229](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | `BGS-TRACE-212` | None registered | 11 |
| [BGS-TRACE-230](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | proved | None registered | None registered | 14 |
| [BGS-TRACE-231](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | conditional | `BGS-TRACE-206`, `BGS-TRACE-212`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-230`, `BGS-TRACE-232`, `BGS-TRACE-235` | `EXT-DAVENPORT-1980`, `EXT-VINOGRADOV-1937`, `EXT-WEYL-1916` | 2 |
| [BGS-TRACE-232](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | open | `BGS-TRACE-206`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-228` | None registered | 2 |
| [BGS-TRACE-233](../mathematics/fixed-map/lineJ_d7_twisted_coefficient.md) | open | `BGS-TRACE-223` | None registered | 0 |
| [BGS-TRACE-234](../mathematics/fixed-map/lineK_harg_removal.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-235](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-223`, `BGS-TRACE-225`, `BGS-TRACE-234` | `EXT-DAVENPORT-1980`, `EXT-DIRICHLET-1837`, `EXT-VINOGRADOV-1937`, `EXT-WEYL-1916` | 9 |
| [BGS-TRACE-236](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-225`, `BGS-TRACE-227`, `BGS-TRACE-231`, `BGS-TRACE-235` | None registered | 1 |
| [BGS-TRACE-237](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-212`, `BGS-TRACE-226`, `BGS-TRACE-229` | None registered | 7 |
| [BGS-TRACE-238](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-206`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-230` | None registered | 13 |
| [BGS-TRACE-239](../mathematics/fixed-map/lineK_harg_removal.md) | open | `BGS-TRACE-235`, `BGS-TRACE-238` | None registered | 1 |
| [BGS-TRACE-240](../mathematics/fixed-map/lineK_harg_removal.md) | conditional | `BGS-TRACE-231`, `BGS-TRACE-232`, `BGS-TRACE-235`, `BGS-TRACE-236`, `BGS-TRACE-237`, `BGS-TRACE-238`, `BGS-TRACE-239` | None registered | 0 |
| [BGS-TRACE-241](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-230` | `EXT-WEIL-1948` | 6 |
| [BGS-TRACE-242](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-221`, `BGS-TRACE-226` | None registered | 5 |
| [BGS-TRACE-243](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-221`, `BGS-TRACE-226`, `BGS-TRACE-241` | None registered | 8 |
| [BGS-TRACE-244](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-221`, `BGS-TRACE-226`, `BGS-TRACE-243`, `BGS-TRACE-249`, `BGS-TRACE-250`, `BGS-TRACE-251` | None registered | 4 |
| [BGS-TRACE-245](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-212`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-229`, `BGS-TRACE-235`, `BGS-TRACE-238`, `BGS-TRACE-241`, `BGS-TRACE-242`, `BGS-TRACE-243`, `BGS-TRACE-244`, `BGS-TRACE-250`, `BGS-TRACE-251`, `BGS-TRACE-252` | None registered | 7 |
| [BGS-TRACE-246](../mathematics/fixed-map/lineK_harg_removal.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-212`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-235`, `BGS-TRACE-237`, `BGS-TRACE-238`, `BGS-TRACE-241`, `BGS-TRACE-242`, `BGS-TRACE-244`, `BGS-TRACE-245`, `BGS-TRACE-252`, `BGS-TRACE-283` | None registered | 5 |
| [BGS-TRACE-247](../mathematics/fixed-map/lineK_harg_removal.md) | open | `BGS-TRACE-243`, `BGS-TRACE-244` | None registered | 0 |
| [BGS-TRACE-248](../mathematics/fixed-map/lineL_op_open_range.md) | proved | None registered | None registered | 6 |
| [BGS-TRACE-249](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-221`, `BGS-TRACE-226` | None registered | 5 |
| [BGS-TRACE-250](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-243`, `BGS-TRACE-248`, `BGS-TRACE-249` | None registered | 10 |
| [BGS-TRACE-251](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-248`, `BGS-TRACE-250` | None registered | 6 |
| [BGS-TRACE-252](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-243`, `BGS-TRACE-250`, `BGS-TRACE-251` | None registered | 9 |
| [BGS-TRACE-253](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-238`, `BGS-TRACE-252` | None registered | 2 |
| [BGS-TRACE-254](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-212`, `BGS-TRACE-248` | None registered | 2 |
| [BGS-TRACE-255](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-237` | None registered | 8 |
| [BGS-TRACE-256](../mathematics/fixed-map/lineL_op_open_range.md) | open | `BGS-TRACE-237`, `BGS-TRACE-255` | None registered | 0 |
| [BGS-TRACE-257](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-212`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-235`, `BGS-TRACE-237`, `BGS-TRACE-238`, `BGS-TRACE-241`, `BGS-TRACE-245`, `BGS-TRACE-255` | None registered | 0 |
| [BGS-TRACE-258](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-246`, `BGS-TRACE-251`, `BGS-TRACE-252`, `BGS-TRACE-283` | None registered | 0 |
| [BGS-TRACE-259](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-254`, `BGS-TRACE-255` | None registered | 2 |
| [BGS-TRACE-260](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-250`, `BGS-TRACE-259` | None registered | 0 |
| [BGS-TRACE-261](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-230`, `BGS-TRACE-248`, `BGS-TRACE-259` | None registered | 1 |
| [BGS-TRACE-262](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-238`, `BGS-TRACE-252`, `BGS-TRACE-253`, `BGS-TRACE-261` | None registered | 0 |
| [BGS-TRACE-263](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-212`, `BGS-TRACE-254` | None registered | 2 |
| [BGS-TRACE-264](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-238`, `BGS-TRACE-255`, `BGS-TRACE-263` | None registered | 1 |
| [BGS-TRACE-265](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-230`, `BGS-TRACE-263`, `BGS-TRACE-264` | None registered | 4 |
| [BGS-TRACE-266](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-203`, `BGS-TRACE-206`, `BGS-TRACE-216`, `BGS-TRACE-230`, `BGS-TRACE-277` | None registered | 2 |
| [BGS-TRACE-267](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-243`, `BGS-TRACE-255` | None registered | 0 |
| [BGS-TRACE-268](../mathematics/fixed-map/lineL_op_open_range.md) | proved | `BGS-TRACE-255` | None registered | 0 |
| [BGS-TRACE-269](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-230` | None registered | 1 |
| [BGS-TRACE-270](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-225`, `BGS-TRACE-227`, `BGS-TRACE-235` | None registered | 0 |
| [BGS-TRACE-271](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-225`, `BGS-TRACE-228`, `BGS-TRACE-230`, `BGS-TRACE-238`, `BGS-TRACE-246`, `BGS-TRACE-269`, `BGS-TRACE-273` | None registered | 3 |
| [BGS-TRACE-272](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-206` | None registered | 0 |
| [BGS-TRACE-273](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-206` | None registered | 7 |
| [BGS-TRACE-274](../mathematics/fixed-map/lineMN_conductor_structure.md) | open | `BGS-TRACE-206`, `BGS-TRACE-238` | None registered | 0 |
| [BGS-TRACE-275](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-237`, `BGS-TRACE-238` | None registered | 1 |
| [BGS-TRACE-276](../mathematics/fixed-map/lineMN_conductor_structure.md) | open | `BGS-TRACE-206`, `BGS-TRACE-221`, `BGS-TRACE-222`, `BGS-TRACE-228`, `BGS-TRACE-229`, `BGS-TRACE-293` | None registered | 0 |
| [BGS-TRACE-277](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-230` | None registered | 6 |
| [BGS-TRACE-278](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-230`, `BGS-TRACE-241`, `BGS-TRACE-243`, `BGS-TRACE-245`, `BGS-TRACE-250`, `BGS-TRACE-252` | None registered | 4 |
| [BGS-TRACE-279](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-230`, `BGS-TRACE-278` | `EXT-CP-2011`, `EXT-OSV-2023`, `EXT-OSV-2024` | 1 |
| [BGS-TRACE-280](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-245`, `BGS-TRACE-252`, `BGS-TRACE-278`, `BGS-TRACE-279` | `EXT-CP-2011`, `EXT-OSV-2023`, `EXT-OSV-2024` | 1 |
| [BGS-TRACE-281](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-230`, `BGS-TRACE-245`, `BGS-TRACE-278` | `EXT-BOURGAIN-2005` | 1 |
| [BGS-TRACE-282](../mathematics/fixed-map/lineMN_conductor_structure.md) | open | `BGS-TRACE-278` | None registered | 1 |
| [BGS-TRACE-283](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-230`, `BGS-TRACE-243`, `BGS-TRACE-250`, `BGS-TRACE-251`, `BGS-TRACE-252`, `BGS-TRACE-277` | None registered | 3 |
| [BGS-TRACE-284](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-246`, `BGS-TRACE-271`, `BGS-TRACE-283` | None registered | 0 |
| [BGS-TRACE-285](../mathematics/fixed-map/lineMN_conductor_structure.md) | proved | `BGS-TRACE-266`, `BGS-TRACE-277` | None registered | 2 |
| [BGS-TRACE-286](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-197`, `BGS-TRACE-198`, `BGS-TRACE-212`, `BGS-TRACE-213`, `BGS-TRACE-225`, `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-229`, `BGS-TRACE-235`, `BGS-TRACE-237`, `BGS-TRACE-238`, `BGS-TRACE-241`, `BGS-TRACE-242`, `BGS-TRACE-245`, `BGS-TRACE-246`, `BGS-TRACE-253` | None registered | 0 |
| [BGS-TRACE-287](../mathematics/fixed-map/lineN2N4_inherited_level.md) | open | `BGS-TRACE-228`, `BGS-TRACE-229`, `BGS-TRACE-242`, `BGS-TRACE-245`, `BGS-TRACE-246` | None registered | 0 |
| [BGS-TRACE-288](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-228`, `BGS-TRACE-229`, `BGS-TRACE-266`, `BGS-TRACE-277`, `BGS-TRACE-285` | None registered | 2 |
| [BGS-TRACE-289](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-242`, `BGS-TRACE-248`, `BGS-TRACE-249`, `BGS-TRACE-250`, `BGS-TRACE-288` | None registered | 2 |
| [BGS-TRACE-290](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-248`, `BGS-TRACE-249`, `BGS-TRACE-250` | None registered | 1 |
| [BGS-TRACE-291](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-230`, `BGS-TRACE-277` | None registered | 2 |
| [BGS-TRACE-292](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-229`, `BGS-TRACE-255`, `BGS-TRACE-291` | None registered | 1 |
| [BGS-TRACE-293](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-228`, `BGS-TRACE-229` | None registered | 1 |
| [BGS-TRACE-294](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-249`, `BGS-TRACE-250` | None registered | 2 |
| [BGS-TRACE-295](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-222`, `BGS-TRACE-226` | None registered | 1 |
| [BGS-TRACE-296](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-228`, `BGS-TRACE-229`, `BGS-TRACE-288`, `BGS-TRACE-289`, `BGS-TRACE-290`, `BGS-TRACE-294`, `BGS-TRACE-295` | None registered | 4 |
| [BGS-TRACE-297](../mathematics/fixed-map/lineN2N4_inherited_level.md) | proved | `BGS-TRACE-197` | None registered | 1 |
| [BGS-TRACE-298](../mathematics/fixed-map/lineN2N4_inherited_level.md) | open | `BGS-TRACE-255`, `BGS-TRACE-291`, `BGS-TRACE-292`, `BGS-TRACE-297` | None registered | 0 |
| [BGS-TRACE-299](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | conditional | `BGS-TRACE-206`, `BGS-TRACE-210`, `BGS-TRACE-213`, `BGS-TRACE-227`, `BGS-TRACE-271`, `BGS-TRACE-273`, `BGS-TRACE-296`, `BGS-TRACE-300`, `BGS-TRACE-301`, `BGS-TRACE-302`, `BGS-TRACE-303`, `BGS-TRACE-304`, `BGS-TRACE-305`, `BGS-TRACE-306`, `BGS-TRACE-307`, `BGS-TRACE-308`, `BGS-TRACE-309`, `BGS-TRACE-310`, `BGS-TRACE-311`, `BGS-TRACE-312`, `BGS-TRACE-313`, `BGS-TRACE-314`, `BGS-TRACE-315`, `BGS-TRACE-317`, `BGS-TRACE-318`, `BGS-TRACE-319`, `BGS-TRACE-320`, `BGS-TRACE-321`, `BGS-TRACE-322`, `BGS-TRACE-323`, `BGS-TRACE-324` | None registered | 0 |
| [BGS-TRACE-300](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-309`, `BGS-TRACE-312` | None registered | 3 |
| [BGS-TRACE-301](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-300`, `BGS-TRACE-307`, `BGS-TRACE-321` | None registered | 1 |
| [BGS-TRACE-302](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-307`, `BGS-TRACE-322`, `BGS-TRACE-326`, `BGS-TRACE-327`, `BGS-TRACE-328` | None registered | 1 |
| [BGS-TRACE-303](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-313`, `BGS-TRACE-319`, `BGS-TRACE-320` | None registered | 2 |
| [BGS-TRACE-304](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-296`, `BGS-TRACE-315` | None registered | 2 |
| [BGS-TRACE-305](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-223`, `BGS-TRACE-227`, `BGS-TRACE-238`, `BGS-TRACE-244`, `BGS-TRACE-251`, `BGS-TRACE-252`, `BGS-TRACE-265`, `BGS-TRACE-273`, `BGS-TRACE-275`, `BGS-TRACE-280`, `BGS-TRACE-281`, `BGS-TRACE-282`, `BGS-TRACE-317` | None registered | 3 |
| [BGS-TRACE-306](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-300`, `BGS-TRACE-308`, `BGS-TRACE-320` | None registered | 2 |
| [BGS-TRACE-307](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-309`, `BGS-TRACE-311` | None registered | 10 |
| [BGS-TRACE-308](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-309` | None registered | 2 |
| [BGS-TRACE-309](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-213`, `BGS-TRACE-313` | None registered | 9 |
| [BGS-TRACE-310](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-309` | None registered | 3 |
| [BGS-TRACE-311](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-309` | None registered | 8 |
| [BGS-TRACE-312](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-309` | None registered | 5 |
| [BGS-TRACE-313](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-229`, `BGS-TRACE-285` | None registered | 5 |
| [BGS-TRACE-314](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-226`, `BGS-TRACE-227`, `BGS-TRACE-228`, `BGS-TRACE-229` | None registered | 1 |
| [BGS-TRACE-315](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-265`, `BGS-TRACE-277` | None registered | 3 |
| [BGS-TRACE-316](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-315` | None registered | 0 |
| [BGS-TRACE-317](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-206`, `BGS-TRACE-213`, `BGS-TRACE-273` | None registered | 2 |
| [BGS-TRACE-318](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-307`, `BGS-TRACE-310` | None registered | 2 |
| [BGS-TRACE-319](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-313` | None registered | 3 |
| [BGS-TRACE-320](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | verification-pending | `BGS-TRACE-296`, `BGS-TRACE-319` | None registered | 3 |
| [BGS-TRACE-321](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-307`, `BGS-TRACE-309` | None registered | 4 |
| [BGS-TRACE-322](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-307`, `BGS-TRACE-335` | None registered | 3 |
| [BGS-TRACE-323](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-311` | None registered | 4 |
| [BGS-TRACE-324](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | verification-pending | `BGS-TRACE-198`, `BGS-TRACE-199`, `BGS-TRACE-313` | None registered | 1 |
| [BGS-TRACE-325](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | conditional | `BGS-TRACE-206`, `BGS-TRACE-213`, `BGS-TRACE-271`, `BGS-TRACE-273`, `BGS-TRACE-303`, `BGS-TRACE-304`, `BGS-TRACE-305`, `BGS-TRACE-306`, `BGS-TRACE-307`, `BGS-TRACE-326`, `BGS-TRACE-332`, `BGS-TRACE-333`, `BGS-TRACE-336` | None registered | 1 |
| [BGS-TRACE-326](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-307`, `BGS-TRACE-311`, `BGS-TRACE-322`, `BGS-TRACE-323`, `BGS-TRACE-327`, `BGS-TRACE-328`, `BGS-TRACE-335` | None registered | 4 |
| [BGS-TRACE-327](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-323`, `BGS-TRACE-328`, `BGS-TRACE-335` | None registered | 2 |
| [BGS-TRACE-328](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-310`, `BGS-TRACE-311` | None registered | 3 |
| [BGS-TRACE-329](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-311`, `BGS-TRACE-312` | None registered | 0 |
| [BGS-TRACE-330](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-312` | None registered | 1 |
| [BGS-TRACE-331](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-307`, `BGS-TRACE-311`, `BGS-TRACE-321` | None registered | 2 |
| [BGS-TRACE-332](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | conditional | `BGS-TRACE-321`, `BGS-TRACE-326`, `BGS-TRACE-331`, `BGS-TRACE-336` | None registered | 3 |
| [BGS-TRACE-333](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | conditional | `BGS-TRACE-318`, `BGS-TRACE-326`, `BGS-TRACE-332`, `BGS-TRACE-336` | None registered | 3 |
| [BGS-TRACE-335](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | proved | `BGS-TRACE-198`, `BGS-TRACE-307`, `BGS-TRACE-311`, `BGS-TRACE-323` | None registered | 3 |
| [BGS-TRACE-336](../mathematics/fixed-map/lineN5N18_gas_conditional.md) | open | `BGS-TRACE-309`, `BGS-TRACE-312`, `BGS-TRACE-330`, `BGS-TRACE-331` | None registered | 4 |
| [BGS-TRACE-337](../mathematics/fixed-map/lineN_span_theorem.md) | proved | None registered | None registered | 4 |
| [BGS-TRACE-338](../mathematics/fixed-map/lineN_span_theorem.md) | proved | `BGS-TRACE-337` | None registered | 0 |
| [BGS-TRACE-339](../mathematics/fixed-map/lineN_span_theorem.md) | proved | `BGS-TRACE-337` | None registered | 0 |
| [BGS-TRACE-340](../mathematics/fixed-map/lineN_span_theorem.md) | conditional | `BGS-TRACE-332`, `BGS-TRACE-337` | `EXT-UELTSCHI-2004-KP` | 1 |
| [BGS-TRACE-341](../mathematics/fixed-map/lineN_span_theorem.md) | conditional | `BGS-TRACE-333`, `BGS-TRACE-336`, `BGS-TRACE-337`, `BGS-TRACE-340` | None registered | 0 |
| [BGS-TRACE-342](../computations/verification/h6_p0/REPORT_P4_v2.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-343](../computations/verification/h6_p0/REPORT_P4_v2.md) | conditional | `BGS-TRACE-289`, `BGS-TRACE-294`, `BGS-TRACE-296`, `BGS-TRACE-342` | None registered | 0 |
| [BGS-TRACE-344](../computations/verification/h7_scope/REPORT_H7_SCOPE.md) | proved | `BGS-TRACE-265` | None registered | 1 |
| [BGS-TRACE-345](../computations/verification/h7_scope/REPORT_H7_SCOPE.md) | proved | `BGS-TRACE-265`, `BGS-TRACE-273`, `BGS-TRACE-344` | None registered | 2 |
| [BGS-TRACE-346](../computations/verification/h7_scope/REPORT_H7_SCOPE.md) | proved | `BGS-TRACE-221`, `BGS-TRACE-223`, `BGS-TRACE-273`, `BGS-TRACE-345` | None registered | 1 |
| [BGS-TRACE-347](../computations/verification/h7_scope/REPORT_H7_SCOPE.md) | proved | `BGS-TRACE-305`, `BGS-TRACE-325`, `BGS-TRACE-345`, `BGS-TRACE-346` | None registered | 0 |
| [BGS-TRACE-348](../computations/verification/h5_ceiling/REPORT_H5_CEILING.md) | proved | None registered | None registered | 2 |
| [BGS-TRACE-349](../computations/verification/h5_ceiling/REPORT_H5_CEILING.md) | proved | `BGS-TRACE-348` | None registered | 0 |
| [BGS-TRACE-350](../computations/verification/h5_ceiling/REPORT_H5_CEILING.md) | proved | `BGS-TRACE-348` | None registered | 0 |
| [BGS-TRACE-351](../computations/verification/h5_ceiling/REPORT_H5_CEILING.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-352](../computations/verification/lemma_s/REPORT_LEMMA_S.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-353](../computations/verification/lemma_s/REPORT_LEMMA_S.md) | proved | `BGS-TRACE-352` | None registered | 0 |
| [BGS-TRACE-354](../computations/verification/lemma_s/REPORT_LEMMA_S.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-355](../computations/verification/lemma_s/REPORT_LEMMA_S.md) | conditional | `BGS-TRACE-333`, `BGS-TRACE-342` | None registered | 0 |
| [BGS-TRACE-356](../mathematics/fixed-map/archive_continuation/alignment/README.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-113` | None registered | 1 |
| [BGS-TRACE-357](../mathematics/fixed-map/archive_continuation/histories/README.md) | proved | `BGS-FM-001` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-358](../mathematics/fixed-map/archive_continuation/torsion_transport/README.md) | proved | `BGS-FM-001` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-359](../mathematics/fixed-map/archive_continuation/relation_rank/README.md) | proved | `BGS-FM-001` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-360](../mathematics/fixed-map/archive_continuation/exact_splitting/README.md) | proved | `BGS-FM-001` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-361](../mathematics/fixed-map/archive_continuation/effective_gaps/README.md) | proved | `BGS-FM-001`, `BGS-TRACE-360` | `EXT-HUANG-SERT-2022` | 0 |
| [BGS-TRACE-362](../mathematics/fixed-map/archive_continuation/pell/README.md) | proved | `BGS-FM-001` | None registered | 0 |
| [BGS-TRACE-363](../mathematics/fixed-map/archive_continuation/pell/README.md) | proved | `BGS-FM-001`, `BGS-TRACE-113` | None registered | 0 |
| [BGS-TRACE-364](../mathematics/fixed-map/archive_continuation/resolution_precision/README.md) | proved | `BGS-TRACE-115` | None registered | 2 |
| [BGS-TRACE-365](../mathematics/fixed-map/archive_continuation/pair_implications/README.md) | proved | `BGS-RES-006`, `BGS-TRACE-003` | None registered | 4 |
| [BGS-TRACE-366](../mathematics/trace-bridge/sparse_factorial_weight_transfer.md) | proved | `BGS-TRACE-017` | None registered | 1 |
| [BGS-TRACE-367](../mathematics/fixed-map/pinned_abel_second_order.md) | proved | `BGS-FM-002`, `BGS-TRACE-106`, `BGS-TRACE-111` | None registered | 2 |
| [BGS-TRACE-368](../mathematics/fixed-map/pinned_abel_crossover.md) | proved | `BGS-FM-002`, `BGS-TRACE-367` | None registered | 2 |
| [BGS-TRACE-369](../mathematics/fixed-map/primitive_edge_normalization.md) | proved | `BGS-FM-001` | None registered | 8 |
| [BGS-TRACE-370](../mathematics/fixed-map/all_cat_edge_pressure_roughness.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-371](../mathematics/fixed-map/primitive_edge_area_category_dichotomy.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-369`, `BGS-TRACE-370` | None registered | 1 |
| [BGS-TRACE-372](../mathematics/fixed-map/marked_energy_finite_all_time.md) | proved | `BGS-TRACE-369` | None registered | 5 |
| [BGS-TRACE-373](../mathematics/fixed-map/marked_uniform_readout_and_rounding_barrier.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-374](../mathematics/fixed-map/marked_sparse_heisenberg_quantum_rate.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-369`, `BGS-TRACE-371` | None registered | 11 |
| [BGS-TRACE-375](../mathematics/fixed-map/marked_long_window_plateau.md) | proved | `BGS-FM-007`, `BGS-FM-008`, `BGS-FM-011`, `BGS-TRACE-366`, `BGS-TRACE-372`, `BGS-TRACE-374` | None registered | 0 |
| [BGS-TRACE-376](../mathematics/fixed-map/pell_physical_gap_plateau.md) | proved | `BGS-FM-001`, `BGS-TRACE-367` | None registered | 5 |
| [BGS-TRACE-377](../mathematics/fixed-map/pell_matched_palm_crossover.md) | proved | `BGS-FM-002`, `BGS-TRACE-368` | None registered | 1 |
| [BGS-TRACE-378](../mathematics/fixed-map/frozen_projective_kronecker.md) | proved | `BGS-FM-008` | `EXT-MILNE-2008` | 3 |
| [BGS-TRACE-379](../mathematics/fixed-map/pell_centered_mark_contact.md) | proved | `BGS-FM-001`, `BGS-TRACE-125`, `BGS-TRACE-369`, `BGS-TRACE-372` | None registered | 2 |
| [BGS-TRACE-380](../mathematics/fixed-map/pell_uniform_heisenberg_susceptibility.md) | proved | `BGS-TRACE-125`, `BGS-TRACE-369`, `BGS-TRACE-372`, `BGS-TRACE-379` | None registered | 2 |
| [BGS-TRACE-381](../mathematics/fixed-map/sharp_finite_form_factor_recovery.md) | proved | None registered | `EXT-EISENBUD-HARRIS-SCHEMES`, `EXT-STACKS-01WN` | 1 |
| [BGS-TRACE-382](../mathematics/fixed-map/frozen_transcendence_rank_transfer.md) | proved | `BGS-FM-008`, `BGS-FM-011`, `BGS-TRACE-378`, `BGS-TRACE-381` | None registered | 4 |
| [BGS-TRACE-383](../mathematics/fixed-map/frozen_heisenberg_polynomial_rigidity.md) | proved | `BGS-FM-008` | None registered | 1 |
| [BGS-TRACE-384](../mathematics/fixed-map/pell_resolved_trace_energy.md) | proved | `BGS-TRACE-368`, `BGS-TRACE-376`, `BGS-TRACE-377` | None registered | 2 |
| [BGS-TRACE-385](../mathematics/fixed-map/consecutive_form_factor_heights.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-386](../mathematics/fixed-map/frozen_unique_intensity_readout.md) | proved | `BGS-TRACE-382` | None registered | 2 |
| [BGS-TRACE-387](../mathematics/fixed-map/pell_strict_boundary_signs.md) | proved | `BGS-TRACE-125`, `BGS-TRACE-372`, `BGS-TRACE-380` | None registered | 0 |
| [BGS-TRACE-388](../mathematics/fixed-map/marked_return_intensity_rigidity.md) | proved | `BGS-TRACE-125`, `BGS-TRACE-372`, `BGS-TRACE-379` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-389](../mathematics/fixed-map/optimal_bounded_trace_revival_witness.md) | proved | `BGS-TRACE-384` | `EXT-DLMF-BESSEL-TAIL`, `EXT-DYDA-2012` | 1 |
| [BGS-TRACE-390](../mathematics/fixed-map/coherent_bragg_capacity.md) | proved | `BGS-TRACE-389` | `EXT-BJORKLUND-BYLEHN-2026` | 4 |
| [BGS-TRACE-391](../mathematics/fixed-map/coherent_bragg_attainment.md) | proved | `BGS-TRACE-390` | None registered | 2 |
| [BGS-TRACE-392](../mathematics/fixed-map/coherent_bragg_zero_frequency.md) | proved | `BGS-TRACE-391` | None registered | 1 |
| [BGS-TRACE-393](../mathematics/fixed-map/physical_edge_operator_thermodynamics.md) | proved | `BGS-TRACE-369`, `BGS-TRACE-374` | `EXT-COELHO-PARRY-1990`, `EXT-PP-1990` | 9 |
| [BGS-TRACE-394](../mathematics/fixed-map/physical_edge_joint_law.md) | proved | `BGS-TRACE-393` | `EXT-KACHKOVSKIY-SAFAROV-2015`, `EXT-PP-1990` | 7 |
| [BGS-TRACE-395](../mathematics/fixed-map/physical_edge_sine_variance.md) | proved | `BGS-TRACE-369`, `BGS-TRACE-394` | None registered | 7 |
| [BGS-TRACE-396](../mathematics/fixed-map/coherent_joint_origin_realization.md) | proved | `BGS-TRACE-390`, `BGS-TRACE-391`, `BGS-TRACE-392` | None registered | 3 |
| [BGS-TRACE-397](../mathematics/fixed-map/mixed_frequency_static_transport.md) | proved | `BGS-TRACE-396` | None registered | 0 |
| [BGS-TRACE-398](../mathematics/fixed-map/physical_edge_entire_covariance.md) | proved | `BGS-TRACE-394`, `BGS-TRACE-395` | None registered | 4 |
| [BGS-TRACE-399](../mathematics/fixed-map/physical_edge_phase_localization.md) | proved | `BGS-TRACE-374`, `BGS-TRACE-393` | `EXT-CHOI-2000-SELBERG-WINDOW` | 6 |
| [BGS-TRACE-400](../mathematics/fixed-map/physical_edge_phase_boundary.md) | proved | `BGS-TRACE-399` | None registered | 2 |
| [BGS-TRACE-401](../mathematics/fixed-map/physical_edge_compression_crossover_law.md) | proved | `BGS-TRACE-393`, `BGS-TRACE-399`, `BGS-TRACE-400` | `EXT-MELBOURNE-NICOL-2006` | 0 |
| [BGS-TRACE-402](../mathematics/fixed-map/toral_quadratic_filter_rationality.md) | proved | `BGS-TRACE-398` | None registered | 1 |
| [BGS-TRACE-403](../mathematics/fixed-map/toral_all_degree_filter_rationality.md) | proved | `BGS-TRACE-402` | None registered | 1 |
| [BGS-TRACE-404](../mathematics/fixed-map/toral_connected_filter_cumulants.md) | proved | `BGS-TRACE-403` | None registered | 2 |
| [BGS-TRACE-405](../mathematics/fixed-map/toral_quadratic_catalan_cumulants.md) | proved | `BGS-TRACE-404` | None registered | 0 |
| [BGS-TRACE-406](../mathematics/fixed-map/physical_edge_local_limit_and_skew.md) | proved | `BGS-TRACE-394`, `BGS-TRACE-395`, `BGS-TRACE-398`, `BGS-TRACE-399` | `EXT-ADLER-1996`, `EXT-BOWEN-1970`, `EXT-KALININ-2011` | 6 |
| [BGS-TRACE-407](../mathematics/fixed-map/physical_edge_phase_dirichlet_form.md) | proved | `BGS-TRACE-400` | None registered | 0 |
| [BGS-TRACE-408](../mathematics/fixed-map/physical_edge_cumulant_hierarchy.md) | proved | `BGS-TRACE-395`, `BGS-TRACE-398`, `BGS-TRACE-404`, `BGS-TRACE-406` | None registered | 3 |
| [BGS-TRACE-409](../mathematics/fixed-map/physical_edge_scalar_quantile.md) | proved | `BGS-TRACE-394`, `BGS-TRACE-406`, `BGS-TRACE-408` | `EXT-FERNANDO-PENE-2022` | 1 |
| [BGS-TRACE-410](../mathematics/fixed-map/physical_long_time_signed_source_frame.md) | proved | `BGS-TRACE-374`, `BGS-TRACE-393`, `BGS-TRACE-398` | None registered | 5 |
| [BGS-TRACE-411](../mathematics/fixed-map/full_weyl_word_rounding_and_resolution.md) | proved | `BGS-TRACE-410` | None registered | 4 |
| [BGS-TRACE-412](../mathematics/fixed-map/physical_edge_functional_calculus.md) | proved | `BGS-TRACE-374`, `BGS-TRACE-393`, `BGS-TRACE-408` | None registered | 3 |
| [BGS-TRACE-413](../mathematics/fixed-map/physical_edge_high_dimensional_joint_law.md) | proved | `BGS-TRACE-406`, `BGS-TRACE-412` | None registered | 0 |
| [BGS-TRACE-414](../mathematics/fixed-map/physical_edge_period_two_rank.md) | proved | `BGS-TRACE-409`, `BGS-TRACE-412` | None registered | 1 |
| [BGS-TRACE-415](../mathematics/fixed-map/factorial_pair_echo_transfer.md) | proved | `BGS-TRACE-411` | None registered | 1 |
| [BGS-TRACE-416](../mathematics/fixed-map/physical_parametric_eigenphase_transport.md) | proved | `BGS-TRACE-399`, `BGS-TRACE-415` | None registered | 22 |
| [BGS-TRACE-417](../mathematics/fixed-map/physical_edge_clock_capacity.md) | proved | `BGS-TRACE-412`, `BGS-TRACE-414` | `EXT-NAYAK-1999-RANDOM-ACCESS`, `EXT-WALTERS-1975-BERNOULLI` | 1 |
| [BGS-TRACE-418](../mathematics/fixed-map/physical_parametric_echo_brownian.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-376`, `BGS-TRACE-395`, `BGS-TRACE-406`, `BGS-TRACE-411`, `BGS-TRACE-416` | `EXT-MELBOURNE-NICOL-2006` | 8 |
| [BGS-TRACE-419](../mathematics/fixed-map/physical_parametric_echo_signed_skew.md) | proved | `BGS-TRACE-408`, `BGS-TRACE-418` | None registered | 0 |
| [BGS-TRACE-420](../mathematics/fixed-map/physical_parametric_eigenphase_path_tightness.md) | proved | `BGS-TRACE-416` | None registered | 5 |
| [BGS-TRACE-421](../mathematics/fixed-map/physical_parametric_eigenphase_continuity_equation.md) | proved | `BGS-TRACE-420` | None registered | 1 |
| [BGS-TRACE-422](../mathematics/fixed-map/physical_edge_predictive_gaussian_cutoff.md) | proved | `BGS-TRACE-393`, `BGS-TRACE-395`, `BGS-TRACE-417` | `EXT-MELBOURNE-NICOL-2006` | 5 |
| [BGS-TRACE-423](../mathematics/fixed-map/physical_edge_predictor_erasure_experiment.md) | proved | `BGS-TRACE-422` | None registered | 3 |
| [BGS-TRACE-424](../mathematics/fixed-map/physical_edge_actual_readout_no_go.md) | proved | `BGS-TRACE-422`, `BGS-TRACE-423` | None registered | 1 |
| [BGS-TRACE-425](../mathematics/fixed-map/physical_parametric_eigenstate_line_shape.md) | proved | `BGS-TRACE-399`, `BGS-TRACE-406`, `BGS-TRACE-418` | None registered | 5 |
| [BGS-TRACE-426](../mathematics/fixed-map/physical_parametric_local_density.md) | proved | `BGS-TRACE-425` | None registered | 1 |
| [BGS-TRACE-427](../mathematics/fixed-map/physical_relative_echo_late_blocks.md) | proved | `BGS-TRACE-410`, `BGS-TRACE-418`, `BGS-TRACE-425` | None registered | 1 |
| [BGS-TRACE-428](../mathematics/fixed-map/physical_mesoscopic_phase_velocity_current.md) | proved | `BGS-TRACE-399`, `BGS-TRACE-416`, `BGS-TRACE-420`, `BGS-TRACE-421` | None registered | 4 |
| [BGS-TRACE-429](../mathematics/fixed-map/physical_edge_predictive_erased_sector.md) | proved | `BGS-TRACE-422`, `BGS-TRACE-423` | None registered | 1 |
| [BGS-TRACE-430](../mathematics/fixed-map/physical_edge_predictive_fourier_norm_gap.md) | proved | `BGS-TRACE-424`, `BGS-TRACE-429` | None registered | 0 |
| [BGS-TRACE-431](../mathematics/fixed-map/physical_edge_shared_erasure_clock.md) | proved | `BGS-TRACE-422`, `BGS-TRACE-423` | None registered | 1 |
| [BGS-TRACE-432](../mathematics/fixed-map/physical_edge_copy_clock_complexity.md) | proved | `BGS-TRACE-422`, `BGS-TRACE-431` | None registered | 0 |
| [BGS-TRACE-433](../mathematics/fixed-map/physical_native_coordinate_single_state_bridge.md) | proved | `BGS-TRACE-410`, `BGS-TRACE-427` | None registered | 27 |
| [BGS-TRACE-434](../mathematics/fixed-map/physical_single_state_spectral_measure.md) | proved | `BGS-TRACE-425`, `BGS-TRACE-433` | None registered | 13 |
| [BGS-TRACE-435](../mathematics/fixed-map/physical_single_state_pair_readout.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-434` | None registered | 6 |
| [BGS-TRACE-436](../mathematics/fixed-map/physical_single_state_correlation_hierarchy.md) | proved | `BGS-TRACE-434`, `BGS-TRACE-435` | None registered | 0 |
| [BGS-TRACE-437](../mathematics/fixed-map/physical_native_time_band_concentration.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-435` | None registered | 6 |
| [BGS-TRACE-438](../mathematics/fixed-map/physical_single_state_gaussian_return_noise.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-435`, `BGS-TRACE-437` | None registered | 0 |
| [BGS-TRACE-439](../mathematics/fixed-map/physical_short_long_covariance_closure.md) | proved | `BGS-TRACE-410`, `BGS-TRACE-433`, `BGS-TRACE-435` | None registered | 2 |
| [BGS-TRACE-440](../mathematics/fixed-map/physical_native_band_exponential_tails.md) | proved | `BGS-TRACE-437` | `EXT-GROSS-1975-GAUSSIAN-LOGSOBOLEV` | 2 |
| [BGS-TRACE-441](../mathematics/fixed-map/native_band_flat_character_sharpness.md) | proved | `BGS-TRACE-440` | None registered | 0 |
| [BGS-TRACE-442](../mathematics/fixed-map/physical_native_finite_phase_masks.md) | proved | `BGS-TRACE-434`, `BGS-TRACE-437`, `BGS-TRACE-440` | None registered | 0 |
| [BGS-TRACE-443](../mathematics/fixed-map/physical_native_identified_path_kernel.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-439` | None registered | 15 |
| [BGS-TRACE-444](../mathematics/fixed-map/physical_native_polynomial_contact_suppression.md) | proved | `BGS-TRACE-439`, `BGS-TRACE-443` | None registered | 6 |
| [BGS-TRACE-445](../mathematics/fixed-map/physical_native_all_sliding_encounter_records.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-444` | None registered | 1 |
| [BGS-TRACE-446](../mathematics/fixed-map/physical_native_lacunary_encounter_islands.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-444` | None registered | 0 |
| [BGS-TRACE-447](../mathematics/fixed-map/physical_native_equal_occupation_ramp.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-443`, `BGS-TRACE-444` | None registered | 8 |
| [BGS-TRACE-448](../mathematics/fixed-map/physical_native_equal_occupation_reversal_crossover.md) | proved | `BGS-TRACE-447` | None registered | 1 |
| [BGS-TRACE-449](../mathematics/fixed-map/physical_native_weak_kick_signed_gauss_flats.md) | proved | `BGS-TRACE-448` | None registered | 0 |
| [BGS-TRACE-450](../mathematics/fixed-map/physical_native_balanced_trace_moments.md) | proved | `BGS-TRACE-447` | `EXT-BROOKS-1941-COLORING` | 7 |
| [BGS-TRACE-451](../mathematics/fixed-map/physical_native_first_unequal_shell.md) | proved | `BGS-TRACE-447`, `BGS-TRACE-450` | None registered | 5 |
| [BGS-TRACE-452](../mathematics/fixed-map/physical_native_all_fixed_multihole_derivative_norms.md) | proved | `BGS-TRACE-450` | None registered | 1 |
| [BGS-TRACE-453](../mathematics/fixed-map/physical_native_all_fixed_unequal_occupation_shells.md) | proved | `BGS-TRACE-451`, `BGS-TRACE-452` | None registered | 0 |
| [BGS-TRACE-454](../mathematics/fixed-map/physical_native_high_charge_fourier_power.md) | proved | `BGS-TRACE-450`, `BGS-TRACE-451` | None registered | 4 |
| [BGS-TRACE-455](../mathematics/fixed-map/physical_native_coordinate_monomial_rigidity.md) | proved | `BGS-FM-008` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-456](../mathematics/fixed-map/physical_native_prime_finite_phase_isospectral_rigidity.md) | proved | `BGS-TRACE-455` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-457](../mathematics/fixed-map/physical_native_algebraic_diagonal_trace_injectivity.md) | proved | `BGS-FM-005`, `BGS-FM-008` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-458](../mathematics/fixed-map/physical_native_even_charge_cancellation.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-450`, `BGS-TRACE-451` | None registered | 1 |
| [BGS-TRACE-459](../mathematics/fixed-map/physical_native_radial_parity_hessian.md) | proved | `BGS-TRACE-458` | None registered | 2 |
| [BGS-TRACE-460](../mathematics/fixed-map/physical_native_no_unit_charge.md) | proved | `BGS-TRACE-451`, `BGS-TRACE-459` | None registered | 2 |
| [BGS-TRACE-461](../mathematics/fixed-map/physical_native_prime_unit_charge_nonvanishing.md) | proved | `BGS-FM-008`, `BGS-TRACE-454`, `BGS-TRACE-455` | `EXT-POPESCU-2023` | 5 |
| [BGS-TRACE-462](../mathematics/fixed-map/physical_native_aggregate_unit_charge_residue.md) | proved | `BGS-TRACE-461` | `EXT-ZAGIER-1997` | 2 |
| [BGS-TRACE-463](../mathematics/fixed-map/physical_native_composite_unit_crt_residue.md) | proved | `BGS-TRACE-461`, `BGS-TRACE-462` | None registered | 1 |
| [BGS-TRACE-464](../mathematics/fixed-map/physical_native_half_filling_intensity.md) | proved | `BGS-TRACE-461` | None registered | 0 |
| [BGS-TRACE-465](../mathematics/fixed-map/physical_native_integral_gauss_clock.md) | proved | `BGS-TRACE-461`, `BGS-TRACE-462`, `BGS-TRACE-463` | None registered | 0 |
| [BGS-TRACE-466](../mathematics/fixed-map/maximal_simple_disjoint_phase_witness.md) | proved | `BGS-TRACE-450`, `BGS-TRACE-454` | None registered | 0 |
| [BGS-TRACE-467](../mathematics/fixed-map/physical_native_disjoint_renewal_bridge.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-447` | None registered | 6 |
| [BGS-TRACE-468](../mathematics/fixed-map/physical_native_two_particle_collision_pencil.md) | proved | `BGS-TRACE-467` | None registered | 3 |
| [BGS-TRACE-469](../mathematics/fixed-map/physical_native_charge_histogram_collapse.md) | proved | `BGS-TRACE-447`, `BGS-TRACE-450`, `BGS-TRACE-460`, `BGS-TRACE-467` | None registered | 6 |
| [BGS-TRACE-470](../mathematics/fixed-map/physical_native_common_dipole_ward_tail.md) | proved | `BGS-TRACE-461`, `BGS-TRACE-469` | None registered | 2 |
| [BGS-TRACE-471](../mathematics/fixed-map/physical_native_block_ward_pell_fibers.md) | proved | `BGS-TRACE-470` | None registered | 8 |
| [BGS-TRACE-472](../mathematics/fixed-map/physical_native_uniform_force_shadowing.md) | proved | `BGS-TRACE-471` | None registered | 7 |
| [BGS-TRACE-473](../mathematics/fixed-map/physical_native_negative_rotation_ward_ramp.md) | proved | `BGS-TRACE-451`, `BGS-TRACE-454`, `BGS-TRACE-470`, `BGS-TRACE-471` | None registered | 13 |
| [BGS-TRACE-474](../mathematics/fixed-map/physical_native_negative_unit_histogram_ward.md) | proved | `BGS-TRACE-469`, `BGS-TRACE-473` | None registered | 0 |
| [BGS-TRACE-475](../mathematics/fixed-map/physical_native_nonlinear_histogram_joint_saddle.md) | proved | `BGS-TRACE-450`, `BGS-TRACE-459`, `BGS-TRACE-469` | None registered | 3 |
| [BGS-TRACE-476](../mathematics/fixed-map/general_cat_exact_bin_ward_screening.md) | proved | `BGS-TRACE-471`, `BGS-TRACE-472` | None registered | 6 |
| [BGS-TRACE-477](../mathematics/fixed-map/physical_native_clean_partial_reorders.md) | proved | `BGS-TRACE-472`, `BGS-TRACE-473` | None registered | 0 |
| [BGS-TRACE-478](../mathematics/fixed-map/physical_native_bounded_integer_force_escape.md) | proved | `BGS-TRACE-471`, `BGS-TRACE-472` | None registered | 12 |
| [BGS-TRACE-479](../mathematics/fixed-map/physical_native_resolvent_transport_gap.md) | proved | `BGS-TRACE-447`, `BGS-TRACE-467`, `BGS-TRACE-468` | None registered | 2 |
| [BGS-TRACE-480](../mathematics/fixed-map/physical_native_resolvent_nonaccretivity.md) | proved | `BGS-TRACE-468`, `BGS-TRACE-479` | None registered | 0 |
| [BGS-TRACE-481](../mathematics/fixed-map/physical_native_forward_position_distortion_20261211.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-467`, `BGS-TRACE-468`, `BGS-TRACE-479` | None registered | 12 |
| [BGS-TRACE-482](../mathematics/fixed-map/physical_native_force_information_budget.md) | proved | `BGS-TRACE-471`, `BGS-TRACE-478` | None registered | 2 |
| [BGS-TRACE-483](../mathematics/fixed-map/physical_native_single_step_offset_entropy.md) | proved | `BGS-TRACE-478`, `BGS-TRACE-482` | None registered | 18 |
| [BGS-TRACE-484](../mathematics/fixed-map/physical_native_shadow_monodromy_gauge.md) | proved | `BGS-TRACE-471`, `BGS-TRACE-472`, `BGS-TRACE-476` | None registered | 7 |
| [BGS-TRACE-485](../mathematics/fixed-map/physical_native_nonliftable_shadow_suppression.md) | proved | `BGS-TRACE-472`, `BGS-TRACE-476`, `BGS-TRACE-484` | None registered | 4 |
| [BGS-TRACE-486](../mathematics/fixed-map/physical_native_coordinate_winding_shadow_bridge.md) | proved | `BGS-TRACE-472`, `BGS-TRACE-484`, `BGS-TRACE-485` | None registered | 3 |
| [BGS-TRACE-487](../mathematics/fixed-map/physical_native_second_clock_dimension_dephasing.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-481` | None registered | 6 |
| [BGS-TRACE-488](../mathematics/fixed-map/physical_native_forward_balanced_two_two_20261211.md) | proved | `BGS-TRACE-467`, `BGS-TRACE-481` | None registered | 1 |
| [BGS-TRACE-489](../mathematics/fixed-map/physical_native_forward_unbalanced_selection_20261211.md) | proved | `BGS-TRACE-467`, `BGS-TRACE-481`, `BGS-TRACE-488` | None registered | 0 |
| [BGS-TRACE-490](../mathematics/fixed-map/physical_native_mixed_clock_seam_ward.md) | proved | `BGS-TRACE-471`, `BGS-TRACE-472`, `BGS-TRACE-476` | None registered | 2 |
| [BGS-TRACE-491](../mathematics/fixed-map/explicit_probe_primitive_actions_20261211.md) | proved | `BGS-TRACE-455` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-492](../mathematics/fixed-map/explicit_probe_odd_trace_gaussian_20261211.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-491` | `EXT-FAURE-2007` | 2 |
| [BGS-TRACE-493](../mathematics/fixed-map/relative_primitive_actions_preserve_native_jets_20261211.md) | proved | `BGS-TRACE-491`, `BGS-TRACE-492` | None registered | 1 |
| [BGS-TRACE-494](../mathematics/fixed-map/explicit_probe_log_field_analytic_coupling_20261211.md) | proved | `BGS-TRACE-492`, `BGS-TRACE-493` | None registered | 0 |
| [BGS-TRACE-495](../mathematics/fixed-map/physical_native_anisotropic_force_floor.md) | proved | `BGS-TRACE-478`, `BGS-TRACE-482`, `BGS-TRACE-483` | None registered | 6 |
| [BGS-TRACE-496](../mathematics/fixed-map/physical_native_weyl_null_deck_class.md) | proved | `BGS-TRACE-471`, `BGS-TRACE-486`, `BGS-TRACE-495` | None registered | 15 |
| [BGS-TRACE-497](../mathematics/fixed-map/physical_native_shadow_code_pressure.md) | proved | `BGS-TRACE-484`, `BGS-TRACE-485`, `BGS-TRACE-486` | None registered | 2 |
| [BGS-TRACE-498](../mathematics/fixed-map/physical_native_mixed_dirichlet_arc_echo.md) | proved | `BGS-TRACE-486`, `BGS-TRACE-490` | None registered | 8 |
| [BGS-TRACE-499](../mathematics/fixed-map/physical_native_principal_arc_taylor_flatness.md) | proved | `BGS-TRACE-490`, `BGS-TRACE-498` | None registered | 0 |
| [BGS-TRACE-500](../mathematics/fixed-map/physical_native_weyl_small_deck_classes.md) | proved | `BGS-TRACE-495`, `BGS-TRACE-496` | None registered | 9 |
| [BGS-TRACE-501](../mathematics/fixed-map/physical_native_weyl_deck_eighty_percent.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-500` | None registered | 22 |
| [BGS-TRACE-502](../mathematics/fixed-map/physical_native_bloch_near_grid_energy.md) | proved | `BGS-TRACE-501` | None registered | 16 |
| [BGS-TRACE-503](../mathematics/fixed-map/physical_native_pell_deck_action.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-501` | None registered | 0 |
| [BGS-TRACE-504](../mathematics/fixed-map/physical_native_bloch_pinned_nonidentifiability.md) | proved | `BGS-TRACE-502` | None registered | 4 |
| [BGS-TRACE-505](../mathematics/fixed-map/physical_native_four_sheet_principal_channel.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-498`, `BGS-TRACE-501` | None registered | 2 |
| [BGS-TRACE-506](../mathematics/fixed-map/physical_general_cat_dirichlet_sheet_dominance.md) | proved | `BGS-TRACE-498`, `BGS-TRACE-505` | None registered | 2 |
| [BGS-TRACE-507](../mathematics/fixed-map/physical_native_finite_dimension_action_filtration.md) | proved | `BGS-TRACE-487` | None registered | 7 |
| [BGS-TRACE-508](../mathematics/fixed-map/physical_native_second_clock_literal_moment_transfer.md) | proved | `BGS-TRACE-487`, `BGS-TRACE-507` | None registered | 4 |
| [BGS-TRACE-509](../mathematics/fixed-map/physical_native_second_clock_literal_quantitative_law.md) | proved | `BGS-TRACE-487`, `BGS-TRACE-507`, `BGS-TRACE-508` | `EXT-DE-2001` | 5 |
| [BGS-TRACE-510](../mathematics/fixed-map/physical_native_protected_mixed_trace_cycle_type_coherence.md) | proved | `BGS-TRACE-487`, `BGS-TRACE-507`, `BGS-TRACE-508`, `BGS-TRACE-509` | `EXT-DE-2001` | 5 |
| [BGS-TRACE-511](../mathematics/fixed-map/physical_native_all_weyl_dirichlet_scattering.md) | proved | `BGS-TRACE-498`, `BGS-TRACE-505`, `BGS-TRACE-506` | None registered | 3 |
| [BGS-TRACE-512](../mathematics/fixed-map/physical_native_centered_beam_information_boundary.md) | proved | `BGS-TRACE-504`, `BGS-TRACE-511` | None registered | 0 |
| [BGS-TRACE-513](../mathematics/fixed-map/physical_native_third_clock_cubic_splitting_and_cycle_gram.md) | proved | `BGS-TRACE-507`, `BGS-TRACE-509`, `BGS-TRACE-510` | `EXT-DE-2001` | 3 |
| [BGS-TRACE-514](../mathematics/fixed-map/physical_native_third_clock_connected_quartet_dephasing.md) | proved | `BGS-TRACE-513` | `EXT-DE-2001` | 2 |
| [BGS-TRACE-515](../mathematics/fixed-map/physical_native_effective_cyclotomic_dimension_dephasing.md) | proved | `BGS-TRACE-507`, `BGS-TRACE-509` | None registered | 1 |
| [BGS-TRACE-516](../mathematics/fixed-map/physical_native_three_clock_joint_torus_exhaustion.md) | proved | `BGS-TRACE-507`, `BGS-TRACE-510`, `BGS-TRACE-513`, `BGS-TRACE-514`, `BGS-TRACE-515` | None registered | 2 |
| [BGS-TRACE-517](../mathematics/fixed-map/physical_native_literal_joint_phase_lattice_law.md) | proved | `BGS-TRACE-507`, `BGS-TRACE-509`, `BGS-TRACE-510`, `BGS-TRACE-513`, `BGS-TRACE-514`, `BGS-TRACE-516` | `EXT-DE-2001` | 1 |
| [BGS-TRACE-518](../mathematics/fixed-map/physical_native_literal_trace_support_and_recurrence.md) | proved | `BGS-TRACE-516`, `BGS-TRACE-517` | `EXT-CHOI-2000-SELBERG-WINDOW` | 0 |
| [BGS-TRACE-519](../mathematics/fixed-map/physical_native_smooth_dirichlet_boundary_calculus.md) | proved | `BGS-TRACE-498`, `BGS-TRACE-511` | None registered | 3 |
| [BGS-TRACE-520](../mathematics/fixed-map/physical_native_dirichlet_boundary_lacunary_response.md) | proved | `BGS-TRACE-519` | None registered | 2 |
| [BGS-TRACE-521](../mathematics/fixed-map/physical_native_single_echo_boundary_law.md) | proved | `BGS-TRACE-498`, `BGS-TRACE-519`, `BGS-TRACE-520` | None registered | 1 |
| [BGS-TRACE-522](../mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-501`, `BGS-TRACE-502` | `EXT-DE-2001` | 42 |
| [BGS-TRACE-523](../mathematics/fixed-map/physical_native_bloch_local_moment_floor.md) | proved | `BGS-TRACE-522` | None registered | 0 |
| [BGS-TRACE-524](../mathematics/fixed-map/physical_native_bloch_adjacent_moment_contrast.md) | proved | `BGS-TRACE-502`, `BGS-TRACE-522` | None registered | 2 |
| [BGS-TRACE-525](../mathematics/fixed-map/physical_native_bloch_peripheral_fgr.md) | proved | `BGS-TRACE-495`, `BGS-TRACE-522`, `BGS-TRACE-524` | None registered | 14 |
| [BGS-TRACE-526](../mathematics/fixed-map/physical_native_bloch_generic_projective_haar.md) | proved | `BGS-TRACE-522`, `BGS-TRACE-525` | None registered | 3 |
| [BGS-TRACE-527](../mathematics/fixed-map/physical_native_bloch_uniform_fourth_mixing.md) | proved | `BGS-TRACE-522`, `BGS-TRACE-525` | None registered | 9 |
| [BGS-TRACE-528](../mathematics/fixed-map/physical_bloch_polynomial_lie_coercivity.md) | proved | `BGS-TRACE-525` | None registered | 2 |
| [BGS-TRACE-529](../mathematics/fixed-map/physical_native_bloch_tensor_quantitative_mixing.md) | proved | `BGS-TRACE-522`, `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-528` | None registered | 3 |
| [BGS-TRACE-530](../mathematics/fixed-map/physical_native_bloch_auxiliary_sine2_polynomial_clocks.md) | proved | `BGS-TRACE-526`, `BGS-TRACE-529` | None registered | 7 |
| [BGS-TRACE-531](../mathematics/fixed-map/physical_native_two_end_dirichlet_clock_mixing.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-FM-018`, `BGS-TRACE-498`, `BGS-TRACE-511`, `BGS-TRACE-519`, `BGS-TRACE-520` | None registered | 2 |
| [BGS-TRACE-532](../mathematics/fixed-map/physical_native_marked_gap_density_from_boundary_echo.md) | proved | `BGS-TRACE-521`, `BGS-TRACE-531` | None registered | 2 |
| [BGS-TRACE-533](../mathematics/fixed-map/physical_general_cat_order_one_marked_gap.md) | proved | `BGS-TRACE-506`, `BGS-TRACE-532` | None registered | 1 |
| [BGS-TRACE-534](../mathematics/fixed-map/physical_native_auxiliary_sine2_pinned_scope.md) | proved | `BGS-TRACE-502`, `BGS-TRACE-524`, `BGS-TRACE-526`, `BGS-TRACE-530` | None registered | 2 |
| [BGS-TRACE-535](../mathematics/fixed-map/physical_native_bloch_near_pin_auxiliary_sine2.md) | proved | `BGS-TRACE-502`, `BGS-TRACE-522`, `BGS-TRACE-529`, `BGS-TRACE-530`, `BGS-TRACE-534` | None registered | 3 |
| [BGS-TRACE-536](../mathematics/fixed-map/physical_native_bloch_algebraic_literal_haar.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-502`, `BGS-TRACE-522`, `BGS-TRACE-526` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-537](../mathematics/fixed-map/physical_native_bloch_literal_late_clock_sine2.md) | proved | `BGS-TRACE-530`, `BGS-TRACE-534`, `BGS-TRACE-535`, `BGS-TRACE-536` | None registered | 6 |
| [BGS-TRACE-538](../mathematics/fixed-map/physical_unmodified_optimized_marked_gap_witness.md) | proved | `BGS-TRACE-532`, `BGS-TRACE-533` | None registered | 2 |
| [BGS-TRACE-539](../mathematics/fixed-map/physical_half_circle_binary_transition_certificate.md) | proved | `BGS-TRACE-538` | None registered | 0 |
| [BGS-TRACE-540](../mathematics/fixed-map/physical_native_fgr_independent_coordinate_verification.md) | proved | `BGS-TRACE-525`, `BGS-TRACE-527` | None registered | 6 |
| [BGS-TRACE-541](../mathematics/fixed-map/physical_native_fgr_sharp_axis_poincare.md) | proved | `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-540` | None registered | 4 |
| [BGS-TRACE-542](../mathematics/fixed-map/physical_native_fgr_hyperbolic_fourier_uncertainty.md) | proved | `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-541` | None registered | 3 |
| [BGS-TRACE-543](../mathematics/fixed-map/physical_native_heisenberg_weak_bond_shells_20261211.md) | proved | `BGS-FM-007`, `BGS-TRACE-433` | None registered | 3 |
| [BGS-TRACE-544](../mathematics/fixed-map/physical_native_pinned_isospectral_kick_branches.md) | proved | `BGS-FM-008`, `BGS-TRACE-382` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-545](../mathematics/fixed-map/physical_native_dressed_local_defect_stability.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-543` | None registered | 3 |
| [BGS-TRACE-546](../mathematics/fixed-map/hyperbolic_weyl_fourier_uncertainty_and_routing.md) | proved | `BGS-TRACE-541`, `BGS-TRACE-542` | None registered | 4 |
| [BGS-TRACE-547](../mathematics/fixed-map/hyperbolic_modular_weyl_compatible_fourth_mixing.md) | proved | `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-546` | None registered | 1 |
| [BGS-TRACE-548](../mathematics/fixed-map/hyperbolic_modular_weyl_orbit_sum_damping.md) | proved | `BGS-TRACE-546`, `BGS-TRACE-547` | None registered | 2 |
| [BGS-TRACE-549](../mathematics/fixed-map/hyperbolic_weyl_subheisenberg_escape.md) | proved | `BGS-TRACE-542`, `BGS-TRACE-546`, `BGS-TRACE-548` | None registered | 1 |
| [BGS-TRACE-550](../mathematics/fixed-map/hyperbolic_weyl_wrapped_strip_polylog_escape.md) | proved | `BGS-TRACE-542`, `BGS-TRACE-546`, `BGS-TRACE-548`, `BGS-TRACE-549` | None registered | 5 |
| [BGS-TRACE-551](../mathematics/fixed-map/physical_native_sharp_chain_forbidden_itineraries_20261211.md) | proved | `BGS-FM-007`, `BGS-TRACE-433`, `BGS-TRACE-543` | None registered | 3 |
| [BGS-TRACE-552](../mathematics/fixed-map/physical_native_smooth_chain_forbidden_itineraries_20261211.md) | proved | `BGS-TRACE-551` | None registered | 3 |
| [BGS-TRACE-553](../mathematics/fixed-map/physical_native_entropy_scale_position_codes.md) | proved | `BGS-TRACE-551`, `BGS-TRACE-552` | None registered | 0 |
| [BGS-TRACE-554](../mathematics/fixed-map/physical_native_offset_graded_singular_hierarchy.md) | proved | `BGS-TRACE-478` | None registered | 4 |
| [BGS-TRACE-555](../mathematics/fixed-map/physical_native_rough_mask_cusp.md) | proved | `BGS-TRACE-478`, `BGS-TRACE-538`, `BGS-TRACE-554` | None registered | 0 |
| [BGS-TRACE-556](../mathematics/fixed-map/physical_native_gabor_shadow_variation_20261211.md) | proved | `BGS-FM-001`, `BGS-TRACE-522`, `BGS-TRACE-552` | None registered | 15 |
| [BGS-TRACE-557](../mathematics/fixed-map/physical_native_four_sheet_coordinate_law.md) | proved | `BGS-TRACE-108`, `BGS-TRACE-478`, `BGS-TRACE-554` | None registered | 9 |
| [BGS-TRACE-558](../mathematics/fixed-map/physical_cyclotomic_sheet_phase_criterion.md) | proved | `BGS-TRACE-557` | None registered | 2 |
| [BGS-TRACE-559](../mathematics/fixed-map/physical_native_offset_schatten_bifurcation.md) | proved | `BGS-TRACE-478`, `BGS-TRACE-554`, `BGS-TRACE-557` | None registered | 0 |
| [BGS-TRACE-560](../mathematics/fixed-map/physical_native_two_scale_sheet_crossover.md) | proved | `BGS-TRACE-557`, `BGS-TRACE-558` | None registered | 0 |
| [BGS-TRACE-561](../mathematics/fixed-map/physical_native_diagonal_and_transposed_sheet_laws.md) | proved | `BGS-TRACE-108`, `BGS-TRACE-557`, `BGS-TRACE-558` | None registered | 3 |
| [BGS-TRACE-562](../mathematics/fixed-map/physical_native_directed_coordinate_array.md) | proved | `BGS-TRACE-557`, `BGS-TRACE-561` | None registered | 1 |
| [BGS-TRACE-563](../mathematics/fixed-map/physical_native_one_link_oriented_determinant.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-561`, `BGS-TRACE-562` | None registered | 1 |
| [BGS-TRACE-564](../mathematics/fixed-map/physical_native_dominant_dihedral_resonance.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-554`, `BGS-TRACE-561`, `BGS-TRACE-563` | None registered | 1 |
| [BGS-TRACE-565](../mathematics/fixed-map/physical_native_subleading_signed_dihedral_resonances.md) | proved | `BGS-FM-021`, `BGS-FM-022`, `BGS-TRACE-564` | None registered | 0 |
| [BGS-TRACE-566](../mathematics/fixed-map/hyperbolic_weyl_sandwiched_twist_frequency.md) | proved | `BGS-TRACE-535`, `BGS-TRACE-550` | None registered | 2 |
| [BGS-TRACE-567](../mathematics/fixed-map/physical_native_conditional_microscopy_exponential_twists.md) | proved | `BGS-TRACE-530`, `BGS-TRACE-535`, `BGS-TRACE-566` | None registered | 4 |
| [BGS-TRACE-568](../mathematics/fixed-map/hyperbolic_weyl_mean_sandwich_near_mesh.md) | proved | `BGS-TRACE-537`, `BGS-TRACE-550`, `BGS-TRACE-566`, `BGS-TRACE-567` | None registered | 3 |
| [BGS-TRACE-569](../mathematics/fixed-map/physical_native_optimal_conditional_twist_mesh.md) | proved | `BGS-TRACE-536`, `BGS-TRACE-537`, `BGS-TRACE-568` | None registered | 2 |
| [BGS-TRACE-570](../mathematics/fixed-map/physical_native_literal_first_energy_near_mesh.md) | proved | `BGS-TRACE-498`, `BGS-TRACE-568`, `BGS-TRACE-569` | None registered | 0 |
| [BGS-TRACE-571](../mathematics/fixed-map/physical_native_recurrent_mesh_moment_obstructions.md) | proved | `BGS-TRACE-537`, `BGS-TRACE-569` | None registered | 1 |
| [BGS-TRACE-572](../mathematics/fixed-map/physical_native_gabor_absolute_obstruction.md) | proved | `BGS-TRACE-556` | None registered | 1 |
| [BGS-TRACE-573](../mathematics/fixed-map/physical_native_reversal_coincidence_and_complete_gabor_pairs_20261211.md) | proved | `BGS-FM-001`, `BGS-TRACE-556`, `BGS-TRACE-572` | None registered | 0 |
| [BGS-TRACE-592](../mathematics/fixed-map/physical_native_short_loop_overlap_and_signed_kernel.md) | proved | `BGS-FM-001`, `BGS-FM-006` | `EXT-PP-1990` | 2 |
| [BGS-TRACE-593](../mathematics/fixed-map/physical_native_two_encounter_gibbs_bound.md) | proved | `BGS-FM-001`, `BGS-FM-006` | `EXT-PP-1990` | 5 |
| [BGS-TRACE-594](../mathematics/fixed-map/physical_native_two_short_links_absolute_bound.md) | proved | `BGS-TRACE-592`, `BGS-TRACE-593` | `EXT-PP-1990` | 35 |
| [BGS-TRACE-595](../mathematics/fixed-map/physical_native_mixed_lag_signed_kernel.md) | proved | `BGS-TRACE-592`, `BGS-TRACE-594` | None registered | 1 |
| [BGS-TRACE-596](../mathematics/fixed-map/physical_native_two_short_once_counting.md) | proved | `BGS-TRACE-595` | None registered | 2 |
| [BGS-TRACE-597](../mathematics/fixed-map/physical_native_two_short_hard_cancellation.md) | proved | `BGS-TRACE-596` | None registered | 1 |
| [BGS-TRACE-598](../mathematics/fixed-map/physical_native_interleaved_winding_threshold.md) | proved | `BGS-TRACE-593`, `BGS-TRACE-594` | None registered | 5 |
| [BGS-TRACE-599](../mathematics/fixed-map/physical_native_four_switches_intrinsic_cell.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-594`, `BGS-TRACE-596`, `BGS-TRACE-597` | None registered | 56 |
| [BGS-TRACE-600](../mathematics/fixed-map/physical_native_intrinsic_cell_two_graphs.md) | proved | `BGS-TRACE-599` | None registered | 5 |
| [BGS-TRACE-601](../mathematics/fixed-map/physical_native_many_separated_transpositions.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-600` | None registered | 7 |
| [BGS-TRACE-602](../mathematics/fixed-map/physical_native_eight_cut_winding.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-598` | None registered | 1 |
| [BGS-TRACE-603](../mathematics/fixed-map/physical_native_critical_gaussian_turns.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-600`, `BGS-TRACE-601` | None registered | 4 |
| [BGS-TRACE-604](../mathematics/fixed-map/physical_native_separated_polygon_cycles.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-601`, `BGS-TRACE-603` | None registered | 6 |
| [BGS-TRACE-605](../mathematics/fixed-map/physical_native_intrinsic_family_scope.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-600`, `BGS-TRACE-601`, `BGS-TRACE-603` | None registered | 0 |
| [BGS-TRACE-606](../mathematics/fixed-map/physical_native_distinguished_polygon_row.md) | proved | `BGS-TRACE-600`, `BGS-TRACE-603`, `BGS-TRACE-604` | None registered | 1 |
| [BGS-TRACE-607](../mathematics/fixed-map/physical_native_triangle_movable_wall.md) | proved | `BGS-TRACE-603`, `BGS-TRACE-604`, `BGS-TRACE-606` | None registered | 5 |
| [BGS-TRACE-608](../mathematics/fixed-map/physical_native_exponential_cap_completion.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-601`, `BGS-TRACE-604`, `BGS-TRACE-607` | None registered | 3 |
| [BGS-TRACE-609](../mathematics/fixed-map/physical_native_general_relinking_winding.md) | proved | `BGS-TRACE-598`, `BGS-TRACE-602`, `BGS-TRACE-604` | None registered | 13 |
| [BGS-TRACE-610](../mathematics/fixed-map/physical_native_four_fibre_cross_color.md) | proved | `BGS-TRACE-609` | `EXT-POPESCU-2023` | 22 |
| [BGS-TRACE-611](../mathematics/fixed-map/physical_native_four_fibre_factorial_projection.md) | proved | `BGS-TRACE-610` | None registered | 1 |
| [BGS-TRACE-612](../mathematics/fixed-map/physical_native_all_orders_cap_completion.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-600`, `BGS-TRACE-608` | None registered | 1 |
| [BGS-TRACE-613](../mathematics/fixed-map/physical_native_four_fibre_kernel_separation.md) | proved | `BGS-TRACE-086`, `BGS-TRACE-610`, `BGS-TRACE-611` | None registered | 7 |
| [BGS-TRACE-614](../mathematics/fixed-map/physical_native_orbit_assignment_entropy.md) | proved | `BGS-TRACE-593`, `BGS-TRACE-594`, `BGS-TRACE-609` | `EXT-BONA-FLYNN-2009-HULTMAN` | 15 |
| [BGS-TRACE-615](../mathematics/fixed-map/physical_native_orbit_assignment_polynomial.md) | proved | `BGS-TRACE-612`, `BGS-TRACE-614` | None registered | 4 |
| [BGS-TRACE-616](../mathematics/fixed-map/physical_native_quantum_radius_exact_injective_deficit.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-615` | None registered | 6 |
| [BGS-TRACE-617](../mathematics/fixed-map/physical_native_assignment_bottleneck_threshold.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-615`, `BGS-TRACE-616` | None registered | 5 |
| [BGS-TRACE-618](../mathematics/fixed-map/physical_native_four_fibre_all_odd_exposed_edge.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-613` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-619](../mathematics/fixed-map/physical_native_assignment_deficit_pressure_profile.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-615`, `BGS-TRACE-616`, `BGS-TRACE-617` | None registered | 3 |
| [BGS-TRACE-620](../mathematics/fixed-map/physical_native_orbit_matching_gaussian_crossover.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-616`, `BGS-TRACE-619` | None registered | 2 |
| [BGS-TRACE-621](../mathematics/fixed-map/physical_native_signed_soft_assignment_variation.md) | proved | `BGS-TRACE-598`, `BGS-TRACE-610`, `BGS-TRACE-616` | None registered | 2 |
| [BGS-TRACE-622](../mathematics/fixed-map/physical_native_signed_joint_assignment_certificate.md) | proved | `BGS-TRACE-615`, `BGS-TRACE-616`, `BGS-TRACE-619`, `BGS-TRACE-621` | None registered | 2 |
| [BGS-TRACE-623](../mathematics/fixed-map/physical_native_transverse_pair_zoom_weibull.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-617`, `BGS-TRACE-619`, `BGS-TRACE-620` | `EXT-POPESCU-2023`, `EXT-PP-1990` | 5 |
| [BGS-TRACE-624](../mathematics/fixed-map/physical_native_actual_phase_encounter_array.md) | proved | `BGS-TRACE-598`, `BGS-TRACE-610`, `BGS-TRACE-621`, `BGS-TRACE-623` | None registered | 5 |
| [BGS-TRACE-625](../mathematics/fixed-map/physical_native_exact_wiener_sector_harmonics.md) | proved | `BGS-TRACE-598`, `BGS-TRACE-610`, `BGS-TRACE-624` | None registered | 99 |
| [BGS-TRACE-626](../mathematics/fixed-map/physical_native_dense_phase_hidden_area_block.md) | proved | `BGS-TRACE-617`, `BGS-TRACE-623`, `BGS-TRACE-624` | None registered | 6 |
| [BGS-TRACE-627](../mathematics/fixed-map/physical_native_longest_encounter_lattice_extreme.md) | proved | `BGS-TRACE-617`, `BGS-TRACE-620`, `BGS-TRACE-623` | None registered | 0 |
| [BGS-TRACE-628](../mathematics/fixed-map/physical_native_full_support_conditional_phase_obstruction.md) | proved | `BGS-TRACE-616`, `BGS-TRACE-617`, `BGS-TRACE-622`, `BGS-TRACE-626` | None registered | 4 |
| [BGS-TRACE-629](../mathematics/fixed-map/physical_native_dense_phase_sharp_information_exponent.md) | proved | `BGS-TRACE-623`, `BGS-TRACE-625`, `BGS-TRACE-626`, `BGS-TRACE-628` | None registered | 11 |
| [BGS-TRACE-630](../mathematics/fixed-map/physical_native_dense_phase_maximal_runs.md) | proved | `BGS-TRACE-622`, `BGS-TRACE-626`, `BGS-TRACE-628` | None registered | 2 |
| [BGS-TRACE-631](../mathematics/fixed-map/physical_native_literal_canonical_pair_discrepancy.md) | proved | None registered | None registered | 8 |
| [BGS-TRACE-632](../mathematics/fixed-map/physical_native_raw_clock_pressure_prefix.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-631` | None registered | 42 |
| [BGS-TRACE-633](../mathematics/fixed-map/physical_native_finite_floquet_clock_transition.md) | proved | `BGS-TRACE-631` | None registered | 2 |
| [BGS-TRACE-634](../mathematics/fixed-map/physical_native_finite_floquet_overlap_transport.md) | proved | `BGS-TRACE-633` | None registered | 2 |
| [BGS-TRACE-635](../mathematics/fixed-map/physical_native_transverse_bilinear_critical_flags.md) | proved | `BGS-TRACE-623` | None registered | 1 |
| [BGS-TRACE-636](../mathematics/fixed-map/physical_native_transverse_bilinear_weak_pressure_crossover.md) | proved | `BGS-TRACE-635` | None registered | 0 |
| [BGS-TRACE-637](../mathematics/fixed-map/physical_native_dense_phase_joint_reconstruction.md) | proved | `BGS-TRACE-626`, `BGS-TRACE-628`, `BGS-TRACE-629` | None registered | 4 |
| [BGS-TRACE-638](../mathematics/fixed-map/physical_native_dense_phase_joint_bootstrap.md) | proved | `BGS-TRACE-629`, `BGS-TRACE-637` | None registered | 4 |
| [BGS-TRACE-639](../mathematics/fixed-map/physical_native_dense_phase_two_angles_full.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-626`, `BGS-TRACE-629`, `BGS-TRACE-637` | None registered | 0 |
| [BGS-TRACE-640](../mathematics/fixed-map/physical_native_dense_phase_natural_support.md) | proved | `BGS-TRACE-626`, `BGS-TRACE-629`, `BGS-TRACE-637` | None registered | 5 |
| [BGS-TRACE-641](../mathematics/fixed-map/physical_native_dense_phase_signed_palette.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-630`, `BGS-TRACE-640` | None registered | 0 |
| [BGS-TRACE-642](../mathematics/fixed-map/physical_native_literal_parabolic_canonical_lower.md) | proved | `BGS-TRACE-631`, `BGS-TRACE-634` | None registered | 1 |
| [BGS-TRACE-643](../mathematics/fixed-map/physical_native_literal_signed_carry_turns.md) | proved | `BGS-TRACE-631`, `BGS-TRACE-633`, `BGS-TRACE-634`, `BGS-TRACE-642` | None registered | 5 |
| [BGS-TRACE-644](../mathematics/fixed-map/physical_native_dense_phase_natural_run_minimum.md) | proved | `BGS-TRACE-601`, `BGS-TRACE-630`, `BGS-TRACE-640` | None registered | 3 |
| [BGS-TRACE-645](../mathematics/fixed-map/physical_native_dense_phase_occupation_interaction.md) | proved | `BGS-TRACE-629`, `BGS-TRACE-638`, `BGS-TRACE-640` | None registered | 2 |
| [BGS-TRACE-646](../mathematics/fixed-map/physical_native_dense_phase_adaptive_hall.md) | proved | `BGS-TRACE-640`, `BGS-TRACE-645` | None registered | 1 |
| [BGS-TRACE-647](../mathematics/fixed-map/physical_native_weak_kick_zero_free_turns.md) | proved | `BGS-TRACE-643` | None registered | 3 |
| [BGS-TRACE-648](../mathematics/fixed-map/physical_native_weak_kick_antipodal_quartic.md) | proved | `BGS-TRACE-631`, `BGS-TRACE-643`, `BGS-TRACE-647` | None registered | 1 |
| [BGS-TRACE-649](../mathematics/fixed-map/physical_native_dense_phase_exact_matching.md) | proved | `BGS-TRACE-628`, `BGS-TRACE-629`, `BGS-TRACE-637`, `BGS-TRACE-640`, `BGS-TRACE-645`, `BGS-TRACE-646` | None registered | 1 |
| [BGS-TRACE-650](../mathematics/fixed-map/physical_native_dense_phase_all_run_fugacity.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-644`, `BGS-TRACE-649` | None registered | 2 |
| [BGS-TRACE-651](../mathematics/fixed-map/physical_native_raw_leclerc_pressure_prefix.md) | proved | `BGS-FM-006`, `BGS-TRACE-018` | `EXT-LECLERC-2026-FOURIER` | 39 |
| [BGS-TRACE-652](../mathematics/fixed-map/physical_native_raw_synchronized_diagonal.md) | proved | `BGS-TRACE-625` | None registered | 5 |
| [BGS-TRACE-653](../mathematics/fixed-map/physical_native_factorial_natural_break_law.md) | proved | `BGS-TRACE-644`, `BGS-TRACE-650` | None registered | 1 |
| [BGS-TRACE-654](../mathematics/fixed-map/physical_native_weak_kick_star_cycle_orientation.md) | proved | `BGS-TRACE-631`, `BGS-TRACE-643`, `BGS-TRACE-647`, `BGS-TRACE-648` | None registered | 0 |
| [BGS-TRACE-655](../mathematics/fixed-map/physical_native_raw_synchronized_polynomial_floor.md) | proved | `BGS-TRACE-652` | None registered | 2 |
| [BGS-TRACE-656](../mathematics/fixed-map/physical_native_raw_critical_polynomial_residue.md) | proved | `BGS-TRACE-651`, `BGS-TRACE-652`, `BGS-TRACE-655` | None registered | 3 |
| [BGS-TRACE-657](../mathematics/fixed-map/physical_native_raw_critical_spatial_mixture.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-656` | None registered | 1 |
| [BGS-TRACE-658](../mathematics/fixed-map/physical_native_uncut_natural_triple_crossover.md) | proved | `BGS-TRACE-644`, `BGS-TRACE-650`, `BGS-TRACE-653` | None registered | 0 |
| [BGS-TRACE-659](../mathematics/fixed-map/physical_native_raw_uniform_chord_gap.md) | proved | `BGS-FM-010`, `BGS-TRACE-625` | None registered | 19 |
| [BGS-TRACE-660](../mathematics/fixed-map/physical_native_raw_pointwise_quantum_parametrix.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-657` | None registered | 7 |
| [BGS-TRACE-661](../mathematics/fixed-map/physical_native_raw_clock_short_block_rank.md) | proved | `BGS-FM-008`, `BGS-FM-010` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-662](../mathematics/fixed-map/physical_native_raw_translated_chord_gap.md) | proved | `BGS-TRACE-659` | None registered | 2 |
| [BGS-TRACE-663](../mathematics/fixed-map/physical_native_raw_asynchronous_couplings.md) | proved | `BGS-TRACE-652`, `BGS-TRACE-656` | None registered | 0 |
| [BGS-TRACE-664](../mathematics/fixed-map/physical_native_raw_synchronized_broad_packets.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-656`, `BGS-TRACE-660` | None registered | 1 |
| [BGS-TRACE-665](../mathematics/fixed-map/physical_native_raw_multiset_moments.md) | proved | `BGS-TRACE-659`, `BGS-TRACE-662` | `EXT-CAPUTO-LIGGETT-RICHTHAMMER-2010` | 1 |
| [BGS-TRACE-666](../mathematics/fixed-map/physical_native_raw_clock_supplementary_recovery.md) | proved | `BGS-FM-008`, `BGS-TRACE-661` | None registered | 0 |
| [BGS-TRACE-667](../mathematics/fixed-map/physical_native_raw_chord_colored_ginibre.md) | proved | `BGS-TRACE-659`, `BGS-TRACE-662`, `BGS-TRACE-665` | None registered | 1 |
| [BGS-TRACE-668](../mathematics/fixed-map/physical_native_raw_position_ginibre_blocks.md) | proved | `BGS-FM-021`, `BGS-TRACE-447`, `BGS-TRACE-667` | None registered | 0 |
| [BGS-TRACE-671](../mathematics/fixed-map/physical_native_adjacent_coherent_phase_gate.md) | proved | `BGS-TRACE-109`, `BGS-TRACE-631`, `BGS-TRACE-664` | None registered | 11 |
| [BGS-TRACE-672](../mathematics/fixed-map/physical_native_plateau_deficit_7power.md) | proved | `BGS-TRACE-631`, `BGS-TRACE-671` | None registered | 19 |
| [BGS-TRACE-673](../mathematics/fixed-map/physical_native_relative_plateau_excess.md) | proved | `BGS-TRACE-672` | None registered | 2 |
| [BGS-TRACE-674](../mathematics/fixed-map/physical_native_7power_protected_turn.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-673` | None registered | 4 |
| [BGS-TRACE-675](../mathematics/fixed-map/physical_native_7power_full_cotangent_conditional.md) | proved | `BGS-TRACE-674` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-676](../mathematics/fixed-map/physical_native_7power_protected_fold.md) | proved | `BGS-TRACE-674` | None registered | 1 |
| [BGS-TRACE-677](../mathematics/fixed-map/physical_native_7power_ordered_average_gap.md) | proved | `BGS-FM-016`, `BGS-TRACE-390`, `BGS-TRACE-676` | None registered | 0 |
| [BGS-TRACE-678](../mathematics/fixed-map/physical_native_sparse_split_orbit_echo.md) | proved | `BGS-FM-016`, `BGS-TRACE-390`, `BGS-TRACE-674` | `EXT-FORD-2002-EXPLICIT-VMVT` | 4 |
| [BGS-TRACE-679](../mathematics/fixed-map/weyl_carrier_pair_precision.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-680](../mathematics/fixed-map/physical_native_relinked_grid_partner_damping.md) | proved | `BGS-FM-001`, `BGS-TRACE-678` | `EXT-FORD-2002-EXPLICIT-VMVT` | 5 |
| [BGS-TRACE-681](../mathematics/fixed-map/physical_native_translated_packet_independence.md) | proved | `BGS-FM-001`, `BGS-FM-016`, `BGS-TRACE-678`, `BGS-TRACE-680` | None registered | 0 |
| [BGS-TRACE-682](../mathematics/fixed-map/physical_native_two_generator_gap.md) | proved | `BGS-FM-001`, `BGS-TRACE-678` | None registered | 0 |
| [BGS-TRACE-683](../mathematics/fixed-map/physical_native_plateau_unsigned_barrier.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-673` | None registered | 3 |
| [BGS-TRACE-684](../mathematics/fixed-map/physical_native_split_line_fejer_bridge.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-660`, `BGS-TRACE-678`, `BGS-TRACE-680` | None registered | 28 |
| [BGS-TRACE-685](../mathematics/fixed-map/physical_native_local_phase_precision_barrier.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-671`, `BGS-TRACE-684` | None registered | 3 |
| [BGS-TRACE-686](../mathematics/fixed-map/physical_native_local_packet_energy_diagnostic.md) | proved | `BGS-TRACE-593`, `BGS-TRACE-660`, `BGS-TRACE-684` | None registered | 1 |
| [BGS-TRACE-687](../mathematics/fixed-map/physical_native_split_line_quadrature_signed.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-684`, `BGS-TRACE-685`, `BGS-TRACE-686` | None registered | 1 |
| [BGS-TRACE-688](../mathematics/fixed-map/physical_native_adjacent_tube_removal.md) | proved | `BGS-TRACE-660`, `BGS-TRACE-671`, `BGS-TRACE-684`, `BGS-TRACE-687` | None registered | 4 |
| [BGS-TRACE-689](../mathematics/fixed-map/physical_native_centered_clock_consistency.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-501`, `BGS-TRACE-502`, `BGS-TRACE-624`, `BGS-TRACE-625`, `BGS-TRACE-671`, `BGS-TRACE-685` | None registered | 11 |
| [BGS-TRACE-690](../mathematics/fixed-map/physical_native_cyclic_insertion_frame.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-496`, `BGS-TRACE-500`, `BGS-TRACE-501`, `BGS-TRACE-502`, `BGS-TRACE-625`, `BGS-TRACE-671`, `BGS-TRACE-684`, `BGS-TRACE-688`, `BGS-TRACE-689` | None registered | 16 |
| [BGS-TRACE-691](../mathematics/fixed-map/physical_native_adjacent_block_dispersion.md) | proved | `BGS-TRACE-660`, `BGS-TRACE-671`, `BGS-TRACE-688`, `BGS-TRACE-690` | None registered | 0 |
| [BGS-TRACE-692](../mathematics/fixed-map/physical_native_adjacent_rotation_summability.md) | proved | `BGS-TRACE-501`, `BGS-TRACE-625`, `BGS-TRACE-684`, `BGS-TRACE-688`, `BGS-TRACE-689`, `BGS-TRACE-690` | None registered | 3 |
| [BGS-TRACE-693](../mathematics/fixed-map/physical_native_adjacent_rotation_constant.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-671`, `BGS-TRACE-689`, `BGS-TRACE-690`, `BGS-TRACE-692` | None registered | 1 |
| [BGS-TRACE-694](../mathematics/fixed-map/physical_native_log_clock_insertion_span.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-496`, `BGS-TRACE-500`, `BGS-TRACE-501`, `BGS-TRACE-502`, `BGS-TRACE-625`, `BGS-TRACE-684`, `BGS-TRACE-689`, `BGS-TRACE-690`, `BGS-TRACE-692`, `BGS-TRACE-693`, `BGS-TRACE-695` | None registered | 2 |
| [BGS-TRACE-695](../mathematics/fixed-map/physical_native_adjacent_translated_ramp.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-496`, `BGS-TRACE-500`, `BGS-TRACE-501`, `BGS-TRACE-502`, `BGS-TRACE-625`, `BGS-TRACE-671`, `BGS-TRACE-688`, `BGS-TRACE-690`, `BGS-TRACE-692` | None registered | 18 |
| [BGS-TRACE-696](../mathematics/fixed-map/physical_native_adjacent_dirichlet_operator.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-496`, `BGS-TRACE-500`, `BGS-TRACE-501`, `BGS-TRACE-502`, `BGS-TRACE-625`, `BGS-TRACE-684`, `BGS-TRACE-689`, `BGS-TRACE-690`, `BGS-TRACE-694`, `BGS-TRACE-695` | None registered | 15 |
| [BGS-TRACE-697](../mathematics/fixed-map/physical_native_general_translated_ramp.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-695`, `BGS-TRACE-696` | None registered | 1 |
| [BGS-TRACE-698](../mathematics/fixed-map/physical_native_balanced_deck_obstruction.md) | proved | `BGS-TRACE-501`, `BGS-TRACE-671`, `BGS-TRACE-695` | None registered | 4 |
| [BGS-TRACE-699](../mathematics/fixed-map/physical_native_degree_zero_signed_cancellation.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-113`, `BGS-TRACE-671`, `BGS-TRACE-695`, `BGS-TRACE-698` | None registered | 6 |
| [BGS-TRACE-700](../mathematics/fixed-map/physical_native_degree_zero_uniform_kick_crossover.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-113`, `BGS-TRACE-697`, `BGS-TRACE-699` | None registered | 5 |
| [BGS-TRACE-701](../mathematics/fixed-map/physical_native_degree_zero_midpoint_modes.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-113`, `BGS-TRACE-698`, `BGS-TRACE-699`, `BGS-TRACE-700` | None registered | 8 |
| [BGS-TRACE-702](../mathematics/fixed-map/physical_native_degree_zero_true_complement.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-698`, `BGS-TRACE-700`, `BGS-TRACE-701` | None registered | 6 |
| [BGS-TRACE-703](../mathematics/fixed-map/physical_native_degree_zero_packet_true_complement.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-700`, `BGS-TRACE-701`, `BGS-TRACE-702` | None registered | 4 |
| [BGS-TRACE-704](../mathematics/fixed-map/physical_native_resonant_two_date_compensation.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-700`, `BGS-TRACE-701`, `BGS-TRACE-702`, `BGS-TRACE-703` | None registered | 2 |
| [BGS-TRACE-705](../mathematics/fixed-map/physical_native_interior_central_star.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-701`, `BGS-TRACE-702`, `BGS-TRACE-703`, `BGS-TRACE-704` | None registered | 1 |
| [BGS-TRACE-706](../mathematics/fixed-map/physical_native_interior_one_hole_operator.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-702`, `BGS-TRACE-703`, `BGS-TRACE-705` | None registered | 5 |
| [BGS-TRACE-707](../mathematics/fixed-map/physical_native_interior_activation_law.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-703`, `BGS-TRACE-706` | None registered | 1 |
| [BGS-TRACE-708](../mathematics/fixed-map/physical_native_activation_two_circles.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-699`, `BGS-TRACE-706`, `BGS-TRACE-707` | None registered | 0 |
| [BGS-TRACE-709](../mathematics/fixed-map/physical_native_midpoint_holonomy.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-701`, `BGS-TRACE-702`, `BGS-TRACE-706` | None registered | 8 |
| [BGS-TRACE-710](../mathematics/fixed-map/physical_native_midpoint_holonomy_complement.md) | proved | `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-698`, `BGS-TRACE-702`, `BGS-TRACE-706`, `BGS-TRACE-709` | None registered | 4 |
| [BGS-TRACE-711](../mathematics/fixed-map/physical_native_midpoint_physical_tests.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-671`, `BGS-TRACE-689`, `BGS-TRACE-696`, `BGS-TRACE-706`, `BGS-TRACE-709`, `BGS-TRACE-710` | None registered | 10 |
| [BGS-TRACE-712](../mathematics/fixed-map/physical_native_plateau_signed_transport.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-683`, `BGS-TRACE-700` | None registered | 1 |
| [BGS-TRACE-713](../mathematics/fixed-map/physical_native_plateau_far_windows.md) | proved | `BGS-TRACE-689`, `BGS-TRACE-695`, `BGS-TRACE-711` | None registered | 3 |
| [BGS-TRACE-714](../mathematics/fixed-map/physical_native_plateau_far_log_clocks.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-624`, `BGS-TRACE-709`, `BGS-TRACE-711`, `BGS-TRACE-713` | None registered | 3 |
| [BGS-TRACE-715](../mathematics/fixed-map/physical_native_plateau_two_windows.md) | proved | `BGS-TRACE-711`, `BGS-TRACE-713` | None registered | 0 |
| [BGS-TRACE-716](../mathematics/fixed-map/physical_native_plateau_far_transfer.md) | proved | `BGS-TRACE-709`, `BGS-TRACE-711`, `BGS-TRACE-713`, `BGS-TRACE-714` | None registered | 1 |
| [BGS-TRACE-717](../mathematics/fixed-map/physical_native_planck_graph_cancellation.md) | proved | `BGS-TRACE-624`, `BGS-TRACE-660`, `BGS-TRACE-689`, `BGS-TRACE-695`, `BGS-TRACE-709`, `BGS-TRACE-710`, `BGS-TRACE-711`, `BGS-TRACE-714` | None registered | 2 |
| [BGS-TRACE-718](../mathematics/fixed-map/physical_native_planck_graph_union.md) | proved | `BGS-TRACE-714`, `BGS-TRACE-716`, `BGS-TRACE-717` | None registered | 2 |
| [BGS-TRACE-719](../mathematics/fixed-map/physical_native_plateau_open_derivative.md) | proved | None registered | None registered | 6 |
| [BGS-TRACE-720](../mathematics/fixed-map/physical_native_plateau_open_clock_sieve.md) | proved | `BGS-TRACE-719` | None registered | 1 |
| [BGS-TRACE-721](../mathematics/fixed-map/physical_native_plateau_open_annulus.md) | proved | `BGS-TRACE-109`, `BGS-TRACE-113`, `BGS-TRACE-719` | None registered | 1 |
| [BGS-TRACE-722](../mathematics/fixed-map/physical_native_plateau_comoving_blocks.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-672`, `BGS-TRACE-719`, `BGS-TRACE-721` | None registered | 0 |
| [BGS-TRACE-723](../mathematics/fixed-map/physical_native_plateau_shallow_critical.md) | proved | `BGS-TRACE-719`, `BGS-TRACE-720` | None registered | 3 |
| [BGS-TRACE-724](../mathematics/fixed-map/physical_native_literal_shell_calibration.md) | proved | `BGS-TRACE-712`, `BGS-TRACE-719`, `BGS-TRACE-723` | None registered | 0 |
| [BGS-TRACE-725](../mathematics/fixed-map/physical_native_plateau_log_inverse.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-454`, `BGS-TRACE-460`, `BGS-TRACE-718` | None registered | 3 |
| [BGS-TRACE-726](../mathematics/fixed-map/physical_native_critical_short_gap_matching.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-719`, `BGS-TRACE-723`, `BGS-TRACE-725` | None registered | 0 |
| [BGS-TRACE-727](../mathematics/fixed-map/physical_native_plateau_mixed_alternations.md) | proved | `BGS-TRACE-469`, `BGS-TRACE-475`, `BGS-TRACE-725` | None registered | 3 |
| [BGS-TRACE-728](../mathematics/fixed-map/physical_native_weyl_column_morse.md) | proved | None registered | None registered | 18 |
| [BGS-TRACE-729](../mathematics/fixed-map/physical_native_periodic_coordinate_gap_comparison.md) | proved | `BGS-TRACE-376`, `BGS-TRACE-380`, `BGS-TRACE-469`, `BGS-TRACE-475`, `BGS-TRACE-727`, `BGS-TRACE-728` | None registered | 0 |
| [BGS-TRACE-730](../mathematics/fixed-map/physical_native_ordered_arrival_gram.md) | proved | `BGS-TRACE-728` | None registered | 3 |
| [BGS-TRACE-731](../mathematics/fixed-map/physical_native_ordered_arrival_marks.md) | proved | `BGS-TRACE-469`, `BGS-TRACE-475`, `BGS-TRACE-727`, `BGS-TRACE-728`, `BGS-TRACE-730` | None registered | 1 |
| [BGS-TRACE-732](../mathematics/fixed-map/physical_native_cyclic_short_return_removal.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-711`, `BGS-TRACE-730` | None registered | 2 |
| [BGS-TRACE-733](../mathematics/fixed-map/physical_native_cyclic_short_return_removal.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-444`, `BGS-TRACE-445`, `BGS-TRACE-711`, `BGS-TRACE-718`, `BGS-TRACE-732` | None registered | 3 |
| [BGS-TRACE-734](../mathematics/fixed-map/physical_native_identified_path_operator.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-444` | None registered | 4 |
| [BGS-TRACE-735](../mathematics/fixed-map/physical_native_rank_three_single_clump.md) | proved | `BGS-TRACE-444`, `BGS-TRACE-711`, `BGS-TRACE-733`, `BGS-TRACE-734` | None registered | 3 |
| [BGS-TRACE-736](../mathematics/fixed-map/physical_native_anchored_short_overlap.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-734`, `BGS-TRACE-735` | None registered | 1 |
| [BGS-TRACE-737](../mathematics/fixed-map/physical_native_zero_lift_contact_order.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-728`, `BGS-TRACE-734`, `BGS-TRACE-736` | None registered | 1 |
| [BGS-TRACE-738](../mathematics/fixed-map/physical_native_terminal_charge_screen.md) | proved | `BGS-TRACE-443`, `BGS-TRACE-711`, `BGS-TRACE-733`, `BGS-TRACE-734`, `BGS-TRACE-735` | None registered | 1 |
| [BGS-TRACE-739](../mathematics/fixed-map/physical_native_balanced_weyl_defect.md) | proved | `BGS-TRACE-733`, `BGS-TRACE-735`, `BGS-TRACE-737`, `BGS-TRACE-738` | None registered | 0 |
| [BGS-TRACE-740](../mathematics/fixed-map/physical_native_unmarked_deck_planck_test.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-672`, `BGS-TRACE-709`, `BGS-TRACE-710`, `BGS-TRACE-711`, `BGS-TRACE-717` | None registered | 11 |
| [BGS-TRACE-741](../mathematics/fixed-map/physical_native_clean_blank_threshold.md) | proved | `BGS-TRACE-740` | None registered | 11 |
| [BGS-TRACE-742](../mathematics/fixed-map/physical_native_rough_positive_packet.md) | proved | `BGS-FM-006`, `BGS-TRACE-683`, `BGS-TRACE-709`, `BGS-TRACE-710`, `BGS-TRACE-740` | None registered | 0 |
| [BGS-TRACE-743](../mathematics/fixed-map/physical_native_7power_partial_quadrature.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-674` | None registered | 1 |
| [BGS-TRACE-744](../mathematics/fixed-map/physical_native_7power_partial_cubic.md) | proved | `BGS-TRACE-743` | None registered | 1 |
| [BGS-TRACE-745](../mathematics/fixed-map/physical_native_single_kick_quartic.md) | proved | `BGS-TRACE-699`, `BGS-TRACE-701` | None registered | 0 |
| [BGS-TRACE-746](../mathematics/fixed-map/physical_native_exact_zero_resonant_masks.md) | proved | `BGS-TRACE-701`, `BGS-TRACE-704` | None registered | 2 |
| [BGS-TRACE-747](../mathematics/fixed-map/physical_native_ordered_coarse_packets.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-699`, `BGS-TRACE-701`, `BGS-TRACE-746` | None registered | 15 |
| [BGS-TRACE-748](../mathematics/fixed-map/physical_native_bare_complement_transport.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-696`, `BGS-TRACE-699`, `BGS-TRACE-746`, `BGS-TRACE-747` | None registered | 2 |
| [BGS-TRACE-749](../mathematics/fixed-map/physical_native_marked_log_frame.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-113`, `BGS-TRACE-689`, `BGS-TRACE-744`, `BGS-TRACE-747`, `BGS-TRACE-748` | None registered | 3 |
| [BGS-TRACE-750](../mathematics/fixed-map/physical_native_full_position_frame.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-481` | None registered | 3 |
| [BGS-TRACE-751](../mathematics/fixed-map/physical_native_dense_position_primitive_complement.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-113`, `BGS-TRACE-433`, `BGS-TRACE-481`, `BGS-TRACE-689`, `BGS-TRACE-696`, `BGS-TRACE-728`, `BGS-TRACE-750` | None registered | 0 |
| [BGS-TRACE-752](../mathematics/fixed-map/physical_native_open_weyl_cone_frame.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-501`, `BGS-TRACE-690`, `BGS-TRACE-696` | None registered | 1 |
| [BGS-TRACE-753](../mathematics/fixed-map/physical_native_pinned_cayley_pair_probe.md) | proved | `BGS-FM-001`, `BGS-FM-029`, `BGS-TRACE-696`, `BGS-TRACE-749` | None registered | 0 |
| [BGS-TRACE-754](../mathematics/fixed-map/physical_native_pinned_fermionic_profile.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-393`, `BGS-TRACE-638`, `BGS-TRACE-696`, `BGS-TRACE-747`, `BGS-TRACE-749` | None registered | 0 |
| [BGS-TRACE-755](../mathematics/fixed-map/physical_native_pinned_return_channels.md) | proved | `BGS-FM-007`, `BGS-TRACE-543`, `BGS-TRACE-727` | None registered | 5 |
| [BGS-TRACE-756](../mathematics/fixed-map/physical_native_pinned_open_slab_escape.md) | proved | `BGS-FM-007`, `BGS-TRACE-113`, `BGS-TRACE-755` | None registered | 4 |
| [BGS-TRACE-757](../mathematics/fixed-map/physical_native_pinned_fine_matching.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-728`, `BGS-TRACE-756` | None registered | 1 |
| [BGS-TRACE-758](../mathematics/fixed-map/physical_native_pinned_critical_sparsity.md) | proved | `BGS-TRACE-481`, `BGS-TRACE-728`, `BGS-TRACE-750` | None registered | 1 |
| [BGS-TRACE-759](../mathematics/fixed-map/physical_native_pinned_singleton_word_hole.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-750`, `BGS-TRACE-757` | None registered | 0 |
| [BGS-TRACE-760](../mathematics/fixed-map/physical_native_pinned_three_chart_sparsity.md) | proved | `BGS-TRACE-481`, `BGS-TRACE-728`, `BGS-TRACE-758` | None registered | 1 |
| [BGS-TRACE-761](../mathematics/fixed-map/physical_native_pinned_monitored_stability.md) | proved | `BGS-TRACE-017`, `BGS-TRACE-481`, `BGS-TRACE-755` | None registered | 0 |
| [BGS-TRACE-762](../mathematics/fixed-map/physical_native_pinned_killed_cone.md) | proved | `BGS-TRACE-690`, `BGS-TRACE-752` | None registered | 2 |
| [BGS-TRACE-763](../mathematics/fixed-map/physical_native_pinned_relative_channel.md) | proved | `BGS-FM-001`, `BGS-TRACE-496` | None registered | 0 |
| [BGS-TRACE-764](../mathematics/fixed-map/physical_native_reflected_relative_decks.md) | proved | `BGS-TRACE-496`, `BGS-TRACE-500`, `BGS-TRACE-501` | None registered | 0 |
| [BGS-TRACE-765](../mathematics/fixed-map/physical_native_corrected_prequantum_bridge.md) | proved | `BGS-FM-001`, `BGS-TRACE-106`, `BGS-TRACE-115`, `BGS-TRACE-116` | None registered | 108 |
| [BGS-TRACE-766](../mathematics/fixed-map/physical_native_corrected_prequantum_marked.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-501`, `BGS-TRACE-747`, `BGS-TRACE-765` | None registered | 10 |
| [BGS-TRACE-767](../mathematics/fixed-map/physical_native_corrected_crossed_chord_ward.md) | proved | `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 0 |
| [BGS-TRACE-768](../mathematics/fixed-map/physical_native_negative_ap_relinked_primitive_family.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-112`, `BGS-TRACE-115`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-765` | None registered | 22 |
| [BGS-TRACE-769](../mathematics/fixed-map/physical_native_growing_ap_cartesian_degeneracies.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-768` | None registered | 1 |
| [BGS-TRACE-770](../mathematics/fixed-map/physical_native_intrinsic_three_port_macroscopic_smooth_cancellation.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-768` | None registered | 5 |
| [BGS-TRACE-771](../mathematics/fixed-map/physical_native_free_time_hard_aperture_extensive_compensation.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-768`, `BGS-TRACE-769`, `BGS-TRACE-770` | None registered | 2 |
| [BGS-TRACE-772](../mathematics/fixed-map/physical_native_canonical_comparable_relinking.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-770` | None registered | 14 |
| [BGS-TRACE-773](../mathematics/fixed-map/physical_native_canonical_three_port_all_quantum_close_ratios.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-770`, `BGS-TRACE-772` | None registered | 6 |
| [BGS-TRACE-774](../mathematics/fixed-map/physical_native_full_hard_quantum_close_three_port_section.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-770`, `BGS-TRACE-772`, `BGS-TRACE-773` | None registered | 4 |
| [BGS-TRACE-775](../mathematics/fixed-map/physical_native_hard_three_port_oscillatory_exterior.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-768`, `BGS-TRACE-774` | None registered | 2 |
| [BGS-TRACE-776](../mathematics/fixed-map/physical_native_hard_last_wall_integer_negative.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-115`, `BGS-TRACE-599`, `BGS-TRACE-684`, `BGS-TRACE-768`, `BGS-TRACE-774`, `BGS-TRACE-775` | None registered | 3 |
| [BGS-TRACE-777](../mathematics/fixed-map/physical_native_hard_thin_shell_order_one.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-770`, `BGS-TRACE-774`, `BGS-TRACE-775`, `BGS-TRACE-776` | None registered | 0 |
| [BGS-TRACE-778](../mathematics/fixed-map/physical_native_global_odd_level_shift_action_localization.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-115`, `BGS-TRACE-765`, `BGS-TRACE-768` | None registered | 5 |
| [BGS-TRACE-779](../mathematics/fixed-map/physical_native_all_power_spectral_reflection.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-FM-024`, `BGS-FM-025` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-780](../mathematics/fixed-map/physical_native_exact_finite_relinking_phase.md) | proved | `BGS-TRACE-604`, `BGS-TRACE-765`, `BGS-TRACE-772` | None registered | 14 |
| [BGS-TRACE-781](../mathematics/fixed-map/physical_native_abstract_constrained_green_arcs.md) | proved | `BGS-TRACE-780` | None registered | 0 |
| [BGS-TRACE-782](../mathematics/fixed-map/physical_native_all_power_weyl_stabilizer.md) | proved | `BGS-FM-008`, `BGS-FM-010`, `BGS-FM-024`, `BGS-TRACE-779` | None registered | 3 |
| [BGS-TRACE-783](../mathematics/fixed-map/physical_native_half_translation_majorant_separation.md) | proved | `BGS-FM-001`, `BGS-TRACE-609`, `BGS-TRACE-765`, `BGS-TRACE-778` | None registered | 1 |
| [BGS-TRACE-784](../mathematics/fixed-map/physical_native_high_order_flat_action_filters.md) | proved | `BGS-TRACE-765`, `BGS-TRACE-778` | None registered | 0 |
| [BGS-TRACE-785](../mathematics/fixed-map/physical_native_dimension_window_pressure_cap.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-725`, `BGS-TRACE-765`, `BGS-TRACE-778`, `BGS-TRACE-783` | None registered | 0 |
| [BGS-TRACE-786](../mathematics/fixed-map/physical_native_41power_two_clock_weights.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-672`, `BGS-TRACE-765` | None registered | 41 |
| [BGS-TRACE-787](../mathematics/fixed-map/physical_native_uniform_mixed_trace_and_return_deletion.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-747`, `BGS-TRACE-765`, `BGS-TRACE-776`, `BGS-TRACE-786` | None registered | 5 |
| [BGS-TRACE-788](../mathematics/fixed-map/physical_native_affine_transversality_squeezed_packets.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-599`, `BGS-TRACE-747`, `BGS-TRACE-776`, `BGS-TRACE-787` | None registered | 5 |
| [BGS-TRACE-789](../mathematics/fixed-map/physical_native_long_clock_gaussian_trace.md) | proved | `BGS-TRACE-374`, `BGS-TRACE-416` | None registered | 5 |
| [BGS-TRACE-790](../mathematics/fixed-map/physical_native_macroscopic_coarse_commutant.md) | proved | `BGS-TRACE-747`, `BGS-TRACE-765`, `BGS-TRACE-786`, `BGS-TRACE-787` | None registered | 5 |
| [BGS-TRACE-791](../mathematics/fixed-map/physical_native_short_imbalance_signed_sector.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772`, `BGS-TRACE-774`, `BGS-TRACE-780` | None registered | 3 |
| [BGS-TRACE-792](../mathematics/fixed-map/physical_native_virtual_exchange.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772`, `BGS-TRACE-780`, `BGS-TRACE-791` | None registered | 2 |
| [BGS-TRACE-793](../mathematics/fixed-map/physical_native_all_times_three_cut.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772`, `BGS-TRACE-773`, `BGS-TRACE-780`, `BGS-TRACE-792` | None registered | 1 |
| [BGS-TRACE-794](../mathematics/fixed-map/physical_native_balanced_cycles.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772`, `BGS-TRACE-773`, `BGS-TRACE-780`, `BGS-TRACE-792`, `BGS-TRACE-793` | None registered | 4 |
| [BGS-TRACE-795](../mathematics/fixed-map/physical_native_discriminant_band_criterion.md) | proved | `BGS-FM-008`, `BGS-TRACE-007`, `BGS-TRACE-113` | None registered | 16 |
| [BGS-TRACE-796](../mathematics/fixed-map/physical_native_variance_band_criterion.md) | proved | `BGS-TRACE-455`, `BGS-TRACE-723`, `BGS-TRACE-795` | None registered | 2 |
| [BGS-TRACE-797](../mathematics/fixed-map/physical_native_growing_killed_echo_obstruction.md) | proved | `BGS-FM-029`, `BGS-TRACE-112`, `BGS-TRACE-747`, `BGS-TRACE-762`, `BGS-TRACE-765`, `BGS-TRACE-787`, `BGS-TRACE-790` | None registered | 0 |
| [BGS-TRACE-798](../mathematics/fixed-map/physical_native_rotation_meeting_deficit.md) | proved | `BGS-FM-021`, `BGS-TRACE-762` | None registered | 4 |
| [BGS-TRACE-799](../mathematics/fixed-map/physical_native_exact_seven_code_subtotal.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-551`, `BGS-TRACE-672` | None registered | 4 |
| [BGS-TRACE-800](../mathematics/fixed-map/physical_native_near_code_saturation.md) | proved | `BGS-FM-001`, `BGS-TRACE-497`, `BGS-TRACE-799` | None registered | 5 |
| [BGS-TRACE-801](../mathematics/fixed-map/physical_native_one_pulse_sharp_discrepancies.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-629`, `BGS-TRACE-672`, `BGS-TRACE-799` | None registered | 4 |
| [BGS-TRACE-802](../mathematics/fixed-map/physical_native_full_exterior_action_pressure.md) | proved | `BGS-FM-006`, `BGS-TRACE-599`, `BGS-TRACE-625`, `BGS-TRACE-768`, `BGS-TRACE-799`, `BGS-TRACE-800`, `BGS-TRACE-801` | None registered | 9 |
| [BGS-TRACE-803](../mathematics/fixed-map/physical_native_coarse_sector_escape_and_visits.md) | proved | `BGS-FM-001`, `BGS-TRACE-790` | None registered | 3 |
| [BGS-TRACE-804](../mathematics/fixed-map/physical_native_critical_directed_sector_profile.md) | proved | `BGS-FM-001`, `BGS-TRACE-803` | None registered | 4 |
| [BGS-TRACE-805](../mathematics/fixed-map/physical_native_three_letter_chirality_reverse_pass.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-FM-007`, `BGS-TRACE-799`, `BGS-TRACE-800` | None registered | 0 |
| [BGS-TRACE-806](../mathematics/fixed-map/physical_native_41power_double_abel.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-782`, `BGS-TRACE-786` | None registered | 6 |
| [BGS-TRACE-807](../mathematics/fixed-map/physical_native_41_cayley_spectral_barriers.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-786`, `BGS-TRACE-806` | None registered | 20 |
| [BGS-TRACE-808](../mathematics/fixed-map/physical_native_41_n33_quartic_chronology_defect.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-786`, `BGS-TRACE-806`, `BGS-TRACE-807` | None registered | 1 |
| [BGS-TRACE-809](../mathematics/fixed-map/physical_native_41_n33_T22_pairable_reduction.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-786`, `BGS-TRACE-806`, `BGS-TRACE-808` | None registered | 7 |
| [BGS-TRACE-810](../mathematics/fixed-map/physical_native_41_n33_T22_signed_depth_families.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-806`, `BGS-TRACE-809` | None registered | 1 |
| [BGS-TRACE-811](../mathematics/fixed-map/physical_native_41_n33_T22_projected_ball_resummation.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-809`, `BGS-TRACE-810` | None registered | 1 |
| [BGS-TRACE-812](../mathematics/fixed-map/physical_native_41_n33_central_second_drift.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-809`, `BGS-TRACE-811` | None registered | 0 |
| [BGS-TRACE-813](../mathematics/fixed-map/physical_native_41_n33_full_M_orbit_local_trace.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-806`, `BGS-TRACE-809` | None registered | 12 |
| [BGS-TRACE-814](../mathematics/fixed-map/physical_native_41_all_order_two_energy_switching.md) | proved | `BGS-TRACE-786` | None registered | 2 |
| [BGS-TRACE-815](../mathematics/fixed-map/physical_native_41_n33_two_energy_signed_cutoff.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-813`, `BGS-TRACE-814` | None registered | 1 |
| [BGS-TRACE-816](../mathematics/fixed-map/physical_native_41_three_energy_switching_SU3.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-814` | None registered | 2 |
| [BGS-TRACE-817](../mathematics/fixed-map/physical_native_41_full_prefix_bessel.md) | proved | `BGS-TRACE-816` | None registered | 2 |
| [BGS-TRACE-818](../mathematics/fixed-map/physical_native_41_coarsened_prefix_signed_cancellation.md) | proved | `BGS-TRACE-816`, `BGS-TRACE-817` | None registered | 1 |
| [BGS-TRACE-819](../mathematics/fixed-map/physical_native_41_multiport_prefix_returns.md) | proved | `BGS-TRACE-817`, `BGS-TRACE-818` | None registered | 1 |
| [BGS-TRACE-820](../mathematics/fixed-map/physical_native_41_full_residue_spin_echo.md) | proved | `BGS-TRACE-819` | None registered | 1 |
| [BGS-TRACE-821](../mathematics/fixed-map/physical_native_41_dark_cycle_rare_compensation.md) | proved | `BGS-TRACE-803`, `BGS-TRACE-820` | None registered | 1 |
| [BGS-TRACE-822](../mathematics/fixed-map/physical_native_41_n33_dark_boundary_switches.md) | proved | `BGS-TRACE-821` | None registered | 0 |
| [BGS-TRACE-823](../mathematics/fixed-map/physical_native_canonical_high_site_contacts.md) | proved | `BGS-TRACE-755`, `BGS-TRACE-798` | None registered | 2 |
| [BGS-TRACE-824](../mathematics/fixed-map/physical_native_canonical_high_site_contact_power_tail.md) | proved | `BGS-TRACE-755`, `BGS-TRACE-823` | None registered | 4 |
| [BGS-TRACE-825](../mathematics/fixed-map/physical_native_41_n33_full_first_period_two_energy_gauges.md) | proved | `BGS-TRACE-813` | None registered | 11 |
| [BGS-TRACE-826](../mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md) | proved | `BGS-FM-005`, `BGS-FM-007`, `BGS-FM-008`, `BGS-TRACE-113` | `EXT-POPESCU-2023` | 38 |
| [BGS-TRACE-827](../mathematics/fixed-map/physical_native_exact_geometric_level_one_amplifier.md) | proved | `BGS-FM-001`, `BGS-TRACE-625`, `BGS-TRACE-765`, `BGS-TRACE-802` | None registered | 9 |
| [BGS-TRACE-828](../mathematics/fixed-map/physical_native_raw_action_layers_and_alias_projection.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-113`, `BGS-TRACE-115`, `BGS-TRACE-116`, `BGS-TRACE-625`, `BGS-TRACE-802`, `BGS-TRACE-827` | None registered | 1 |
| [BGS-TRACE-829](../mathematics/fixed-map/physical_native_41_n33_small_gaps_from_first_return.md) | proved | `BGS-TRACE-825` | None registered | 2 |
| [BGS-TRACE-830](../mathematics/fixed-map/physical_native_41_n33_sharp_cartan_small_gaps.md) | proved | `BGS-TRACE-825`, `BGS-TRACE-829` | None registered | 2 |
| [BGS-TRACE-831](../mathematics/fixed-map/physical_native_41_n33_two_return_canonical_sign_certificate.md) | proved | `BGS-TRACE-825` | None registered | 1 |
| [BGS-TRACE-832](../mathematics/fixed-map/physical_native_41_n33_grouped_first_return.md) | proved | `BGS-TRACE-825` | None registered | 12 |
| [BGS-TRACE-833](../mathematics/fixed-map/physical_native_41_n33_gaps_from_grouped_return.md) | proved | `BGS-TRACE-830`, `BGS-TRACE-831`, `BGS-TRACE-832` | None registered | 0 |
| [BGS-TRACE-834](../mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-786`, `BGS-TRACE-813`, `BGS-TRACE-815`, `BGS-TRACE-825` | None registered | 7 |
| [BGS-TRACE-835](../mathematics/fixed-map/physical_native_signed_weyl_fold_compensation.md) | proved | `BGS-TRACE-728` | None registered | 7 |
| [BGS-TRACE-836](../mathematics/fixed-map/physical_native_two_window_negative_boolean_sector.md) | proved | `BGS-TRACE-728`, `BGS-TRACE-835` | None registered | 1 |
| [BGS-TRACE-837](../mathematics/fixed-map/physical_native_growing_reversal_hierarchy.md) | proved | `BGS-TRACE-089`, `BGS-TRACE-113`, `BGS-TRACE-728`, `BGS-TRACE-835`, `BGS-TRACE-836` | `EXT-PITTEL-2016` | 6 |
| [BGS-TRACE-838](../mathematics/fixed-map/physical_native_fixed_tau_near_full_weighted_pressure_register.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-625` | `EXT-DJN-2022`, `EXT-VACOSSIN-2024` | 4 |
| [BGS-TRACE-839](../mathematics/fixed-map/physical_native_fixed_tau_shrinking_seam_guard_union.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-838` | None registered | 0 |
| [BGS-TRACE-840](../mathematics/fixed-map/physical_native_fixed_tau_schedule_uniform_register.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-756`, `BGS-TRACE-838` | `EXT-NEWHOUSE-1979` | 1 |
| [BGS-TRACE-841](../mathematics/fixed-map/physical_native_fixed_tau_smooth_physical_register_marks.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-838`, `BGS-TRACE-840` | None registered | 1 |
| [BGS-TRACE-842](../mathematics/fixed-map/physical_native_fixed_tau_hard_rooted_pressure_drop.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-838`, `BGS-TRACE-841` | None registered | 0 |
| [BGS-TRACE-843](../mathematics/fixed-map/physical_native_fixed_tau_smooth_planck_pairs.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-496`, `BGS-TRACE-500`, `BGS-TRACE-501`, `BGS-TRACE-625`, `BGS-TRACE-651`, `BGS-TRACE-690`, `BGS-TRACE-749` | None registered | 2 |
| [BGS-TRACE-844](../mathematics/fixed-map/physical_native_true_contracting_leaf_weyl_dispersion.md) | proved | `BGS-FM-001`, `BGS-FM-016`, `BGS-TRACE-843` | None registered | 0 |
| [BGS-TRACE-845](../mathematics/fixed-map/physical_native_fixed_tau_high_scattering_cayley.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-500`, `BGS-TRACE-501`, `BGS-TRACE-843` | None registered | 0 |
| [BGS-TRACE-846](../mathematics/fixed-map/physical_native_41_n33_local_void_and_green_cue.md) | proved | `BGS-FM-008`, `BGS-TRACE-832` | None registered | 2 |
| [BGS-TRACE-847](../mathematics/fixed-map/physical_native_uncorrected_orbit_spectral_response.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-416`, `BGS-TRACE-765`, `BGS-TRACE-778` | None registered | 7 |
| [BGS-TRACE-848](../mathematics/fixed-map/physical_native_feedback_linear_and_raw_resonance.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-410`, `BGS-TRACE-416`, `BGS-TRACE-625`, `BGS-TRACE-765`, `BGS-TRACE-779`, `BGS-TRACE-802`, `BGS-TRACE-827`, `BGS-TRACE-828`, `BGS-TRACE-847` | `EXT-PP-1990` | 1 |
| [BGS-TRACE-849](../mathematics/fixed-map/physical_native_port_clock_diagonal_and_reversal.md) | proved | `BGS-FM-001`, `BGS-FM-007`, `BGS-FM-021`, `BGS-TRACE-756` | None registered | 33 |
| [BGS-TRACE-850](../mathematics/fixed-map/physical_native_port_occupation_compensation.md) | proved | `BGS-FM-007`, `BGS-TRACE-088`, `BGS-TRACE-683`, `BGS-TRACE-849` | None registered | 2 |
| [BGS-TRACE-851](../mathematics/fixed-map/physical_native_two_cavity_off_chord_feedback.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-478`, `BGS-TRACE-849`, `BGS-TRACE-850` | None registered | 0 |
| [BGS-TRACE-852](../mathematics/fixed-map/physical_native_marked_rotation_resonant_difference.md) | proved | `BGS-FM-021`, `BGS-TRACE-786`, `BGS-TRACE-804`, `BGS-TRACE-849` | None registered | 8 |
| [BGS-TRACE-853](../mathematics/fixed-map/physical_native_growing_nearmatch_cancellation.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852` | None registered | 1 |
| [BGS-TRACE-854](../mathematics/fixed-map/physical_native_fixed_asynchronous_surgery.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852` | None registered | 2 |
| [BGS-TRACE-855](../mathematics/fixed-map/physical_native_linear_hamming_schur_log.md) | proved | `BGS-FM-021`, `BGS-TRACE-594`, `BGS-TRACE-740`, `BGS-TRACE-849`, `BGS-TRACE-852`, `BGS-TRACE-853` | None registered | 2 |
| [BGS-TRACE-856](../mathematics/fixed-map/physical_native_half_turn_overlap_component.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852`, `BGS-TRACE-855` | None registered | 2 |
| [BGS-TRACE-857](../mathematics/fixed-map/physical_native_sharp_port_seam_clock.md) | proved | `BGS-FM-001`, `BGS-FM-007`, `BGS-TRACE-756`, `BGS-TRACE-849` | None registered | 0 |
| [BGS-TRACE-858](../mathematics/fixed-map/physical_native_general_fixed_maximal_edits.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852`, `BGS-TRACE-854` | None registered | 0 |
| [BGS-TRACE-859](../mathematics/fixed-map/physical_native_exact_half_full_fixed_order_overlap.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852`, `BGS-TRACE-855`, `BGS-TRACE-856` | None registered | 8 |
| [BGS-TRACE-860](../mathematics/fixed-map/physical_native_lone_pair_spectator_clocks.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852`, `BGS-TRACE-856` | None registered | 4 |
| [BGS-TRACE-861](../mathematics/fixed-map/physical_native_pure_rows_large_order_overlap.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-852`, `BGS-TRACE-859` | None registered | 5 |
| [BGS-TRACE-862](../mathematics/fixed-map/physical_native_nearest_full_two_lag_half.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-854`, `BGS-TRACE-859` | None registered | 1 |
| [BGS-TRACE-863](../mathematics/fixed-map/physical_native_static_mixed_all_generators.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-859`, `BGS-TRACE-861` | None registered | 4 |
| [BGS-TRACE-864](../mathematics/fixed-map/physical_native_ward_tagged_spectator.md) | proved | `BGS-TRACE-473`, `BGS-TRACE-798`, `BGS-TRACE-849`, `BGS-TRACE-860` | None registered | 4 |
| [BGS-TRACE-865](../mathematics/fixed-map/physical_native_three_row_nearest_static.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-859`, `BGS-TRACE-861`, `BGS-TRACE-863` | None registered | 2 |
| [BGS-TRACE-866](../mathematics/fixed-map/physical_native_native_sparsification_barrier.md) | proved | `BGS-TRACE-849` | None registered | 0 |
| [BGS-TRACE-867](../mathematics/fixed-map/physical_native_signed_gram_joint_abel.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-860`, `BGS-TRACE-864` | None registered | 3 |
| [BGS-TRACE-868](../mathematics/fixed-map/physical_native_separated_dynamic_strings.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-859`, `BGS-TRACE-862`, `BGS-TRACE-863`, `BGS-TRACE-865` | None registered | 3 |
| [BGS-TRACE-869](../mathematics/fixed-map/physical_native_negative_nonrotation_contact.md) | proved | `BGS-TRACE-798`, `BGS-TRACE-849`, `BGS-TRACE-864`, `BGS-TRACE-867` | None registered | 2 |
| [BGS-TRACE-870](../mathematics/fixed-map/physical_native_uncut_positive_no_meet_lower.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-860`, `BGS-TRACE-867`, `BGS-TRACE-869` | None registered | 1 |
| [BGS-TRACE-871](../mathematics/fixed-map/physical_native_translated_triangle_contact.md) | proved | `BGS-TRACE-798`, `BGS-TRACE-867`, `BGS-TRACE-869` | None registered | 0 |
| [BGS-TRACE-872](../mathematics/fixed-map/physical_native_functional_contour_large_h.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-859`, `BGS-TRACE-861`, `BGS-TRACE-863`, `BGS-TRACE-865`, `BGS-TRACE-868` | None registered | 6 |
| [BGS-TRACE-873](../mathematics/fixed-map/physical_native_coarea_return_gap_transport.md) | proved | `BGS-FM-001`, `BGS-TRACE-849`, `BGS-TRACE-860`, `BGS-TRACE-870` | None registered | 1 |
| [BGS-TRACE-874](../mathematics/fixed-map/physical_native_generic_functional_lags.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-859`, `BGS-TRACE-861`, `BGS-TRACE-863`, `BGS-TRACE-868`, `BGS-TRACE-872` | None registered | 0 |
| [BGS-TRACE-875](../mathematics/fixed-map/physical_native_separated_nil_double_gas.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-859`, `BGS-TRACE-868`, `BGS-TRACE-872` | None registered | 4 |
| [BGS-TRACE-876](../mathematics/fixed-map/physical_native_third_clock_split_join_ward.md) | proved | `BGS-TRACE-473`, `BGS-TRACE-849`, `BGS-TRACE-864`, `BGS-TRACE-873` | None registered | 2 |
| [BGS-TRACE-877](../mathematics/fixed-map/physical_native_protected_consecutive_nil_runs.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-872`, `BGS-TRACE-875` | None registered | 3 |
| [BGS-TRACE-878](../mathematics/fixed-map/physical_native_corrected_local_ward.md) | proved | `BGS-TRACE-473`, `BGS-TRACE-849`, `BGS-TRACE-861`, `BGS-TRACE-864`, `BGS-TRACE-876` | None registered | 3 |
| [BGS-TRACE-879](../mathematics/fixed-map/physical_native_all_dates_corrected_ward.md) | proved | `BGS-TRACE-878` | None registered | 1 |
| [BGS-TRACE-880](../mathematics/fixed-map/physical_native_cover_periodic_localization.md) | proved | `BGS-TRACE-473`, `BGS-TRACE-878`, `BGS-TRACE-879` | None registered | 11 |
| [BGS-TRACE-881](../mathematics/fixed-map/physical_native_guarded_mixed_nil_double_packets.md) | proved | `BGS-TRACE-872`, `BGS-TRACE-875`, `BGS-TRACE-877` | None registered | 3 |
| [BGS-TRACE-882](../mathematics/fixed-map/physical_native_cover_rotation_paucity.md) | proved | `BGS-TRACE-880` | None registered | 4 |
| [BGS-TRACE-883](../mathematics/fixed-map/physical_native_cover_green_locality.md) | proved | `BGS-TRACE-880`, `BGS-TRACE-882` | None registered | 6 |
| [BGS-TRACE-884](../mathematics/fixed-map/physical_native_exact_action_four_corner.md) | proved | `BGS-TRACE-880`, `BGS-TRACE-883` | None registered | 2 |
| [BGS-TRACE-885](../mathematics/fixed-map/physical_native_cover_green_pair_absolute_mass.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-880`, `BGS-TRACE-882`, `BGS-TRACE-883` | None registered | 8 |
| [BGS-TRACE-886](../mathematics/fixed-map/physical_native_ranked_contact_green.md) | proved | `BGS-TRACE-880`, `BGS-TRACE-883` | None registered | 2 |
| [BGS-TRACE-887](../mathematics/fixed-map/physical_native_nearest_two_row_stack.md) | proved | `BGS-TRACE-872`, `BGS-TRACE-875`, `BGS-TRACE-877`, `BGS-TRACE-881` | None registered | 2 |
| [BGS-TRACE-888](../mathematics/fixed-map/physical_native_orbit_phase_regrouping.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-883`, `BGS-TRACE-884`, `BGS-TRACE-885`, `BGS-TRACE-886` | None registered | 1 |
| [BGS-TRACE-889](../mathematics/fixed-map/physical_native_gibbs_contact_orbit_pairs.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-883`, `BGS-TRACE-885`, `BGS-TRACE-888` | None registered | 3 |
| [BGS-TRACE-890](../mathematics/fixed-map/physical_native_hard_seam_obstruction.md) | proved | `BGS-TRACE-849`, `BGS-TRACE-872`, `BGS-TRACE-881`, `BGS-TRACE-886`, `BGS-TRACE-887` | None registered | 1 |
| [BGS-TRACE-891](../mathematics/fixed-map/physical_native_open_alias_contact_entropy.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-882`, `BGS-TRACE-883`, `BGS-TRACE-885`, `BGS-TRACE-889` | None registered | 5 |
| [BGS-TRACE-892](../mathematics/fixed-map/physical_native_all_date_contact_diagonal.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-880`, `BGS-TRACE-889`, `BGS-TRACE-891` | None registered | 5 |
| [BGS-TRACE-893](../mathematics/fixed-map/physical_native_planck_contact_threshold.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-882`, `BGS-TRACE-885`, `BGS-TRACE-889`, `BGS-TRACE-891`, `BGS-TRACE-892` | None registered | 6 |
| [BGS-TRACE-894](../mathematics/fixed-map/physical_native_critical_impulse_planck.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-880`, `BGS-TRACE-885`, `BGS-TRACE-891`, `BGS-TRACE-892`, `BGS-TRACE-893` | None registered | 1 |
| [BGS-TRACE-895](../mathematics/fixed-map/physical_native_connected_overlap_patch.md) | proved | `BGS-TRACE-875`, `BGS-TRACE-877`, `BGS-TRACE-881`, `BGS-TRACE-887`, `BGS-TRACE-890` | None registered | 0 |
| [BGS-TRACE-896](../mathematics/fixed-map/physical_native_critical_planck_total.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-880`, `BGS-TRACE-884`, `BGS-TRACE-885`, `BGS-TRACE-891`, `BGS-TRACE-892`, `BGS-TRACE-893`, `BGS-TRACE-894` | None registered | 11 |
| [BGS-TRACE-897](../mathematics/fixed-map/physical_native_canonical_long_encounter.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-849`, `BGS-TRACE-885`, `BGS-TRACE-893`, `BGS-TRACE-896` | None registered | 17 |
| [BGS-TRACE-898](../mathematics/fixed-map/physical_native_native_q_critical_union.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-885`, `BGS-TRACE-891`, `BGS-TRACE-893`, `BGS-TRACE-896`, `BGS-TRACE-897` | None registered | 6 |
| [BGS-TRACE-899](../mathematics/fixed-map/physical_native_bare_canonical_complement.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-897` | None registered | 11 |
| [BGS-TRACE-900](../mathematics/fixed-map/physical_native_raw_gaussian_channel.md) | proved | `BGS-TRACE-473`, `BGS-TRACE-878`, `BGS-TRACE-880`, `BGS-TRACE-898` | None registered | 6 |
| [BGS-TRACE-901](../mathematics/fixed-map/physical_native_raw_boolean_encounter_union.md) | proved | `BGS-TRACE-897`, `BGS-TRACE-898`, `BGS-TRACE-900` | None registered | 4 |
| [BGS-TRACE-902](../mathematics/fixed-map/physical_native_sparse_torsion_complement.md) | proved | `BGS-TRACE-497`, `BGS-TRACE-800`, `BGS-TRACE-897`, `BGS-TRACE-899` | None registered | 2 |
| [BGS-TRACE-903](../mathematics/fixed-map/physical_native_relink_compensation_complement.md) | proved | `BGS-TRACE-608`, `BGS-TRACE-771`, `BGS-TRACE-897`, `BGS-TRACE-898` | None registered | 2 |
| [BGS-TRACE-904](../mathematics/fixed-map/physical_native_masked_complement_low_cover.md) | proved | `BGS-TRACE-880`, `BGS-TRACE-900`, `BGS-TRACE-901` | None registered | 2 |
| [BGS-TRACE-905](../mathematics/fixed-map/physical_native_wider_raw_complement.md) | proved | `BGS-TRACE-900`, `BGS-TRACE-901`, `BGS-TRACE-904` | None registered | 2 |
| [BGS-TRACE-906](../mathematics/fixed-map/physical_native_short_raw_boolean.md) | proved | `BGS-TRACE-900`, `BGS-TRACE-901`, `BGS-TRACE-905` | None registered | 1 |
| [BGS-TRACE-907](../mathematics/fixed-map/physical_native_rare_noise_norm_barrier.md) | proved | `BGS-TRACE-900` | None registered | 0 |
| [BGS-TRACE-908](../mathematics/fixed-map/physical_native_dense_survivor_relink.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-601`, `BGS-TRACE-608`, `BGS-TRACE-771`, `BGS-TRACE-800`, `BGS-TRACE-897`, `BGS-TRACE-902`, `BGS-TRACE-903` | None registered | 1 |
| [BGS-TRACE-909](../mathematics/fixed-map/physical_native_short_raw_masked_cover.md) | proved | `BGS-TRACE-880`, `BGS-TRACE-900`, `BGS-TRACE-901`, `BGS-TRACE-904`, `BGS-TRACE-905`, `BGS-TRACE-906` | None registered | 0 |
| [BGS-TRACE-910](../mathematics/fixed-map/physical_native_colour_resolved_complement.md) | proved | `BGS-TRACE-609`, `BGS-TRACE-610`, `BGS-TRACE-800`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-898`, `BGS-TRACE-902` | None registered | 2 |
| [BGS-TRACE-911](../mathematics/fixed-map/physical_native_compact_contrast.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-618` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-912](../mathematics/fixed-map/physical_native_stable_packing.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-601`, `BGS-TRACE-604`, `BGS-TRACE-607`, `BGS-TRACE-609`, `BGS-TRACE-903`, `BGS-TRACE-908`, `BGS-TRACE-910` | None registered | 2 |
| [BGS-TRACE-913](../mathematics/fixed-map/physical_native_exposed_strip.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-618`, `BGS-TRACE-911` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-914](../mathematics/fixed-map/physical_native_short_clock_hall.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-609`, `BGS-TRACE-910`, `BGS-TRACE-912` | None registered | 6 |
| [BGS-TRACE-915](../mathematics/fixed-map/physical_native_far_cotangent.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-416`, `BGS-TRACE-610`, `BGS-TRACE-613`, `BGS-TRACE-789`, `BGS-TRACE-848`, `BGS-TRACE-911` | None registered | 2 |
| [BGS-TRACE-916](../mathematics/fixed-map/physical_native_dense_exchange.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-609`, `BGS-TRACE-780`, `BGS-TRACE-912`, `BGS-TRACE-914` | None registered | 3 |
| [BGS-TRACE-917](../mathematics/fixed-map/physical_native_dense_polymer.md) | proved | `BGS-TRACE-599`, `BGS-TRACE-609`, `BGS-TRACE-780`, `BGS-TRACE-914`, `BGS-TRACE-916` | None registered | 10 |
| [BGS-TRACE-918](../mathematics/fixed-map/physical_native_complex_frame.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-416`, `BGS-TRACE-610`, `BGS-TRACE-789`, `BGS-TRACE-911`, `BGS-TRACE-913`, `BGS-TRACE-915` | None registered | 3 |
| [BGS-TRACE-919](../mathematics/fixed-map/physical_native_cross_polymer.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-609`, `BGS-TRACE-914`, `BGS-TRACE-916`, `BGS-TRACE-917` | None registered | 3 |
| [BGS-TRACE-920](../mathematics/fixed-map/physical_native_typical_symbolic_geometry.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-609`, `BGS-TRACE-914`, `BGS-TRACE-916`, `BGS-TRACE-919` | None registered | 6 |
| [BGS-TRACE-921](../mathematics/fixed-map/physical_native_typical_symbolic_phase.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-607`, `BGS-TRACE-780`, `BGS-TRACE-917`, `BGS-TRACE-919`, `BGS-TRACE-920` | None registered | 6 |
| [BGS-TRACE-922](../mathematics/fixed-map/physical_native_common_low_pocket.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-416`, `BGS-TRACE-610`, `BGS-TRACE-613`, `BGS-TRACE-789`, `BGS-TRACE-915`, `BGS-TRACE-918` | None registered | 4 |
| [BGS-TRACE-923](../mathematics/fixed-map/physical_native_zero_charge_deck.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-613`, `BGS-TRACE-789`, `BGS-TRACE-918`, `BGS-TRACE-922` | None registered | 3 |
| [BGS-TRACE-924](../mathematics/fixed-map/physical_native_typical_multiway.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-780`, `BGS-TRACE-914`, `BGS-TRACE-917`, `BGS-TRACE-919`, `BGS-TRACE-920`, `BGS-TRACE-921` | None registered | 2 |
| [BGS-TRACE-925](../mathematics/fixed-map/physical_native_relative_deck_clock.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-613`, `BGS-TRACE-922`, `BGS-TRACE-923` | None registered | 7 |
| [BGS-TRACE-926](../mathematics/fixed-map/physical_native_euler_selector.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-609`, `BGS-TRACE-780`, `BGS-TRACE-914`, `BGS-TRACE-920`, `BGS-TRACE-924` | None registered | 2 |
| [BGS-TRACE-927](../mathematics/fixed-map/physical_native_relative_flat_transition.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-613`, `BGS-TRACE-922`, `BGS-TRACE-923`, `BGS-TRACE-925` | None registered | 3 |
| [BGS-TRACE-928](../mathematics/fixed-map/physical_native_primitive_chain.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-925`, `BGS-TRACE-927` | None registered | 0 |
| [BGS-TRACE-929](../mathematics/fixed-map/physical_native_phase_fibre_det2.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-607`, `BGS-TRACE-780`, `BGS-TRACE-917`, `BGS-TRACE-926` | None registered | 1 |
| [BGS-TRACE-930](../mathematics/fixed-map/physical_native_fine_euler_full_weight.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-607`, `BGS-TRACE-609`, `BGS-TRACE-780`, `BGS-TRACE-917`, `BGS-TRACE-924`, `BGS-TRACE-926`, `BGS-TRACE-929` | None registered | 1 |
| [BGS-TRACE-931](../mathematics/fixed-map/physical_native_relative_wkb_markov.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-416`, `BGS-TRACE-610`, `BGS-TRACE-613`, `BGS-TRACE-789`, `BGS-TRACE-922`, `BGS-TRACE-923`, `BGS-TRACE-925`, `BGS-TRACE-927` | None registered | 5 |
| [BGS-TRACE-932](../mathematics/fixed-map/physical_native_hamming_density.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-925`, `BGS-TRACE-927`, `BGS-TRACE-931` | None registered | 3 |
| [BGS-TRACE-933](../mathematics/fixed-map/physical_native_fixed_power_markov.md) | proved | `BGS-TRACE-925`, `BGS-TRACE-931`, `BGS-TRACE-932` | None registered | 3 |
| [BGS-TRACE-934](../mathematics/fixed-map/physical_native_rooted_contact_shells.md) | proved | `BGS-TRACE-931`, `BGS-TRACE-932`, `BGS-TRACE-933` | None registered | 3 |
| [BGS-TRACE-935](../mathematics/fixed-map/physical_native_canonical_transverse_removal.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-610`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-898`, `BGS-TRACE-930` | None registered | 4 |
| [BGS-TRACE-936](../mathematics/fixed-map/physical_native_positive_contact_density.md) | proved | `BGS-TRACE-925`, `BGS-TRACE-931`, `BGS-TRACE-932`, `BGS-TRACE-933`, `BGS-TRACE-934` | None registered | 2 |
| [BGS-TRACE-937](../mathematics/fixed-map/physical_native_majority_match_union.md) | proved | `BGS-TRACE-925`, `BGS-TRACE-933`, `BGS-TRACE-934`, `BGS-TRACE-936` | None registered | 0 |
| [BGS-TRACE-938](../mathematics/fixed-map/physical_native_bulk_stationary_alias.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-780`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-935` | None registered | 7 |
| [BGS-TRACE-939](../mathematics/fixed-map/physical_native_bare_canonical_curvature.md) | proved | `BGS-TRACE-672`, `BGS-TRACE-786`, `BGS-TRACE-806` | None registered | 10 |
| [BGS-TRACE-940](../mathematics/fixed-map/physical_native_echo_pulse_pairing.md) | proved | `BGS-TRACE-780`, `BGS-TRACE-896`, `BGS-TRACE-935`, `BGS-TRACE-938` | None registered | 2 |
| [BGS-TRACE-941](../mathematics/fixed-map/physical_native_growing_quadratic_window.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-939` | None registered | 0 |
| [BGS-TRACE-942](../mathematics/fixed-map/physical_native_macroscopic_kick_gram.md) | proved | `BGS-TRACE-747`, `BGS-TRACE-786`, `BGS-TRACE-787`, `BGS-TRACE-804` | None registered | 9 |
| [BGS-TRACE-943](../mathematics/fixed-map/physical_native_pure_pulse_chain.md) | proved | `BGS-TRACE-896`, `BGS-TRACE-935`, `BGS-TRACE-938`, `BGS-TRACE-940` | None registered | 2 |
| [BGS-TRACE-944](../mathematics/fixed-map/physical_native_averaged_displacement_pressure.md) | proved | `BGS-TRACE-610`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-898`, `BGS-TRACE-935`, `BGS-TRACE-943` | None registered | 1 |
| [BGS-TRACE-945](../mathematics/fixed-map/physical_native_constant_echo_guard.md) | proved | `BGS-TRACE-897`, `BGS-TRACE-938`, `BGS-TRACE-940`, `BGS-TRACE-943` | None registered | 1 |
| [BGS-TRACE-946](../mathematics/fixed-map/physical_native_long_blank_torsion_ceiling.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-938`, `BGS-TRACE-944` | None registered | 2 |
| [BGS-TRACE-947](../mathematics/fixed-map/physical_native_balanced_visit_twist_countermodel.md) | proved | `BGS-TRACE-803`, `BGS-TRACE-804`, `BGS-TRACE-942` | None registered | 1 |
| [BGS-TRACE-948](../mathematics/fixed-map/physical_native_signed_blank_cluster.md) | proved | `BGS-TRACE-938`, `BGS-TRACE-945`, `BGS-TRACE-946` | None registered | 0 |
| [BGS-TRACE-949](../mathematics/fixed-map/physical_native_coprime_torsion_data_ambiguity.md) | proved | `BGS-TRACE-786`, `BGS-TRACE-946`, `BGS-TRACE-947` | None registered | 0 |
| [BGS-TRACE-950](../mathematics/fixed-map/physical_native_native_coherent_joining.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-TRACE-747`, `BGS-TRACE-786`, `BGS-TRACE-804`, `BGS-TRACE-931`, `BGS-TRACE-936`, `BGS-TRACE-938`, `BGS-TRACE-942` | `EXT-ZEHNDER-2019-TORUS-FP` | 15 |
| [BGS-TRACE-951](../mathematics/fixed-map/physical_native_low_defect_weyl_echo.md) | proved | `BGS-TRACE-747`, `BGS-TRACE-786`, `BGS-TRACE-942`, `BGS-TRACE-950` | None registered | 3 |
| [BGS-TRACE-952](../mathematics/fixed-map/physical_native_upper_echo_endpoint.md) | proved | `BGS-FM-013`, `BGS-TRACE-786`, `BGS-TRACE-942`, `BGS-TRACE-950`, `BGS-TRACE-951` | None registered | 2 |
| [BGS-TRACE-953](../mathematics/fixed-map/physical_native_large_wrap_diversity.md) | proved | `BGS-TRACE-741`, `BGS-TRACE-942`, `BGS-TRACE-950`, `BGS-TRACE-951` | None registered | 4 |
| [BGS-TRACE-954](../mathematics/fixed-map/physical_native_native_wrap_graph_tracking.md) | proved | `BGS-TRACE-741`, `BGS-TRACE-942`, `BGS-TRACE-950`, `BGS-TRACE-951`, `BGS-TRACE-953` | None registered | 3 |
| [BGS-TRACE-955](../mathematics/fixed-map/physical_native_weyl_local_center_phase.md) | proved | `BGS-FM-013`, `BGS-TRACE-741`, `BGS-TRACE-942`, `BGS-TRACE-950`, `BGS-TRACE-952`, `BGS-TRACE-954` | None registered | 4 |
| [BGS-TRACE-956](../mathematics/fixed-map/physical_native_tracked_weyl_stationary.md) | proved | `BGS-FM-013`, `BGS-TRACE-741`, `BGS-TRACE-942`, `BGS-TRACE-954`, `BGS-TRACE-955` | None registered | 3 |
| [BGS-TRACE-957](../mathematics/fixed-map/physical_native_long_chord_angle_law.md) | proved | `BGS-FM-001`, `BGS-FM-018`, `BGS-TRACE-531`, `BGS-TRACE-950`, `BGS-TRACE-954`, `BGS-TRACE-955`, `BGS-TRACE-956` | None registered | 3 |
| [BGS-TRACE-958](../mathematics/fixed-map/physical_native_center_frame_gluing.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-FM-018`, `BGS-TRACE-747`, `BGS-TRACE-786`, `BGS-TRACE-788`, `BGS-TRACE-950`, `BGS-TRACE-955`, `BGS-TRACE-956`, `BGS-TRACE-957` | None registered | 11 |
| [BGS-TRACE-959](../mathematics/fixed-map/physical_native_frame_encounter_union.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-FM-018`, `BGS-TRACE-741`, `BGS-TRACE-786`, `BGS-TRACE-788`, `BGS-TRACE-849`, `BGS-TRACE-950`, `BGS-TRACE-953`, `BGS-TRACE-958` | None registered | 8 |
| [BGS-TRACE-960](../mathematics/fixed-map/physical_native_frame_winding_bridge.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-FM-018`, `BGS-TRACE-378`, `BGS-TRACE-786`, `BGS-TRACE-849`, `BGS-TRACE-950`, `BGS-TRACE-952`, `BGS-TRACE-958`, `BGS-TRACE-959` | None registered | 4 |
| [BGS-TRACE-961](../mathematics/fixed-map/physical_native_frame_arc_cycle.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-FM-018`, `BGS-TRACE-741`, `BGS-TRACE-849`, `BGS-TRACE-950`, `BGS-TRACE-953`, `BGS-TRACE-958`, `BGS-TRACE-959`, `BGS-TRACE-960` | None registered | 1 |
| [BGS-TRACE-962](../mathematics/fixed-map/physical_native_log_high_marker.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-FM-018`, `BGS-TRACE-747`, `BGS-TRACE-787`, `BGS-TRACE-788`, `BGS-TRACE-950`, `BGS-TRACE-956`, `BGS-TRACE-957`, `BGS-TRACE-958` | None registered | 0 |
| [BGS-TRACE-963](../mathematics/fixed-map/physical_native_frame_short_overlap.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-FM-018`, `BGS-TRACE-741`, `BGS-TRACE-950`, `BGS-TRACE-953`, `BGS-TRACE-958`, `BGS-TRACE-959`, `BGS-TRACE-961` | None registered | 0 |
| [BGS-TRACE-964](../mathematics/fixed-map/physical_replica_invariant_linear_complement.md) | proved | `BGS-TRACE-958`, `BGS-TRACE-959` | `EXT-CS-2006` | 3 |
| [BGS-TRACE-965](../mathematics/fixed-map/physical_gaussian_eigenpair_complement.md) | proved | `BGS-TRACE-660`, `BGS-TRACE-788`, `BGS-TRACE-958`, `BGS-TRACE-959`, `BGS-TRACE-964` | None registered | 3 |
| [BGS-TRACE-966](../mathematics/fixed-map/physical_native_same_cube_local_compensation.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-614`, `BGS-TRACE-892`, `BGS-TRACE-897`, `BGS-TRACE-917`, `BGS-TRACE-920`, `BGS-TRACE-921` | None registered | 4 |
| [BGS-TRACE-967](../mathematics/fixed-map/physical_native_gaussian_rotation_saturation.md) | proved | `BGS-TRACE-614`, `BGS-TRACE-827`, `BGS-TRACE-892`, `BGS-TRACE-897`, `BGS-TRACE-917`, `BGS-TRACE-920`, `BGS-TRACE-921`, `BGS-TRACE-966` | None registered | 2 |
| [BGS-TRACE-968](../mathematics/fixed-map/native_frozen_mask_power_window.md) | proved | `BGS-FM-001`, `BGS-TRACE-599`, `BGS-TRACE-614`, `BGS-TRACE-625`, `BGS-TRACE-893`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-917`, `BGS-TRACE-921`, `BGS-TRACE-966`, `BGS-TRACE-967` | None registered | 1 |
| [BGS-TRACE-969](../mathematics/fixed-map/native_canonical_kick_tangent.md) | proved | `BGS-FM-008`, `BGS-TRACE-383` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-970](../mathematics/fixed-map/native_outer_kick_response.md) | proved | `BGS-TRACE-416`, `BGS-TRACE-614`, `BGS-TRACE-893`, `BGS-TRACE-896`, `BGS-TRACE-897`, `BGS-TRACE-917`, `BGS-TRACE-921`, `BGS-TRACE-960`, `BGS-TRACE-966`, `BGS-TRACE-968`, `BGS-TRACE-969` | None registered | 1 |
| [BGS-TRACE-971](../mathematics/fixed-map/native_kick_tangent_occupancy_criterion.md) | proved | `BGS-TRACE-416`, `BGS-TRACE-847`, `BGS-TRACE-969`, `BGS-TRACE-970` | None registered | 0 |
| [BGS-TRACE-972](../mathematics/fixed-map/native_wide_packet_bridge.md) | proved | `BGS-FM-001`, `BGS-TRACE-614`, `BGS-TRACE-625`, `BGS-TRACE-959`, `BGS-TRACE-960` | None registered | 3 |
| [BGS-TRACE-973](../mathematics/fixed-map/native_growing_haar_aperture.md) | proved | `BGS-TRACE-958`, `BGS-TRACE-959`, `BGS-TRACE-964`, `BGS-TRACE-972` | `EXT-CS-2006` | 2 |
| [BGS-TRACE-974](../mathematics/fixed-map/native_polylog_cube_exterior_transfer.md) | proved | `BGS-TRACE-594`, `BGS-TRACE-614`, `BGS-TRACE-897`, `BGS-TRACE-917`, `BGS-TRACE-920`, `BGS-TRACE-921`, `BGS-TRACE-960`, `BGS-TRACE-966`, `BGS-TRACE-967`, `BGS-TRACE-972`, `BGS-TRACE-973` | None registered | 0 |
| [BGS-TRACE-975](../mathematics/fixed-map/native_late_time_covariance_energy.md) | proved | `BGS-FM-008`, `BGS-TRACE-632`, `BGS-TRACE-826` | None registered | 0 |
| [BGS-TRACE-976](../mathematics/fixed-map/native_wide_eigenword_entropy.md) | proved | `BGS-FM-001`, `BGS-TRACE-614`, `BGS-TRACE-958`, `BGS-TRACE-959`, `BGS-TRACE-964`, `BGS-TRACE-965`, `BGS-TRACE-972`, `BGS-TRACE-973` | `EXT-NONNENMACHER-2010` | 0 |
| [BGS-TRACE-977](../mathematics/fixed-map/native_weyl_arrival_schatten_return.md) | proved | `BGS-FM-001`, `BGS-TRACE-728`, `BGS-TRACE-730`, `BGS-TRACE-731` | None registered | 0 |
| [BGS-TRACE-978](../mathematics/fixed-map/native_41_marked_spectral_kernel.md) | proved | `BGS-FM-008`, `BGS-TRACE-829`, `BGS-TRACE-830`, `BGS-TRACE-832`, `BGS-TRACE-834` | None registered | 0 |
| [BGS-TRACE-979](../mathematics/fixed-map/native_full_rare_trace_phase_rigidity.md) | proved | `BGS-FM-001`, `BGS-TRACE-786`, `BGS-TRACE-939` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-980](../mathematics/fixed-map/native_finite_scalar_erasure_flux_through29.md) | proved | `BGS-FM-001`, `BGS-TRACE-786`, `BGS-TRACE-813` | None registered | 14 |
| [BGS-TRACE-981](../mathematics/fixed-map/native_coordinate_erasure_doubling.md) | proved | `BGS-FM-001`, `BGS-TRACE-786` | `EXT-POPESCU-2023`, `EXT-ZS-2000` | 3 |
| [BGS-TRACE-982](../mathematics/fixed-map/native_finite_angular_transport.md) | proved | `BGS-TRACE-807`, `BGS-TRACE-813`, `BGS-TRACE-980` | None registered | 1 |
| [BGS-TRACE-983](../mathematics/fixed-map/native_position_direct_majority_union.md) | proved | `BGS-FM-021`, `BGS-TRACE-545` | None registered | 1 |
| [BGS-TRACE-984](../mathematics/fixed-map/fixed_alignment_contact_sign_obstruction.md) | proved | `BGS-TRACE-983` | None registered | 0 |
| [BGS-TRACE-985](../mathematics/fixed-map/native_disjoint_position_nonzero.md) | proved | None registered | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-986](../mathematics/fixed-map/native_five_first_paired_return.md) | proved | `BGS-FM-001` | None registered | 3 |
| [BGS-TRACE-987](../mathematics/fixed-map/native_critical_sparse_full_switch.md) | proved | `BGS-TRACE-986` | None registered | 1 |
| [BGS-TRACE-988](../mathematics/fixed-map/native_twisted_paired_returns.md) | proved | `BGS-TRACE-986`, `BGS-TRACE-987` | None registered | 1 |
| [BGS-TRACE-989](../mathematics/fixed-map/native_hard_transverse_response.md) | proved | `BGS-TRACE-988` | None registered | 5 |
| [BGS-TRACE-990](../mathematics/fixed-map/native_hard_pilot_and_bare_center_blocks.md) | proved | `BGS-FM-001`, `BGS-TRACE-989` | None registered | 4 |
| [BGS-TRACE-991](../mathematics/fixed-map/native_maximal_hard_trace_sign.md) | proved | `BGS-FM-001`, `BGS-TRACE-990` | None registered | 0 |
| [BGS-TRACE-992](../mathematics/fixed-map/native_finite_long_cut_certificates.md) | proved | `BGS-FM-001`, `BGS-TRACE-989`, `BGS-TRACE-990` | None registered | 0 |
| [BGS-TRACE-993](../mathematics/fixed-map/native_fixed_word_free_haar.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-TRACE-106` | None registered | 15 |
| [BGS-TRACE-994](../mathematics/fixed-map/physical_native_41_n33_first_pell_upper.md) | proved | `BGS-FM-001`, `BGS-FM-021`, `BGS-TRACE-825`, `BGS-TRACE-832`, `BGS-TRACE-834` | None registered | 2 |
| [BGS-TRACE-995](../mathematics/fixed-map/native_projected_central_signed_tower.md) | proved | `BGS-FM-001`, `BGS-TRACE-989`, `BGS-TRACE-990` | None registered | 6 |
| [BGS-TRACE-996](../mathematics/fixed-map/native_bounded_lag_resolvent_tail.md) | proved | `BGS-FM-001`, `BGS-TRACE-481`, `BGS-TRACE-989`, `BGS-TRACE-995` | None registered | 3 |
| [BGS-TRACE-997](../mathematics/fixed-map/native_multicut_fixed_angular_transport_through32.md) | proved | `BGS-TRACE-807`, `BGS-TRACE-813`, `BGS-TRACE-980`, `BGS-TRACE-982` | None registered | 8 |
| [BGS-TRACE-998](../mathematics/fixed-map/native_punctured_hard_positional_tube.md) | proved | `BGS-FM-001`, `BGS-TRACE-1005`, `BGS-TRACE-807`, `BGS-TRACE-826`, `BGS-TRACE-997` | None registered | 0 |
| [BGS-TRACE-999](../mathematics/fixed-map/native_full_twofactor_cosine_through32.md) | proved | `BGS-FM-001`, `BGS-TRACE-990`, `BGS-TRACE-995` | None registered | 0 |
| [BGS-TRACE-1000](../mathematics/fixed-map/native_full_hard_chronology_fejer_near_model.md) | proved | `BGS-FM-001`, `BGS-TRACE-481`, `BGS-TRACE-989`, `BGS-TRACE-995`, `BGS-TRACE-996` | None registered | 0 |
| [BGS-TRACE-1001](../mathematics/fixed-map/native_primitive_signed_hard_fejer_n25_n27.md) | proved | `BGS-FM-001`, `BGS-TRACE-826`, `BGS-TRACE-995`, `BGS-TRACE-997` | None registered | 1 |
| [BGS-TRACE-1002](../mathematics/fixed-map/native_hard_fejer_through29/level28_causal_closure.md) | proved | `BGS-FM-001`, `BGS-TRACE-1001`, `BGS-TRACE-826`, `BGS-TRACE-995` | None registered | 2 |
| [BGS-TRACE-1003](../mathematics/fixed-map/native_heisenberg_low_conductor_suppression.md) | proved | `BGS-FM-001`, `BGS-TRACE-996` | None registered | 1 |
| [BGS-TRACE-1004](../mathematics/fixed-map/weak_sine2_fixed_grid_energy_defect.md) | proved | None registered | None registered | 8 |
| [BGS-TRACE-1005](../mathematics/fixed-map/native_projective_phase_independence.md) | proved | `BGS-FM-001`, `BGS-TRACE-826` | None registered | 70 |
| [BGS-TRACE-1006](../mathematics/fixed-map/native_hard_fejer_n30.md) | proved | `BGS-FM-001`, `BGS-TRACE-1002`, `BGS-TRACE-813`, `BGS-TRACE-980`, `BGS-TRACE-995` | None registered | 0 |
| [BGS-TRACE-1007](../mathematics/fixed-map/physical_native_41_n34_all_raw_cubic.md) | proved | `BGS-FM-001`, `BGS-TRACE-786`, `BGS-TRACE-809`, `BGS-TRACE-939` | None registered | 0 |
| [BGS-TRACE-1008](../mathematics/fixed-map/native_n34_sixth_date_sectors.md) | proved | `BGS-FM-001`, `BGS-TRACE-786`, `BGS-TRACE-809`, `BGS-TRACE-939` | None registered | 4 |
| [BGS-TRACE-1009](../mathematics/fixed-map/native_n34_sixth_five_date_annex.md) | proved | `BGS-FM-001`, `BGS-TRACE-1008`, `BGS-TRACE-786`, `BGS-TRACE-809`, `BGS-TRACE-939` | None registered | 0 |
| [BGS-TRACE-1010](../mathematics/fixed-map/native_n34_sixth_J0_affine_rank.md) | proved | `BGS-FM-001`, `BGS-TRACE-1008`, `BGS-TRACE-939` | None registered | 0 |
| [BGS-TRACE-1011](../mathematics/fixed-map/native_n34_sixth_parallel_pure7_all_words.md) | proved | `BGS-FM-001`, `BGS-TRACE-1008`, `BGS-TRACE-939` | None registered | 1 |
| [BGS-TRACE-1012](../mathematics/fixed-map/native_far_contact_multireturn.md) | proved | `BGS-FM-001`, `BGS-TRACE-1005`, `BGS-TRACE-433` | None registered | 2 |
| [BGS-TRACE-1013](../mathematics/fixed-map/native_finite_microscopic_count_and_selected_near_through32.md) | proved | `BGS-FM-001`, `BGS-TRACE-1005`, `BGS-TRACE-1458`, `BGS-TRACE-807`, `BGS-TRACE-997` | None registered | 8 |
| [BGS-TRACE-1014](../mathematics/fixed-map/native_n34_sixth_parallel_pure7_depth9.md) | proved | `BGS-FM-001`, `BGS-TRACE-1008`, `BGS-TRACE-1011`, `BGS-TRACE-939` | None registered | 0 |
| [BGS-TRACE-1015](../mathematics/fixed-map/native_scalar_tiny_far_remainder.md) | proved | `BGS-FM-001`, `BGS-TRACE-1005`, `BGS-TRACE-1012`, `BGS-TRACE-433` | None registered | 0 |
| [BGS-TRACE-1016](../mathematics/fixed-map/balanced_scalar_dynamic_negative_lobe.md) | proved | `BGS-FM-001`, `BGS-TRACE-1005`, `BGS-TRACE-1012`, `BGS-TRACE-433` | None registered | 0 |
| [BGS-TRACE-1017](../mathematics/fixed-map/balanced_scalar_finite_complete_first_return.md) | proved | `BGS-FM-001`, `BGS-TRACE-1005`, `BGS-TRACE-1013`, `BGS-TRACE-807`, `BGS-TRACE-813`, `BGS-TRACE-980`, `BGS-TRACE-997` | None registered | 1 |
| [BGS-TRACE-1018](../mathematics/fixed-map/native_all_start_position_mobius_sieve.md) | proved | `BGS-FM-001`, `BGS-TRACE-728` | None registered | 5 |
| [BGS-TRACE-1019](../mathematics/fixed-map/native_restart_fusion_and_clock_smoothing.md) | proved | None registered | None registered | 4 |
| [BGS-TRACE-1020](../mathematics/fixed-map/native_fixed_torsion_weyl_echo.md) | proved | `BGS-FM-001`, `BGS-TRACE-786` | None registered | 2 |
| [BGS-TRACE-1021](../mathematics/fixed-map/native_foreign_three_cycle_cancellation.md) | proved | `BGS-FM-001`, `BGS-TRACE-1018`, `BGS-TRACE-1019`, `BGS-TRACE-113`, `BGS-TRACE-728`, `BGS-TRACE-837` | None registered | 10 |
| [BGS-TRACE-1022](../mathematics/fixed-map/native_foreign_four_cycle_public_reduction.md) | proved | `BGS-TRACE-1019`, `BGS-TRACE-1021`, `BGS-TRACE-113`, `BGS-TRACE-728`, `BGS-TRACE-835`, `BGS-TRACE-837` | None registered | 7 |
| [BGS-TRACE-1023](../mathematics/fixed-map/native_maximal_rank_determinant_resummation.md) | proved | `BGS-TRACE-1021`, `BGS-TRACE-1022`, `BGS-TRACE-835` | `EXT-STANLEY-1981` | 6 |
| [BGS-TRACE-1024](../mathematics/fixed-map/native_all_rank_tail_transfer.md) | proved | `BGS-TRACE-1021`, `BGS-TRACE-1023`, `BGS-TRACE-835` | None registered | 6 |
| [BGS-TRACE-1025](../mathematics/fixed-map/native_all_rank_timed_cycle_removal.md) | proved | `BGS-TRACE-1019`, `BGS-TRACE-1021`, `BGS-TRACE-1022`, `BGS-TRACE-1024`, `BGS-TRACE-112`, `BGS-TRACE-113`, `BGS-TRACE-728`, `BGS-TRACE-835` | None registered | 5 |
| [BGS-TRACE-1026](../mathematics/fixed-map/native_uncharged_physical_fourier_harmonics.md) | proved | `BGS-TRACE-1023`, `BGS-TRACE-1024`, `BGS-TRACE-1025` | None registered | 3 |
| [BGS-TRACE-1027](../mathematics/fixed-map/native_vertical_caustic_weyl_moments.md) | proved | `BGS-TRACE-659`, `BGS-TRACE-728`, `BGS-TRACE-835` | None registered | 19 |
| [BGS-TRACE-1028](../mathematics/fixed-map/native_two_mark_true_complement_cutoff_comparison.md) | proved | `BGS-TRACE-1018`, `BGS-TRACE-1021`, `BGS-TRACE-1024`, `BGS-TRACE-113` | None registered | 1 |
| [BGS-TRACE-1029](../mathematics/fixed-map/native_principal_caustic_packet_c4_reduction.md) | proved | `BGS-TRACE-1022`, `BGS-TRACE-1025`, `BGS-TRACE-1027` | None registered | 3 |
| [BGS-TRACE-1030](../mathematics/fixed-map/native_caustic_echo_arithmetic_exclusions.md) | proved | `BGS-TRACE-1022`, `BGS-TRACE-1029`, `BGS-TRACE-786` | None registered | 1 |
| [BGS-TRACE-1031](../mathematics/fixed-map/native_all_vertical_carrier_windows_c4_reduction.md) | proved | `BGS-TRACE-1022`, `BGS-TRACE-1027`, `BGS-TRACE-1029` | None registered | 3 |
| [BGS-TRACE-1032](../mathematics/fixed-map/native_mixed_fold_cusp_geometry.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1031`, `BGS-TRACE-728`, `BGS-TRACE-955` | None registered | 3 |
| [BGS-TRACE-1033](../mathematics/fixed-map/native_full_vertical_reduction.md) | proved | `BGS-TRACE-1022`, `BGS-TRACE-1027`, `BGS-TRACE-1030`, `BGS-TRACE-1031`, `BGS-TRACE-1032` | None registered | 2 |
| [BGS-TRACE-1034](../mathematics/fixed-map/native_internal_unique_dictionary_complement_gram.md) | proved | `BGS-TRACE-1018`, `BGS-TRACE-1021`, `BGS-TRACE-1027`, `BGS-TRACE-1028` | None registered | 2 |
| [BGS-TRACE-1035](../mathematics/fixed-map/native_two_kick_cusp_and_nuclear.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1032`, `BGS-TRACE-1033` | None registered | 5 |
| [BGS-TRACE-1036](../mathematics/fixed-map/native_paired_charge_removal_and_odd_derivative.md) | proved | `BGS-TRACE-1019`, `BGS-TRACE-1021`, `BGS-TRACE-1022`, `BGS-TRACE-1025`, `BGS-TRACE-1035` | None registered | 2 |
| [BGS-TRACE-1037](../mathematics/fixed-map/native_fine_block_all_cycle_charge_removal.md) | proved | `BGS-TRACE-1021`, `BGS-TRACE-1024`, `BGS-TRACE-1025`, `BGS-TRACE-1034`, `BGS-TRACE-1036` | None registered | 10 |
| [BGS-TRACE-1038](../mathematics/fixed-map/portable_rail_moment_interference.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1032` | None registered | 0 |
| [BGS-TRACE-1039](../mathematics/fixed-map/native_vertical_szego_profile.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1029`, `BGS-TRACE-1031`, `BGS-TRACE-1033` | None registered | 1 |
| [BGS-TRACE-1040](../mathematics/fixed-map/order_preserving_heisenberg_transport_barrier.md) | proved | `BGS-TRACE-1035`, `BGS-TRACE-1039`, `BGS-TRACE-113` | None registered | 6 |
| [BGS-TRACE-1041](../mathematics/fixed-map/native_true_no_common_near_rotation.md) | proved | `BGS-TRACE-1034`, `BGS-TRACE-1035`, `BGS-TRACE-1036`, `BGS-TRACE-1037`, `BGS-TRACE-837` | None registered | 7 |
| [BGS-TRACE-1042](../mathematics/fixed-map/native_smooth_subprincipal_canonical_energy.md) | proved | `BGS-TRACE-1040`, `BGS-TRACE-374`, `BGS-TRACE-416` | None registered | 4 |
| [BGS-TRACE-1043](../mathematics/fixed-map/native_fixed_block_relative_deck_uniformity.md) | proved | `BGS-TRACE-1021`, `BGS-TRACE-1037`, `BGS-TRACE-837` | None registered | 3 |
| [BGS-TRACE-1044](../mathematics/fixed-map/native_hamiltonian_heisenberg_transport.md) | proved | `BGS-TRACE-1040`, `BGS-TRACE-113`, `BGS-TRACE-374`, `BGS-TRACE-416`, `BGS-TRACE-418`, `BGS-TRACE-651`, `BGS-TRACE-786`, `BGS-TRACE-790`, `BGS-TRACE-993` | None registered | 18 |
| [BGS-TRACE-1045](../mathematics/fixed-map/native_hamiltonian_ellipticity_two_hop_frame.md) | proved | `BGS-TRACE-1035`, `BGS-TRACE-1040`, `BGS-TRACE-1043`, `BGS-TRACE-1044`, `BGS-TRACE-113`, `BGS-TRACE-374`, `BGS-TRACE-416` | None registered | 7 |
| [BGS-TRACE-1046](../mathematics/fixed-map/native_fine_block_all_uncharged_spectral_functional.md) | proved | `BGS-TRACE-1024`, `BGS-TRACE-1025`, `BGS-TRACE-1026`, `BGS-TRACE-1037`, `BGS-TRACE-1040` | None registered | 1 |
| [BGS-TRACE-1047](../mathematics/fixed-map/native_far_equal_displacement_area_cancellation.md) | proved | `BGS-TRACE-1037`, `BGS-TRACE-1041`, `BGS-TRACE-1043`, `BGS-TRACE-837` | None registered | 3 |
| [BGS-TRACE-1048](../mathematics/fixed-map/native_uncharged_hall_littlewood_self_inversive.md) | proved | `BGS-TRACE-1024`, `BGS-TRACE-1026`, `BGS-TRACE-1037`, `BGS-TRACE-1040`, `BGS-TRACE-1046` | None registered | 1 |
| [BGS-TRACE-1049](../mathematics/fixed-map/native_far_generic_permutation_arithmetic_rank.md) | proved | `BGS-TRACE-1037`, `BGS-TRACE-1041`, `BGS-TRACE-1043`, `BGS-TRACE-1047`, `BGS-TRACE-837` | None registered | 4 |
| [BGS-TRACE-1050](../mathematics/fixed-map/native_far_short_track_fourier_cancellation.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1037`, `BGS-TRACE-1041`, `BGS-TRACE-1047`, `BGS-TRACE-1049` | None registered | 5 |
| [BGS-TRACE-1051](../mathematics/fixed-map/native_far_full_resonance_absolute_entropy.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1037`, `BGS-TRACE-1047`, `BGS-TRACE-1049`, `BGS-TRACE-1050` | None registered | 5 |
| [BGS-TRACE-1052](../mathematics/fixed-map/native_far_additive_offset_entropy_cancellation.md) | proved | `BGS-TRACE-1018`, `BGS-TRACE-1021`, `BGS-TRACE-1041`, `BGS-TRACE-1051` | None registered | 3 |
| [BGS-TRACE-1053](../mathematics/fixed-map/native_high_hook_poisson_tail_inequality.md) | proved | `BGS-TRACE-1040`, `BGS-TRACE-1042`, `BGS-TRACE-1048`, `BGS-TRACE-113` | None registered | 1 |
| [BGS-TRACE-1054](../mathematics/fixed-map/native_signed_short_dephasing_limit.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1044`, `BGS-TRACE-1045`, `BGS-TRACE-374` | None registered | 5 |
| [BGS-TRACE-1055](../mathematics/fixed-map/native_kinetic_curvature_two_hop_residue.md) | proved | `BGS-TRACE-1037`, `BGS-TRACE-1044`, `BGS-TRACE-1045`, `BGS-TRACE-1054` | None registered | 1 |
| [BGS-TRACE-1056](../mathematics/fixed-map/native_algebraic_pin_parametric_transversality.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-416` | None registered | 3 |
| [BGS-TRACE-1057](../mathematics/fixed-map/native_far_partial_matching_coherent_free_arcs.md) | proved | `BGS-TRACE-1037`, `BGS-TRACE-1041`, `BGS-TRACE-1049`, `BGS-TRACE-1050`, `BGS-TRACE-1051` | None registered | 2 |
| [BGS-TRACE-1058](../mathematics/fixed-map/native_far_fixed_partial_backbone_robust_true_sector.md) | proved | `BGS-TRACE-1041`, `BGS-TRACE-1049`, `BGS-TRACE-1050`, `BGS-TRACE-1051`, `BGS-TRACE-1057` | None registered | 1 |
| [BGS-TRACE-1059](../mathematics/fixed-map/far_translated_short_track_different_histograms.md) | proved | `BGS-TRACE-1050`, `BGS-TRACE-1051`, `BGS-TRACE-1057` | None registered | 0 |
| [BGS-TRACE-1060](../mathematics/fixed-map/native_weak_rail_cut_poisson_square_stability.md) | proved | `BGS-TRACE-1053`, `BGS-TRACE-545` | None registered | 5 |
| [BGS-TRACE-1061](../mathematics/fixed-map/pell_late_dephaser_connected_sign.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1054`, `BGS-TRACE-1055` | None registered | 0 |
| [BGS-TRACE-1062](../mathematics/fixed-map/native_krylov_rank_one_opening_energy_equivalence.md) | proved | `BGS-TRACE-1060`, `BGS-TRACE-545` | None registered | 9 |
| [BGS-TRACE-1063](../mathematics/fixed-map/far_holonomy_aggregate_and_two_seam_near_echo.md) | proved | `BGS-TRACE-1041`, `BGS-TRACE-1050`, `BGS-TRACE-1052`, `BGS-TRACE-1058` | None registered | 4 |
| [BGS-TRACE-1064](../mathematics/fixed-map/native_41_tower_character_scattering_obstruction.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1052` | None registered | 5 |
| [BGS-TRACE-1065](../mathematics/fixed-map/shallow_resonance_exact_short_prefix_obstruction.md) | proved | `BGS-TRACE-1060`, `BGS-TRACE-1062` | None registered | 0 |
| [BGS-TRACE-1066](../mathematics/fixed-map/early_pell_native_twohop_and_echo_bounds.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1045`, `BGS-TRACE-807`, `BGS-TRACE-825`, `BGS-TRACE-834` | None registered | 1 |
| [BGS-TRACE-1067](../mathematics/fixed-map/far_single_alignment_high_entropy_barrier.md) | proved | `BGS-TRACE-1051`, `BGS-TRACE-1052`, `BGS-TRACE-1063` | None registered | 1 |
| [BGS-TRACE-1068](../mathematics/fixed-map/far_confined_shift_all_root_interactions.md) | proved | `BGS-TRACE-1018`, `BGS-TRACE-1063`, `BGS-TRACE-1067` | None registered | 1 |
| [BGS-TRACE-1069](../mathematics/fixed-map/far_cross_arc_two_mark_holonomy_spread.md) | proved | `BGS-TRACE-1026`, `BGS-TRACE-1063`, `BGS-TRACE-1068` | None registered | 1 |
| [BGS-TRACE-1070](../mathematics/fixed-map/native_dynamical_joining_transport_gap.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1045`, `BGS-TRACE-1054`, `BGS-TRACE-1066` | None registered | 8 |
| [BGS-TRACE-1071](../mathematics/fixed-map/native_attainable_joining_graph_masses.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1070` | None registered | 7 |
| [BGS-TRACE-1072](../mathematics/fixed-map/deck_tower_coherent_recurrence_obstruction.md) | proved | `BGS-TRACE-1056`, `BGS-TRACE-1064` | None registered | 5 |
| [BGS-TRACE-1073](../mathematics/fixed-map/native_schur_bulk_survival_ward.md) | proved | `BGS-TRACE-1060`, `BGS-TRACE-1062` | None registered | 2 |
| [BGS-TRACE-1074](../mathematics/fixed-map/native_joining_echo_spectral_disk.md) | proved | `BGS-TRACE-1054`, `BGS-TRACE-1070`, `BGS-TRACE-1071` | None registered | 0 |
| [BGS-TRACE-1075](../mathematics/fixed-map/native_drifting_clock_joinings_and_twohop_constraints.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1054`, `BGS-TRACE-1070`, `BGS-TRACE-1071` | None registered | 2 |
| [BGS-TRACE-1076](../mathematics/fixed-map/native_mixed_growing_conductor_adaptive_budget.md) | proved | `BGS-TRACE-1064`, `BGS-TRACE-790` | None registered | 14 |
| [BGS-TRACE-1077](../mathematics/fixed-map/far_same_loop_affine_twirl_and_adaptive_budget.md) | proved | `BGS-TRACE-1063`, `BGS-TRACE-1069`, `BGS-TRACE-1076` | None registered | 0 |
| [BGS-TRACE-1078](../mathematics/fixed-map/actual_aperture_average_frobenius_finite_survival.md) | proved | `BGS-TRACE-1062`, `BGS-TRACE-1073`, `BGS-TRACE-807`, `BGS-TRACE-825`, `BGS-TRACE-834` | None registered | 0 |
| [BGS-TRACE-1079](../mathematics/fixed-map/native_literal_pell_translated_kick_mismatch.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1076` | None registered | 5 |
| [BGS-TRACE-1080](../mathematics/fixed-map/sparse_soft_pell_defect_mean_square.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1076`, `BGS-TRACE-1079` | None registered | 4 |
| [BGS-TRACE-1081](../mathematics/fixed-map/uniform_hamming_sphere_native_defect_dephasing.md) | proved | `BGS-TRACE-1080` | None registered | 1 |
| [BGS-TRACE-1082](../mathematics/fixed-map/sparse_soft_literal_endpoint_limits.md) | proved | `BGS-TRACE-1072`, `BGS-TRACE-1079`, `BGS-TRACE-1080`, `BGS-TRACE-1081` | None registered | 0 |
| [BGS-TRACE-1083](../mathematics/fixed-map/literal_one_defect_profile_and_commutant_dephasing.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1079`, `BGS-TRACE-1080` | None registered | 7 |
| [BGS-TRACE-1084](../mathematics/fixed-map/native_ward_and_high_order_pell_response.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1079`, `BGS-TRACE-1083`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-1085](../mathematics/fixed-map/native_angular_bulk_critical_mask_suppression.md) | proved | `BGS-TRACE-1003`, `BGS-TRACE-1060`, `BGS-TRACE-1062`, `BGS-TRACE-760`, `BGS-TRACE-996` | None registered | 0 |
| [BGS-TRACE-1086](../mathematics/fixed-map/far_restoring_zero_mode_planted_weyl_obstruction.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1072`, `BGS-TRACE-1076` | `EXT-MECKES-2019-HAAR-CONCENTRATION` | 1 |
| [BGS-TRACE-1087](../mathematics/fixed-map/native_matched_defect_deck_commutant.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1076`, `BGS-TRACE-1083`, `BGS-TRACE-1084` | None registered | 5 |
| [BGS-TRACE-1088](../mathematics/fixed-map/native_two_defect_temporal_factorization.md) | proved | `BGS-TRACE-1083`, `BGS-TRACE-1087` | None registered | 0 |
| [BGS-TRACE-1089](../mathematics/fixed-map/exact_native_pell_lift_barrier_and_intertwiner.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1072`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 7 |
| [BGS-TRACE-1090](../mathematics/fixed-map/native_undressed_twohop_signed_bound.md) | proved | `BGS-TRACE-1070`, `BGS-TRACE-1071`, `BGS-TRACE-1087` | None registered | 3 |
| [BGS-TRACE-1091](../mathematics/fixed-map/quantum_radius_pinned_curvature_and_affine_gauge.md) | proved | `BGS-TRACE-1083`, `BGS-TRACE-1084`, `BGS-TRACE-1087` | None registered | 0 |
| [BGS-TRACE-1092](../mathematics/fixed-map/exact_algebraic_native_pell_root_lift_rigidity.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1089` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-1093](../mathematics/fixed-map/quantitative_finite_support_root_transversality.md) | proved | `BGS-TRACE-1080`, `BGS-TRACE-1083`, `BGS-TRACE-1089`, `BGS-TRACE-1092` | None registered | 3 |
| [BGS-TRACE-1094](../mathematics/fixed-map/native_late_pell_connected_covariance_obstruction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1087`, `BGS-TRACE-1090` | None registered | 0 |
| [BGS-TRACE-1095](../mathematics/fixed-map/actual_hamiltonian_delay_finite_exceptions.md) | proved | `BGS-TRACE-1045`, `BGS-TRACE-1070`, `BGS-TRACE-1071` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION` | 18 |
| [BGS-TRACE-1096](../mathematics/fixed-map/native_polynomial_commutant_gap.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1070`, `BGS-TRACE-1083`, `BGS-TRACE-1087`, `BGS-TRACE-1095` | `EXT-BRESSAUD-LIVERANI-2002-MIXING`, `EXT-NONNENMACHER-2010` | 10 |
| [BGS-TRACE-1097](../mathematics/fixed-map/algebraic_power_characteristic_rigidity.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1089`, `BGS-TRACE-1092`, `BGS-TRACE-457`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 7 |
| [BGS-TRACE-1098](../mathematics/fixed-map/native_opposite_record_negative_gap_and_twohop_deficit.md) | proved | `BGS-TRACE-1045`, `BGS-TRACE-1090`, `BGS-TRACE-1095`, `BGS-TRACE-1096` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION`, `EXT-NONNENMACHER-2010` | 4 |
| [BGS-TRACE-1099](../mathematics/fixed-map/native_centered_weyl_low_band_escape.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1083`, `BGS-TRACE-1096` | `EXT-BRESSAUD-LIVERANI-2002-MIXING` | 9 |
| [BGS-TRACE-1100](../mathematics/fixed-map/native_mesoscopic_chord_annular_escape.md) | proved | `BGS-TRACE-1070`, `BGS-TRACE-1071`, `BGS-TRACE-1095`, `BGS-TRACE-1099` | `EXT-DYATLOV-JEZEQUEL-2023-TORUS-CALCULUS` | 4 |
| [BGS-TRACE-1101](../mathematics/fixed-map/diagonal_joining_bare_arithmetic_escape_and_same_map_barrier.md) | proved | `BGS-TRACE-1070`, `BGS-TRACE-1071`, `BGS-TRACE-1099`, `BGS-TRACE-1100` | None registered | 1 |
| [BGS-TRACE-1102](../mathematics/fixed-map/native_schatten_sensitive_commutant_and_pell_lift_lock.md) | proved | `BGS-TRACE-1089`, `BGS-TRACE-1092`, `BGS-TRACE-1093`, `BGS-TRACE-1096` | None registered | 2 |
| [BGS-TRACE-1103](../mathematics/fixed-map/fixed_effective_rank_native_commutator_gap.md) | proved | `BGS-FM-008`, `BGS-TRACE-1095`, `BGS-TRACE-1096`, `BGS-TRACE-1098`, `BGS-TRACE-1102` | `EXT-NONNENMACHER-2010` | 1 |
| [BGS-TRACE-1104](../mathematics/fixed-map/native_kinetic_gap_uniform_ac_entropy.md) | proved | `BGS-FM-008`, `BGS-TRACE-1090`, `BGS-TRACE-1095`, `BGS-TRACE-1096`, `BGS-TRACE-1103` | `EXT-NONNENMACHER-2010` | 3 |
| [BGS-TRACE-1105](../mathematics/fixed-map/native_subcoherent_symbol_koopman_annular_bridge.md) | proved | `BGS-TRACE-1099`, `BGS-TRACE-1100`, `BGS-TRACE-1101` | `EXT-DYATLOV-JEZEQUEL-2023-TORUS-CALCULUS` | 4 |
| [BGS-TRACE-1106](../mathematics/fixed-map/native_two_sided_polynomial_chord_escape.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1099`, `BGS-TRACE-1100`, `BGS-TRACE-1105` | `EXT-DYATLOV-JEZEQUEL-2023-TORUS-CALCULUS` | 3 |
| [BGS-TRACE-1107](../mathematics/fixed-map/n33_early_signed_and_undressed_deficit.md) | proved | `BGS-TRACE-1045`, `BGS-TRACE-1093`, `BGS-TRACE-1098`, `BGS-TRACE-994` | None registered | 2 |
| [BGS-TRACE-1108](../mathematics/fixed-map/native_logarithmic_hamiltonian_commutant_gap.md) | proved | `BGS-FM-008`, `BGS-TRACE-1095`, `BGS-TRACE-1096`, `BGS-TRACE-1098`, `BGS-TRACE-1099`, `BGS-TRACE-1100`, `BGS-TRACE-1102`, `BGS-TRACE-1105`, `BGS-TRACE-1106` | `EXT-DYATLOV-JEZEQUEL-2023-TORUS-CALCULUS`, `EXT-NONNENMACHER-2010` | 2 |
| [BGS-TRACE-1109](../mathematics/fixed-map/finite_log_husimi_entropy_actual_map.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1104`, `BGS-TRACE-1105` | `EXT-NONNENMACHER-2010` | 5 |
| [BGS-TRACE-1110](../mathematics/fixed-map/native_growing_arc_row_exclusion.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1104`, `BGS-TRACE-1109` | `EXT-NONNENMACHER-2010` | 2 |
| [BGS-TRACE-1111](../mathematics/fixed-map/open_analytic_cat_observation_entropy_weyl_class.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1098`, `BGS-TRACE-1104`, `BGS-TRACE-1105`, `BGS-TRACE-1106`, `BGS-TRACE-1108`, `BGS-TRACE-1109`, `BGS-TRACE-1110` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION`, `EXT-BRESSAUD-LIVERANI-2002-MIXING`, `EXT-DYATLOV-JEZEQUEL-2023-TORUS-CALCULUS`, `EXT-NONNENMACHER-2010` | 5 |
| [BGS-TRACE-1112](../mathematics/fixed-map/native_energy_transfer_shifted_windows_and_phase_plate_volume.md) | proved | `BGS-FM-008`, `BGS-TRACE-1044`, `BGS-TRACE-1111`, `BGS-TRACE-425`, `BGS-TRACE-544`, `BGS-TRACE-986` | None registered | 2 |
| [BGS-TRACE-1113](../mathematics/fixed-map/open_kicked_cat_shifted_energy_transfer.md) | proved | `BGS-TRACE-1111`, `BGS-TRACE-1112` | None registered | 0 |
| [BGS-TRACE-1114](../mathematics/fixed-map/native_log_clock_torsion_color_analytic_leaf_contact.md) | proved | `BGS-FM-001`, `BGS-TRACE-1020`, `BGS-TRACE-1076`, `BGS-TRACE-1106`, `BGS-TRACE-1111` | None registered | 10 |
| [BGS-TRACE-1115](../mathematics/fixed-map/native_two_site_full_cyclicity_no_pure_color.md) | proved | `BGS-FM-008`, `BGS-FM-038`, `BGS-TRACE-1020` | None registered | 14 |
| [BGS-TRACE-1116](../mathematics/fixed-map/native_relative_leaf_contact_growing_conductor.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1111`, `BGS-TRACE-1114` | None registered | 9 |
| [BGS-TRACE-1117](../mathematics/fixed-map/native_cross_hopping_log_joint_spectral_and_marked_frame.md) | proved | `BGS-TRACE-1114`, `BGS-TRACE-1116` | None registered | 0 |
| [BGS-TRACE-1118](../mathematics/fixed-map/native_maximal_comb_flatness_individual_entropy.md) | proved | `BGS-FM-001`, `BGS-TRACE-1076`, `BGS-TRACE-1114`, `BGS-TRACE-1116`, `BGS-TRACE-481` | None registered | 4 |
| [BGS-TRACE-1119](../mathematics/fixed-map/native_same_color_poisson_square_suppression.md) | proved | `BGS-TRACE-1116`, `BGS-TRACE-1118` | None registered | 2 |
| [BGS-TRACE-1120](../mathematics/fixed-map/native_growing_rank_comb_flatness_four_ninths.md) | proved | `BGS-FM-001`, `BGS-TRACE-1118` | None registered | 0 |
| [BGS-TRACE-1121](../mathematics/fixed-map/native_log_clock_maximal_comb_flatness.md) | proved | `BGS-FM-001`, `BGS-TRACE-1114`, `BGS-TRACE-1116`, `BGS-TRACE-1118`, `BGS-TRACE-481` | None registered | 5 |
| [BGS-TRACE-1122](../mathematics/fixed-map/native_signed_and_monitored_color_collision_diagrams.md) | proved | `BGS-TRACE-1119`, `BGS-TRACE-1121` | None registered | 2 |
| [BGS-TRACE-1123](../mathematics/fixed-map/native_signed_color_hit_schur_log_bound.md) | proved | `BGS-TRACE-1119`, `BGS-TRACE-1122` | None registered | 5 |
| [BGS-TRACE-1124](../mathematics/fixed-map/cue_fourier_hard_schur_reference.md) | proved | `BGS-TRACE-1123` | None registered | 0 |
| [BGS-TRACE-1125](../mathematics/fixed-map/native_schur_positive_stationary_mass.md) | proved | `BGS-FM-008`, `BGS-TRACE-1121`, `BGS-TRACE-1123` | None registered | 1 |
| [BGS-TRACE-1126](../mathematics/fixed-map/native_critical_soft_schur_kinetic_stability.md) | proved | `BGS-FM-008`, `BGS-TRACE-1044`, `BGS-TRACE-1121`, `BGS-TRACE-1123`, `BGS-TRACE-1125` | None registered | 0 |
| [BGS-TRACE-1127](../mathematics/fixed-map/native_random_relative_color_matching_anova.md) | proved | `BGS-TRACE-1121`, `BGS-TRACE-1122`, `BGS-TRACE-1123` | None registered | 0 |
| [BGS-TRACE-1128](../mathematics/fixed-map/native_corrected_orbit_determinant_micro_matching.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-765` | None registered | 17 |
| [BGS-TRACE-1129](../mathematics/fixed-map/native_endpoint_increment_signed_distinct_orbit_cancellation.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-113`, `BGS-TRACE-765` | None registered | 6 |
| [BGS-TRACE-1130](../mathematics/fixed-map/corrected_orbit_sharp_pair_and_jackson_L2.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-113`, `BGS-TRACE-765`, `BGS-TRACE-847` | None registered | 5 |
| [BGS-TRACE-1131](../mathematics/fixed-map/actual_n33_long_void_and_strong_green.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-832`, `BGS-TRACE-846` | None registered | 2 |
| [BGS-TRACE-1132](../mathematics/fixed-map/native_pressure_zero_action_dephasing_and_primitive_determinant.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1130`, `BGS-TRACE-684`, `BGS-TRACE-765`, `BGS-TRACE-768`, `BGS-TRACE-778` | None registered | 35 |
| [BGS-TRACE-1133](../mathematics/fixed-map/native_marked_pressure_zero_action_equidistribution.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-765` | None registered | 9 |
| [BGS-TRACE-1134](../mathematics/fixed-map/native_primitive_orbit_wick_factorial_product.md) | proved | `BGS-TRACE-017`, `BGS-TRACE-020`, `BGS-TRACE-1128`, `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-684`, `BGS-TRACE-765` | None registered | 6 |
| [BGS-TRACE-1135](../mathematics/fixed-map/native_nearcritical_unstable_tilt_signed_trace.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1132`, `BGS-TRACE-765` | None registered | 0 |
| [BGS-TRACE-1136](../mathematics/fixed-map/same_sign_sharp_homoclinic_primitive_phase.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-801`, `BGS-TRACE-847` | None registered | 2 |
| [BGS-TRACE-1137](../mathematics/fixed-map/native_odd_primitive_one_step_repeat_insertion_sector.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772`, `BGS-TRACE-791` | None registered | 8 |
| [BGS-TRACE-1138](../mathematics/fixed-map/native_abel_blaschke_deficit_and_clock_rigidity.md) | proved | `BGS-TRACE-109`, `BGS-TRACE-1128`, `BGS-TRACE-1129`, `BGS-TRACE-113`, `BGS-TRACE-1130`, `BGS-TRACE-1131` | None registered | 3 |
| [BGS-TRACE-1139](../mathematics/fixed-map/native_fixed_aperture_primitive_insertion_shore_removal.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-1137`, `BGS-TRACE-599`, `BGS-TRACE-772`, `BGS-TRACE-791` | None registered | 1 |
| [BGS-TRACE-1140](../mathematics/fixed-map/native_same_sign_sparse_winding_independent_dates.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-1136`, `BGS-TRACE-801` | None registered | 2 |
| [BGS-TRACE-1141](../mathematics/fixed-map/native_growing_short_primitive_insertion_library_shore.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1137`, `BGS-TRACE-1139`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772` | None registered | 9 |
| [BGS-TRACE-1142](../mathematics/fixed-map/opposite_sign_actual_smooth_homoclinic_mixed_differences.md) | proved | `BGS-TRACE-1136`, `BGS-TRACE-1140`, `BGS-TRACE-801`, `BGS-TRACE-847` | None registered | 0 |
| [BGS-TRACE-1143](../mathematics/fixed-map/dense_winding_canonical_recentering_obstruction.md) | proved | `BGS-TRACE-019` | None registered | 0 |
| [BGS-TRACE-1144](../mathematics/fixed-map/native_secular_relative_stability_and_mesoscopic_half_zero_free.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-113`, `BGS-TRACE-1132`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-1145](../mathematics/fixed-map/dense_opposite_winding_microscopic_visit_elimination.md) | proved | `BGS-TRACE-500`, `BGS-TRACE-740` | None registered | 6 |
| [BGS-TRACE-1146](../mathematics/fixed-map/dense_opposite_winding_centered_blank_envelope.md) | proved | `BGS-TRACE-1145` | None registered | 3 |
| [BGS-TRACE-1147](../mathematics/fixed-map/actual_mesoscopic_low_gate_coherent_chord_obstruction.md) | proved | `BGS-TRACE-1145`, `BGS-TRACE-1146`, `BGS-TRACE-740` | None registered | 3 |
| [BGS-TRACE-1148](../mathematics/fixed-map/native_full_radial_primitive_shore_pair_stability.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1130`, `BGS-TRACE-1132`, `BGS-TRACE-1141`, `BGS-TRACE-765` | None registered | 14 |
| [BGS-TRACE-1149](../mathematics/fixed-map/native_macro_bilinear_type_four_and_rail_cubic_contact.md) | proved | `BGS-TRACE-1145`, `BGS-TRACE-1147`, `BGS-TRACE-740` | None registered | 2 |
| [BGS-TRACE-1150](../mathematics/fixed-map/actual_two_kick_forbidden_macro_chord_smooth_gate.md) | proved | `BGS-TRACE-1145`, `BGS-TRACE-1147`, `BGS-TRACE-1149` | None registered | 1 |
| [BGS-TRACE-1151](../mathematics/fixed-map/dense_opposite_near_planck_blank_excess_full_removal.md) | proved | `BGS-TRACE-1145`, `BGS-TRACE-1146`, `BGS-TRACE-740` | None registered | 1 |
| [BGS-TRACE-1152](../mathematics/fixed-map/native_force_delay_soft_gate_and_exceptional_template_entropy.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1145`, `BGS-TRACE-1146`, `BGS-TRACE-1147`, `BGS-TRACE-1149`, `BGS-TRACE-1150`, `BGS-TRACE-740` | None registered | 1 |
| [BGS-TRACE-1153](../mathematics/fixed-map/fixed_window_distinct_primitive_high_clock_pair_tail.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1130`, `BGS-TRACE-1148`, `BGS-TRACE-694`, `BGS-TRACE-765` | None registered | 4 |
| [BGS-TRACE-1154](../mathematics/fixed-map/exceptional_template_all_clock_signed_tail_localization.md) | proved | `BGS-TRACE-1129`, `BGS-TRACE-1152`, `BGS-TRACE-1153` | None registered | 4 |
| [BGS-TRACE-1155](../mathematics/fixed-map/translated_pair_covariance_lower_jackson_cutoff.md) | proved | `BGS-TRACE-1130`, `BGS-TRACE-1148`, `BGS-TRACE-1153`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1156](../mathematics/fixed-map/pell_residue_resolved_high_clock_pair_increment.md) | proved | `BGS-TRACE-1148`, `BGS-TRACE-1153` | None registered | 1 |
| [BGS-TRACE-1157](../mathematics/fixed-map/general_prime_tower_full_pair_comb.md) | proved | None registered | None registered | 11 |
| [BGS-TRACE-1158](../mathematics/fixed-map/complete_critical_clock_profile.md) | proved | `BGS-TRACE-1129`, `BGS-TRACE-113`, `BGS-TRACE-1153`, `BGS-TRACE-1155` | None registered | 4 |
| [BGS-TRACE-1159](../mathematics/fixed-map/optimal_canonical_mass_cross_scale_obstruction.md) | proved | `BGS-TRACE-1155`, `BGS-TRACE-1158` | None registered | 2 |
| [BGS-TRACE-1160](../mathematics/fixed-map/fixed_nonlinear_odd_skew_exact_isospectral.md) | proved | `BGS-TRACE-1157` | None registered | 5 |
| [BGS-TRACE-1161](../mathematics/fixed-map/native_mixed_kick_polarization_half_pell_free_words.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-1160`, `BGS-TRACE-782` | None registered | 2 |
| [BGS-TRACE-1162](../mathematics/fixed-map/native_dense_free_consecutive_kicks_order_sensitivity.md) | proved | `BGS-FM-005`, `BGS-FM-008`, `BGS-TRACE-1161` | None registered | 1 |
| [BGS-TRACE-1163](../mathematics/fixed-map/native_joint_floquet_kick_phase_independence.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1161`, `BGS-TRACE-1162`, `BGS-TRACE-826` | None registered | 7 |
| [BGS-TRACE-1164](../mathematics/fixed-map/noncommuting_parity_algebraic_revive_rigidity.md) | proved | `BGS-FM-010`, `BGS-TRACE-1157`, `BGS-TRACE-1160` | None registered | 1 |
| [BGS-TRACE-1165](../mathematics/fixed-map/quantitative_bispectrum_bandwidth_stability.md) | proved | `BGS-FM-010`, `BGS-TRACE-1157` | None registered | 0 |
| [BGS-TRACE-1166](../mathematics/fixed-map/fixed_even_skew_full_poisson_pair_limit.md) | proved | `BGS-TRACE-1157`, `BGS-TRACE-1160` | None registered | 3 |
| [BGS-TRACE-1167](../mathematics/fixed-map/native_split_cartans_operator_partial_cancellation.md) | proved | `BGS-FM-001`, `BGS-TRACE-1107` | None registered | 1 |
| [BGS-TRACE-1168](../mathematics/fixed-map/native_split_uniform_entry_sparse_path_removal.md) | proved | `BGS-FM-001`, `BGS-TRACE-1027`, `BGS-TRACE-1118`, `BGS-TRACE-1166`, `BGS-TRACE-659` | None registered | 4 |
| [BGS-TRACE-1169](../mathematics/fixed-map/highdim_fixed_nonlinear_prescribed_factorial_poisson.md) | proved | `BGS-TRACE-1160`, `BGS-TRACE-1166` | None registered | 1 |
| [BGS-TRACE-1170](../mathematics/fixed-map/fixed_t4_multiquadratic_allorder_poisson.md) | proved | `BGS-TRACE-1160`, `BGS-TRACE-1166`, `BGS-TRACE-1169` | None registered | 2 |
| [BGS-TRACE-1171](../mathematics/fixed-map/native_split_singular_gap_and_dense_rotational_ramp.md) | proved | `BGS-TRACE-1168`, `BGS-TRACE-659` | None registered | 10 |
| [BGS-TRACE-1172](../mathematics/fixed-map/inert_primitive_tower_joint_parity_poisson_prevalence.md) | proved | `BGS-TRACE-1170` | None registered | 1 |
| [BGS-TRACE-1173](../mathematics/fixed-map/native_split_asymptotic_rank_one_cohomological_gram.md) | proved | `BGS-TRACE-1171`, `BGS-TRACE-659` | None registered | 2 |
| [BGS-TRACE-1174](../mathematics/fixed-map/all_inert_orders_full_poisson_prevalence.md) | proved | `BGS-TRACE-1170`, `BGS-TRACE-1172` | None registered | 1 |
| [BGS-TRACE-1175](../mathematics/fixed-map/all_nonramified_towers_weak_poisson_prevalence.md) | proved | `BGS-TRACE-1174` | None registered | 1 |
| [BGS-TRACE-1176](../mathematics/fixed-map/split_prime_universal_factorial_divergence.md) | proved | `BGS-TRACE-1175` | None registered | 2 |
| [BGS-TRACE-1177](../mathematics/fixed-map/native_all_fixed_powers_every_chord_regularity.md) | proved | `BGS-TRACE-659`, `BGS-TRACE-747`, `BGS-TRACE-957` | None registered | 23 |
| [BGS-TRACE-1178](../mathematics/fixed-map/native_all_fixed_powers_split_mixing_and_renewal.md) | proved | `BGS-TRACE-1168`, `BGS-TRACE-1173`, `BGS-TRACE-1177` | None registered | 13 |
| [BGS-TRACE-1179](../mathematics/fixed-map/split_rare_clusters_power_wide_clock_divergence.md) | proved | `BGS-TRACE-1176` | None registered | 0 |
| [BGS-TRACE-1180](../mathematics/fixed-map/weak_moment_high_band_nonimplication_comparators.md) | proved | `BGS-TRACE-1176` | None registered | 0 |
| [BGS-TRACE-1181](../mathematics/fixed-map/native_full_repeated_relative_displacement_deletion.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178` | None registered | 6 |
| [BGS-TRACE-1182](../mathematics/fixed-map/native_critical_jackson_defect_recovery_bridge.md) | proved | `BGS-TRACE-1148`, `BGS-TRACE-1156`, `BGS-TRACE-1158`, `BGS-TRACE-1159` | None registered | 0 |
| [BGS-TRACE-1183](../mathematics/fixed-map/native_zero_contact_joint_critical_resonance_profile.md) | proved | `BGS-TRACE-1123`, `BGS-TRACE-1158`, `BGS-TRACE-1181` | None registered | 4 |
| [BGS-TRACE-1184](../mathematics/fixed-map/native_full_affine_near_rotational_union.md) | proved | `BGS-TRACE-1168`, `BGS-TRACE-1171`, `BGS-TRACE-1181` | None registered | 1 |
| [BGS-TRACE-1185](../mathematics/fixed-map/native_diffuse_arithmetic_edge_innovation_deletion.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1181` | None registered | 4 |
| [BGS-TRACE-1186](../mathematics/fixed-map/native_joint_vertex_innovation_recurrence_union.md) | proved | `BGS-TRACE-1181`, `BGS-TRACE-1185` | None registered | 4 |
| [BGS-TRACE-1187](../mathematics/fixed-map/native_polynomial_diffuse_cyclic_ramp_collision_baseline.md) | proved | `BGS-TRACE-1171`, `BGS-TRACE-1173`, `BGS-TRACE-1181` | None registered | 2 |
| [BGS-TRACE-1188](../mathematics/fixed-map/native_quantitative_affine_high_blocks_polynomial_innovation.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1185`, `BGS-TRACE-1186` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION`, `EXT-SIU-1969-FRISCH-NOETHERIAN` | 9 |
| [BGS-TRACE-1189](../mathematics/fixed-map/native_affine_spectral_projector_and_eigenbasis_mixing.md) | proved | `BGS-TRACE-1178`, `BGS-TRACE-1181`, `BGS-TRACE-1187` | None registered | 6 |
| [BGS-TRACE-1190](../mathematics/fixed-map/native_sharper_affine_rotation_overlap_threshold.md) | proved | `BGS-TRACE-1184` | None registered | 0 |
| [BGS-TRACE-1191](../mathematics/fixed-map/native_zero_contact_resonance_exact_boundary.md) | proved | `BGS-TRACE-1163`, `BGS-TRACE-1183` | None registered | 0 |
| [BGS-TRACE-1192](../mathematics/fixed-map/native_lag_two_innovation_memory_power_compact.md) | proved | `BGS-TRACE-1178`, `BGS-TRACE-1185`, `BGS-TRACE-1186` | None registered | 2 |
| [BGS-TRACE-1193](../mathematics/fixed-map/native_high_fixed_lag_innovation_twirl_deletion.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1188`, `BGS-TRACE-1192` | None registered | 3 |
| [BGS-TRACE-1194](../mathematics/fixed-map/native_joint_vertex_edge_lag_two_recurrence_union.md) | proved | `BGS-TRACE-1186`, `BGS-TRACE-1192` | None registered | 1 |
| [BGS-TRACE-1195](../mathematics/fixed-map/native_quantitative_translated_all_fixed_lag_polynomial_twirl.md) | proved | `BGS-TRACE-1188`, `BGS-TRACE-1193` | None registered | 11 |
| [BGS-TRACE-1196](../mathematics/fixed-map/native_one_step_displacement_marginal_l2_flatness.md) | proved | `BGS-TRACE-1187`, `BGS-TRACE-1188`, `BGS-TRACE-1189` | None registered | 1 |
| [BGS-TRACE-1197](../mathematics/fixed-map/native_time_dependent_marked_edge_joint_growth.md) | proved | `BGS-TRACE-1178`, `BGS-TRACE-1185`, `BGS-TRACE-1193` | None registered | 2 |
| [BGS-TRACE-1198](../mathematics/fixed-map/native_every_fixed_clock_displacement_l2_flatness.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1196` | None registered | 1 |
| [BGS-TRACE-1199](../mathematics/fixed-map/native_time_dependent_joint_vertex_edge_growth.md) | proved | `BGS-TRACE-1178`, `BGS-TRACE-1186`, `BGS-TRACE-1197` | None registered | 3 |
| [BGS-TRACE-1200](../mathematics/fixed-map/native_time_dependent_joint_lag_two_vertex_edge_recurrence.md) | proved | `BGS-TRACE-1194`, `BGS-TRACE-1197`, `BGS-TRACE-1199` | None registered | 2 |
| [BGS-TRACE-1201](../mathematics/fixed-map/native_polynomial_temporal_template_recurrence_deletion.md) | proved | `BGS-TRACE-1200` | None registered | 0 |
| [BGS-TRACE-1202](../mathematics/fixed-map/native_polynomial_high_bin_sliding_recurrence_deletion.md) | proved | `BGS-TRACE-1195` | None registered | 2 |
| [BGS-TRACE-1203](../mathematics/fixed-map/native_growing_clock_displacement_l2_flatness.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1198` | None registered | 1 |
| [BGS-TRACE-1204](../mathematics/fixed-map/native_all_fixed_lag_joint_arithmetic_subset_marginal_growth.md) | proved | `BGS-TRACE-1178`, `BGS-TRACE-1195`, `BGS-TRACE-1199`, `BGS-TRACE-1200` | None registered | 9 |
| [BGS-TRACE-1205](../mathematics/fixed-map/native_tensor_higher_moment_all_fixed_lag_signed_deletion.md) | proved | `BGS-TRACE-1195`, `BGS-TRACE-1204` | None registered | 3 |
| [BGS-TRACE-1206](../mathematics/fixed-map/native_zero_contact_observability_singular_profile_depth_count.md) | proved | `BGS-TRACE-1183`, `BGS-TRACE-1189`, `BGS-TRACE-1195` | None registered | 0 |
| [BGS-TRACE-1207](../mathematics/fixed-map/microscopic_rounding_fixed_block_deletion_obstruction.md) | proved | `BGS-TRACE-1204`, `BGS-TRACE-1205` | None registered | 2 |
| [BGS-TRACE-1208](../mathematics/fixed-map/native_exact_w6_primitive_matched_determinant_ratio.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1148`, `BGS-TRACE-625`, `BGS-TRACE-765`, `BGS-TRACE-827` | None registered | 62 |
| [BGS-TRACE-1209](../mathematics/fixed-map/native_w6_triangular_projected_matched_abel_derivative.md) | proved | `BGS-TRACE-1208` | None registered | 4 |
| [BGS-TRACE-1210](../mathematics/fixed-map/native_w6_projected_matched_full_canonical_plateau.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1209` | None registered | 34 |
| [BGS-TRACE-1211](../mathematics/fixed-map/native_full_canonical_rank_aperture_pure_high_reduction.md) | proved | `BGS-TRACE-1183`, `BGS-TRACE-1188`, `BGS-TRACE-1195`, `BGS-TRACE-1204` | None registered | 1 |
| [BGS-TRACE-1212](../mathematics/fixed-map/native_w6_unmatched_macroscopic_degree_localization.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1209`, `BGS-TRACE-1210` | None registered | 8 |
| [BGS-TRACE-1213](../mathematics/fixed-map/native_triangular_short_total_primitive_imbalance_deletion.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1212` | None registered | 5 |
| [BGS-TRACE-1214](../mathematics/fixed-map/native_triangular_high_multiplicity_imbalance_deletion.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1213` | None registered | 3 |
| [BGS-TRACE-1215](../mathematics/fixed-map/native_triangular_macroscopic_primitive_hardcore_deletion.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1132`, `BGS-TRACE-1148`, `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1213`, `BGS-TRACE-684` | None registered | 6 |
| [BGS-TRACE-1216](../mathematics/fixed-map/native_smooth_rank_aperture_all_fixed_lag_polynomial_deletion.md) | proved | `BGS-TRACE-1195`, `BGS-TRACE-1202`, `BGS-TRACE-1204`, `BGS-TRACE-1211` | None registered | 1 |
| [BGS-TRACE-1217](../mathematics/fixed-map/native_triangular_unrestricted_double_imbalance_deletion.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1213`, `BGS-TRACE-1214`, `BGS-TRACE-1215`, `BGS-TRACE-684` | None registered | 5 |
| [BGS-TRACE-1218](../mathematics/fixed-map/native_triangular_two_primitive_early_clock_feedback.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1213`, `BGS-TRACE-1215`, `BGS-TRACE-1217`, `BGS-TRACE-684` | None registered | 10 |
| [BGS-TRACE-1219](../mathematics/fixed-map/native_exact_pressure_prefix_zero_canonical_comparator.md) | proved | `BGS-TRACE-1207`, `BGS-TRACE-632` | None registered | 8 |
| [BGS-TRACE-1220](../mathematics/fixed-map/native_unmatched_prefix_gram_completion_excess_observable.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1208`, `BGS-TRACE-1209`, `BGS-TRACE-1210`, `BGS-TRACE-1212`, `BGS-TRACE-1218` | None registered | 9 |
| [BGS-TRACE-1221](../mathematics/fixed-map/native_w6_exact_scalar_pressure_matched_factorization.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1148`, `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-1220`, `BGS-TRACE-625`, `BGS-TRACE-765`, `BGS-TRACE-827` | None registered | 26 |
| [BGS-TRACE-1222](../mathematics/fixed-map/native_positive_first_half_clock_seam_prefix_gram.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-1220`, `BGS-TRACE-1221` | None registered | 2 |
| [BGS-TRACE-1223](../mathematics/fixed-map/native_primitive_rephasing_exact_matched_zero_canonical_obstruction.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1215`, `BGS-TRACE-1219`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-684` | None registered | 15 |
| [BGS-TRACE-1224](../mathematics/fixed-map/native_seam_free_matched_prefix_box_and_toeplitz_pairing.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1220`, `BGS-TRACE-1221` | None registered | 5 |
| [BGS-TRACE-1225](../mathematics/fixed-map/native_prefix_forced_compensation_and_spectral_seam.md) | proved | `BGS-FM-008`, `BGS-TRACE-1218`, `BGS-TRACE-1220`, `BGS-TRACE-1222`, `BGS-TRACE-1224` | None registered | 1 |
| [BGS-TRACE-1226](../mathematics/fixed-map/native_pressure_normalized_half_seam_and_prefix_operator_convergence.md) | proved | `BGS-TRACE-1220`, `BGS-TRACE-1221`, `BGS-TRACE-1222` | None registered | 1 |
| [BGS-TRACE-1227](../mathematics/fixed-map/native_cross_tower_action_charge_resonance_power_coupling.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1223`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-684`, `BGS-TRACE-802` | None registered | 34 |
| [BGS-TRACE-1228](../mathematics/fixed-map/native_matched_schur_cauchy_dominance_global_symbol_gap.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1220`, `BGS-TRACE-1221`, `BGS-TRACE-1224`, `BGS-TRACE-1226` | None registered | 0 |
| [BGS-TRACE-1229](../mathematics/fixed-map/native_cross_tower_signed_primitive_covariance.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1227`, `BGS-TRACE-625`, `BGS-TRACE-684`, `BGS-TRACE-802` | None registered | 7 |
| [BGS-TRACE-1230](../mathematics/fixed-map/native_cross_tower_matched_prefix_macroscopic_decorrelation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1220`, `BGS-TRACE-1227`, `BGS-TRACE-1229` | None registered | 2 |
| [BGS-TRACE-1231](../mathematics/fixed-map/macroscopic_hook_high_count_tensor_compression.md) | proved | `BGS-TRACE-1188`, `BGS-TRACE-1205`, `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1216`, `BGS-TRACE-1220` | None registered | 3 |
| [BGS-TRACE-1232](../mathematics/fixed-map/native_dimension_compatible_rational_rephase_zero_free_obstruction.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1219`, `BGS-TRACE-1223`, `BGS-TRACE-1227`, `BGS-TRACE-632` | None registered | 5 |
| [BGS-TRACE-1233](../mathematics/fixed-map/finite_block_coherent_rephase_exact_polynomial_full_prefix_obstruction.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1219`, `BGS-TRACE-1223`, `BGS-TRACE-1227`, `BGS-TRACE-1232`, `BGS-TRACE-632` | None registered | 5 |
| [BGS-TRACE-1234](../mathematics/fixed-map/native_multi_tower_charge_neutral_connected_factorization.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1214`, `BGS-TRACE-1227`, `BGS-TRACE-1229`, `BGS-TRACE-1230` | None registered | 0 |
| [BGS-TRACE-1235](../mathematics/fixed-map/finite_block_coherent_rephase_preserving_marked_and_charge_caps.md) | proved | `BGS-TRACE-1223`, `BGS-TRACE-1227`, `BGS-TRACE-1232`, `BGS-TRACE-1233`, `BGS-TRACE-684`, `BGS-TRACE-802` | None registered | 3 |
| [BGS-TRACE-1236](../mathematics/fixed-map/native_logarithmic_denominator_only_hardcore_deletion.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1215`, `BGS-TRACE-1224`, `BGS-TRACE-684` | None registered | 1 |
| [BGS-TRACE-1237](../mathematics/fixed-map/native_exact_pure_primitive_zero_divisor_sharp_count.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1148`, `BGS-TRACE-1208`, `BGS-TRACE-1215`, `BGS-TRACE-1229`, `BGS-TRACE-1236`, `BGS-TRACE-632` | None registered | 10 |
| [BGS-TRACE-1238](../mathematics/fixed-map/native_complete_translated_all_scale_exponential_concentration.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-632`, `BGS-TRACE-826` | None registered | 2 |
| [BGS-TRACE-1239](../mathematics/fixed-map/native_all_twist_quadratic_determinant_fourier_closure.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1229`, `BGS-TRACE-1237`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-684` | None registered | 9 |
| [BGS-TRACE-1240](../mathematics/fixed-map/native_auxiliary_one_dimensional_all_twist_rational_phase_rigidity.md) | proved | `BGS-TRACE-1223`, `BGS-TRACE-1227`, `BGS-TRACE-1232`, `BGS-TRACE-1233`, `BGS-TRACE-1235`, `BGS-TRACE-1239`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-684` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-1241](../mathematics/fixed-map/native_K1_global_algebraic_unit_rephase_classification.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1223`, `BGS-TRACE-1233`, `BGS-TRACE-1235`, `BGS-TRACE-1239`, `BGS-TRACE-1240`, `BGS-TRACE-625`, `BGS-TRACE-684` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-1242](../mathematics/fixed-map/native_auxiliary_algebraic_frequency_and_cyclotomic_conductor.md) | proved | `BGS-TRACE-1239`, `BGS-TRACE-1240`, `BGS-TRACE-1241`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-684` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-1243](../mathematics/fixed-map/native_smooth_rational_action_homoclinic_stabilization.md) | proved | `BGS-TRACE-1223`, `BGS-TRACE-1232`, `BGS-TRACE-1241`, `BGS-TRACE-632` | None registered | 3 |
| [BGS-TRACE-1244](../mathematics/fixed-map/native_analytic_rational_action_local_cohomology.md) | proved | `BGS-TRACE-1243` | None registered | 2 |
| [BGS-TRACE-1245](../mathematics/fixed-map/native_analytic_rational_action_global_C1_cohomology.md) | proved | `BGS-TRACE-1243`, `BGS-TRACE-1244` | None registered | 0 |
| [BGS-TRACE-1246](../mathematics/fixed-map/native_padic_porous_cross_polarization_signed_deletion.md) | proved | `BGS-FM-001`, `BGS-TRACE-1240`, `BGS-TRACE-376` | `EXT-BADALUCCO-FRANCHI-2026-PADIC-FUP` | 1 |
| [BGS-TRACE-1247](../mathematics/fixed-map/native_homoclinic_multiplicative_gauge_and_spectral_type.md) | proved | `BGS-TRACE-018`, `BGS-TRACE-019`, `BGS-TRACE-1133`, `BGS-TRACE-1151` | None registered | 8 |
| [BGS-TRACE-1248](../mathematics/fixed-map/general_prime_triangle_repeat_rigidity.md) | proved | `BGS-TRACE-1241` | None registered | 0 |
| [BGS-TRACE-1249](../mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md) | proved | `BGS-TRACE-019`, `BGS-TRACE-1221`, `BGS-TRACE-1239` | None registered | 114 |
| [BGS-TRACE-1250](../mathematics/fixed-map/native_full_quantum_corrected_joint_homoclinic_exact_haar_phase.md) | proved | `BGS-TRACE-019`, `BGS-TRACE-1239`, `BGS-TRACE-1247`, `BGS-TRACE-1249` | None registered | 6 |
| [BGS-TRACE-1251](../mathematics/fixed-map/native_physical_untransported_porous_coordinate_and_coherent_apertures.md) | proved | `BGS-FM-001`, `BGS-TRACE-1246` | `EXT-DYATLOV-2019-REAL-FUP` | 2 |
| [BGS-TRACE-1252](../mathematics/fixed-map/native_uncorrected_homoclinic_real_and_full_phase_dephasing.md) | proved | `BGS-FM-006`, `BGS-TRACE-018`, `BGS-TRACE-019`, `BGS-TRACE-1247`, `BGS-TRACE-1250`, `BGS-TRACE-651` | `EXT-LECLERC-2026-FOURIER` | 1 |
| [BGS-TRACE-1253](../mathematics/fixed-map/native_dual_bloch_holonomy_cross_spectral_multiplicity.md) | proved | `BGS-TRACE-1239`, `BGS-TRACE-1249`, `BGS-TRACE-1250` | None registered | 29 |
| [BGS-TRACE-1254](../mathematics/fixed-map/native_uniform_marked_weyl_cross_gram_all_bloch.md) | proved | `BGS-TRACE-1239`, `BGS-TRACE-1249`, `BGS-TRACE-1253` | None registered | 10 |
| [BGS-TRACE-1255](../mathematics/fixed-map/native_near_balanced_local_weyl_covariance_and_polynomial_holonomy_frame.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1250`, `BGS-TRACE-1253`, `BGS-TRACE-1254` | None registered | 16 |
| [BGS-TRACE-1256](../mathematics/fixed-map/native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1250`, `BGS-TRACE-1253`, `BGS-TRACE-1254`, `BGS-TRACE-1255` | None registered | 7 |
| [BGS-TRACE-1257](../mathematics/fixed-map/native_full_SU_dual_holonomy_all_fixed_dimension_moments.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1249`, `BGS-TRACE-1253` | None registered | 11 |
| [BGS-TRACE-1258](../mathematics/fixed-map/native_all_time_open_plane_dispersive_kernel.md) | proved | `BGS-FM-001`, `BGS-TRACE-017` | None registered | 8 |
| [BGS-TRACE-1259](../mathematics/fixed-map/native_low_total_tensor_logarithmic_singular_obstruction.md) | proved | `BGS-FM-001`, `BGS-TRACE-1257`, `BGS-TRACE-659` | None registered | 16 |
| [BGS-TRACE-1260](../mathematics/fixed-map/native_relative_tensor_translation_rigidity_and_low_total_macro_escape.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1251`, `BGS-TRACE-1259` | None registered | 6 |
| [BGS-TRACE-1261](../mathematics/fixed-map/native_tensor_trapped_parallelogram_noncommuting_approximants_criterion.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1260` | None registered | 6 |
| [BGS-TRACE-1262](../mathematics/fixed-map/native_relative_tensor_rescaled_chord_shell_escape.md) | proved | `BGS-TRACE-1251`, `BGS-TRACE-1259`, `BGS-TRACE-1260`, `BGS-TRACE-659` | None registered | 4 |
| [BGS-TRACE-1263](../mathematics/fixed-map/native_relative_tensor_double_near_pair_rescaled_escape.md) | proved | `BGS-TRACE-1260`, `BGS-TRACE-1262` | None registered | 7 |
| [BGS-TRACE-1264](../mathematics/fixed-map/native_high_rank_fixed_quadruple_logarithmic_moser_escape.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1244`, `BGS-TRACE-1258`, `BGS-TRACE-1261` | `EXT-SIEGEL-MOSER-1971-HYPERBOLIC-NORMAL-FORM` | 2 |
| [BGS-TRACE-1265](../mathematics/fixed-map/native_fixed_quadruple_local_monitored_logarithmic_escape.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1259`, `BGS-TRACE-1261` | None registered | 2 |
| [BGS-TRACE-1266](../mathematics/fixed-map/native_full_diagonal_monitored_pressure_contraction.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1261` | `EXT-NONNENMACHER-2010` | 5 |
| [BGS-TRACE-1267](../mathematics/fixed-map/native_bounded_product_tangent_lift_and_low_total_near_invariants.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1263`, `BGS-TRACE-1266` | None registered | 4 |
| [BGS-TRACE-1268](../mathematics/fixed-map/native_positive_trapped_measure_moving_monitored_gate_fclt.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1261`, `BGS-TRACE-1265` | `EXT-MELBOURNE-NICOL-2009-VECTOR-ASIP`, `EXT-PP-1990` | 2 |
| [BGS-TRACE-1269](../mathematics/fixed-map/native_two_sided_free_uncertainty_gate_fixed_quadruple.md) | proved | `BGS-TRACE-1264`, `BGS-TRACE-1265` | None registered | 1 |
| [BGS-TRACE-1270](../mathematics/fixed-map/native_nonstationary_free_collective_trapped_gate.md) | proved | `BGS-TRACE-1264`, `BGS-TRACE-1268`, `BGS-TRACE-1269` | None registered | 10 |
| [BGS-TRACE-1271](../mathematics/fixed-map/native_critical_pairing_hard_chord_monitors_exact_trace.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1257`, `BGS-TRACE-1263` | `EXT-RUELLE-1976-AXIOM-A-MIXING` | 4 |
| [BGS-TRACE-1272](../mathematics/fixed-map/native_polynomial_total_band_macro_escape_local_sublevel.md) | proved | `BGS-TRACE-1260`, `BGS-TRACE-1263` | None registered | 7 |
| [BGS-TRACE-1273](../mathematics/fixed-map/native_full_microscopic_annulus_all_center_contraction.md) | proved | `BGS-TRACE-1262`, `BGS-TRACE-1263`, `BGS-TRACE-1267`, `BGS-TRACE-1272` | None registered | 5 |
| [BGS-TRACE-1274](../mathematics/fixed-map/native_complete_green_nearunit_count_trapped_tube_egorov.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1261`, `BGS-TRACE-1266`, `BGS-TRACE-1270` | `EXT-NONNENMACHER-2010` | 10 |
| [BGS-TRACE-1275](../mathematics/fixed-map/native_critical_pairing_cross_full_diagonal_localization.md) | proved | `BGS-TRACE-1263`, `BGS-TRACE-1266`, `BGS-TRACE-1271`, `BGS-TRACE-1274` | `EXT-NONNENMACHER-2010` | 1 |
| [BGS-TRACE-1276](../mathematics/fixed-map/native_polynomial_radial_slab_collective_free_escape.md) | proved | `BGS-TRACE-1267`, `BGS-TRACE-1272`, `BGS-TRACE-1273` | None registered | 4 |
| [BGS-TRACE-1277](../mathematics/fixed-map/native_full_critical_coherent_pairing_union_trace_two.md) | proved | `BGS-TRACE-1267`, `BGS-TRACE-1271`, `BGS-TRACE-1275` | None registered | 2 |
| [BGS-TRACE-1278](../mathematics/fixed-map/native_microscopic_radial_mourre_flux.md) | proved | `BGS-TRACE-1267`, `BGS-TRACE-1272`, `BGS-TRACE-1273`, `BGS-TRACE-1276` | None registered | 2 |
| [BGS-TRACE-1279](../mathematics/fixed-map/native_full_microscopic_total_subpower_nearunit_trace.md) | proved | `BGS-TRACE-1272`, `BGS-TRACE-1273`, `BGS-TRACE-1276`, `BGS-TRACE-1278` | None registered | 1 |
| [BGS-TRACE-1280](../mathematics/fixed-map/native_polynomial_positive_pairing_union_trace_two.md) | proved | `BGS-TRACE-1271`, `BGS-TRACE-1277` | None registered | 1 |
| [BGS-TRACE-1281](../mathematics/fixed-map/native_classical_difference_markov_strict_gap.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1271`, `BGS-TRACE-1278`, `BGS-TRACE-1279`, `BGS-TRACE-659` | None registered | 2 |
| [BGS-TRACE-1282](../mathematics/fixed-map/native_complete_micro_total_soft_pairing_residence.md) | proved | `BGS-TRACE-1272`, `BGS-TRACE-1273`, `BGS-TRACE-1276`, `BGS-TRACE-1277`, `BGS-TRACE-1280`, `BGS-TRACE-1281` | None registered | 14 |
| [BGS-TRACE-1283](../mathematics/fixed-map/native_fixed_total_uniform_gap_direct_localization.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1263`, `BGS-TRACE-1281`, `BGS-TRACE-1282`, `BGS-TRACE-659` | None registered | 5 |
| [BGS-TRACE-1284](../mathematics/fixed-map/native_full_trace_micro_excursion_memory_truncation.md) | proved | `BGS-TRACE-1282`, `BGS-TRACE-1283` | None registered | 5 |
| [BGS-TRACE-1285](../mathematics/fixed-map/native_micro_elimination_exact_wide_scattering_dwell_budget.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1282`, `BGS-TRACE-1284`, `BGS-TRACE-826` | None registered | 8 |
| [BGS-TRACE-1286](../mathematics/fixed-map/native_broad_green_nonpair_period4_micro_avoiding_pseudospectrum.md) | proved | `BGS-TRACE-1072`, `BGS-TRACE-1167`, `BGS-TRACE-1274`, `BGS-TRACE-1282`, `BGS-TRACE-659` | `EXT-NONNENMACHER-2010` | 9 |
| [BGS-TRACE-1287](../mathematics/fixed-map/native_translated_outer_total_band_uniform_escape.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1272`, `BGS-TRACE-1274`, `BGS-TRACE-1282`, `BGS-TRACE-1285`, `BGS-TRACE-659` | None registered | 10 |
| [BGS-TRACE-1288](../mathematics/fixed-map/all_fixed_power_micro_mixing_revival_comparator_second_order_freeness.md) | proved | `BGS-TRACE-1282`, `BGS-TRACE-1286`, `BGS-TRACE-659` | `EXT-MSS-2007-SECOND-ORDER` | 4 |
| [BGS-TRACE-1289](../mathematics/fixed-map/native_rank_one_gap_return_radial_pole_law_and_canonical_phase_transfer.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1189`, `BGS-TRACE-1285`, `BGS-TRACE-1287`, `BGS-TRACE-659`, `BGS-TRACE-709` | None registered | 3 |
| [BGS-TRACE-1290](../mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1285` | None registered | 32 |
| [BGS-TRACE-1291](../mathematics/fixed-map/native_normalized_multiset_translated_total_band_power_spreading.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1260`, `BGS-TRACE-1261`, `BGS-TRACE-1262`, `BGS-TRACE-1263`, `BGS-TRACE-1272`, `BGS-TRACE-1273`, `BGS-TRACE-1276`, `BGS-TRACE-1282`, `BGS-TRACE-1287` | None registered | 1 |
| [BGS-TRACE-1292](../mathematics/fixed-map/native_zero_phase_log_clock_filtered_gap_radial_defect.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-109`, `BGS-TRACE-113`, `BGS-TRACE-1189`, `BGS-TRACE-1203`, `BGS-TRACE-1285`, `BGS-TRACE-1287`, `BGS-TRACE-1289` | None registered | 2 |
| [BGS-TRACE-1293](../mathematics/fixed-map/native_common_frame_and_fixed_winding_nonpair_joining.md) | proved | `BGS-FM-001`, `BGS-FM-018`, `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1285`, `BGS-TRACE-1286`, `BGS-TRACE-1290` | None registered | 30 |
| [BGS-TRACE-1294](../mathematics/fixed-map/native_heisenberg_centered_state_fluctuation_and_coherent_obstruction.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1157`, `BGS-TRACE-1158`, `BGS-TRACE-1159`, `BGS-TRACE-1189`, `BGS-TRACE-1288`, `BGS-TRACE-1292`, `BGS-TRACE-131` | None registered | 2 |
| [BGS-TRACE-1295](../mathematics/fixed-map/native_lacunary_tower_full_energy_algebraic_independence.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-1064`, `BGS-TRACE-1072`, `BGS-TRACE-1163`, `BGS-TRACE-969` | `EXT-POPESCU-2023` | 8 |
| [BGS-TRACE-1296](../mathematics/fixed-map/native_exact_stationary_collective_root_gap_and_quantitative_near_pair_rigidity.md) | proved | `BGS-FM-018`, `BGS-TRACE-1005`, `BGS-TRACE-1075`, `BGS-TRACE-1247`, `BGS-TRACE-1249`, `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1290`, `BGS-TRACE-1293` | `EXT-CAPUTO-LIGGETT-RICHTHAMMER-2010` | 47 |
| [BGS-TRACE-1297](../mathematics/fixed-map/native_holonomy_subcritical_multiplicativity_and_critical_curvature.md) | proved | `BGS-FM-006`, `BGS-FM-018`, `BGS-TRACE-1247`, `BGS-TRACE-1253`, `BGS-TRACE-1290`, `BGS-TRACE-1293` | None registered | 26 |
| [BGS-TRACE-1298](../mathematics/fixed-map/native_all_fixed_degree_stationary_gap_and_independent_pair_clock_rigidity.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1247`, `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1297` | `EXT-CAPUTO-LIGGETT-RICHTHAMMER-2010` | 12 |
| [BGS-TRACE-1299](../mathematics/fixed-map/native_dense_near_zero_charge_cluster_transversal_and_marginal_obstruction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-113`, `BGS-TRACE-1189`, `BGS-TRACE-1292`, `BGS-TRACE-1296` | None registered | 3 |
| [BGS-TRACE-1300](../mathematics/fixed-map/native_integer_multiclock_profile_and_no_reflection.md) | proved | `BGS-TRACE-1252`, `BGS-TRACE-1293`, `BGS-TRACE-1297`, `BGS-TRACE-1298` | None registered | 1 |
| [BGS-TRACE-1301](../mathematics/fixed-map/native_torus_overlap_clock_certificate_and_sparse_spectral_delocalization.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1255`, `BGS-TRACE-1296`, `BGS-TRACE-1298`, `BGS-TRACE-1299` | `EXT-THOMPSON-1965-GT` | 3 |
| [BGS-TRACE-1302](../mathematics/fixed-map/native_arbitrary_common_charge_operator_schmidt_delocalization.md) | proved | `BGS-TRACE-1255`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1298`, `BGS-TRACE-1300` | None registered | 1 |
| [BGS-TRACE-1303](../mathematics/fixed-map/native_critical_winding_good_center_holonomy_tail.md) | proved | `BGS-TRACE-1247`, `BGS-TRACE-1253`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1297` | None registered | 8 |
| [BGS-TRACE-1304](../mathematics/fixed-map/native_scalar_critical_and_supercritical_holonomy_character.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1297`, `BGS-TRACE-1303` | None registered | 11 |
| [BGS-TRACE-1305](../mathematics/fixed-map/native_hyperbolic_rectangle_and_long_clock_noncentral_holonomy.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1255`, `BGS-TRACE-1293`, `BGS-TRACE-1297`, `BGS-TRACE-1304` | None registered | 3 |
| [BGS-TRACE-1306](../mathematics/fixed-map/native_quantitative_logarithmic_spectral_support_delocalization.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1301` | None registered | 2 |
| [BGS-TRACE-1307](../mathematics/fixed-map/native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md) | proved | `BGS-FM-006`, `BGS-TRACE-113`, `BGS-TRACE-1293`, `BGS-TRACE-1299`, `BGS-TRACE-1303`, `BGS-TRACE-1304`, `BGS-TRACE-395`, `BGS-TRACE-638` | None registered | 34 |
| [BGS-TRACE-1308](../mathematics/fixed-map/native_all_twist_supercritical_corridor_and_short_path_invisibility.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1303`, `BGS-TRACE-1304`, `BGS-TRACE-1305` | None registered | 19 |
| [BGS-TRACE-1309](../mathematics/fixed-map/native_finite_future_transfer_subcubic_singular_rank_and_algebraic_count.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1257`, `BGS-TRACE-1285`, `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1304`, `BGS-TRACE-1307`, `BGS-TRACE-1308` | None registered | 8 |
| [BGS-TRACE-1310](../mathematics/fixed-map/native_actual_weyl_alias_and_word_marker_readout_obstructions.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1257`, `BGS-TRACE-1285`, `BGS-TRACE-1288`, `BGS-TRACE-1290`, `BGS-TRACE-1309` | None registered | 2 |
| [BGS-TRACE-1311](../mathematics/fixed-map/native_linear_memory_local_cylinder_trace_and_full_word_barrier.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1257`, `BGS-TRACE-1290`, `BGS-TRACE-1307`, `BGS-TRACE-1308`, `BGS-TRACE-1309`, `BGS-TRACE-1310` | None registered | 0 |
| [BGS-TRACE-1312](../mathematics/fixed-map/native_graph_conditioned_lyapunov_and_arbitrary_moment_packet_localization.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1296`, `BGS-TRACE-1303`, `BGS-TRACE-1304`, `BGS-TRACE-1307`, `BGS-TRACE-1308`, `BGS-TRACE-395`, `BGS-TRACE-638` | None registered | 34 |
| [BGS-TRACE-1313](../mathematics/fixed-map/native_superlinear_holonomy_centrality_and_frame_scale.md) | proved | `BGS-TRACE-1255`, `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1304`, `BGS-TRACE-1305`, `BGS-TRACE-1308`, `BGS-TRACE-1312` | None registered | 5 |
| [BGS-TRACE-1314](../mathematics/fixed-map/native_relative_scalar_holonomy_and_fixed_Q_mixed_aperture_escape.md) | proved | `BGS-TRACE-1304`, `BGS-TRACE-1307`, `BGS-TRACE-1308`, `BGS-TRACE-1312` | None registered | 1 |
| [BGS-TRACE-1315](../mathematics/fixed-map/native_adaptive_physical_green_multiplicity_and_singular_rank.md) | proved | `BGS-TRACE-1274`, `BGS-TRACE-1284`, `BGS-TRACE-1299`, `BGS-TRACE-1307`, `BGS-TRACE-1309`, `BGS-TRACE-1312` | None registered | 9 |
| [BGS-TRACE-1316](../mathematics/fixed-map/native_sharp_two_anchor_quantum_expander_gap_and_canonical_readout.md) | proved | `BGS-TRACE-1255`, `BGS-TRACE-1289`, `BGS-TRACE-1296`, `BGS-TRACE-1304`, `BGS-TRACE-1313` | None registered | 5 |
| [BGS-TRACE-1317](../mathematics/fixed-map/native_complete_one_copy_broad_green_mixing_and_canonical_second_trace_renewal.md) | proved | `BGS-TRACE-1274`, `BGS-TRACE-1284`, `BGS-TRACE-1296`, `BGS-TRACE-1304`, `BGS-TRACE-1314`, `BGS-TRACE-1315`, `BGS-TRACE-1316` | None registered | 19 |
| [BGS-TRACE-1318](../mathematics/fixed-map/native_strict_subcubic_actual_hard_green_density_uniformization.md) | proved | `BGS-TRACE-1274`, `BGS-TRACE-1296`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1316` | None registered | 8 |
| [BGS-TRACE-1319](../mathematics/fixed-map/native_complete_signed_broad_high_inside_occupancy_removal.md) | proved | `BGS-TRACE-1284`, `BGS-TRACE-1316`, `BGS-TRACE-1317` | None registered | 5 |
| [BGS-TRACE-1320](../mathematics/fixed-map/native_bounded_real_transport_op_flatness_full_polynomial_winding_bridge.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1298`, `BGS-TRACE-1304`, `BGS-TRACE-1308`, `BGS-TRACE-1313`, `BGS-TRACE-1317` | None registered | 0 |
| [BGS-TRACE-1321](../mathematics/fixed-map/native_complete_cyclic_matched_and_near_itinerary_sector_deletion.md) | proved | `BGS-TRACE-1282`, `BGS-TRACE-1284`, `BGS-TRACE-1318`, `BGS-TRACE-1319` | None registered | 2 |
| [BGS-TRACE-1322](../mathematics/fixed-map/native_uniform_broad_trace_delay_and_static_microscopic_pencil.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1289`, `BGS-TRACE-1296`, `BGS-TRACE-1317`, `BGS-TRACE-1319`, `BGS-TRACE-740` | None registered | 10 |
| [BGS-TRACE-1323](../mathematics/fixed-map/native_outside_marked_rank_stationary_absorption_and_weak_mark_localization.md) | proved | `BGS-TRACE-1285`, `BGS-TRACE-1296`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1319`, `BGS-TRACE-1322` | None registered | 5 |
| [BGS-TRACE-1324](../mathematics/fixed-map/general_analytic_hyperbolic_torus_hard_monitored_fredholm_resonance_limit.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1317`, `BGS-TRACE-1322` | None registered | 5 |
| [BGS-TRACE-1325](../mathematics/fixed-map/general_analytic_hyperbolic_torus_simultaneous_gaussian_noise_and_sharp_threshold.md) | proved | `BGS-TRACE-1322`, `BGS-TRACE-1324` | None registered | 5 |
| [BGS-TRACE-1326](../mathematics/fixed-map/gap_operator_exact_identical_scattering_delay_metric_nonidentical_canonical_laws.md) | proved | `BGS-TRACE-1288`, `BGS-TRACE-1322`, `BGS-TRACE-1323` | None registered | 1 |
| [BGS-TRACE-1327](../mathematics/fixed-map/native_positive_soft_aperture_stationary_excess_and_filter_barriers.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1322`, `BGS-TRACE-1323` | None registered | 5 |
| [BGS-TRACE-1328](../mathematics/fixed-map/general_full_noisy_fredholm_determinant_quantitative_trace_and_poisson_relaxation.md) | proved | `BGS-TRACE-1324`, `BGS-TRACE-1325`, `BGS-TRACE-1327` | None registered | 5 |
| [BGS-TRACE-1329](../mathematics/fixed-map/general_time_dependent_analytic_hamiltonian_kicks_and_nonzero_literal_resonance.md) | proved | `BGS-TRACE-1324`, `BGS-TRACE-1325`, `BGS-TRACE-1328` | None registered | 0 |
| [BGS-TRACE-1330](../mathematics/fixed-map/native_bare_prime_power_noise_threshold_and_same_tower_response_obstruction.md) | proved | `BGS-TRACE-1325`, `BGS-TRACE-1326`, `BGS-TRACE-1328` | None registered | 1 |
| [BGS-TRACE-1331](../mathematics/fixed-map/native_full_chart_net_deck_and_sparse_nonlinear_jump_signed_deletion.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1319`, `BGS-TRACE-1322`, `BGS-TRACE-740` | None registered | 2 |
| [BGS-TRACE-1332](../mathematics/fixed-map/native_complete_matched_net_deck_itinerary_identity_and_subcubic_bound.md) | proved | `BGS-TRACE-1282`, `BGS-TRACE-1318`, `BGS-TRACE-1321`, `BGS-TRACE-1331` | None registered | 2 |
| [BGS-TRACE-1333](../mathematics/fixed-map/native_classical_invariant_distribution_sharp_low_band_coboundary_barrier.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1322`, `BGS-TRACE-1327`, `BGS-TRACE-1328` | None registered | 2 |
| [BGS-TRACE-1334](../mathematics/fixed-map/native_large_wrapped_jump_complete_signed_and_deck_word_l2_deletion.md) | proved | `BGS-TRACE-1318`, `BGS-TRACE-1331`, `BGS-TRACE-1332` | None registered | 3 |
| [BGS-TRACE-1335](../mathematics/fixed-map/native_exact_deck_fibres_peripheral_two_and_classical_observation_entropy.md) | proved | `BGS-FM-001`, `BGS-TRACE-1257`, `BGS-TRACE-1282`, `BGS-TRACE-1313`, `BGS-TRACE-1321`, `BGS-TRACE-1332`, `BGS-TRACE-1334` | None registered | 1 |
| [BGS-TRACE-1336](../mathematics/fixed-map/native_coherent_near_gap_aperture_compression_weak_mark_rank.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1323`, `BGS-TRACE-1327`, `BGS-TRACE-1333` | None registered | 2 |
| [BGS-TRACE-1337](../mathematics/fixed-map/native_full_weak_mark_radial_area_and_angular_rms_subattenuation.md) | proved | `BGS-FM-013`, `BGS-TRACE-1323`, `BGS-TRACE-1327`, `BGS-TRACE-1333`, `BGS-TRACE-1336` | None registered | 2 |
| [BGS-TRACE-1338](../mathematics/fixed-map/native_modular_innovation_matched_mixing_and_cyclic_near_pairing.md) | proved | `BGS-TRACE-1283`, `BGS-TRACE-1287`, `BGS-TRACE-1334`, `BGS-TRACE-659`, `BGS-TRACE-942` | None registered | 2 |
| [BGS-TRACE-1339](../mathematics/fixed-map/native_conditional_local_single_coupling_weak_mark_trace_transfer.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1323`, `BGS-TRACE-1327`, `BGS-TRACE-1336`, `BGS-TRACE-1337` | None registered | 0 |
| [BGS-TRACE-1340](../mathematics/fixed-map/native_quantum_seam_diffraction_matched_deck_gate.md) | proved | `BGS-FM-013`, `BGS-TRACE-1318`, `BGS-TRACE-1334`, `BGS-TRACE-1335` | None registered | 0 |
| [BGS-TRACE-1341](../mathematics/fixed-map/native_modular_innovation_attenuation_and_reducing_copy_trace.md) | proved | `BGS-TRACE-1171`, `BGS-TRACE-1283`, `BGS-TRACE-1287`, `BGS-TRACE-1338` | None registered | 4 |
| [BGS-TRACE-1342](../mathematics/fixed-map/native_critical_modular_mark_spectral_geometry_and_occupancy_abel_transfer.md) | proved | `BGS-TRACE-1171`, `BGS-TRACE-1296`, `BGS-TRACE-1337`, `BGS-TRACE-1341` | None registered | 1 |
| [BGS-TRACE-1343](../mathematics/fixed-map/native_displacement_caustics_sharp_classical_schatten_threshold.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1171`, `BGS-TRACE-1341` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION` | 4 |
| [BGS-TRACE-1344](../mathematics/fixed-map/native_complete_critical_modular_mark_removal_common_caustic_joining.md) | proved | `BGS-TRACE-1111`, `BGS-TRACE-1171`, `BGS-TRACE-1283`, `BGS-TRACE-1341`, `BGS-TRACE-1342`, `BGS-TRACE-1343`, `BGS-TRACE-790` | None registered | 4 |
| [BGS-TRACE-1345](../mathematics/fixed-map/native_sharp_quantum_innovation_schatten_threshold_and_portable_collapse.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1171`, `BGS-TRACE-1341`, `BGS-TRACE-1343`, `BGS-TRACE-1344` | None registered | 1 |
| [BGS-TRACE-1346](../mathematics/fixed-map/native_explicit_caustic_fibres_and_all_clock_thin_echo_transfer.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1343`, `BGS-TRACE-1344`, `BGS-TRACE-1345` | None registered | 0 |
| [BGS-TRACE-1347](../mathematics/fixed-map/native_two_way_canonical_spectral_jitter_rounding_obstruction.md) | proved | `BGS-TRACE-1344`, `BGS-TRACE-950` | None registered | 3 |
| [BGS-TRACE-1348](../mathematics/fixed-map/native_actual_kick_eigenbasis_transition_delocalization_and_common_parameter_barrier.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-106`, `BGS-TRACE-1171`, `BGS-TRACE-1344`, `BGS-TRACE-826` | None registered | 12 |
| [BGS-TRACE-1349](../mathematics/fixed-map/native_independent_phase_equal_occupation_factorial_spectral_bound.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1348`, `BGS-TRACE-826` | None registered | 5 |
| [BGS-TRACE-1350](../mathematics/fixed-map/native_hamiltonian_observation_any_phase_gap_and_kick_basis_markov_mixing.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1096`, `BGS-TRACE-1266`, `BGS-TRACE-1283`, `BGS-TRACE-1348`, `BGS-TRACE-1349`, `BGS-TRACE-1351`, `BGS-TRACE-741` | `EXT-NONNENMACHER-2010` | 23 |
| [BGS-TRACE-1351](../mathematics/fixed-map/native_all_energy_kick_eigenbasis_overlap_and_classical_energy_singular_gap.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1171`, `BGS-TRACE-1348` | None registered | 21 |
| [BGS-TRACE-1352](../mathematics/fixed-map/native_kick_basis_irreversibility_and_complete_reversed_cycle_cancellation.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1350`, `BGS-TRACE-1351` | None registered | 4 |
| [BGS-TRACE-1353](../mathematics/fixed-map/native_long_oriented_segment_rewiring_signed_cancellation.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1351`, `BGS-TRACE-1352` | None registered | 11 |
| [BGS-TRACE-1354](../mathematics/fixed-map/native_generator_all_41_power_two_occupation_rigidity.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1351`, `BGS-TRACE-826` | None registered | 12 |
| [BGS-TRACE-1355](../mathematics/fixed-map/native_independent_phase_coherent_rational_inner_first_return.md) | proved | `BGS-TRACE-1349`, `BGS-TRACE-1350` | None registered | 1 |
| [BGS-TRACE-1356](../mathematics/fixed-map/native_kick_basis_spectral_arc_escape_and_complete_critical_dephasing_removal.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1350`, `BGS-TRACE-1351` | None registered | 5 |
| [BGS-TRACE-1357](../mathematics/fixed-map/native_kick_basis_complete_near_rotation_hamming_union.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1351`, `BGS-TRACE-1352`, `BGS-TRACE-1353` | None registered | 5 |
| [BGS-TRACE-1358](../mathematics/fixed-map/native_kick_basis_cross_alignment_overlap_rank_loop_hierarchy.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1351`, `BGS-TRACE-1353`, `BGS-TRACE-1357` | None registered | 2 |
| [BGS-TRACE-1359](../mathematics/fixed-map/native_generator_arbitrary_degree_base_histogram_congruences.md) | proved | `BGS-TRACE-1354`, `BGS-TRACE-826` | None registered | 4 |
| [BGS-TRACE-1360](../mathematics/fixed-map/native_quantitative_kick_arc_escape_growing_dephasing_corridor.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1351`, `BGS-TRACE-1356` | `EXT-BRESSAUD-LIVERANI-2002-MIXING` | 5 |
| [BGS-TRACE-1361](../mathematics/fixed-map/native_joint_energy_poisson_bracket_separation_and_quantum_norm_excision.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1351`, `BGS-TRACE-1360` | None registered | 10 |
| [BGS-TRACE-1362](../mathematics/fixed-map/native_cross_coupling_hamiltonian_observation_gap_twisted_markov_dephasing.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1096`, `BGS-TRACE-1266`, `BGS-TRACE-1350` | `EXT-NONNENMACHER-2010` | 4 |
| [BGS-TRACE-1363](../mathematics/fixed-map/native_uniform_kick_basis_markov_singular_gap_normalized_commutators.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1350`, `BGS-TRACE-1351`, `BGS-TRACE-1353`, `BGS-TRACE-1361`, `BGS-TRACE-1362` | None registered | 49 |
| [BGS-TRACE-1364](../mathematics/fixed-map/native_incoherent_closed_path_gaussian_and_microscopic_energy_local_limit.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1362`, `BGS-TRACE-1363`, `BGS-TRACE-826` | None registered | 5 |
| [BGS-TRACE-1365](../mathematics/fixed-map/native_cross_parametric_coherent_marked_run_and_near_rotation_decoherence.md) | proved | `BGS-TRACE-1353`, `BGS-TRACE-1357`, `BGS-TRACE-1362`, `BGS-TRACE-1363`, `BGS-TRACE-1364` | None registered | 1 |
| [BGS-TRACE-1366](../mathematics/fixed-map/native_uniform_polynomial_kick_eigenbasis_overlap_critical_rails.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1351`, `BGS-TRACE-1357`, `BGS-TRACE-1361`, `BGS-TRACE-1363` | None registered | 41 |
| [BGS-TRACE-1367](../mathematics/fixed-map/native_uniform_Abel_conditional_dephasing_determinant_comparison.md) | proved | `BGS-TRACE-1356`, `BGS-TRACE-1360`, `BGS-TRACE-1363` | None registered | 3 |
| [BGS-TRACE-1368](../mathematics/fixed-map/native_finite_1681_galois_projective_torus.md) | proved | `BGS-FM-008`, `BGS-TRACE-1354`, `BGS-TRACE-1359`, `BGS-TRACE-378`, `BGS-TRACE-826` | `EXT-JONES-2014-PRIMITIVE-CYCLES`, `EXT-MILNE-2008` | 1 |
| [BGS-TRACE-1369](../mathematics/fixed-map/native_residue_rank_obstruction_and_global_galois_partition_lift.md) | proved | `BGS-TRACE-1354`, `BGS-TRACE-1359`, `BGS-TRACE-1368`, `BGS-TRACE-826` | None registered | 0 |
| [BGS-TRACE-1370](../mathematics/fixed-map/native_incoherent_closed_path_uniform_Poisson_occupation_and_exponential_mismatch.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1364`, `BGS-TRACE-1366` | None registered | 13 |
| [BGS-TRACE-1371](../mathematics/fixed-map/native_higher_tensor_synchronized_multiset_and_dense_modular_rewiring_union.md) | proved | `BGS-FM-013`, `BGS-TRACE-113`, `BGS-TRACE-1353`, `BGS-TRACE-1357`, `BGS-TRACE-1363`, `BGS-TRACE-1366` | None registered | 6 |
| [BGS-TRACE-1372](../mathematics/fixed-map/native_all_clock_growing_order_staggered_dense_column_union.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1371` | None registered | 2 |
| [BGS-TRACE-1373](../mathematics/fixed-map/native_dephased_coherent_midpoint_energy_signed_microscopic_local_limit.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1364`, `BGS-TRACE-1365`, `BGS-TRACE-1367` | None registered | 4 |
| [BGS-TRACE-1374](../mathematics/fixed-map/native_global_occupation_modular_coverage_combinatorial_barrier.md) | proved | `BGS-TRACE-1370`, `BGS-TRACE-1371`, `BGS-TRACE-1372` | None registered | 3 |
| [BGS-TRACE-1375](../mathematics/fixed-map/native_dephased_exact_energy_coherent_positive_frequency_projection.md) | proved | `BGS-TRACE-1359`, `BGS-TRACE-1364`, `BGS-TRACE-1373` | None registered | 1 |
| [BGS-TRACE-1376](../mathematics/fixed-map/native_full_frequency_poisson_susceptibility_unmarked_diagonal_bridge.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1367`, `BGS-TRACE-1373`, `BGS-TRACE-418` | None registered | 3 |
| [BGS-TRACE-1377](../mathematics/fixed-map/native_endpoint_occupation_derivatives_and_dephasing_information_barrier.md) | proved | `BGS-TRACE-1370`, `BGS-TRACE-1373`, `BGS-TRACE-1374`, `BGS-TRACE-1375` | None registered | 2 |
| [BGS-TRACE-1378](../mathematics/fixed-map/native_low_support_deterministic_deletion_near_terminal_Schur_localization.md) | proved | `BGS-TRACE-1355`, `BGS-TRACE-1366`, `BGS-TRACE-1370` | None registered | 0 |
| [BGS-TRACE-1379](../mathematics/fixed-map/native_unitary_path_amplitude_factorization_global_gauge_rigidity.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1377` | None registered | 3 |
| [BGS-TRACE-1380](../mathematics/fixed-map/native_quantitative_all_clock_energy_diagonal_arc_escape_logarithmic_marker_rate.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1356`, `BGS-TRACE-1360`, `BGS-TRACE-1363`, `BGS-TRACE-1376` | `EXT-BRESSAUD-LIVERANI-2002-MIXING` | 19 |
| [BGS-TRACE-1381](../mathematics/fixed-map/native_stable_near_diagonal_detector_frame_unweighted_poisson_reconstruction.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1376` | None registered | 0 |
| [BGS-TRACE-1382](../mathematics/fixed-map/native_transverse_generator_flow_mixing_exact_mesoscopic_susceptibility.md) | proved | `BGS-TRACE-1114`, `BGS-TRACE-1116`, `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1376`, `BGS-TRACE-1380`, `BGS-TRACE-418` | `EXT-BRESSAUD-LIVERANI-2002-MIXING` | 5 |
| [BGS-TRACE-1383](../mathematics/fixed-map/native_factorized_path_overlap_gaussian_tangent_gauge_metric.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1379` | None registered | 2 |
| [BGS-TRACE-1384](../mathematics/fixed-map/native_factorizable_neighbor_signed_dephased_gaussian_information_boundary.md) | proved | `BGS-TRACE-1207`, `BGS-TRACE-1347`, `BGS-TRACE-1350`, `BGS-TRACE-1373`, `BGS-TRACE-1377`, `BGS-TRACE-1379` | None registered | 0 |
| [BGS-TRACE-1385](../mathematics/fixed-map/native_global_occupation_shared_block_removal_all_target_offsets.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1370`, `BGS-TRACE-1374` | None registered | 1 |
| [BGS-TRACE-1386](../mathematics/fixed-map/native_variance_scaled_spectral_tangent_logarithmic_fourier_metric.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1379`, `BGS-TRACE-1380`, `BGS-TRACE-1383` | None registered | 2 |
| [BGS-TRACE-1387](../mathematics/fixed-map/native_actual_floquet_pair_triple_product_nonresonance.md) | proved | `BGS-FM-008`, `BGS-TRACE-1354` | `EXT-POPESCU-2023` | 7 |
| [BGS-TRACE-1388](../mathematics/fixed-map/native_all_energy_critical_angular_husimi_blowup_spectral_arc_escape.md) | proved | `BGS-FM-013`, `BGS-TRACE-1114`, `BGS-TRACE-1116`, `BGS-TRACE-1351`, `BGS-TRACE-1356`, `BGS-TRACE-1360`, `BGS-TRACE-1382` | None registered | 8 |
| [BGS-TRACE-1389](../mathematics/fixed-map/native_microscopic_energy_window_quantum_uncertainty.md) | proved | `BGS-TRACE-1114`, `BGS-TRACE-1116`, `BGS-TRACE-1382`, `BGS-TRACE-1388` | None registered | 5 |
| [BGS-TRACE-1390](../mathematics/fixed-map/native_microscopic_spectral_packet_compound_poisson_overlap.md) | proved | `BGS-TRACE-1383`, `BGS-TRACE-1386`, `BGS-TRACE-1388`, `BGS-TRACE-1389` | None registered | 0 |
| [BGS-TRACE-1391](../mathematics/fixed-map/native_eulerian_equal_edge_exponential_forced_coherent_compensation.md) | proved | `BGS-TRACE-1349`, `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1370` | None registered | 7 |
| [BGS-TRACE-1392](../mathematics/fixed-map/native_fixed_order_contact_topology_global_occupation_canonical_suppression.md) | proved | `BGS-TRACE-1349`, `BGS-TRACE-1353`, `BGS-TRACE-1358`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1385` | None registered | 0 |
| [BGS-TRACE-1393](../mathematics/fixed-map/native_growing_block_occupation_localized_eulerian_cancellation.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1370`, `BGS-TRACE-1391` | None registered | 4 |
| [BGS-TRACE-1394](../mathematics/fixed-map/native_explicit_local_endpoint_product_eulerian_compensation.md) | proved | `BGS-TRACE-1353`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1391`, `BGS-TRACE-1393` | None registered | 2 |
| [BGS-TRACE-1395](../mathematics/fixed-map/native_global_chord_switch_extensive_long_rewire_compensation.md) | proved | `BGS-TRACE-1353`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1370`, `BGS-TRACE-1391`, `BGS-TRACE-1394` | None registered | 2 |
| [BGS-TRACE-1396](../mathematics/fixed-map/native_integer_chord_determinant_dense_fixed_system_compensation.md) | proved | `BGS-TRACE-1353`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1394`, `BGS-TRACE-1395` | None registered | 4 |
| [BGS-TRACE-1397](../mathematics/fixed-map/native_exact_averaged_chord_determinant_compensation_rate.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1395`, `BGS-TRACE-1396` | None registered | 4 |
| [BGS-TRACE-1398](../mathematics/fixed-map/native_classical_microlocal_subcritical_quantum_commutator_spectral_uncertainty.md) | proved | `BGS-TRACE-1114`, `BGS-TRACE-1116`, `BGS-TRACE-1382`, `BGS-TRACE-1388`, `BGS-TRACE-1389` | None registered | 4 |
| [BGS-TRACE-1399](../mathematics/fixed-map/native_full_aperture_planck_commutator_adjacent_phase_exclusion.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1388`, `BGS-TRACE-1389`, `BGS-TRACE-1398` | None registered | 6 |
| [BGS-TRACE-1400](../mathematics/fixed-map/native_general_permutation_short_segment_hamiltonian_copy_network_decay.md) | proved | `BGS-TRACE-1353`, `BGS-TRACE-1358`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1396` | None registered | 4 |
| [BGS-TRACE-1401](../mathematics/fixed-map/native_fully_changed_forward_low_winding_queue_canonical_cancellation.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1396`, `BGS-TRACE-1400` | None registered | 1 |
| [BGS-TRACE-1402](../mathematics/fixed-map/native_full_planck_energy_difference_hard_soft_monitor_near_alignment.md) | proved | `BGS-TRACE-1367`, `BGS-TRACE-1398`, `BGS-TRACE-1399` | None registered | 3 |
| [BGS-TRACE-1403](../mathematics/fixed-map/native_fully_changed_mixed_signed_earliest_generation_queue.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1400`, `BGS-TRACE-1401` | None registered | 3 |
| [BGS-TRACE-1404](../mathematics/fixed-map/native_arbitrary_nonreverse_fully_changed_finite_order_scalar_network_decay.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1396`, `BGS-TRACE-1400`, `BGS-TRACE-1403` | None registered | 2 |
| [BGS-TRACE-1405](../mathematics/fixed-map/native_gaussian_hamiltonian_noise_complete_trace_microscopic_threshold.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1399`, `BGS-TRACE-1402` | None registered | 3 |
| [BGS-TRACE-1406](../mathematics/fixed-map/native_regular_planck_energy_count_hybrid_near_rotation_union.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1357`, `BGS-TRACE-1364`, `BGS-TRACE-1366`, `BGS-TRACE-1389`, `BGS-TRACE-1399`, `BGS-TRACE-1402` | None registered | 1 |
| [BGS-TRACE-1407](../mathematics/fixed-map/native_uniform_all_nonidentity_genuine_permutation_certificate_exponential_decay.md) | proved | `BGS-TRACE-1352`, `BGS-TRACE-1353`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1400`, `BGS-TRACE-1403`, `BGS-TRACE-1404` | None registered | 2 |
| [BGS-TRACE-1408](../mathematics/fixed-map/native_exact_occupation_positional_weighted_partition_volterra_contraction.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1363`, `BGS-TRACE-1370`, `BGS-TRACE-1391`, `BGS-TRACE-1403`, `BGS-TRACE-1404`, `BGS-TRACE-1407` | None registered | 1 |
| [BGS-TRACE-1409](../mathematics/fixed-map/native_logarithmic_block_energy_observability_quantum_union_gaussian_noise.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1382`, `BGS-TRACE-1399`, `BGS-TRACE-1402`, `BGS-TRACE-1405` | None registered | 4 |
| [BGS-TRACE-1410](../mathematics/fixed-map/native_weak_gaussian_bulk_spectral_matching_radial_large_deviation_count.md) | proved | `BGS-TRACE-1268`, `BGS-TRACE-1382`, `BGS-TRACE-1399`, `BGS-TRACE-1405`, `BGS-TRACE-1409`, `BGS-TRACE-393` | `EXT-BRESSAUD-LIVERANI-2002-MIXING`, `EXT-PP-1990` | 4 |
| [BGS-TRACE-1411](../mathematics/fixed-map/native_eulerian_graph_contraction_same_mask_free_projection_principal_minors.md) | proved | `BGS-TRACE-1350`, `BGS-TRACE-1366`, `BGS-TRACE-1393` | None registered | 4 |
| [BGS-TRACE-1412](../mathematics/fixed-map/native_annealed_principal_minor_subexponential_via_eulerian_clusters_zero_free.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1411` | None registered | 5 |
| [BGS-TRACE-1413](../mathematics/fixed-map/native_physical_rotation_fractional_positional_distribution.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1370`, `BGS-TRACE-1393`, `BGS-TRACE-1406`, `BGS-TRACE-1407`, `BGS-TRACE-1408` | None registered | 0 |
| [BGS-TRACE-1414](../mathematics/fixed-map/native_critical_weak_noise_localized_trace_transfer_balanced_pairs.md) | proved | `BGS-FM-008`, `BGS-TRACE-1356`, `BGS-TRACE-1386`, `BGS-TRACE-1399`, `BGS-TRACE-1405`, `BGS-TRACE-1409`, `BGS-TRACE-1410` | `EXT-BRESSAUD-LIVERANI-2002-MIXING`, `EXT-PP-1990` | 3 |
| [BGS-TRACE-1415](../mathematics/fixed-map/native_weak_gaussian_positive_poisson_relative_good_pair_transport.md) | proved | `BGS-TRACE-1409`, `BGS-TRACE-1410`, `BGS-TRACE-1414` | None registered | 4 |
| [BGS-TRACE-1416](../mathematics/fixed-map/native_structural_gap_near_actual_simple_cluster_obstruction.md) | proved | `BGS-TRACE-1352`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1388`, `BGS-TRACE-1389`, `BGS-TRACE-1411`, `BGS-TRACE-1412`, `BGS-TRACE-1415` | None registered | 3 |
| [BGS-TRACE-1417](../mathematics/fixed-map/native_fractional_inverse_determinant_annealed_radial_bound.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1411`, `BGS-TRACE-1412` | None registered | 3 |
| [BGS-TRACE-1418](../mathematics/fixed-map/native_quantitative_weak_gaussian_relative_poisson_corridor.md) | proved | `BGS-TRACE-1409`, `BGS-TRACE-1414`, `BGS-TRACE-1415` | None registered | 1 |
| [BGS-TRACE-1419](../mathematics/fixed-map/native_crowding_weighted_planck_canonical_stability_and_smooth_angle_transport.md) | proved | `BGS-TRACE-115`, `BGS-TRACE-116`, `BGS-TRACE-1387`, `BGS-TRACE-1388`, `BGS-TRACE-1410`, `BGS-TRACE-1414`, `BGS-TRACE-1415`, `BGS-TRACE-1416`, `BGS-TRACE-1418` | None registered | 17 |
| [BGS-TRACE-1420](../mathematics/fixed-map/native_quantitative_double_rank_phase_cluster_transversality.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1411`, `BGS-TRACE-1412`, `BGS-TRACE-1416`, `BGS-TRACE-1417`, `BGS-TRACE-1419` | None registered | 2 |
| [BGS-TRACE-1421](../mathematics/fixed-map/native_product_diagonal_avoidance_no_affine_lines_but_cusp_porosity_obstruction.md) | proved | `BGS-FM-001`, `BGS-FM-006`, `BGS-TRACE-019`, `BGS-TRACE-1249`, `BGS-TRACE-1270` | None registered | 14 |
| [BGS-TRACE-1422](../mathematics/fixed-map/native_sharp_crowding_criterion_for_uniform_sub_planck_smooth_phase_stability.md) | proved | `BGS-TRACE-1415`, `BGS-TRACE-1416`, `BGS-TRACE-1419` | None registered | 4 |
| [BGS-TRACE-1423](../mathematics/fixed-map/native_full_phase_torus_multiscale_volume_and_boundary_inverse_power.md) | proved | `BGS-TRACE-1412`, `BGS-TRACE-1417`, `BGS-TRACE-1420` | `EXT-MILNOR-1964-BETTI` | 2 |
| [BGS-TRACE-1424](../mathematics/fixed-map/native_rate_separated_finite_stop_geometry_and_flat_anisotropic_fup.md) | proved | `BGS-TRACE-1421` | `EXT-JIN-ZHANG-ZHANG-2026-ANISOTROPIC-FUP` | 4 |
| [BGS-TRACE-1425](../mathematics/fixed-map/native_separable_nonlinear_anisotropic_fractal_uncertainty.md) | proved | `BGS-TRACE-1421`, `BGS-TRACE-1424` | `EXT-DJN-2022` | 4 |
| [BGS-TRACE-1426](../mathematics/fixed-map/native_logarithmic_coherent_translation_track_exclusion_and_displacement_entropy.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1421`, `BGS-TRACE-740`, `BGS-TRACE-950` | None registered | 8 |
| [BGS-TRACE-1427](../mathematics/fixed-map/native_scalar_residue_phase_volume_prefactor.md) | proved | `BGS-TRACE-1420`, `BGS-TRACE-1423` | `EXT-MILNOR-1964-BETTI` | 1 |
| [BGS-TRACE-1428](../mathematics/fixed-map/native_swapped_bracket_separation_uniform_two_step_phase_trace_and_inverse_radius.md) | proved | `BGS-TRACE-1361`, `BGS-TRACE-1366`, `BGS-TRACE-1417`, `BGS-TRACE-1423`, `BGS-TRACE-1427` | None registered | 5 |
| [BGS-TRACE-1429](../mathematics/fixed-map/native_exact_homoclinic_translation_quasi_invariance_and_coherent_graph_cap.md) | proved | `BGS-TRACE-1247`, `BGS-TRACE-1249`, `BGS-TRACE-1421`, `BGS-TRACE-1426` | None registered | 1 |
| [BGS-TRACE-1430](../mathematics/fixed-map/native_squeezed_actual_stopped_packet_and_global_neareigenvector_support.md) | proved | `BGS-TRACE-1270`, `BGS-TRACE-1421`, `BGS-TRACE-1424`, `BGS-TRACE-1425`, `BGS-TRACE-950` | None registered | 14 |
| [BGS-TRACE-1431](../mathematics/fixed-map/native_actual_local_dual_fup_rate_separated_nearvector_exclusion.md) | proved | `BGS-TRACE-1270`, `BGS-TRACE-1421`, `BGS-TRACE-1424`, `BGS-TRACE-1425`, `BGS-TRACE-1430` | None registered | 13 |
| [BGS-TRACE-1432](../mathematics/fixed-map/native_generic_three_cycle_energy_contact_all_branch_certificate.md) | proved | `BGS-TRACE-1361`, `BGS-TRACE-1428` | `EXT-BAK-OBERLIN-SEEGER-2002-RADON` | 2 |
| [BGS-TRACE-1433](../mathematics/fixed-map/native_general_asymmetric_two_shore_fup_and_variable_aspect_exclusion.md) | proved | `BGS-TRACE-1421`, `BGS-TRACE-1424`, `BGS-TRACE-1425`, `BGS-TRACE-1430`, `BGS-TRACE-1431` | `EXT-COHEN-2025-HIGHER-FUP`, `EXT-DJN-2022` | 4 |
| [BGS-TRACE-1434](../mathematics/fixed-map/native_all_unitary_squeezed_coherent_rate_balance.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1421`, `BGS-TRACE-1426`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1433` | None registered | 3 |
| [BGS-TRACE-1435](../mathematics/fixed-map/native_hyperelliptic_monodromy_contact_surface_exclusion.md) | proved | `BGS-TRACE-1361`, `BGS-TRACE-1428`, `BGS-TRACE-1432` | None registered | 3 |
| [BGS-TRACE-1436](../mathematics/fixed-map/native_reference_product_aspect_cancellation_coboundary_criterion.md) | proved | `BGS-TRACE-1421`, `BGS-TRACE-1431`, `BGS-TRACE-1433`, `BGS-TRACE-1434` | None registered | 1 |
| [BGS-TRACE-1437](../mathematics/fixed-map/native_multi_reference_aspect_overlap_mirror_constraint.md) | proved | `BGS-TRACE-1421`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1433`, `BGS-TRACE-1434` | None registered | 1 |
| [BGS-TRACE-1438](../mathematics/fixed-map/native_high_density_line_porosity_and_same_center_short_core_mirror.md) | proved | `BGS-TRACE-1421`, `BGS-TRACE-1430`, `BGS-TRACE-1433`, `BGS-TRACE-1434`, `BGS-TRACE-1436`, `BGS-TRACE-1437` | `EXT-COHEN-2025-HIGHER-FUP` | 0 |
| [BGS-TRACE-1439](../mathematics/fixed-map/native_uniform_third_harmonic_planck_energy_band.md) | proved | `BGS-TRACE-1270`, `BGS-TRACE-1361`, `BGS-TRACE-1428`, `BGS-TRACE-1432`, `BGS-TRACE-1435` | None registered | 7 |
| [BGS-TRACE-1440](../mathematics/fixed-map/canonical_band_spectral_packet_lower_and_fixed_clock_obstruction.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1419`, `BGS-TRACE-1422`, `BGS-TRACE-796`, `BGS-TRACE-832` | None registered | 0 |
| [BGS-TRACE-1441](../mathematics/fixed-map/native_rank_time_hard_exterior_pseudospectrum.md) | proved | `BGS-TRACE-1270`, `BGS-TRACE-1274`, `BGS-TRACE-1282`, `BGS-TRACE-1286`, `BGS-TRACE-1421` | None registered | 1 |
| [BGS-TRACE-1442](../mathematics/fixed-map/native_hard_avoiding_joinings_unitary_realization.md) | proved | `BGS-TRACE-1270`, `BGS-TRACE-1286`, `BGS-TRACE-1421`, `BGS-TRACE-1441`, `BGS-TRACE-593` | None registered | 3 |
| [BGS-TRACE-1443](../mathematics/fixed-map/native_literal_quantitative_arbitrary_column_energy_transport.md) | proved | `BGS-TRACE-1270`, `BGS-TRACE-1360`, `BGS-TRACE-1428`, `BGS-TRACE-1439` | `EXT-BRESSAUD-LIVERANI-2002-MIXING`, `EXT-BRIN-STUCK-2002-AC` | 5 |
| [BGS-TRACE-1444](../mathematics/fixed-map/native_growing_charge_block_hard_aperture.md) | proved | `BGS-TRACE-1071`, `BGS-TRACE-1075`, `BGS-TRACE-113`, `BGS-TRACE-1270`, `BGS-TRACE-1442` | None registered | 0 |
| [BGS-TRACE-1445](../mathematics/fixed-map/native_positive_abel_microscopic_coherent_detector.md) | proved | `BGS-TRACE-1439`, `BGS-TRACE-1443`, `BGS-TRACE-788`, `BGS-TRACE-965` | None registered | 1 |
| [BGS-TRACE-1446](../mathematics/fixed-map/native_broad_controllability_and_micro_injection_abel_reduction.md) | proved | `BGS-FM-008`, `BGS-TRACE-1317`, `BGS-TRACE-1322`, `BGS-TRACE-1445`, `BGS-TRACE-965` | None registered | 2 |
| [BGS-TRACE-1447](../mathematics/fixed-map/native_collective_compactness_regular_energy_transitions.md) | proved | `BGS-TRACE-1351`, `BGS-TRACE-1361`, `BGS-TRACE-1363`, `BGS-TRACE-1428`, `BGS-TRACE-1439`, `BGS-TRACE-1443` | None registered | 18 |
| [BGS-TRACE-1448](../mathematics/fixed-map/native_uniform_weak_exterior_damping_rank_resolvent_stability.md) | proved | `BGS-TRACE-1183`, `BGS-TRACE-1319`, `BGS-TRACE-1322`, `BGS-TRACE-1443`, `BGS-TRACE-1446` | None registered | 3 |
| [BGS-TRACE-1449](../mathematics/fixed-map/heisenberg_observation_frame_microscopic_counting_criterion.md) | proved | `BGS-TRACE-1157`, `BGS-TRACE-1419`, `BGS-TRACE-1422`, `BGS-TRACE-1448` | None registered | 1 |
| [BGS-TRACE-1450](../mathematics/fixed-map/native_unconditional_static_scattering_signed_positive_transfer.md) | proved | `BGS-FM-008`, `BGS-TRACE-1322`, `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1443`, `BGS-TRACE-1446`, `BGS-TRACE-1447`, `BGS-TRACE-1448` | None registered | 29 |
| [BGS-TRACE-1451](../mathematics/fixed-map/native_fixed_memory_static_polar_transfer.md) | proved | `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1447`, `BGS-TRACE-1450` | None registered | 9 |
| [BGS-TRACE-1452](../mathematics/fixed-map/native_static_exterior_unistochastic_mixing.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-993` | None registered | 14 |
| [BGS-TRACE-1453](../mathematics/fixed-map/native_nonpolynomial_action_and_all_polynomial_kick_phase_harmonics.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1361`, `BGS-TRACE-1435`, `BGS-TRACE-1439`, `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-993` | None registered | 5 |
| [BGS-TRACE-1454](../mathematics/fixed-map/native_cyclic_ground_uniform_winding_stationary_alias_expansion.md) | proved | `BGS-TRACE-625`, `BGS-TRACE-629`, `BGS-TRACE-938` | None registered | 0 |
| [BGS-TRACE-1455](../mathematics/fixed-map/native_coherent_polynomial_kick_harmonic_sandwich_and_boundary_budget.md) | proved | `BGS-TRACE-1361`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1439`, `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1453` | None registered | 1 |
| [BGS-TRACE-1456](../mathematics/fixed-map/native_coherent_fixed_word_subcritical_harmonics.md) | proved | `BGS-TRACE-1361`, `BGS-TRACE-1439`, `BGS-TRACE-1447`, `BGS-TRACE-1453`, `BGS-TRACE-1455` | None registered | 1 |
| [BGS-TRACE-1457](../mathematics/fixed-map/native_quantitative_literal_kick_harmonic_rate_regular_flow.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1435`, `BGS-TRACE-1453`, `BGS-TRACE-993` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION`, `EXT-KATZ-1970-MONODROMY` | 6 |
| [BGS-TRACE-1458](../mathematics/fixed-map/native_joint_kick_bare_phase_stripe_uncertainty.md) | proved | `BGS-TRACE-1157`, `BGS-TRACE-1363`, `BGS-TRACE-1447`, `BGS-TRACE-1448`, `BGS-TRACE-1450`, `BGS-TRACE-1456`, `BGS-TRACE-1457` | `EXT-BIERSTONE-MILMAN-1988-STRATIFICATION` | 31 |
| [BGS-TRACE-1459](../mathematics/fixed-map/native_polynomial_date_arithmetic_energy_mixing.md) | proved | `BGS-FM-013`, `BGS-TRACE-106`, `BGS-TRACE-1457` | None registered | 2 |
| [BGS-TRACE-1460](../mathematics/fixed-map/native_all_date_commutant_mixed_harmonics.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1157`, `BGS-TRACE-1457`, `BGS-TRACE-1459` | `EXT-NAZAROV-1993-EXPONENTIAL-REMEZ` | 3 |
| [BGS-TRACE-1461](../mathematics/fixed-map/native_quantitative_moving_date_quantum_generator_sum_anticoncentration.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1459`, `BGS-TRACE-1460` | None registered | 0 |
| [BGS-TRACE-1462](../mathematics/fixed-map/native_balanced_actual_kick_alternating_cancellation.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1157`, `BGS-TRACE-1457`, `BGS-TRACE-1460`, `BGS-TRACE-993` | None registered | 2 |
| [BGS-TRACE-1463](../mathematics/fixed-map/native_quantitative_full_bare_charge_kick_dephasing.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1157`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1457`, `BGS-TRACE-1460`, `BGS-TRACE-1462`, `BGS-TRACE-993` | None registered | 6 |
| [BGS-TRACE-1464](../mathematics/fixed-map/native_uniform_small_total_chord_coset_cancellation.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1447`, `BGS-TRACE-1462` | None registered | 0 |
| [BGS-TRACE-1465](../mathematics/fixed-map/native_actual_static_polynomial_harmonic_charge_dephasing.md) | proved | `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1453`, `BGS-TRACE-1463`, `BGS-TRACE-993` | None registered | 2 |
| [BGS-TRACE-1466](../mathematics/fixed-map/native_actual_all_clock_adaptive_sparse_incompressibility.md) | proved | `BGS-TRACE-1443`, `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1465` | None registered | 0 |
| [BGS-TRACE-1467](../mathematics/fixed-map/native_adaptive_threshold_quantitative_affine_and_innovation.md) | proved | `BGS-TRACE-1188`, `BGS-TRACE-1195`, `BGS-TRACE-1202`, `BGS-TRACE-1204` | None registered | 5 |
| [BGS-TRACE-1468](../mathematics/fixed-map/native_flattened_escape_weight_all_innovation_loglog_density.md) | proved | `BGS-TRACE-1188`, `BGS-TRACE-1199`, `BGS-TRACE-1204`, `BGS-TRACE-1463`, `BGS-TRACE-1467` | None registered | 5 |
| [BGS-TRACE-1469](../mathematics/fixed-map/native_flattened_escape_weight_all_fixed_lag_inverse_log.md) | proved | `BGS-TRACE-1195`, `BGS-TRACE-1204`, `BGS-TRACE-1467`, `BGS-TRACE-1468` | None registered | 4 |
| [BGS-TRACE-1470](../mathematics/fixed-map/native_tensor_flattened_inverse_log_all_fixed_lag_recurrence.md) | proved | `BGS-TRACE-1205`, `BGS-TRACE-1468`, `BGS-TRACE-1469` | None registered | 2 |
| [BGS-TRACE-1471](../mathematics/fixed-map/open_bandlimited_analytic_hamiltonian_class_flattened_recurrence.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1188`, `BGS-TRACE-1193`, `BGS-TRACE-1195`, `BGS-TRACE-1463`, `BGS-TRACE-1467`, `BGS-TRACE-1468`, `BGS-TRACE-1469`, `BGS-TRACE-1470` | None registered | 1 |
| [BGS-TRACE-1472](../mathematics/fixed-map/native_computable_vertex_recurrence_effective_fixed_lag.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1195`, `BGS-TRACE-1204`, `BGS-TRACE-1467`, `BGS-TRACE-1468`, `BGS-TRACE-1469`, `BGS-TRACE-1470`, `BGS-TRACE-1471` | None registered | 1 |
| [BGS-TRACE-1473](../mathematics/fixed-map/native_explicit_growing_lag_signed_recurrence.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1178`, `BGS-TRACE-1188`, `BGS-TRACE-1195`, `BGS-TRACE-1204`, `BGS-TRACE-1463`, `BGS-TRACE-1467`, `BGS-TRACE-1468`, `BGS-TRACE-1469`, `BGS-TRACE-1472` | None registered | 1 |
| [BGS-TRACE-1474](../mathematics/fixed-map/native_all_level_projective_independence_late_haar_plateau.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-113`, `BGS-TRACE-1238`, `BGS-TRACE-1295`, `BGS-TRACE-826` | None registered | 13 |
| [BGS-TRACE-1475](../mathematics/fixed-map/native_joint_phase_independence_coupling_robustness_and_nonuniformity.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-113`, `BGS-TRACE-1238`, `BGS-TRACE-1295`, `BGS-TRACE-1474`, `BGS-TRACE-826`, `BGS-TRACE-899` | None registered | 3 |
| [BGS-TRACE-1476](../mathematics/fixed-map/native_binomial_observation_pressure_zero_near_extensive_primitive_library.md) | proved | `BGS-TRACE-1110`, `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-1137`, `BGS-TRACE-1141`, `BGS-TRACE-1148`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1477](../mathematics/fixed-map/native_higher_moment_parameter_flow_pointwise_transfer.md) | proved | `BGS-FLOW-016`, `BGS-TRACE-1044`, `BGS-TRACE-1410`, `BGS-TRACE-1419`, `BGS-TRACE-1422` | None registered | 8 |
| [BGS-TRACE-1478](../mathematics/fixed-map/native_annular_calculus_linear_primitive_library.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-1137`, `BGS-TRACE-1141`, `BGS-TRACE-1148`, `BGS-TRACE-1476`, `BGS-TRACE-765` | `EXT-BADEA-BECKERMANN-CROUZEIX-2009-ANNULUS` | 4 |
| [BGS-TRACE-1479](../mathematics/fixed-map/native_matched_macroscopic_loop_unbalanced_pair_deletion.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-1141`, `BGS-TRACE-1148`, `BGS-TRACE-1476`, `BGS-TRACE-1478`, `BGS-TRACE-594`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-1480](../mathematics/fixed-map/native_collective_marked_word_dephasing_local_edit_obstruction.md) | proved | `BGS-FM-029`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1463`, `BGS-TRACE-1465`, `BGS-TRACE-993` | None registered | 2 |
| [BGS-TRACE-1481](../mathematics/fixed-map/native_smooth_coboundary_normal_form_parameter_corridors.md) | proved | `BGS-FLOW-001`, `BGS-FM-013`, `BGS-TRACE-106`, `BGS-TRACE-1419`, `BGS-TRACE-1477` | None registered | 3 |
| [BGS-TRACE-1482](../mathematics/fixed-map/native_global_primitive_selftrack_coverage_obstruction.md) | proved | `BGS-FM-001`, `BGS-TRACE-1148`, `BGS-TRACE-1478`, `BGS-TRACE-765` | None registered | 4 |
| [BGS-TRACE-1483](../mathematics/fixed-map/native_conjugacy_digit_near_sharp_pressure_dephasing.md) | proved | `BGS-FM-001`, `BGS-TRACE-1132`, `BGS-TRACE-1133`, `BGS-TRACE-1137`, `BGS-TRACE-1141`, `BGS-TRACE-1148`, `BGS-TRACE-1478`, `BGS-TRACE-1482`, `BGS-TRACE-765` | `EXT-ERDOS-TURAN-1948-DISCREPANCY`, `EXT-PP-1990` | 7 |
| [BGS-TRACE-1484](../mathematics/fixed-map/native_growing_multiblock_unbalanced_pair_factorization.md) | proved | `BGS-TRACE-1141`, `BGS-TRACE-1148`, `BGS-TRACE-1478`, `BGS-TRACE-1479`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-768` | `EXT-PP-1990` | 3 |
| [BGS-TRACE-1485](../mathematics/fixed-map/native_balanced_noselftrack_permutations_full_seam_telescope.md) | proved | `BGS-TRACE-1141`, `BGS-TRACE-1482`, `BGS-TRACE-1484`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-772` | `EXT-PP-1990` | 8 |
| [BGS-TRACE-1486](../mathematics/fixed-map/native_balanced_kernel_all_free_durations.md) | proved | `BGS-TRACE-1141`, `BGS-TRACE-1484`, `BGS-TRACE-1485`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-772` | `EXT-PP-1990` | 14 |
| [BGS-TRACE-1487](../mathematics/fixed-map/native_balanced_mesoscopic_symplectic_area_deletion.md) | proved | `BGS-TRACE-1141`, `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-772` | `EXT-PP-1990` | 8 |
| [BGS-TRACE-1488](../mathematics/fixed-map/native_marked_half_density_pressure_interpolation.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1483`, `BGS-TRACE-599`, `BGS-TRACE-765` | None registered | 5 |
| [BGS-TRACE-1489](../mathematics/fixed-map/native_analytic_joint_track_gaussian_sewing.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1482`, `BGS-TRACE-1483`, `BGS-TRACE-1488`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-1490](../mathematics/fixed-map/native_unitary_weighted_nonbacktracking_cell_coefficients.md) | proved | `BGS-TRACE-1486`, `BGS-TRACE-1487` | None registered | 5 |
| [BGS-TRACE-1491](../mathematics/fixed-map/native_critical_primitive_partner_linear_compensation.md) | proved | `BGS-TRACE-1023`, `BGS-TRACE-113`, `BGS-TRACE-115`, `BGS-TRACE-116`, `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-1490`, `BGS-TRACE-765` | `EXT-STANLEY-1981` | 5 |
| [BGS-TRACE-1492](../mathematics/fixed-map/native_balanced_independent_encounter_centers_long_cycles.md) | proved | `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-599`, `BGS-TRACE-765` | `EXT-STANLEY-1981` | 3 |
| [BGS-TRACE-1493](../mathematics/fixed-map/native_planck_area_root_frame_independent_cycle_sewing.md) | proved | `BGS-TRACE-1099`, `BGS-TRACE-1483`, `BGS-TRACE-1488`, `BGS-TRACE-1489`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1494](../mathematics/fixed-map/native_growing_transposition_long_track_invariant_area_deletion.md) | proved | `BGS-TRACE-1397`, `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-1492`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-773`, `BGS-TRACE-794` | `EXT-STANLEY-1981` | 7 |
| [BGS-TRACE-1495](../mathematics/fixed-map/native_chart_pinched_gram_cycle_laws.md) | proved | `BGS-TRACE-1397`, `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-1490`, `BGS-TRACE-765` | None registered | 3 |
| [BGS-TRACE-1496](../mathematics/fixed-map/native_full_translated_root_weyl_sewing.md) | proved | `BGS-TRACE-1099`, `BGS-TRACE-113`, `BGS-TRACE-115`, `BGS-TRACE-116`, `BGS-TRACE-1282`, `BGS-TRACE-1483`, `BGS-TRACE-1488`, `BGS-TRACE-1493`, `BGS-TRACE-765` | None registered | 13 |
| [BGS-TRACE-1497](../mathematics/fixed-map/native_critical_all_coordinate_periods_paired_cancellation.md) | proved | `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-1491`, `BGS-TRACE-599`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1498](../mathematics/fixed-map/native_nested_transposition_exponential_signed_compensation.md) | proved | `BGS-TRACE-1397`, `BGS-TRACE-1494`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-794` | None registered | 1 |
| [BGS-TRACE-1499](../mathematics/fixed-map/native_unit_raw_quantum_close_integer_row_area_coverage.md) | proved | `BGS-TRACE-1494`, `BGS-TRACE-1498`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-773`, `BGS-TRACE-794` | None registered | 3 |
| [BGS-TRACE-1500](../mathematics/fixed-map/native_critical_unmasked_hard_box_negative_all_orders.md) | proved | `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-1491`, `BGS-TRACE-1497`, `BGS-TRACE-599`, `BGS-TRACE-765` | None registered | 4 |
| [BGS-TRACE-1501](../mathematics/fixed-map/native_local_signed_cyclic_gibbs_residual_expansion.md) | proved | `BGS-TRACE-1484`, `BGS-TRACE-1494`, `BGS-TRACE-1499`, `BGS-TRACE-594` | None registered | 5 |
| [BGS-TRACE-1502](../mathematics/fixed-map/native_exact_common_source_single_orbit_localized_compensation.md) | proved | `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-1487`, `BGS-TRACE-1491`, `BGS-TRACE-1494`, `BGS-TRACE-1497`, `BGS-TRACE-1499`, `BGS-TRACE-1500`, `BGS-TRACE-599`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1503](../mathematics/fixed-map/native_pointwise_planck_root_field.md) | proved | `BGS-TRACE-1488`, `BGS-TRACE-1493`, `BGS-TRACE-1496`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-1504](../mathematics/fixed-map/native_relative_translated_root_interior_positive_law.md) | proved | `BGS-TRACE-1099`, `BGS-TRACE-1496`, `BGS-TRACE-1501`, `BGS-TRACE-1503`, `BGS-TRACE-594` | `EXT-PP-1990` | 6 |
| [BGS-TRACE-1505](../mathematics/fixed-map/native_ratio_free_all_cycle_raw_coverage.md) | proved | `BGS-TRACE-1483`, `BGS-TRACE-1494`, `BGS-TRACE-1499`, `BGS-TRACE-1501`, `BGS-TRACE-1502`, `BGS-TRACE-599`, `BGS-TRACE-765`, `BGS-TRACE-773`, `BGS-TRACE-794` | `EXT-PP-1990` | 5 |
| [BGS-TRACE-1506](../mathematics/fixed-map/native_static_spectral_pair_gram_all_label_log_atom_exclusion.md) | proved | `BGS-FM-013`, `BGS-TRACE-1005`, `BGS-TRACE-106`, `BGS-TRACE-1099`, `BGS-TRACE-1114`, `BGS-TRACE-1163`, `BGS-TRACE-1282`, `BGS-TRACE-1473`, `BGS-TRACE-1496`, `BGS-TRACE-1504`, `BGS-TRACE-765` | None registered | 13 |
| [BGS-TRACE-1507](../mathematics/fixed-map/native_core_good_logarithmic_track_matching.md) | proved | `BGS-TRACE-1494`, `BGS-TRACE-1501`, `BGS-TRACE-1502`, `BGS-TRACE-1505`, `BGS-TRACE-594`, `BGS-TRACE-765` | `EXT-PP-1990` | 3 |
| [BGS-TRACE-1508](../mathematics/fixed-map/native_log_track_transposition_local_analytic_gibbs_cancellation.md) | proved | `BGS-TRACE-1494`, `BGS-TRACE-1496`, `BGS-TRACE-1501`, `BGS-TRACE-1505`, `BGS-TRACE-1507`, `BGS-TRACE-599`, `BGS-TRACE-765` | `EXT-PP-1990` | 6 |
| [BGS-TRACE-1509](../mathematics/fixed-map/native_mixed_log_weyl_unmonitored_p0_overlap.md) | proved | `BGS-TRACE-1282`, `BGS-TRACE-1496`, `BGS-TRACE-1504`, `BGS-TRACE-1506` | None registered | 4 |
| [BGS-TRACE-1510](../mathematics/fixed-map/native_log_track_bounded_relative_cycles.md) | proved | `BGS-TRACE-1505`, `BGS-TRACE-1507`, `BGS-TRACE-1508` | None registered | 1 |
| [BGS-TRACE-1511](../mathematics/fixed-map/nonnative_log_row_sharp_weighted_micro_charge_comparison.md) | proved | `BGS-TRACE-1086`, `BGS-TRACE-1288`, `BGS-TRACE-1506`, `BGS-TRACE-1509` | `EXT-MECKES-2019-HAAR-CONCENTRATION`, `EXT-MSS-2007-SECOND-ORDER` | 2 |
| [BGS-TRACE-1512](../mathematics/fixed-map/native_log_track_all_relative_cycle_row_local_physical_cancellation.md) | proved | `BGS-TRACE-1501`, `BGS-TRACE-1505`, `BGS-TRACE-1507`, `BGS-TRACE-1508`, `BGS-TRACE-1510` | None registered | 4 |
| [BGS-TRACE-1513](../mathematics/fixed-map/native_full_period_relative_propagator_dephasing_bare_readout.md) | proved | `BGS-TRACE-1463`, `BGS-TRACE-1506`, `BGS-TRACE-1509` | None registered | 4 |
| [BGS-TRACE-1514](../mathematics/fixed-map/native_far_bare_parallelogram_four_root_contour_deletion.md) | proved | `BGS-TRACE-1496`, `BGS-TRACE-1504`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1515](../mathematics/fixed-map/native_log_track_unit_raw_all_skew_all_cycle_coverage.md) | proved | `BGS-TRACE-1505`, `BGS-TRACE-1508`, `BGS-TRACE-1512` | None registered | 2 |
| [BGS-TRACE-1516](../mathematics/fixed-map/native_prime_power_galois_projective_nonisospectrality.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 8 |
| [BGS-TRACE-1517](../mathematics/fixed-map/native_complex_deck_character_fourier_algebra_contour.md) | proved | `BGS-TRACE-1483`, `BGS-TRACE-1496`, `BGS-TRACE-1514`, `BGS-TRACE-765` | None registered | 4 |
| [BGS-TRACE-1518](../mathematics/fixed-map/native_full_grid_translated_cross_source_four_distinct_swap_cancellation.md) | proved | `BGS-TRACE-1496`, `BGS-TRACE-1504`, `BGS-TRACE-1508`, `BGS-TRACE-1512` | None registered | 2 |
| [BGS-TRACE-1519](../mathematics/fixed-map/native_galois_diameter_all_clock_exact_intensity.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-1516` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-1520](../mathematics/fixed-map/native_different_clock_scalar_far_residual_contour_deletion.md) | proved | `BGS-TRACE-1496`, `BGS-TRACE-1514`, `BGS-TRACE-1517`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-1521](../mathematics/fixed-map/native_all_deck_character_polynomial_marked_word_transfer.md) | proved | `BGS-TRACE-1483`, `BGS-TRACE-1517`, `BGS-TRACE-765` | None registered | 21 |
| [BGS-TRACE-1522](../mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1249`, `BGS-TRACE-1253`, `BGS-TRACE-1298` | None registered | 14 |
| [BGS-TRACE-1523](../mathematics/fixed-map/native_full_grid_two_source_logarithmic_track_relinking.md) | proved | `BGS-TRACE-1504`, `BGS-TRACE-1508`, `BGS-TRACE-1512`, `BGS-TRACE-1515`, `BGS-TRACE-1518` | None registered | 6 |
| [BGS-TRACE-1524](../mathematics/fixed-map/native_full_macro_translated_terminal_mark_field.md) | proved | `BGS-TRACE-1496`, `BGS-TRACE-1504`, `BGS-TRACE-1523`, `BGS-TRACE-765` | None registered | 9 |
| [BGS-TRACE-1525](../mathematics/fixed-map/native_bloch_polynomial_nuclear_norm_spectral_gap_transfer.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1254`, `BGS-TRACE-1522`, `BGS-TRACE-522` | None registered | 6 |
| [BGS-TRACE-1526](../mathematics/fixed-map/native_zero_bare_residual_physical_defect_contour.md) | proved | `BGS-TRACE-1517`, `BGS-TRACE-1521`, `BGS-TRACE-1524` | None registered | 4 |
| [BGS-TRACE-1527](../mathematics/fixed-map/native_affine_bloch_translated_deck_polynomial_character.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1521`, `BGS-TRACE-1525`, `BGS-TRACE-1526`, `BGS-TRACE-765` | None registered | 4 |
| [BGS-TRACE-1528](../mathematics/fixed-map/native_temporal_defect_translated_quartet_envelope.md) | proved | `BGS-TRACE-1512`, `BGS-TRACE-1515`, `BGS-TRACE-1518`, `BGS-TRACE-1523`, `BGS-TRACE-1524` | None registered | 2 |
| [BGS-TRACE-1529](../mathematics/fixed-map/native_subcritical_holonomy_full_tensor_gap_obstruction.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1298`, `BGS-TRACE-1522`, `BGS-TRACE-1525` | None registered | 0 |
| [BGS-TRACE-1530](../mathematics/fixed-map/native_topological_double_parallelogram_nonpair_obstruction.md) | proved | `BGS-TRACE-1524`, `BGS-TRACE-1526` | None registered | 1 |
| [BGS-TRACE-1531](../mathematics/fixed-map/native_full_physical_parallelogram_near_planck_contour.md) | proved | `BGS-TRACE-1517`, `BGS-TRACE-1521`, `BGS-TRACE-1524`, `BGS-TRACE-1526`, `BGS-TRACE-1527` | None registered | 5 |
| [BGS-TRACE-1532](../mathematics/fixed-map/native_zero_bare_residual_physical_defect_small_ball_count.md) | proved | `BGS-TRACE-1114`, `BGS-TRACE-1506`, `BGS-TRACE-1524`, `BGS-TRACE-1526`, `BGS-TRACE-1530`, `BGS-TRACE-1531` | None registered | 1 |
| [BGS-TRACE-1533](../mathematics/fixed-map/native_full_scalar_near_planck_physical_matching_contour.md) | proved | `BGS-TRACE-1520`, `BGS-TRACE-1521`, `BGS-TRACE-1527`, `BGS-TRACE-1531` | None registered | 2 |
| [BGS-TRACE-1534](../mathematics/fixed-map/native_signed_bounded_time_syndrome_relative_cycles.md) | proved | `BGS-TRACE-1523`, `BGS-TRACE-1524`, `BGS-TRACE-1528`, `BGS-TRACE-1531` | None registered | 2 |
| [BGS-TRACE-1535](../mathematics/fixed-map/native_all_bare_class_near_physical_increment_small_ball.md) | proved | `BGS-TRACE-1116`, `BGS-TRACE-1506`, `BGS-TRACE-1524`, `BGS-TRACE-1531`, `BGS-TRACE-1532` | None registered | 2 |
| [BGS-TRACE-1536](../mathematics/fixed-map/native_all_bloch_chronological_collective_weyl_comparison.md) | proved | `BGS-TRACE-1496`, `BGS-TRACE-1521`, `BGS-TRACE-1524`, `BGS-TRACE-1527`, `BGS-TRACE-765` | None registered | 5 |
| [BGS-TRACE-1537](../mathematics/fixed-map/native_full_physical_translated_winding_blank_and_central_charge_library.md) | proved | `BGS-TRACE-1421`, `BGS-TRACE-1426`, `BGS-TRACE-1513`, `BGS-TRACE-1527`, `BGS-TRACE-1536`, `BGS-TRACE-680` | None registered | 4 |
| [BGS-TRACE-1538](../mathematics/fixed-map/native_actual_planck_opposite_pair_mask_near_total_bound.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1506`, `BGS-TRACE-1521`, `BGS-TRACE-1531`, `BGS-TRACE-1535`, `BGS-TRACE-1536`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-1539](../mathematics/fixed-map/native_higher_corrected_full_jet_affine_lift_and_low_support_deletion.md) | proved | `BGS-TRACE-1536`, `BGS-TRACE-1537`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 2 |
| [BGS-TRACE-1540](../mathematics/fixed-map/native_exact_corrected_short_clock_supertrace.md) | proved | `BGS-TRACE-1533`, `BGS-TRACE-1536`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 2 |
| [BGS-TRACE-1541](../mathematics/fixed-map/native_full_scalar_near_planck_arbitrary_short_clock_contour.md) | proved | `BGS-TRACE-1533`, `BGS-TRACE-1540` | None registered | 1 |
| [BGS-TRACE-1542](../mathematics/fixed-map/native_short_clock_scalar_exact_matching_stationary_reproduction.md) | proved | `BGS-TRACE-1540`, `BGS-TRACE-1541`, `BGS-TRACE-766` | None registered | 0 |
| [BGS-TRACE-1543](../mathematics/fixed-map/native_higher_corrected_full_low_support_near_physical_mask_cancellation.md) | proved | `BGS-TRACE-1537`, `BGS-TRACE-1538`, `BGS-TRACE-1539` | None registered | 1 |
| [BGS-TRACE-1544](../mathematics/fixed-map/native_zero_syndrome_neutral_connector_exact_reduction.md) | proved | `BGS-TRACE-1534` | None registered | 1 |
| [BGS-TRACE-1545](../mathematics/fixed-map/native_all_nonzero_time_cycles_independent_edge_pulse_signed_bands.md) | proved | `BGS-TRACE-1523`, `BGS-TRACE-1524`, `BGS-TRACE-1528`, `BGS-TRACE-1534`, `BGS-TRACE-1544` | None registered | 0 |
| [BGS-TRACE-1546](../mathematics/fixed-map/native_all_long_blank_central_charge_energy_positive_wiener_mask.md) | proved | `BGS-TRACE-1537`, `BGS-TRACE-1539`, `BGS-TRACE-1543` | None registered | 0 |
| [BGS-TRACE-1547](../mathematics/fixed-map/native_actual_full_bloch_fourth_moment_incompressibility.md) | proved | `BGS-TRACE-1506`, `BGS-TRACE-1536`, `BGS-TRACE-1537`, `BGS-TRACE-747` | None registered | 0 |
| [BGS-TRACE-1548](../mathematics/fixed-map/native_quantitative_static_exterior_all_scales.md) | proved | `BGS-FM-008`, `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1380`, `BGS-TRACE-1450`, `BGS-TRACE-795` | None registered | 13 |
| [BGS-TRACE-1549](../mathematics/fixed-map/minimal_port_angular_averaging_paley_obstruction.md) | proved | `BGS-TRACE-1349` | `EXT-GRAF-VAGHI-2006` | 7 |
| [BGS-TRACE-1550](../mathematics/fixed-map/weak_sine_phase_lattice_palm_aliases.md) | proved | `BGS-TRACE-1004`, `BGS-TRACE-396`, `BGS-TRACE-832` | `EXT-SOSH-2000` | 4 |
| [BGS-TRACE-1551](../mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1296`, `BGS-TRACE-1522` | None registered | 17 |
| [BGS-TRACE-1552](../mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1525` | None registered | 3 |
| [BGS-TRACE-1553](../mathematics/fixed-map/conditional_marked_multiplier_dpp_rigidity_plateau.md) | proved | `BGS-TRACE-1004`, `BGS-TRACE-396` | `EXT-BISCIO-LAVANCIER-2016`, `EXT-GABRIELLI-2004`, `EXT-SOSH-2000` | 0 |
| [BGS-TRACE-1554](../mathematics/fixed-map/native_homoclinic_bridge_coupling_without_rare_path_loss.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1298`, `BGS-TRACE-1305`, `BGS-TRACE-1309`, `BGS-TRACE-1522`, `BGS-TRACE-1552` | None registered | 3 |
| [BGS-TRACE-1555](../mathematics/fixed-map/native_conditional_discriminant_dlr_resampling.md) | proved | `BGS-FM-008`, `BGS-TRACE-1548`, `BGS-TRACE-795` | `EXT-ASSIOTIS-2026`, `EXT-LEBLE-SERFATY-2017` | 9 |
| [BGS-TRACE-1556](../mathematics/fixed-map/native_deterministic_coupling_angle_pin_criterion.md) | proved | `BGS-TRACE-1477`, `BGS-TRACE-1549` | None registered | 4 |
| [BGS-TRACE-1557](../mathematics/fixed-map/static_exterior_flat_polynomial_clock_obstruction.md) | proved | `BGS-TRACE-1219`, `BGS-TRACE-1511`, `BGS-TRACE-1548`, `BGS-TRACE-795` | None registered | 1 |
| [BGS-TRACE-1558](../mathematics/fixed-map/native_pell_hard_void_marked_clock_aliases.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1089`, `BGS-TRACE-1550`, `BGS-TRACE-651` | None registered | 6 |
| [BGS-TRACE-1559](../mathematics/fixed-map/native_two_color_winding_panel_high_frame.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1298`, `BGS-TRACE-1522`, `BGS-TRACE-1552`, `BGS-TRACE-1554` | None registered | 2 |
| [BGS-TRACE-1560](../mathematics/fixed-map/native_logarithmic_joint_return_budget_and_comparator.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-1549`, `BGS-TRACE-1556` | None registered | 3 |
| [BGS-TRACE-1561](../mathematics/fixed-map/native_logarithmic_joint_return_budget_and_comparator.md) | proved | `BGS-FM-008`, `BGS-TRACE-1056`, `BGS-TRACE-1380`, `BGS-TRACE-1477`, `BGS-TRACE-1549`, `BGS-TRACE-1556`, `BGS-TRACE-1560` | None registered | 1 |
| [BGS-TRACE-1562](../mathematics/fixed-map/nonnative_fixed_generator_dlr_resampling_obstruction.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1089`, `BGS-TRACE-1477`, `BGS-TRACE-1555`, `BGS-TRACE-1557`, `BGS-TRACE-1558`, `BGS-TRACE-428`, `BGS-TRACE-795`, `BGS-TRACE-826` | None registered | 0 |
| [BGS-TRACE-1563](../mathematics/fixed-map/native_discriminant_clark_krylov_log_energy.md) | proved | `BGS-FM-008`, `BGS-TRACE-1062`, `BGS-TRACE-1115`, `BGS-TRACE-1548`, `BGS-TRACE-651`, `BGS-TRACE-795`, `BGS-TRACE-832` | None registered | 8 |
| [BGS-TRACE-1564](../mathematics/fixed-map/native_discriminant_clark_krylov_log_energy.md) | proved | `BGS-TRACE-1062`, `BGS-TRACE-1563`, `BGS-TRACE-651`, `BGS-TRACE-795` | None registered | 5 |
| [BGS-TRACE-1565](../mathematics/fixed-map/native_high_tensor_short_bridge_obstruction.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1290`, `BGS-TRACE-1298`, `BGS-TRACE-1522`, `BGS-TRACE-1554`, `BGS-TRACE-1559` | None registered | 4 |
| [BGS-TRACE-1566](../mathematics/fixed-map/native_bridge_polylog_nuclear_burnin.md) | proved | `BGS-TRACE-1309`, `BGS-TRACE-1552`, `BGS-TRACE-1554`, `BGS-TRACE-1559` | None registered | 0 |
| [BGS-TRACE-1567](../mathematics/fixed-map/native_two_port_transversality_and_slow_flow.md) | proved | `BGS-FM-008`, `BGS-TRACE-1056`, `BGS-TRACE-1380`, `BGS-TRACE-1477`, `BGS-TRACE-1549`, `BGS-TRACE-1556`, `BGS-TRACE-1560` | None registered | 2 |
| [BGS-TRACE-1568](../mathematics/fixed-map/native_two_port_transversality_and_slow_flow.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-1477`, `BGS-TRACE-1549`, `BGS-TRACE-1560`, `BGS-TRACE-1561`, `BGS-TRACE-1567` | None registered | 0 |
| [BGS-TRACE-1569](../mathematics/fixed-map/robust_single_width_abel_dlr_universality.md) | proved | `BGS-TRACE-1555`, `BGS-TRACE-1558`, `BGS-TRACE-651`, `BGS-TRACE-795` | None registered | 5 |
| [BGS-TRACE-1570](../mathematics/fixed-map/robust_single_width_abel_dlr_universality.md) | proved | `BGS-TRACE-1555`, `BGS-TRACE-1563`, `BGS-TRACE-795` | None registered | 2 |
| [BGS-TRACE-1571](../mathematics/fixed-map/native_circular_dlr_residual_transport_and_primitive_purification.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1555`, `BGS-TRACE-1569`, `BGS-TRACE-428` | None registered | 8 |
| [BGS-TRACE-1572](../mathematics/fixed-map/native_circular_dlr_residual_transport_and_primitive_purification.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1134`, `BGS-TRACE-1496`, `BGS-TRACE-1555`, `BGS-TRACE-1571`, `BGS-TRACE-651`, `BGS-TRACE-765` | None registered | 3 |
| [BGS-TRACE-1573](../mathematics/fixed-map/native_unitary_virial_rank_pressure.md) | proved | `BGS-FM-008`, `BGS-TRACE-1044`, `BGS-TRACE-1477`, `BGS-TRACE-1567`, `BGS-TRACE-428`, `BGS-TRACE-651` | None registered | 0 |
| [BGS-TRACE-1574](../mathematics/fixed-map/random_port_phase_loop_factorial_gap_barriers.md) | proved | `BGS-TRACE-1549`, `BGS-TRACE-1556`, `BGS-TRACE-850` | None registered | 1 |
| [BGS-TRACE-1575](../mathematics/fixed-map/random_port_phase_loop_factorial_gap_barriers.md) | proved | `BGS-TRACE-1549`, `BGS-TRACE-1574` | None registered | 0 |
| [BGS-TRACE-1576](../mathematics/fixed-map/stationary_beta2_dlr_density_mixture_and_weak_transfer.md) | proved | `BGS-TRACE-1555`, `BGS-TRACE-1569`, `BGS-TRACE-1570`, `BGS-TRACE-1571` | `EXT-COTLAR-COMEZ-2006`, `EXT-KUIJLAARS-MINA-DIAZ-2019` | 8 |
| [BGS-TRACE-1577](../mathematics/fixed-map/stationary_beta2_dlr_density_mixture_and_weak_transfer.md) | proved | `BGS-TRACE-1558`, `BGS-TRACE-1569`, `BGS-TRACE-1576`, `BGS-TRACE-651`, `BGS-TRACE-795` | None registered | 3 |
| [BGS-TRACE-1578](../mathematics/fixed-map/nonnative_exact_prefix_rare_gap_obstruction.md) | proved | `BGS-FM-008`, `BGS-TRACE-1558`, `BGS-TRACE-1569`, `BGS-TRACE-1576`, `BGS-TRACE-651` | None registered | 1 |
| [BGS-TRACE-1579](../mathematics/fixed-map/native_block_winding_residue_equidistribution.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1290`, `BGS-TRACE-1303`, `BGS-TRACE-1522`, `BGS-TRACE-1565` | `EXT-SIEMASZKO-WOJTKOWSKI-2011` | 2 |
| [BGS-TRACE-1580](../mathematics/fixed-map/native_modular_dephasing_short_bridge_separation.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1338`, `BGS-TRACE-1565`, `BGS-TRACE-1579` | None registered | 0 |
| [BGS-TRACE-1581](../mathematics/fixed-map/native_density_conditional_primitive_compact_clock_resampling.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1134`, `BGS-TRACE-1571`, `BGS-TRACE-1572`, `BGS-TRACE-1576` | None registered | 1 |
| [BGS-TRACE-1582](../mathematics/fixed-map/native_smooth_high_cutoff_and_fixed_action_primitive_foil.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1134`, `BGS-TRACE-1482`, `BGS-TRACE-1491`, `BGS-TRACE-1496`, `BGS-TRACE-1571`, `BGS-TRACE-1572`, `BGS-TRACE-1581`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-1583](../mathematics/fixed-map/native_exact_adaptive_area_mask_cancellation.md) | proved | `BGS-TRACE-1491`, `BGS-TRACE-1582` | None registered | 1 |
| [BGS-TRACE-1584](../mathematics/fixed-map/circular_beta2_residual_vacuum_tilt_selection.md) | proved | `BGS-TRACE-1571`, `BGS-TRACE-1576`, `BGS-TRACE-1577` | `EXT-COTLAR-COMEZ-2006`, `EXT-KUIJLAARS-MINA-DIAZ-2019` | 11 |
| [BGS-TRACE-1585](../mathematics/fixed-map/circular_beta2_jensen_green_density_domination.md) | proved | `BGS-TRACE-1584` | None registered | 2 |
| [BGS-TRACE-1586](../mathematics/fixed-map/native_growing_exterior_sine_resampling.md) | proved | `BGS-TRACE-1576`, `BGS-TRACE-651` | `EXT-KUIJLAARS-MINA-DIAZ-2019` | 1 |
| [BGS-TRACE-1587](../mathematics/fixed-map/native_growing_gibbs_tv_quantization_sparse_refresh.md) | proved | `BGS-TRACE-1555`, `BGS-TRACE-1586`, `BGS-TRACE-651` | None registered | 3 |
| [BGS-TRACE-1588](../mathematics/fixed-map/native_complete_dense_probe_response_trace_dust_spikes.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-1134`, `BGS-TRACE-1572`, `BGS-TRACE-1582`, `BGS-TRACE-651`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-1589](../mathematics/fixed-map/native_unmarked_hard_box_physical_gibbs_endpoints.md) | proved | `BGS-TRACE-1215`, `BGS-TRACE-1227`, `BGS-TRACE-1237`, `BGS-TRACE-1500`, `BGS-TRACE-1583`, `BGS-TRACE-1588`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-1590](../mathematics/fixed-map/native_dense_reference_free_energy_and_quartic_confinement.md) | proved | `BGS-TRACE-1588`, `BGS-TRACE-1589`, `BGS-TRACE-651` | None registered | 0 |
| [BGS-TRACE-1591](../mathematics/fixed-map/nonnative_hard_arc_circular_dlr_sharpness_exact_prefix.md) | proved | `BGS-TRACE-1578`, `BGS-TRACE-1584`, `BGS-TRACE-651` | None registered | 3 |
| [BGS-TRACE-1592](../mathematics/fixed-map/nonnative_reflectionless_arc_independent_cells.md) | proved | `BGS-TRACE-1584` | None registered | 1 |
| [BGS-TRACE-1593](../mathematics/fixed-map/circular_beta2_complete_green_phase_realization.md) | proved | `BGS-TRACE-1584`, `BGS-TRACE-1585`, `BGS-TRACE-1591` | None registered | 2 |
| [BGS-TRACE-1594](../mathematics/fixed-map/nonnative_universal_green_phase_exact_native_prefix.md) | proved | `BGS-TRACE-1591`, `BGS-TRACE-1593`, `BGS-TRACE-651` | None registered | 5 |
| [BGS-TRACE-1595](../mathematics/fixed-map/circular_beta2_one_void_neighbor_harnack_selection.md) | proved | `BGS-TRACE-1584`, `BGS-TRACE-1585`, `BGS-TRACE-1591` | None registered | 3 |
| [BGS-TRACE-1596](../mathematics/fixed-map/circular_beta2_critical_orlicz_selection.md) | proved | `BGS-TRACE-1584`, `BGS-TRACE-1592`, `BGS-TRACE-1595` | None registered | 0 |
| [BGS-TRACE-1597](../mathematics/fixed-map/circular_beta2_log_convolution_phase_stability.md) | proved | `BGS-TRACE-1593`, `BGS-TRACE-1594`, `BGS-TRACE-1595` | None registered | 1 |
| [BGS-TRACE-1598](../mathematics/fixed-map/circular_beta2_green_phase_hankel_hierarchy.md) | proved | `BGS-TRACE-1597` | None registered | 0 |
| [BGS-TRACE-1599](../mathematics/fixed-map/native_flat_clark_first_return_survival.md) | proved | `BGS-FM-008`, `BGS-TRACE-1062`, `BGS-TRACE-1073`, `BGS-TRACE-1115`, `BGS-TRACE-114`, `BGS-TRACE-1563`, `BGS-TRACE-1576`, `BGS-TRACE-651` | None registered | 7 |
| [BGS-TRACE-1600](../mathematics/fixed-map/native_n33_cartan_transport_upper_palm_tails.md) | proved | `BGS-TRACE-1131`, `BGS-TRACE-813`, `BGS-TRACE-825`, `BGS-TRACE-834` | None registered | 10 |
| [BGS-TRACE-1601](../mathematics/fixed-map/native_rank_one_delay_krylov_vacuum_criterion.md) | proved | `BGS-TRACE-1060`, `BGS-TRACE-1584`, `BGS-TRACE-1599`, `BGS-TRACE-1600`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-1602](../mathematics/fixed-map/native_weak_bond_void_resampling_stability.md) | proved | `BGS-TRACE-1584`, `BGS-TRACE-1601`, `BGS-TRACE-755` | None registered | 0 |
| [BGS-TRACE-1603](../mathematics/fixed-map/native_hard_green_word_singular_sandwich.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1256`, `BGS-TRACE-1290`, `BGS-TRACE-1309`, `BGS-TRACE-1579`, `BGS-TRACE-522` | None registered | 30 |
| [BGS-TRACE-1604](../mathematics/fixed-map/native_polylog_short_clock_lie_frame.md) | proved | `BGS-TRACE-1522`, `BGS-TRACE-1565`, `BGS-TRACE-1603` | None registered | 4 |
| [BGS-TRACE-1605](../mathematics/fixed-map/native_all_degree_logarithmic_digit_lie_frame.md) | proved | `BGS-TRACE-1301`, `BGS-TRACE-1604` | None registered | 1 |
| [BGS-TRACE-1606](../mathematics/fixed-map/native_actual_log_clock_no_lossless_high_survivor.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1604`, `BGS-TRACE-525`, `BGS-TRACE-536`, `BGS-TRACE-541` | None registered | 3 |
| [BGS-TRACE-1607](../mathematics/fixed-map/native_actual_one_step_lossless_high_multiplicity.md) | proved | `BGS-TRACE-1606`, `BGS-TRACE-540` | None registered | 1 |
| [BGS-TRACE-1608](../mathematics/fixed-map/native_actual_double_ehrenfest_high_singular_rank.md) | proved | `BGS-TRACE-1565`, `BGS-TRACE-1603`, `BGS-TRACE-1606`, `BGS-TRACE-1607` | None registered | 0 |
| [BGS-TRACE-1609](../mathematics/fixed-map/native_coherent_magnetic_deck_factor_finite_floor.md) | proved | `BGS-TRACE-1256`, `BGS-TRACE-522`, `BGS-TRACE-540`, `BGS-TRACE-813` | None registered | 15 |
| [BGS-TRACE-1610](../mathematics/fixed-map/native_magnetic_scalar_strict_mesoscopic_decay.md) | proved | `BGS-TRACE-1426`, `BGS-TRACE-1609`, `BGS-TRACE-536`, `BGS-TRACE-540` | None registered | 0 |
| [BGS-TRACE-1611](../mathematics/fixed-map/native_actual_neutral_one_step_sharp_literal_band.md) | proved | `BGS-TRACE-1604`, `BGS-TRACE-1605`, `BGS-TRACE-1606`, `BGS-TRACE-540`, `BGS-TRACE-541` | None registered | 0 |
| [BGS-TRACE-1612](../mathematics/fixed-map/native_dark_cluster_escape_short_palm_selection.md) | proved | `BGS-TRACE-1064`, `BGS-TRACE-1584`, `BGS-TRACE-1595`, `BGS-TRACE-1599`, `BGS-TRACE-1601` | None registered | 0 |
| [BGS-TRACE-1613](../mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md) | proved | `BGS-TRACE-1317`, `BGS-TRACE-1426`, `BGS-TRACE-1551`, `BGS-TRACE-1603`, `BGS-TRACE-1609`, `BGS-TRACE-522` | None registered | 29 |
| [BGS-TRACE-1700](../mathematics/fixed-map/native_real_moving_aperture_excursion_loss.md) | proved | `BGS-TRACE-1317`, `BGS-TRACE-1426`, `BGS-TRACE-1551`, `BGS-TRACE-1613` | None registered | 10 |
| [BGS-TRACE-1701](../mathematics/fixed-map/native_signed_cyclic_torsion_shadow_track_union.md) | proved | `BGS-TRACE-1254`, `BGS-TRACE-1317`, `BGS-TRACE-1613`, `BGS-TRACE-1700` | None registered | 6 |
| [BGS-TRACE-1702](../mathematics/fixed-map/native_rational_conductor_shadow_signed_dense_sector.md) | proved | `BGS-TRACE-1254`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1701` | None registered | 5 |
| [BGS-TRACE-1703](../mathematics/fixed-map/native_arbitrary_moving_weyl_tube_traceless_escape.md) | proved | `BGS-TRACE-1317`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-522` | None registered | 14 |
| [BGS-TRACE-1710](../mathematics/fixed-map/F6_conditional_haar2_weak_complete.md) | proved | `BGS-TRACE-1604`, `BGS-TRACE-1609`, `BGS-TRACE-1613`, `BGS-TRACE-522`, `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-540`, `BGS-TRACE-550` | None registered | 10 |
| [BGS-TRACE-1711](../mathematics/fixed-map/F7_haar2_finite_schur_budget.md) | proved | `BGS-TRACE-1710`, `BGS-TRACE-525`, `BGS-TRACE-527` | None registered | 5 |
| [BGS-TRACE-1712](../mathematics/fixed-map/F8_haar2_finite34_41.md) | proved | `BGS-TRACE-1710`, `BGS-TRACE-1711` | None registered | 7 |
| [BGS-TRACE-1713](../mathematics/fixed-map/recovery-gibbs-ready.md) | proved | `BGS-TRACE-1013`, `BGS-TRACE-1555`, `BGS-TRACE-1584`, `BGS-TRACE-1600`, `BGS-TRACE-807`, `BGS-TRACE-997` | None registered | 0 |
| [BGS-TRACE-1720](../mathematics/fixed-map/F10_weak_uniform_and_finite42_44.md) | proved | `BGS-TRACE-1710`, `BGS-TRACE-1711`, `BGS-TRACE-1712`, `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-550` | None registered | 1 |
| [BGS-TRACE-1721](../mathematics/fixed-map/triangular-weak-haar-corridor.md) | proved | `BGS-TRACE-1710`, `BGS-TRACE-1711`, `BGS-TRACE-1712` | None registered | 2 |
| [BGS-TRACE-1722](../mathematics/fixed-map/sharp-weak-haar-threshold.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1710`, `BGS-TRACE-1720`, `BGS-TRACE-1721` | None registered | 3 |
| [BGS-TRACE-1730](../mathematics/fixed-map/growing-genus-polynomial-resolvent.md) | proved | `BGS-TRACE-1613`, `BGS-TRACE-522`, `BGS-TRACE-525`, `BGS-TRACE-527`, `BGS-TRACE-528`, `BGS-TRACE-529`, `BGS-TRACE-550` | `EXT-NISSIM-2026-WEINGARTEN` | 4 |
| [BGS-TRACE-1731](../mathematics/fixed-map/critical-window-effective-channel.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1710`, `BGS-TRACE-1711`, `BGS-TRACE-1712`, `BGS-TRACE-522`, `BGS-TRACE-525` | None registered | 5 |
| [BGS-TRACE-1732](../mathematics/fixed-map/critical-two-copy-norm-profile.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1721`, `BGS-TRACE-1722`, `BGS-TRACE-1731` | None registered | 3 |
| [BGS-TRACE-1733](../mathematics/fixed-map/growing-degree-critical-effective-law.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1710`, `BGS-TRACE-1712`, `BGS-TRACE-1731`, `BGS-TRACE-1732` | None registered | 3 |
| [BGS-TRACE-1734](../mathematics/fixed-map/critical-normalized-trace-concentration.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1731`, `BGS-TRACE-1732` | None registered | 0 |
| [BGS-TRACE-1740](../mathematics/fixed-map/half-character-deck-rigidity.md) | proved | `BGS-TRACE-1097`, `BGS-TRACE-1241`, `BGS-TRACE-1310`, `BGS-TRACE-1516`, `BGS-TRACE-1613`, `BGS-TRACE-522` | `EXT-POPESCU-2023` | 15 |
| [BGS-TRACE-1741](../mathematics/fixed-map/single-root-projective-rigidity.md) | proved | `BGS-TRACE-1097`, `BGS-TRACE-1516`, `BGS-TRACE-1740`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-1742](../mathematics/fixed-map/ordered-gap-projective-rigidity.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1097`, `BGS-TRACE-1516`, `BGS-TRACE-1740`, `BGS-TRACE-1741`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-1743](../mathematics/fixed-map/native-full-symmetric-wall.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1097`, `BGS-TRACE-1742`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 11 |
| [BGS-TRACE-1744](../mathematics/fixed-map/native-same-profile-rigidity.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1097`, `BGS-TRACE-1742`, `BGS-TRACE-1743` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-1745](../mathematics/fixed-map/native-complete-relative-phase-independence.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1097`, `BGS-TRACE-1740`, `BGS-TRACE-1742`, `BGS-TRACE-1743`, `BGS-TRACE-1744` | `EXT-POPESCU-2023` | 6 |
| [BGS-TRACE-1750](../mathematics/fixed-map/growing-degree-sharp-haar-gap.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1731`, `BGS-TRACE-1732`, `BGS-TRACE-1733` | None registered | 10 |
| [BGS-TRACE-1751](../mathematics/fixed-map/heisenberg-strong-growing-genus.md) | proved | `BGS-TRACE-1710`, `BGS-TRACE-1711`, `BGS-TRACE-1712`, `BGS-TRACE-1730`, `BGS-TRACE-1731`, `BGS-TRACE-1733`, `BGS-TRACE-1750` | `EXT-NISSIM-2026-WEINGARTEN` | 9 |
| [BGS-TRACE-1752](../mathematics/fixed-map/adjacent-genus-individual-recovery.md) | proved | `BGS-TRACE-1730`, `BGS-TRACE-1751` | `EXT-NISSIM-2026-WEINGARTEN` | 7 |
| [BGS-TRACE-1753](../mathematics/fixed-map/heisenberg-adaptive-kinetic-block.md) | proved | `BGS-TRACE-1712`, `BGS-TRACE-1733`, `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1752` | None registered | 3 |
| [BGS-TRACE-1760](../mathematics/fixed-map/native-compatible-pin-locking-and-frame-obstruction.md) | proved | `BGS-TRACE-1710`, `BGS-TRACE-1722`, `BGS-TRACE-504`, `BGS-TRACE-522`, `BGS-TRACE-568`, `BGS-TRACE-571` | None registered | 4 |
| [BGS-TRACE-1761](../mathematics/fixed-map/native-nearby-analytic-pinned-surgery.md) | proved | `BGS-TRACE-1525`, `BGS-TRACE-1710`, `BGS-TRACE-1712`, `BGS-TRACE-1722`, `BGS-TRACE-1751`, `BGS-TRACE-1760`, `BGS-TRACE-504`, `BGS-TRACE-522`, `BGS-TRACE-567`, `BGS-TRACE-796` | None registered | 2 |
| [BGS-TRACE-1762](../mathematics/fixed-map/native-unmeasured-marginal-escape-and-surgery-bandwidth.md) | proved | `BGS-TRACE-1551`, `BGS-TRACE-1700`, `BGS-TRACE-1703`, `BGS-TRACE-1761`, `BGS-TRACE-522` | None registered | 0 |
| [BGS-TRACE-1763](../mathematics/fixed-map/native-arbitrary-mask-twist-gauge.md) | proved | `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1701`, `BGS-TRACE-1702`, `BGS-TRACE-1703`, `BGS-TRACE-1740`, `BGS-TRACE-522` | None registered | 5 |
| [BGS-TRACE-1764](../mathematics/fixed-map/native-effective-profile-clock-floor.md) | proved | `BGS-FM-011`, `BGS-TRACE-1005`, `BGS-TRACE-1740`, `BGS-TRACE-1744`, `BGS-TRACE-1745`, `BGS-TRACE-826` | `EXT-ROY-2016` | 2 |
| [BGS-TRACE-1765](../mathematics/fixed-map/native-projective-character-heisenberg-rank-obstruction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1745`, `BGS-TRACE-1764` | None registered | 1 |
| [BGS-TRACE-1770](../mathematics/fixed-map/native-one-step-calibrated-inverse.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1740`, `BGS-TRACE-522`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 7 |
| [BGS-TRACE-1771](../mathematics/fixed-map/native-prime-clock-projective-pin-extraction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1609`, `BGS-TRACE-1740`, `BGS-TRACE-1770`, `BGS-TRACE-522` | `EXT-POPESCU-2023`, `EXT-ZAGIER-1997` | 1 |
| [BGS-TRACE-1772](../mathematics/fixed-map/native-symbolic-prime-orbit-frobenius.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1740`, `BGS-TRACE-1770`, `BGS-TRACE-1771`, `BGS-TRACE-522` | None registered | 1 |
| [BGS-TRACE-1773](../mathematics/fixed-map/circular-gibbs-microscopic-transport-stability.md) | proved | `BGS-TRACE-1555`, `BGS-TRACE-1571`, `BGS-TRACE-1584`, `BGS-TRACE-1770` | None registered | 0 |
| [BGS-TRACE-1774](../mathematics/fixed-map/native-arbitrary-calendar-convex-tube-winding.md) | proved | `BGS-TRACE-1254`, `BGS-TRACE-1613`, `BGS-TRACE-1701`, `BGS-TRACE-1702`, `BGS-TRACE-1703`, `BGS-TRACE-1763` | None registered | 5 |
| [BGS-TRACE-1775](../mathematics/fixed-map/native-unshadowed-odd-winding-operator-obstruction.md) | proved | `BGS-TRACE-1254`, `BGS-TRACE-1613`, `BGS-TRACE-1701`, `BGS-TRACE-1702`, `BGS-TRACE-1703`, `BGS-TRACE-1763`, `BGS-TRACE-1774` | None registered | 2 |
| [BGS-TRACE-1776](../mathematics/fixed-map/optimal-deleted-winding-large-sieve-obstruction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1089`, `BGS-TRACE-1347`, `BGS-TRACE-1474`, `BGS-TRACE-1701`, `BGS-TRACE-1702`, `BGS-TRACE-1743`, `BGS-TRACE-1745`, `BGS-TRACE-1765`, `BGS-TRACE-1774`, `BGS-TRACE-1775`, `BGS-TRACE-504` | None registered | 0 |
| [BGS-TRACE-1777](../mathematics/fixed-map/native-three-moment-linear-inverse.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1740`, `BGS-TRACE-1770`, `BGS-TRACE-522`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-1778](../mathematics/fixed-map/native-two-moment-cubic-inverse.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1740`, `BGS-TRACE-1770`, `BGS-TRACE-1777`, `BGS-TRACE-522`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-1779](../mathematics/fixed-map/native-symbolic-prime-finite-budget.md) | proved | `BGS-TRACE-1772` | None registered | 1 |
| [BGS-TRACE-1780](../mathematics/fixed-map/native-single-moment-metric-inverse.md) | proved | `BGS-TRACE-1609`, `BGS-TRACE-1740`, `BGS-TRACE-1770`, `BGS-TRACE-1777`, `BGS-TRACE-1778`, `BGS-TRACE-826` | None registered | 0 |
| [BGS-TRACE-1781](../mathematics/fixed-map/elementary-abelian-deck-circuit-inverse.md) | proved | `BGS-TRACE-1740`, `BGS-TRACE-1770`, `BGS-TRACE-1777`, `BGS-TRACE-522` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-1782](../mathematics/fixed-map/heisenberg-commutator-adaptive-corridor.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1752`, `BGS-TRACE-1753` | None registered | 2 |
| [BGS-TRACE-1783](../mathematics/fixed-map/heisenberg-harmonic-kinetic-degree-corridor.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1752`, `BGS-TRACE-1753`, `BGS-TRACE-1782` | None registered | 8 |
| [BGS-TRACE-1784](../mathematics/fixed-map/native-first-clock-half-character-microscopic-separation.md) | proved | `BGS-TRACE-1740`, `BGS-TRACE-510`, `BGS-TRACE-610` | None registered | 7 |
| [BGS-TRACE-1785](../mathematics/fixed-map/native-signed-gap-poisson-localization.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-1254`, `BGS-TRACE-1296`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1701`, `BGS-TRACE-1702`, `BGS-TRACE-1740`, `BGS-TRACE-1774`, `BGS-TRACE-1775`, `BGS-TRACE-522`, `BGS-TRACE-651`, `BGS-TRACE-918` | None registered | 2 |
| [BGS-TRACE-1786](../mathematics/fixed-map/fixed-laplace-generic-rate-obstruction.md) | proved | `BGS-TRACE-1587` | None registered | 0 |
| [BGS-TRACE-1787](../mathematics/fixed-map/heisenberg-harmonic-commutator-gauge-corridor.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1752`, `BGS-TRACE-1753`, `BGS-TRACE-1782`, `BGS-TRACE-1783` | None registered | 8 |
| [BGS-TRACE-1788](../mathematics/fixed-map/heisenberg-harmonic-relative-trace-moderate-deviations.md) | proved | `BGS-TRACE-1783`, `BGS-TRACE-1787` | None registered | 3 |
| [BGS-TRACE-1789](../mathematics/fixed-map/native-harmonic-shallow-entry-genus-corridor.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1752`, `BGS-TRACE-1783`, `BGS-TRACE-1787` | None registered | 1 |
| [BGS-TRACE-1790](../mathematics/fixed-map/native-harmonic-laguerre-gram-small-ball.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1783`, `BGS-TRACE-1787`, `BGS-TRACE-1788` | None registered | 1 |
| [BGS-TRACE-1791](../mathematics/fixed-map/native-harmonic-relative-cdf-trace-law.md) | proved | `BGS-TRACE-1787`, `BGS-TRACE-1788`, `BGS-TRACE-1790` | None registered | 1 |
| [BGS-TRACE-1792](../mathematics/fixed-map/native-all-clock-weyl-algebraic-escape.md) | proved | `BGS-TRACE-1164`, `BGS-TRACE-1516`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-1793](../mathematics/fixed-map/native-joint-all-p-galois-phase-independence.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1743`, `BGS-TRACE-1745`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-1794](../mathematics/fixed-map/native-joint-all-qhalf-field-distinction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1743`, `BGS-TRACE-1745`, `BGS-TRACE-1793`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-1795](../mathematics/fixed-map/native-joint-late-alternative-extremes.md) | proved | `BGS-TRACE-1740`, `BGS-TRACE-1793`, `BGS-TRACE-1794` | None registered | 0 |
| [BGS-TRACE-1796](../mathematics/fixed-map/native-conditioned-moment-entropy-pin-envelope.md) | proved | `BGS-TRACE-1613`, `BGS-TRACE-1760`, `BGS-TRACE-522` | `EXT-SCHENSTED-1961-LDS` | 2 |
| [BGS-TRACE-1797](../mathematics/fixed-map/native-complete-channel-absolute-pin-information-barrier.md) | proved | `BGS-TRACE-1613`, `BGS-TRACE-1760`, `BGS-TRACE-1796`, `BGS-TRACE-522` | None registered | 1 |
| [BGS-TRACE-1798](../mathematics/fixed-map/fixed-physical-arithmetic-cover-obstruction.md) | proved | `BGS-TRACE-120`, `BGS-TRACE-1481` | None registered | 0 |
| [BGS-TRACE-1799](../mathematics/fixed-map/native-second-clock-protected-parity-oscillation.md) | proved | `BGS-TRACE-1784`, `BGS-TRACE-487`, `BGS-TRACE-610` | None registered | 0 |
| [BGS-TRACE-1800](../mathematics/fixed-map/native-large-beta-layer-cake-escape.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1317`, `BGS-TRACE-1525`, `BGS-TRACE-1603`, `BGS-TRACE-1613`, `BGS-TRACE-1730`, `BGS-TRACE-1797`, `BGS-TRACE-522` | None registered | 2 |
| [BGS-TRACE-1801](../mathematics/fixed-map/native-broad-monitor-exact-logarithmic-leakage.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1792`, `BGS-TRACE-1800` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-1802](../mathematics/fixed-map/native-harmonic-schur-all-permutation-genus.md) | proved | `BGS-TRACE-1730`, `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1752`, `BGS-TRACE-1783`, `BGS-TRACE-1787`, `BGS-TRACE-1789` | None registered | 3 |
| [BGS-TRACE-1803](../mathematics/fixed-map/native-harmonic-schur-repeated-diagram-companion.md) | proved | `BGS-TRACE-1752`, `BGS-TRACE-1783`, `BGS-TRACE-1787`, `BGS-TRACE-1802` | None registered | 2 |
| [BGS-TRACE-1804](../mathematics/fixed-map/native-even-winding-commutator-anchor-gap.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1298`, `BGS-TRACE-1317`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1703`, `BGS-TRACE-522` | `EXT-CAPUTO-LIGGETT-RICHTHAMMER-2010` | 2 |
| [BGS-TRACE-1805](../mathematics/fixed-map/native-harmonic-joint-matrix-entry-cdf.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1783`, `BGS-TRACE-1787`, `BGS-TRACE-1791`, `BGS-TRACE-1802`, `BGS-TRACE-1803` | None registered | 1 |
| [BGS-TRACE-1806](../mathematics/fixed-map/native-broad-survivor-marginals-and-moving-gap-reduction.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1317`, `BGS-TRACE-1551`, `BGS-TRACE-1603`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1800` | None registered | 5 |
| [BGS-TRACE-1807](../mathematics/fixed-map/native-holonomy-centered-eigenbasis-spreading.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1301` | None registered | 0 |
| [BGS-TRACE-1808](../mathematics/fixed-map/native-unbalanced-harmonic-chosen-gauge-complex-law.md) | proved | `BGS-TRACE-1750`, `BGS-TRACE-1751`, `BGS-TRACE-1783`, `BGS-TRACE-1787`, `BGS-TRACE-1788`, `BGS-TRACE-1802`, `BGS-TRACE-1803`, `BGS-TRACE-1805`, `BGS-TRACE-502`, `BGS-TRACE-522` | None registered | 1 |
| [BGS-TRACE-1809](../mathematics/fixed-map/native-dyadic-sublattice-spectator-clock-intersection.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1298`, `BGS-TRACE-1317`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1703`, `BGS-TRACE-1804` | None registered | 2 |
| [BGS-TRACE-1810](../mathematics/fixed-map/native-pair-clock-window-commutator-cost.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1298`, `BGS-TRACE-1426`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1804`, `BGS-TRACE-1809` | None registered | 1 |
| [BGS-TRACE-1811](../mathematics/fixed-map/native-projective-anchor-and-product-tensor-gap.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1551`, `BGS-TRACE-1613` | None registered | 2 |
| [BGS-TRACE-1812](../mathematics/fixed-map/native-quantum-nonpair-joining-near-charge-realization.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1259`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1317`, `BGS-TRACE-1442`, `BGS-TRACE-1603`, `BGS-TRACE-1810` | None registered | 13 |
| [BGS-TRACE-1813](../mathematics/fixed-map/native-bounded-schmidt-collective-joint-gap.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1426`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1703`, `BGS-TRACE-1806` | None registered | 3 |
| [BGS-TRACE-1814](../mathematics/fixed-map/native-quantitative-schmidt-delocalization-inverse-power.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1302`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1806`, `BGS-TRACE-1809`, `BGS-TRACE-1813` | None registered | 3 |
| [BGS-TRACE-1815](../mathematics/fixed-map/native-compatible-exact-scalar-deck-symmetry-revised.md) | proved | `BGS-TRACE-1097`, `BGS-TRACE-1330`, `BGS-TRACE-1613`, `BGS-TRACE-1745`, `BGS-TRACE-1808`, `BGS-TRACE-496`, `BGS-TRACE-502`, `BGS-TRACE-522` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-1816](../mathematics/fixed-map/native-nonpair-leaf-line-porosity-obstruction.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1286`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1317`, `BGS-TRACE-1603`, `BGS-TRACE-1812` | None registered | 0 |
| [BGS-TRACE-1817](../mathematics/fixed-map/native-logarithmic-nonpair-packet-filter-high-rank-quasimodes-final.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1259`, `BGS-TRACE-1286`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1306`, `BGS-TRACE-1307`, `BGS-TRACE-1317`, `BGS-TRACE-1603`, `BGS-TRACE-1812`, `BGS-TRACE-847`, `BGS-TRACE-958` | None registered | 6 |
| [BGS-TRACE-1818](../mathematics/fixed-map/native-haar-sum-graph-near-cubic-monitor-singular-rank.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1286`, `BGS-TRACE-1290`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1306`, `BGS-TRACE-1307`, `BGS-TRACE-1317`, `BGS-TRACE-1603`, `BGS-TRACE-1812`, `BGS-TRACE-1817` | None registered | 2 |
| [BGS-TRACE-1819](../mathematics/fixed-map/native-gibbs-homoclinic-conditional-frostman.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1297`, `BGS-TRACE-1307`, `BGS-TRACE-1817`, `BGS-TRACE-1818` | None registered | 3 |
| [BGS-TRACE-1820](../mathematics/fixed-map/native-hard-monitor-logarithmic-pressure-rank-law.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1286`, `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1317`, `BGS-TRACE-1603`, `BGS-TRACE-1812`, `BGS-TRACE-1817`, `BGS-TRACE-1818` | None registered | 3 |
| [BGS-TRACE-1821](../mathematics/fixed-map/gibbs-integral-affine-factor-conditional-regularity-revised.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1297`, `BGS-TRACE-1307`, `BGS-TRACE-1819`, `BGS-TRACE-958` | None registered | 0 |
| [BGS-TRACE-1822](../mathematics/fixed-map/native-shadowed-schmidt-Pell-separation-refinement.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1551`, `BGS-TRACE-1613`, `BGS-TRACE-1814` | None registered | 0 |
| [BGS-TRACE-1823](../mathematics/fixed-map/hard-monitor-capped-pressure-rank.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1603`, `BGS-TRACE-1820` | None registered | 4 |
| [BGS-TRACE-1824](../mathematics/fixed-map/hard-monitor-radial-bulk.md) | proved | `BGS-TRACE-1297`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1603` | None registered | 0 |
| [BGS-TRACE-1825](../mathematics/fixed-map/hard-monitor-smooth-stopped-fractal-weyl.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1603`, `BGS-TRACE-1823` | None registered | 5 |
| [BGS-TRACE-1826](../mathematics/fixed-map/hard-monitor-polynomial-singular-plateau-entropy.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1603`, `BGS-TRACE-1820`, `BGS-TRACE-1823`, `BGS-TRACE-1825` | None registered | 0 |
| [BGS-TRACE-1827](../mathematics/fixed-map/dual-port-carrier-hard-counts.md) | proved | `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1548` | None registered | 2 |
| [BGS-TRACE-1828](../mathematics/fixed-map/optional-dual-port-transport-speeds.md) | proved | `BGS-FM-008`, `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1380`, `BGS-TRACE-1548`, `BGS-TRACE-1827` | None registered | 0 |
| [BGS-TRACE-1829](../mathematics/fixed-map/pinned-compatible-surgery.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1613`, `BGS-TRACE-1760`, `BGS-TRACE-1761`, `BGS-TRACE-1796`, `BGS-TRACE-522` | `EXT-ERDOS-TURAN-1948-DISCREPANCY` | 11 |
| [BGS-TRACE-1830](../mathematics/fixed-map/hard_monitor_jordan_mixture_shifted_singular_law.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1315`, `BGS-TRACE-1603` | None registered | 0 |
| [BGS-TRACE-1831](../mathematics/fixed-map/recentered-native-marked-return-interpolation.md) | proved | `BGS-TRACE-1516`, `BGS-TRACE-1525`, `BGS-TRACE-1613`, `BGS-TRACE-1792`, `BGS-TRACE-522` | None registered | 1 |
| [BGS-TRACE-1832](../mathematics/fixed-map/hard-monitor-strict-subcubic-inverse-log-squared.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1316`, `BGS-TRACE-1318`, `BGS-TRACE-1603`, `BGS-TRACE-1813`, `BGS-TRACE-1814`, `BGS-TRACE-1823` | None registered | 1 |
| [BGS-TRACE-1833](../mathematics/fixed-map/hard-monitor-time-tapered-strict-subcubic-singular-rank.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1309`, `BGS-TRACE-1312`, `BGS-TRACE-1316`, `BGS-TRACE-1318`, `BGS-TRACE-1603`, `BGS-TRACE-1813`, `BGS-TRACE-1814`, `BGS-TRACE-1823`, `BGS-TRACE-1832` | None registered | 0 |
| [BGS-TRACE-1834](../mathematics/fixed-map/hard-monitor-interior-polynomial-pseudospectral-count.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1603`, `BGS-TRACE-1825` | None registered | 7 |
| [BGS-TRACE-1835](../mathematics/fixed-map/hard-monitor-unit-edge-logarithmic-resolution.md) | proved | `BGS-TRACE-1259`, `BGS-TRACE-1274`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1603`, `BGS-TRACE-1825`, `BGS-TRACE-1834` | None registered | 3 |
| [BGS-TRACE-1836](../mathematics/fixed-map/hard-monitor-unit-edge-colored-sharp-rank.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1825`, `BGS-TRACE-1834`, `BGS-TRACE-1835` | None registered | 8 |
| [BGS-TRACE-1837](../mathematics/fixed-map/hard-monitor-uniform-jordan-clock-robin-crossover.md) | proved | `BGS-TRACE-1834`, `BGS-TRACE-1835`, `BGS-TRACE-1836` | None registered | 1 |
| [BGS-TRACE-1838](../mathematics/fixed-map/hard-monitor-two-sided-clock-exterior-floor.md) | proved | `BGS-TRACE-1835`, `BGS-TRACE-1836`, `BGS-TRACE-1837` | None registered | 0 |
| [BGS-TRACE-1839](../mathematics/fixed-map/hard-monitor-numerical-range-scalar-compressions.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1603`, `BGS-TRACE-1825`, `BGS-TRACE-1834`, `BGS-TRACE-1836` | `EXT-LI-SZE-2008-NUMERICAL-RANGE` | 3 |
| [BGS-TRACE-1840](../mathematics/fixed-map/hard-monitor-exact-matricial-ball-universality.md) | proved | `BGS-TRACE-1839` | None registered | 0 |
| [BGS-TRACE-1841](../mathematics/fixed-map/native-static-exterior-occupancy-trace-norm.md) | proved | `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1380`, `BGS-TRACE-1548` | None registered | 3 |
| [BGS-TRACE-1842](../mathematics/fixed-map/static-stationary-one-body-incidence.md) | proved | `BGS-FM-008`, `BGS-TRACE-1351`, `BGS-TRACE-1363`, `BGS-TRACE-1388`, `BGS-TRACE-1548`, `BGS-TRACE-1841` | None registered | 0 |
| [BGS-TRACE-1843](../mathematics/fixed-map/sparse-eigenweights-ui-minimax.md) | proved | `BGS-FM-001`, `BGS-TRACE-1044`, `BGS-TRACE-1093`, `BGS-TRACE-1419`, `BGS-TRACE-1422`, `BGS-TRACE-1516`, `BGS-TRACE-1792`, `BGS-TRACE-1829`, `BGS-TRACE-1831`, `BGS-TRACE-1841`, `BGS-TRACE-522` | None registered | 3 |
| [BGS-TRACE-1844](../mathematics/fixed-map/sub-heisenberg-overcrowding-and-regularized-logdet.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1548`, `BGS-TRACE-1841`, `BGS-TRACE-1843`, `BGS-TRACE-795` | None registered | 4 |
| [BGS-TRACE-1845](../mathematics/fixed-map/recentered-endpoint-subgaussian-prefix-transfer.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1843`, `BGS-TRACE-1844`, `BGS-TRACE-1846`, `BGS-TRACE-369`, `BGS-TRACE-374`, `BGS-TRACE-393` | None registered | 0 |
| [BGS-TRACE-1846](../mathematics/fixed-map/subheisenberg_prefix_radial_energy_equivalence.md) | proved | `BGS-TRACE-1548`, `BGS-TRACE-1844` | None registered | 8 |
| [BGS-TRACE-1847](../mathematics/fixed-map/cauchy_schur_exact_radial_extremizers.md) | proved | `BGS-TRACE-1548`, `BGS-TRACE-1846` | None registered | 3 |
| [BGS-TRACE-1848](../mathematics/fixed-map/literal-finite-prefix-and-sharp-comparator-defect.md) | proved | `BGS-TRACE-1013`, `BGS-TRACE-1458`, `BGS-TRACE-1829`, `BGS-TRACE-1844`, `BGS-TRACE-522`, `BGS-TRACE-807`, `BGS-TRACE-997` | None registered | 3 |
| [BGS-TRACE-1849](../mathematics/fixed-map/monomial_obstruction_native_polarization_gap.md) | proved | `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1318`, `BGS-TRACE-433` | None registered | 1 |
| [BGS-TRACE-1850](../mathematics/fixed-map/native_overlapping_pair_twirl_coherence_witness.md) | proved | `BGS-TRACE-1260`, `BGS-TRACE-1318`, `BGS-TRACE-1812` | None registered | 2 |
| [BGS-TRACE-1851](../mathematics/fixed-map/native_moving_monomial_collision_quasimodes.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1442`, `BGS-TRACE-1603`, `BGS-TRACE-1812`, `BGS-TRACE-1849`, `BGS-TRACE-1850` | None registered | 1 |
| [BGS-TRACE-1852](../mathematics/fixed-map/native_all_phase_commuting_product_quasimodes.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1812`, `BGS-TRACE-1851` | None registered | 0 |
| [BGS-TRACE-1853](../mathematics/fixed-map/native_all_phase_logarithmic_orbit_packed_product_quasimodes.md) | proved | `BGS-TRACE-1274`, `BGS-TRACE-1290`, `BGS-TRACE-1296`, `BGS-TRACE-1312`, `BGS-TRACE-1522`, `BGS-TRACE-1551`, `BGS-TRACE-1603`, `BGS-TRACE-1811` | None registered | 1 |
| [BGS-TRACE-1854](../mathematics/fixed-map/native_superlinear_winding_mesoscopic_all_phase_sieve.md) | proved | `BGS-TRACE-1255`, `BGS-TRACE-1274`, `BGS-TRACE-1290`, `BGS-TRACE-1296`, `BGS-TRACE-1312`, `BGS-TRACE-1313`, `BGS-TRACE-1522`, `BGS-TRACE-1551`, `BGS-TRACE-1603`, `BGS-TRACE-1811`, `BGS-TRACE-1853` | None registered | 0 |
| [BGS-TRACE-1855](../mathematics/fixed-map/hard-monitor-simultaneous-power-compressions.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1836` | None registered | 3 |
| [BGS-TRACE-1856](../mathematics/fixed-map/hard-monitor-exact-logarithmic-power-dilations.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1834`, `BGS-TRACE-1836`, `BGS-TRACE-1839`, `BGS-TRACE-1855` | `EXT-DR-2009` | 2 |
| [BGS-TRACE-1857](../mathematics/fixed-map/hard-monitor-harmonic-mixed-words.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1836`, `BGS-TRACE-1855`, `BGS-TRACE-1856` | None registered | 0 |
| [BGS-TRACE-1858](../mathematics/fixed-map/hard-monitor-toeplitz-body-sharp-minimax.md) | proved | `BGS-TRACE-1603`, `BGS-TRACE-1834`, `BGS-TRACE-1836`, `BGS-TRACE-1839`, `BGS-TRACE-1855`, `BGS-TRACE-1856` | None registered | 1 |
| [BGS-TRACE-1859](../mathematics/fixed-map/hard-monitor-all-horizon-moment-resolution.md) | proved | `BGS-TRACE-1834`, `BGS-TRACE-1836`, `BGS-TRACE-1858` | `EXT-DR-2009` | 0 |
| [BGS-TRACE-1860](../mathematics/fixed-map/native_sparse_lag_arithmetic_conditioning.md) | proved | `BGS-TRACE-1154`, `BGS-TRACE-1249`, `BGS-TRACE-680` | None registered | 3 |
| [BGS-TRACE-1861](../mathematics/fixed-map/native_mixed_conductor_polynomial_preimages.md) | proved | `BGS-TRACE-1154`, `BGS-TRACE-1249`, `BGS-TRACE-1860` | None registered | 2 |
| [BGS-TRACE-1862](../mathematics/fixed-map/native_critical_sparse_carry_signed_entropy.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1154`, `BGS-TRACE-1249`, `BGS-TRACE-1847`, `BGS-TRACE-1860`, `BGS-TRACE-1861` | None registered | 10 |
| [BGS-TRACE-1863](../mathematics/fixed-map/native_positive_density_clustered_carry_cancellation.md) | proved | `BGS-TRACE-1154`, `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1862`, `BGS-TRACE-741` | None registered | 5 |
| [BGS-TRACE-1864](../mathematics/fixed-map/matched_wasserstein_critical_prefix_transport.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1600`, `BGS-TRACE-1848` | None registered | 4 |
| [BGS-TRACE-1865](../mathematics/fixed-map/winding_variance_critical_harmonic_interpolation.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1144`, `BGS-TRACE-1829`, `BGS-TRACE-1847`, `BGS-TRACE-1864` | None registered | 2 |
| [BGS-TRACE-1866](../mathematics/fixed-map/native_bandlimited_winding_highpass.md) | verification-pending | `BGS-TRACE-113`, `BGS-TRACE-1864`, `BGS-TRACE-1865`, `BGS-TRACE-689` | None registered | 0 |
| [BGS-TRACE-1867](../mathematics/fixed-map/literal-counting-staircase-transport.md) | proved | `BGS-TRACE-1219`, `BGS-TRACE-1458`, `BGS-TRACE-1594`, `BGS-TRACE-1600`, `BGS-TRACE-1785`, `BGS-TRACE-1848`, `BGS-TRACE-1864`, `BGS-TRACE-632`, `BGS-TRACE-651`, `BGS-TRACE-997` | None registered | 7 |
| [BGS-TRACE-1868](../mathematics/fixed-map/literal-primitive-log-and-clark-transfer.md) | proved | `BGS-TRACE-1062`, `BGS-TRACE-1208`, `BGS-TRACE-1209`, `BGS-TRACE-1223`, `BGS-TRACE-1249`, `BGS-TRACE-1563`, `BGS-TRACE-1564`, `BGS-TRACE-1860`, `BGS-TRACE-1865`, `BGS-TRACE-1867`, `BGS-TRACE-651`, `BGS-TRACE-680` | None registered | 4 |
| [BGS-TRACE-1869](../mathematics/fixed-map/native_regularized_clark_mean_transfer.md) | proved | `BGS-TRACE-1062`, `BGS-TRACE-1115`, `BGS-TRACE-1563`, `BGS-TRACE-1564`, `BGS-TRACE-1867`, `BGS-TRACE-651` | None registered | 1 |
| [BGS-TRACE-1870](../mathematics/fixed-map/native_topological_entropy_clustered_winding_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1863`, `BGS-TRACE-741` | None registered | 5 |
| [BGS-TRACE-1871](../mathematics/fixed-map/native_clean_twenty_three_exact_symbol_dyadic_contraction.md) | proved | `BGS-TRACE-1863`, `BGS-TRACE-1870`, `BGS-TRACE-741` | None registered | 2 |
| [BGS-TRACE-1872](../mathematics/fixed-map/native_whole_geometric_primitive_pair_cluster_excision.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1868`, `BGS-TRACE-1870` | None registered | 2 |
| [BGS-TRACE-1876](../mathematics/fixed-map/folded_support_rank_entropy.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1870`, `BGS-TRACE-1871`, `BGS-TRACE-1872` | None registered | 4 |
| [BGS-TRACE-1877](../mathematics/fixed-map/rank_one_pin.md) | proved | `BGS-TRACE-1115`, `BGS-TRACE-1563`, `BGS-TRACE-1564`, `BGS-TRACE-1599`, `BGS-TRACE-1827`, `BGS-TRACE-1880` | `EXT-SOSH-2000` | 6 |
| [BGS-TRACE-1878](../mathematics/fixed-map/native_product_continuous_centralizer_and_mixed_graph_exclusion.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1296`, `BGS-TRACE-1307`, `BGS-TRACE-1812`, `BGS-TRACE-1850` | `EXT-PP-1990`, `EXT-WALTERS-1975-BERNOULLI` | 9 |
| [BGS-TRACE-1879](../mathematics/fixed-map/actual_w6_factorial_lattice.md) | proved | `BGS-TRACE-1134`, `BGS-TRACE-1208`, `BGS-TRACE-1229`, `BGS-TRACE-1237`, `BGS-TRACE-1249` | None registered | 7 |
| [BGS-TRACE-1880](../mathematics/fixed-map/information_rigidity.md) | proved | `BGS-TRACE-1004`, `BGS-TRACE-1587`, `BGS-TRACE-365` | `EXT-ALGOET-COVER-1988-BREIMAN-AEP`, `EXT-LYONS-2014-DPP-NA`, `EXT-MCSWIGGEN-2021-UNITARY-HCIZ`, `EXT-SOSH-2000` | 5 |
| [BGS-TRACE-1881](../mathematics/fixed-map/common_calendar_plancherel_and_length_weighted_tails.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1774`, `BGS-TRACE-1863`, `BGS-TRACE-1870`, `BGS-TRACE-1871`, `BGS-TRACE-1872`, `BGS-TRACE-1876` | None registered | 5 |
| [BGS-TRACE-1882](../mathematics/fixed-map/native_relative_weak_mixing_equal_sum_joinings.md) | proved | `BGS-TRACE-1293`, `BGS-TRACE-1307`, `BGS-TRACE-1812`, `BGS-TRACE-1817`, `BGS-TRACE-1819`, `BGS-TRACE-1878` | `EXT-PP-1990` | 2 |
| [BGS-TRACE-1883](../mathematics/fixed-map/w6_saturation_extremal_information_barrier.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1223`, `BGS-TRACE-1237`, `BGS-TRACE-1249`, `BGS-TRACE-1868`, `BGS-TRACE-1879`, `BGS-TRACE-632` | None registered | 3 |
| [BGS-TRACE-1884](../mathematics/fixed-map/native_rank_budget_transport.md) | proved | `BGS-FM-001`, `BGS-TRACE-1458`, `BGS-TRACE-1550`, `BGS-TRACE-1600`, `BGS-TRACE-1864`, `BGS-TRACE-1867`, `BGS-TRACE-1877`, `BGS-TRACE-1880`, `BGS-TRACE-834` | `EXT-LYONS-2014-DPP-NA`, `EXT-MCSWIGGEN-2021-UNITARY-HCIZ`, `EXT-SOSH-2000` | 6 |
| [BGS-TRACE-1885](../mathematics/fixed-map/jacobi_overcrowding_halo.md) | proved | `BGS-TRACE-1880` | `EXT-COLLINS-SNIADY-2004-UNITARY-WG`, `EXT-MCSWIGGEN-2021-UNITARY-HCIZ`, `EXT-SOSH-2000` | 3 |
| [BGS-TRACE-1886](../mathematics/fixed-map/quantitative_multirank_pin.md) | proved | `BGS-TRACE-1877` | `EXT-SOSH-2000` | 1 |
| [BGS-TRACE-1887](../mathematics/fixed-map/near_native_dense_mode_information_obstruction.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1774`, `BGS-TRACE-1863`, `BGS-TRACE-1870`, `BGS-TRACE-1876`, `BGS-TRACE-1881`, `BGS-TRACE-1883` | None registered | 1 |
| [BGS-TRACE-1888](../mathematics/fixed-map/native_conditional_phase_and_sharp_shadow_front.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1296`, `BGS-TRACE-1312`, `BGS-TRACE-1876`, `BGS-TRACE-1881`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-802` | `EXT-BOWEN-1970`, `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 3 |
| [BGS-TRACE-1889](../mathematics/fixed-map/native_relative_K_and_entropy_maximal_joining.md) | proved | `BGS-TRACE-1247`, `BGS-TRACE-1293`, `BGS-TRACE-1307`, `BGS-TRACE-1812`, `BGS-TRACE-1817`, `BGS-TRACE-1819`, `BGS-TRACE-1878`, `BGS-TRACE-1882` | `EXT-BARREIRA-PESIN-SCHMELING-1999`, `EXT-LEDRAPPIER-YOUNG-1985-DIMENSION`, `EXT-PP-1990` | 2 |
| [BGS-TRACE-1890](../mathematics/fixed-map/native_transport_profile_flux.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1550`, `BGS-TRACE-1600`, `BGS-TRACE-1867`, `BGS-TRACE-1877`, `BGS-TRACE-1884`, `BGS-TRACE-433`, `BGS-TRACE-434`, `BGS-TRACE-510` | `EXT-LYONS-2014-DPP-NA`, `EXT-ZEILBERGER-ZUDILIN-2020-PI-IRRATIONALITY` | 1 |
| [BGS-TRACE-1891](../mathematics/fixed-map/digit_matching_evacuation.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1550`, `BGS-TRACE-1600`, `BGS-TRACE-1867`, `BGS-TRACE-1884`, `BGS-TRACE-1885`, `BGS-TRACE-1890` | `EXT-LYONS-2014-DPP-NA` | 2 |
| [BGS-TRACE-1892](../mathematics/fixed-map/local_gibbs_shadow_packing.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1307`, `BGS-TRACE-1312`, `BGS-TRACE-1876`, `BGS-TRACE-1881` | `EXT-BOWEN-1970`, `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 1 |
| [BGS-TRACE-1893](../mathematics/fixed-map/ordered_kraus_wire_dense_repetition_cancellation.md) | proved | `BGS-FM-008`, `BGS-TRACE-1163`, `BGS-TRACE-1881`, `BGS-TRACE-1887`, `BGS-TRACE-483` | `EXT-POPESCU-2023` | 14 |
| [BGS-TRACE-1894](../mathematics/fixed-map/native_bare_action_low_modes_and_fractional_charge_instability.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1881`, `BGS-TRACE-1888`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-802` | None registered | 3 |
| [BGS-TRACE-1895](../mathematics/fixed-map/native_arbitrarily_low_entropy_exact_Choi_nonpair_obstruction.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1293`, `BGS-TRACE-1812`, `BGS-TRACE-1817`, `BGS-TRACE-1878`, `BGS-TRACE-1882`, `BGS-TRACE-1889` | None registered | 0 |
| [BGS-TRACE-1896](../mathematics/fixed-map/native_annular_clark_probe.md) | proved | `BGS-TRACE-1563`, `BGS-TRACE-1564`, `BGS-TRACE-1599`, `BGS-TRACE-1877`, `BGS-TRACE-1884`, `BGS-TRACE-1886`, `BGS-TRACE-433`, `BGS-TRACE-434` | None registered | 1 |
| [BGS-TRACE-1897](../mathematics/fixed-map/actual_equal_sum_all_clock_graph_cancellation.md) | proved | `BGS-TRACE-001`, `BGS-TRACE-002`, `BGS-TRACE-003`, `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1458`, `BGS-TRACE-1888`, `BGS-TRACE-625` | None registered | 6 |
| [BGS-TRACE-1898](../mathematics/fixed-map/primitive_distinct_orbit_raw_network_cancellation.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1868`, `BGS-TRACE-1897`, `BGS-TRACE-625` | None registered | 8 |
| [BGS-TRACE-1899](../mathematics/fixed-map/dated_native_network_and_distinct_orbit_cancellation.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1897`, `BGS-TRACE-1898`, `BGS-TRACE-625` | None registered | 3 |
| [BGS-TRACE-1900](../mathematics/fixed-map/native_quotient_offset_network_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1897`, `BGS-TRACE-1898`, `BGS-TRACE-1899`, `BGS-TRACE-625` | None registered | 1 |
| [BGS-TRACE-1901](../mathematics/fixed-map/native_conditional_gcd_energy_and_four_slot_clock_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1296`, `BGS-TRACE-1312`, `BGS-TRACE-1862`, `BGS-TRACE-1878`, `BGS-TRACE-1897`, `BGS-TRACE-1898`, `BGS-TRACE-1899`, `BGS-TRACE-625` | None registered | 8 |
| [BGS-TRACE-1902](../mathematics/fixed-map/native_equal_offset_polynomial_norm_gap.md) | proved | `BGS-TRACE-1163`, `BGS-TRACE-1893`, `BGS-TRACE-483` | None registered | 2 |
| [BGS-TRACE-1903](../mathematics/fixed-map/native_balanced_probe_cumulants.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1896`, `BGS-TRACE-433`, `BGS-TRACE-434` | None registered | 0 |
| [BGS-TRACE-1904](../mathematics/fixed-map/fine_gcd_all_order_native_marked_network_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1862`, `BGS-TRACE-1897`, `BGS-TRACE-1898`, `BGS-TRACE-1899`, `BGS-TRACE-1901`, `BGS-TRACE-625` | None registered | 6 |
| [BGS-TRACE-1905](../mathematics/fixed-map/fine_gcd_rankfree_coarse_coset_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1862`, `BGS-TRACE-1898`, `BGS-TRACE-1900`, `BGS-TRACE-1904`, `BGS-TRACE-625` | None registered | 1 |
| [BGS-TRACE-1906](../mathematics/fixed-map/rankfree_sparse_polynomial_native_network_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1862`, `BGS-TRACE-1898`, `BGS-TRACE-1901`, `BGS-TRACE-1904`, `BGS-TRACE-625` | None registered | 3 |
| [BGS-TRACE-1907](../mathematics/fixed-map/native_equal_offset_backward_direct_stripe_gap.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1902`, `BGS-TRACE-483` | None registered | 7 |
| [BGS-TRACE-1908](../mathematics/fixed-map/rankfree_sparse_large_coarse_coset_cancellation.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1312`, `BGS-TRACE-1862`, `BGS-TRACE-1898`, `BGS-TRACE-1901`, `BGS-TRACE-1904`, `BGS-TRACE-1905`, `BGS-TRACE-1906`, `BGS-TRACE-625` | None registered | 1 |
| [BGS-TRACE-1909](../mathematics/fixed-map/native_equal_offset_all_power_semiclassical_gap.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1902`, `BGS-TRACE-1907`, `BGS-TRACE-483` | None registered | 23 |
| [BGS-TRACE-1910](../mathematics/fixed-map/native_generic_clock_winding_information.md) | proved | `BGS-FM-006`, `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1307`, `BGS-TRACE-1862`, `BGS-TRACE-1878`, `BGS-TRACE-1879`, `BGS-TRACE-1901`, `BGS-TRACE-1904`, `BGS-TRACE-1906`, `BGS-TRACE-625` | None registered | 8 |
| [BGS-TRACE-1911](../mathematics/fixed-map/actual_macroblock_pair_wire_heisenberg_deletion.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1909`, `BGS-TRACE-483` | None registered | 22 |
| [BGS-TRACE-1912](../mathematics/fixed-map/phase_robust_arbitrary_difference_calendar_gap.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1907`, `BGS-TRACE-1909`, `BGS-TRACE-1911`, `BGS-TRACE-483` | None registered | 3 |
| [BGS-TRACE-1913](../mathematics/fixed-map/native_growing_calendar_winding_information.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1901`, `BGS-TRACE-1904`, `BGS-TRACE-1910`, `BGS-TRACE-625` | None registered | 3 |
| [BGS-TRACE-1914](../mathematics/fixed-map/native_two_probe_positive_variance.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-435`, `BGS-TRACE-651` | None registered | 4 |
| [BGS-TRACE-1915](../mathematics/fixed-map/native_power_weighted_phase_and_complex_winding_decoder.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1249`, `BGS-TRACE-1910`, `BGS-TRACE-625` | None registered | 5 |
| [BGS-TRACE-1916](../mathematics/fixed-map/rankfree_balanced_centralizer_coarse_coset.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1249`, `BGS-TRACE-1901`, `BGS-TRACE-1904`, `BGS-TRACE-1906`, `BGS-TRACE-1908`, `BGS-TRACE-625` | None registered | 0 |
| [BGS-TRACE-1917](../mathematics/fixed-map/native_collective_total_hop_classical_gap_quantum_delocalization.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1907`, `BGS-TRACE-1909`, `BGS-TRACE-659` | None registered | 22 |
| [BGS-TRACE-1918](../mathematics/fixed-map/native_static_exterior_same_label_pair_gap.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1893`, `BGS-TRACE-1909`, `BGS-TRACE-1911` | None registered | 7 |
| [BGS-TRACE-1919](../mathematics/fixed-map/separated_weight_multishore_monitor_and_coarse_obstruction.md) | proved | `BGS-TRACE-1907`, `BGS-TRACE-1909`, `BGS-TRACE-1911`, `BGS-TRACE-1912` | None registered | 2 |
| [BGS-TRACE-1920](../mathematics/fixed-map/native_growing_carrier_quotient_phase_law.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1901`, `BGS-TRACE-1910`, `BGS-TRACE-1913`, `BGS-TRACE-1915`, `BGS-TRACE-625` | None registered | 0 |
| [BGS-TRACE-1921](../mathematics/fixed-map/native_half_density_winding_reciprocal_barrier.md) | proved | `BGS-FM-006`, `BGS-TRACE-1132`, `BGS-TRACE-1249`, `BGS-TRACE-1307`, `BGS-TRACE-1910`, `BGS-TRACE-1913`, `BGS-TRACE-1915`, `BGS-TRACE-625` | None registered | 8 |
| [BGS-TRACE-1922](../mathematics/fixed-map/native_collective_total_hop_high_high_trace_rank.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-483` | None registered | 3 |
| [BGS-TRACE-1923](../mathematics/fixed-map/native_static_nonsingleton_partition_calendar_gap.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1452`, `BGS-TRACE-1893`, `BGS-TRACE-1911`, `BGS-TRACE-1918` | None registered | 13 |
| [BGS-TRACE-1924](../mathematics/fixed-map/native_static_microscopic_energy_permutation_pair_gap.md) | proved | `BGS-TRACE-1095`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1911`, `BGS-TRACE-1918` | None registered | 2 |
| [BGS-TRACE-1925](../mathematics/fixed-map/native_static_singleton_partition_transfer_and_soft_switch_obstruction.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1911`, `BGS-TRACE-1918`, `BGS-TRACE-1923`, `BGS-TRACE-1924` | None registered | 3 |
| [BGS-TRACE-1926](../mathematics/fixed-map/native_static_entropy_free_relink_bit_union.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1925` | None registered | 1 |
| [BGS-TRACE-1927](../mathematics/fixed-map/native_static_transpose_wick_poisson_calendar.md) | proved | `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1918`, `BGS-TRACE-1923` | None registered | 3 |
| [BGS-TRACE-1928](../mathematics/fixed-map/native_every_balanced_static_calendar_survival.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1918`, `BGS-TRACE-1923`, `BGS-TRACE-1927` | None registered | 2 |
| [BGS-TRACE-1929](../mathematics/fixed-map/native_collective_all_fixed_order_pair_support.md) | proved | `BGS-TRACE-1907`, `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1922` | None registered | 5 |
| [BGS-TRACE-1930](../mathematics/fixed-map/native_static_chronological_transpose_fold.md) | proved | `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1927`, `BGS-TRACE-625` | None registered | 1 |
| [BGS-TRACE-1931](../mathematics/fixed-map/native_collective_total_hop_logarithmic_distance_drift.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1812`, `BGS-TRACE-1907`, `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1922`, `BGS-TRACE-1929` | None registered | 26 |
| [BGS-TRACE-1932](../mathematics/fixed-map/native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md) | proved | `BGS-TRACE-1296`, `BGS-TRACE-1812`, `BGS-TRACE-1907`, `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1922`, `BGS-TRACE-1929`, `BGS-TRACE-1931` | None registered | 40 |
| [BGS-TRACE-1933](../mathematics/fixed-map/native_unbalanced_collective_hop_gap_marked_gaussian.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1929`, `BGS-TRACE-1931`, `BGS-TRACE-1932` | None registered | 14 |
| [BGS-TRACE-1934](../mathematics/fixed-map/native_raw_offset_record_positive_signed_mass_law.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1909`, `BGS-TRACE-1931`, `BGS-TRACE-483` | None registered | 5 |
| [BGS-TRACE-1935](../mathematics/fixed-map/native_signed_balanced_collision_calendar_total_variation.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1923`, `BGS-TRACE-1927`, `BGS-TRACE-1928` | None registered | 1 |
| [BGS-TRACE-1936](../mathematics/fixed-map/native_one_copy_balanced_block_calendar_boundary.md) | proved | `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1928`, `BGS-TRACE-1930`, `BGS-TRACE-1935`, `BGS-TRACE-625` | None registered | 0 |
| [BGS-TRACE-1937](../mathematics/fixed-map/static_all_distinct_character_collision_resolvent_localization.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1925`, `BGS-TRACE-1926` | None registered | 0 |
| [BGS-TRACE-1938](../mathematics/fixed-map/native_raw_sign_distinct_macroblock_reduction.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1909`, `BGS-TRACE-1911`, `BGS-TRACE-1912`, `BGS-TRACE-1931`, `BGS-TRACE-1934`, `BGS-TRACE-483` | None registered | 8 |
| [BGS-TRACE-1939](../mathematics/fixed-map/native_uniform_affine_collective_calendar_and_linearly_conditioned_design.md) | proved | `BGS-TRACE-1929`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933` | None registered | 32 |
| [BGS-TRACE-1940](../mathematics/fixed-map/native_sparse_minorized_collective_design.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939` | None registered | 11 |
| [BGS-TRACE-1941](../mathematics/fixed-map/native_sparse_affine_conditioned_collective_design.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940` | None registered | 6 |
| [BGS-TRACE-1942](../mathematics/fixed-map/native_static_one_endpoint_macroblock_gap.md) | proved | `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1893`, `BGS-TRACE-1911`, `BGS-TRACE-1918`, `BGS-TRACE-1924`, `BGS-TRACE-1925` | None registered | 0 |
| [BGS-TRACE-1943](../mathematics/fixed-map/native_raw_collective_column_zero_reduction.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1938`, `BGS-TRACE-1939`, `BGS-TRACE-483` | None registered | 7 |
| [BGS-TRACE-1944](../mathematics/fixed-map/native_sign_distinct_activity_dephasing_polynomial.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1938`, `BGS-TRACE-1939`, `BGS-TRACE-483` | None registered | 2 |
| [BGS-TRACE-1945](../mathematics/fixed-map/marked_gaussian_raw_mass_sign_distinct_pin_information_obstruction.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1934`, `BGS-TRACE-1938`, `BGS-TRACE-1944` | None registered | 2 |
| [BGS-TRACE-1946](../mathematics/fixed-map/native_planck_spectral_rounding_robust_marked_design_barrier.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1941`, `BGS-TRACE-483` | None registered | 6 |
| [BGS-TRACE-1947](../mathematics/fixed-map/conditioned_mark_pin_obstruction_companion.md) | proved | `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1941`, `BGS-TRACE-1945` | None registered | 0 |
| [BGS-TRACE-1948](../mathematics/fixed-map/native_fuzzy_affine_monitor_signed_defect_polynomial.md) | proved | `BGS-TRACE-1912`, `BGS-TRACE-1919`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1938`, `BGS-TRACE-1939`, `BGS-TRACE-1943`, `BGS-TRACE-1944` | None registered | 6 |
| [BGS-TRACE-1949](../mathematics/fixed-map/native_repeated_mark_trace_power_calendar_mass.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1941`, `BGS-TRACE-1943` | None registered | 2 |
| [BGS-TRACE-1950](../mathematics/fixed-map/native_primitive_reroot_displacement_entropy_threshold.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1296`, `BGS-TRACE-1307`, `BGS-TRACE-1879`, `BGS-TRACE-1910`, `BGS-TRACE-1921`, `BGS-TRACE-625` | None registered | 10 |
| [BGS-TRACE-1951](../mathematics/fixed-map/native_affine_symmetric_half_orbit_absolute_trace_deletion.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-1307`, `BGS-TRACE-1915`, `BGS-TRACE-1921`, `BGS-TRACE-625` | None registered | 1 |
| [BGS-TRACE-1952](../mathematics/fixed-map/native_static_exterior_rounding_barrier_and_phase_family_rigidity.md) | proved | `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1452`, `BGS-TRACE-1918`, `BGS-TRACE-1946` | None registered | 6 |
| [BGS-TRACE-1953](../mathematics/fixed-map/native_generator_phase_diffuse_super_planck_local_rigidity.md) | proved | `BGS-TRACE-1419`, `BGS-TRACE-1450`, `BGS-TRACE-1452`, `BGS-TRACE-1571`, `BGS-TRACE-1946`, `BGS-TRACE-1952` | None registered | 12 |
| [BGS-TRACE-1954](../mathematics/fixed-map/native_weak_rank_port_anneal_exact_retention.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1940`, `BGS-TRACE-1945`, `BGS-TRACE-1946` | None registered | 0 |
| [BGS-TRACE-1955](../mathematics/fixed-map/native_sign_distinct_collective_total_hamming_ball_deletion.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1938`, `BGS-TRACE-1939`, `BGS-TRACE-1943`, `BGS-TRACE-1948`, `BGS-TRACE-483` | None registered | 5 |
| [BGS-TRACE-1956](../mathematics/fixed-map/native_equal_clock_approximate_piecewise_affine_partner_deletion.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-1307`, `BGS-TRACE-1921`, `BGS-TRACE-1950`, `BGS-TRACE-1951`, `BGS-TRACE-625` | None registered | 2 |
| [BGS-TRACE-1957](../mathematics/fixed-map/native_coarse_affine_ehrenfest_window_obstruction.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1919`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939` | None registered | 1 |
| [BGS-TRACE-1958](../mathematics/fixed-map/native_w6_arithmetic_radical_and_retained_signed_cross_nonvanishing.md) | proved | `BGS-TRACE-1242`, `BGS-TRACE-1249`, `BGS-TRACE-1458`, `BGS-TRACE-1910`, `BGS-TRACE-1950` | `EXT-POPESCU-2023` | 17 |
| [BGS-TRACE-1959](../mathematics/fixed-map/native_diffuse_phase_dephasing_rate_limit.md) | proved | `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1946`, `BGS-TRACE-1952`, `BGS-TRACE-1953` | None registered | 3 |
| [BGS-TRACE-1960](../mathematics/fixed-map/native_overlapping_subset_collective_monitor_atom_gap.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-1943`, `BGS-TRACE-1948`, `BGS-TRACE-1955`, `BGS-TRACE-483` | None registered | 4 |
| [BGS-TRACE-1961](../mathematics/fixed-map/native_static_bare_comb_canonical_nonvanishing.md) | proved | `BGS-FM-008`, `BGS-TRACE-1363`, `BGS-TRACE-1419`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1458`, `BGS-TRACE-1952`, `BGS-TRACE-1958` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-1962](../mathematics/fixed-map/native_equal_clock_complete_displacement_joint_phase_law.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1888`, `BGS-TRACE-1894`, `BGS-TRACE-1915`, `BGS-TRACE-1921`, `BGS-TRACE-1950`, `BGS-TRACE-1956`, `BGS-TRACE-1958`, `BGS-TRACE-625` | None registered | 5 |
| [BGS-TRACE-1963](../mathematics/fixed-map/native_generator_phase_brownian_weighted_dyson_residual.md) | proved | `BGS-TRACE-1419`, `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1952`, `BGS-TRACE-1953`, `BGS-TRACE-1959` | None registered | 6 |
| [BGS-TRACE-1964](../mathematics/fixed-map/native_uniform_mixed_sign_affine_collective_calendar_gap.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1929`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939` | None registered | 17 |
| [BGS-TRACE-1965](../mathematics/fixed-map/native_asynchronous_subset_monitor_window_gap.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1932`, `BGS-TRACE-1938`, `BGS-TRACE-1939`, `BGS-TRACE-1943`, `BGS-TRACE-1948`, `BGS-TRACE-1955`, `BGS-TRACE-1960`, `BGS-TRACE-483` | None registered | 3 |
| [BGS-TRACE-1966](../mathematics/fixed-map/native_signed_incidence_atom_overlap_and_staggered_monitor_gap.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1932`, `BGS-TRACE-1938`, `BGS-TRACE-1939`, `BGS-TRACE-1943`, `BGS-TRACE-1948`, `BGS-TRACE-1955`, `BGS-TRACE-1960`, `BGS-TRACE-1964`, `BGS-TRACE-1965` | None registered | 4 |
| [BGS-TRACE-1967](../mathematics/fixed-map/native_closed_weyl_gauge_translated_kick_bridge.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1941`, `BGS-TRACE-1949`, `BGS-TRACE-483` | None registered | 22 |
| [BGS-TRACE-1968](../mathematics/fixed-map/native_mixed_actual_bare_affine_gap_and_closed_gauge_complex_gaussian.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1941`, `BGS-TRACE-1964`, `BGS-TRACE-1967` | None registered | 5 |
| [BGS-TRACE-1969](../mathematics/fixed-map/native_uniform_complete_displacement_affinity_entropy_and_phase_exceptional_support.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1894`, `BGS-TRACE-1921`, `BGS-TRACE-1950`, `BGS-TRACE-1956`, `BGS-TRACE-1962`, `BGS-TRACE-625` | None registered | 0 |
| [BGS-TRACE-1970](../mathematics/fixed-map/native_eigenvector_intensity_overlap_positive_abel_bridge.md) | proved | `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1451`, `BGS-TRACE-1946`, `BGS-TRACE-1952`, `BGS-TRACE-1953`, `BGS-TRACE-1959`, `BGS-TRACE-1963` | None registered | 6 |
| [BGS-TRACE-1971](../mathematics/fixed-map/native_arbitrary_weighted_soft_marker_nuclear_deletion.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1938`, `BGS-TRACE-1948`, `BGS-TRACE-1955`, `BGS-TRACE-1960`, `BGS-TRACE-1964`, `BGS-TRACE-1965`, `BGS-TRACE-1966` | None registered | 2 |
| [BGS-TRACE-1972](../mathematics/fixed-map/native_proper_period_displacement_exact_cyclic_difference_fold.md) | proved | `BGS-TRACE-1242`, `BGS-TRACE-1249`, `BGS-TRACE-1286`, `BGS-TRACE-1613`, `BGS-TRACE-1763`, `BGS-TRACE-1901`, `BGS-TRACE-1958`, `BGS-TRACE-1964`, `BGS-TRACE-1966`, `BGS-TRACE-502`, `BGS-TRACE-522` | None registered | 19 |
| [BGS-TRACE-1973](../mathematics/fixed-map/native_bare_super_planck_canonical_stability.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1952`, `BGS-TRACE-1953`, `BGS-TRACE-1961` | None registered | 9 |
| [BGS-TRACE-1974](../mathematics/fixed-map/native_prime_power_unique_center_and_signed_static_difference_seam.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1458`, `BGS-TRACE-1958`, `BGS-TRACE-1964`, `BGS-TRACE-1972`, `BGS-TRACE-684` | None registered | 13 |
| [BGS-TRACE-1975](../mathematics/fixed-map/native_stable_actual_affine_gap_arbitrary_bare_spectator_and_joint_decoupling.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1964`, `BGS-TRACE-1967`, `BGS-TRACE-1968` | None registered | 9 |
| [BGS-TRACE-1976](../mathematics/fixed-map/native_uniform_gauge_cocycle_phase_and_exact_phase_conditioned_complex_gaussian.md) | proved | `BGS-TRACE-1939`, `BGS-TRACE-1967`, `BGS-TRACE-1968`, `BGS-TRACE-1975` | None registered | 2 |
| [BGS-TRACE-1977](../mathematics/fixed-map/native_rms_canonical_transfer_and_bare_cubic_window.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1953`, `BGS-TRACE-1973` | None registered | 10 |
| [BGS-TRACE-1978](../mathematics/fixed-map/native_quantitative_logarithmic_generator_phase_weak_transfer.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-1447`, `BGS-TRACE-1450`, `BGS-TRACE-1477`, `BGS-TRACE-1571`, `BGS-TRACE-1953`, `BGS-TRACE-1959`, `BGS-TRACE-1963`, `BGS-TRACE-1970` | None registered | 5 |
| [BGS-TRACE-1979](../mathematics/fixed-map/native_polynomial_index_arithmetic_subgroup_affine_monitor_design.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1941`, `BGS-TRACE-1957`, `BGS-TRACE-1964` | None registered | 14 |
| [BGS-TRACE-1980](../mathematics/fixed-map/sharp_local_factorial_moment_transport_hierarchy.md) | proved | `BGS-TRACE-1419`, `BGS-TRACE-1953`, `BGS-TRACE-1977`, `BGS-TRACE-1978` | None registered | 9 |
| [BGS-TRACE-1981](../mathematics/fixed-map/native_subsquare_root_arithmetic_subgroup_endpoint_corollary.md) | proved | `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1967`, `BGS-TRACE-1968`, `BGS-TRACE-1975`, `BGS-TRACE-1979` | None registered | 5 |
| [BGS-TRACE-1982](../mathematics/fixed-map/native_stable_polynomial_subgroup_spectator_and_coset_gauge_phase_conditioning.md) | proved | `BGS-TRACE-1939`, `BGS-TRACE-1967`, `BGS-TRACE-1968`, `BGS-TRACE-1975`, `BGS-TRACE-1976`, `BGS-TRACE-1979`, `BGS-TRACE-1981` | None registered | 6 |
| [BGS-TRACE-1983](../mathematics/fixed-map/native_broad_difference_plateau_wiener_cost_barrier.md) | proved | `BGS-TRACE-1964`, `BGS-TRACE-1971`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-1979` | None registered | 2 |
| [BGS-TRACE-1984](../mathematics/fixed-map/sharp_linear_factorial_and_canonical_transport_rates.md) | proved | `BGS-TRACE-1977`, `BGS-TRACE-1980` | None registered | 8 |
| [BGS-TRACE-1985](../mathematics/fixed-map/native_antiperiodic_displacement_total_seam_and_exact_nonvanishing.md) | proved | `BGS-TRACE-1242`, `BGS-TRACE-1249`, `BGS-TRACE-1458`, `BGS-TRACE-1613`, `BGS-TRACE-1763`, `BGS-TRACE-1910`, `BGS-TRACE-1958`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-502`, `BGS-TRACE-522`, `BGS-TRACE-684` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-1986](../mathematics/fixed-map/native_critical_arithmetic_subgroup_unbalanced_gap_quantum_echo.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1975`, `BGS-TRACE-1979`, `BGS-TRACE-1981`, `BGS-TRACE-1982` | None registered | 3 |
| [BGS-TRACE-1987](../mathematics/fixed-map/native_independent_generator_phase_all_order_log_transport.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-1953`, `BGS-TRACE-1963`, `BGS-TRACE-1970`, `BGS-TRACE-1977`, `BGS-TRACE-1978`, `BGS-TRACE-1980`, `BGS-TRACE-1984` | None registered | 1 |
| [BGS-TRACE-1988](../mathematics/fixed-map/native_polynomial_spacing_unbalanced_affine_gap_iterated_quantum_echo.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1979`, `BGS-TRACE-1981`, `BGS-TRACE-1982`, `BGS-TRACE-1986` | None registered | 9 |
| [BGS-TRACE-1989](../mathematics/fixed-map/native_supercritical_arithmetic_subgroup_squeezed_pair_gap_and_second_carrier.md) | proved | `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-1975`, `BGS-TRACE-1979`, `BGS-TRACE-1981`, `BGS-TRACE-1982`, `BGS-TRACE-1986`, `BGS-TRACE-1988` | None registered | 5 |
| [BGS-TRACE-1990](../mathematics/fixed-map/native_paired_sine_residual_and_all_polynomial_balanced_subgroup_gap.md) | proved | `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1933`, `BGS-TRACE-1939`, `BGS-TRACE-1940`, `BGS-TRACE-1975`, `BGS-TRACE-1979`, `BGS-TRACE-1981`, `BGS-TRACE-1982`, `BGS-TRACE-1988`, `BGS-TRACE-1989` | None registered | 7 |
| [BGS-TRACE-1991](../mathematics/fixed-map/native_general_cyclotomic_displacement_total_seam_and_exact_nonvanishing.md) | proved | `BGS-TRACE-1242`, `BGS-TRACE-1249`, `BGS-TRACE-1458`, `BGS-TRACE-1613`, `BGS-TRACE-1763`, `BGS-TRACE-1897`, `BGS-TRACE-1958`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-1985`, `BGS-TRACE-684` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-1992](../mathematics/fixed-map/native_bare_all_fixed_local_factorial_window.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1973`, `BGS-TRACE-1977`, `BGS-TRACE-1980`, `BGS-TRACE-1984` | None registered | 6 |
| [BGS-TRACE-1993](../mathematics/fixed-map/general_paired_common_flow_egorov_and_subpolynomial_native_alphabet.md) | proved | `BGS-TRACE-1988`, `BGS-TRACE-1989`, `BGS-TRACE-1990` | None registered | 4 |
| [BGS-TRACE-1994](../mathematics/fixed-map/native_bare_summed_cayley_cut_weak_cluster_stability.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1973`, `BGS-TRACE-1977`, `BGS-TRACE-1980`, `BGS-TRACE-1992` | None registered | 3 |
| [BGS-TRACE-1995](../mathematics/fixed-map/native_independent_generator_phase_optimal_linear_factorial_rate.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-1977`, `BGS-TRACE-1978`, `BGS-TRACE-1980`, `BGS-TRACE-1984`, `BGS-TRACE-1987` | None registered | 0 |
| [BGS-TRACE-1996](../mathematics/fixed-map/native_full_polynomial_arithmetic_subgroup_signed_mixed_affine_gap.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-1964`, `BGS-TRACE-1975`, `BGS-TRACE-1988`, `BGS-TRACE-1989`, `BGS-TRACE-1990` | None registered | 4 |
| [BGS-TRACE-1997](../mathematics/fixed-map/native_arithmetic_signed_incidence_staggered_raw_congruence_calendar_deletion.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1923`, `BGS-TRACE-1948`, `BGS-TRACE-1955`, `BGS-TRACE-1960`, `BGS-TRACE-1964`, `BGS-TRACE-1965`, `BGS-TRACE-1966`, `BGS-TRACE-1971`, `BGS-TRACE-1979`, `BGS-TRACE-1990`, `BGS-TRACE-1996` | None registered | 1 |
| [BGS-TRACE-1998](../mathematics/fixed-map/native_bare_depth_resolved_cayley_factorial_canonical_window.md) | proved | `BGS-TRACE-1107`, `BGS-TRACE-1458`, `BGS-TRACE-1973`, `BGS-TRACE-1977`, `BGS-TRACE-1980`, `BGS-TRACE-1984`, `BGS-TRACE-1992`, `BGS-TRACE-1994` | None registered | 7 |
| [BGS-TRACE-1999](../mathematics/fixed-map/native_arbitrary_integer_weight_polynomial_affine_gap_harmonic_kernel_isolation.md) | proved | `BGS-TRACE-1909`, `BGS-TRACE-1917`, `BGS-TRACE-1932`, `BGS-TRACE-1964`, `BGS-TRACE-1975`, `BGS-TRACE-1979`, `BGS-TRACE-1988`, `BGS-TRACE-1989`, `BGS-TRACE-1990`, `BGS-TRACE-1993`, `BGS-TRACE-1996` | None registered | 4 |
| [BGS-TRACE-2000](../mathematics/fixed-map/native_explicit_stretched_log_alphabet_filtered_growing_echo_design.md) | proved | `BGS-TRACE-1917`, `BGS-TRACE-1939`, `BGS-TRACE-1975`, `BGS-TRACE-1979`, `BGS-TRACE-1982`, `BGS-TRACE-1988`, `BGS-TRACE-1989`, `BGS-TRACE-1990`, `BGS-TRACE-1993` | None registered | 6 |
| [BGS-TRACE-2001](../mathematics/fixed-map/native_fixed_residual_alphabet_discrete_group_barriers_and_conditional_gap_criterion.md) | proved | `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-1979`, `BGS-TRACE-1988`, `BGS-TRACE-1990`, `BGS-TRACE-1993`, `BGS-TRACE-2000` | None registered | 5 |
| [BGS-TRACE-2002](../mathematics/fixed-map/native_explicit_stretched_log_signed_row_raw_congruence_deletion.md) | proved | `BGS-TRACE-1964`, `BGS-TRACE-1966`, `BGS-TRACE-1996`, `BGS-TRACE-1997`, `BGS-TRACE-2000` | None registered | 4 |
| [BGS-TRACE-2003](../mathematics/fixed-map/native_weighted_stretched_log_filtered_echo_and_joint_scaled_bridge_design.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-1968`, `BGS-TRACE-1976`, `BGS-TRACE-1982`, `BGS-TRACE-1988`, `BGS-TRACE-1990`, `BGS-TRACE-1993`, `BGS-TRACE-1999`, `BGS-TRACE-2000` | None registered | 6 |
| [BGS-TRACE-2004](../mathematics/fixed-map/native_depth_rank_deletion_uniform_factorial_cayley_window.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1973`, `BGS-TRACE-1977`, `BGS-TRACE-1980`, `BGS-TRACE-1984`, `BGS-TRACE-1992`, `BGS-TRACE-1994`, `BGS-TRACE-1998` | None registered | 2 |
| [BGS-TRACE-2005](../mathematics/fixed-map/native_finite_alphabet_stable_classical_pair_gap.md) | proved | `BGS-TRACE-1398`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-2001` | None registered | 8 |
| [BGS-TRACE-2006](../mathematics/fixed-map/native_short_closed_echo_full_local_pair_profile.md) | proved | `BGS-TRACE-1914`, `BGS-TRACE-1967`, `BGS-TRACE-2000`, `BGS-TRACE-2003`, `BGS-TRACE-433` | None registered | 4 |
| [BGS-TRACE-2007](../mathematics/fixed-map/native_blind_interval_signed_raw_graph_phase_loss.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1934`, `BGS-TRACE-1943`, `BGS-TRACE-1964`, `BGS-TRACE-2002` | None registered | 3 |
| [BGS-TRACE-2008](../mathematics/fixed-map/optimal_rank_one_doublet_susceptibility.md) | proved | `BGS-FM-008`, `BGS-TRACE-1877`, `BGS-TRACE-1884` | None registered | 2 |
| [BGS-TRACE-2009](../mathematics/fixed-map/native_fixed_gap_fourth_moment_square_root_cayley_pair_window.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1973`, `BGS-TRACE-1977`, `BGS-TRACE-1980`, `BGS-TRACE-1984`, `BGS-TRACE-1992`, `BGS-TRACE-1998`, `BGS-TRACE-2004` | None registered | 6 |
| [BGS-TRACE-2010](../mathematics/fixed-map/native_fixed_alphabet_quantum_regular_bulk_law.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-1996`, `BGS-TRACE-2001`, `BGS-TRACE-2005` | None registered | 2 |
| [BGS-TRACE-2011](../mathematics/fixed-map/native_short_closed_pulse_full_weak_spectral_law.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2003`, `BGS-TRACE-2006`, `BGS-TRACE-434` | None registered | 18 |
| [BGS-TRACE-2012](../mathematics/fixed-map/native_blind_interval_pointwise_relative.md) | proved | `BGS-TRACE-1934`, `BGS-TRACE-1964`, `BGS-TRACE-2002`, `BGS-TRACE-2007`, `BGS-TRACE-478`, `BGS-TRACE-483` | None registered | 1 |
| [BGS-TRACE-2013](../mathematics/fixed-map/fixed_phase_doublet_susceptibility.md) | proved | `BGS-FM-008`, `BGS-TRACE-1877`, `BGS-TRACE-2008`, `BGS-TRACE-364` | None registered | 0 |
| [BGS-TRACE-2014](../mathematics/fixed-map/optimal_positive_rank_multiplicity_susceptibility.md) | proved | `BGS-TRACE-2008` | None registered | 0 |
| [BGS-TRACE-2015](../mathematics/fixed-map/native_fixed_alphabet_polynomial_quantum_outlier_count.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-2001`, `BGS-TRACE-2005`, `BGS-TRACE-2010` | None registered | 1 |
| [BGS-TRACE-2016](../mathematics/fixed-map/native_sparse_caustic_rank_third_factorial_cayley_window.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1973`, `BGS-TRACE-1992`, `BGS-TRACE-1998`, `BGS-TRACE-2004`, `BGS-TRACE-2009` | None registered | 1 |
| [BGS-TRACE-2017](../mathematics/fixed-map/native_sparse_closed_window_scrambling_uniform_deterministic_completion.md) | proved | `BGS-TRACE-1398`, `BGS-TRACE-1917`, `BGS-TRACE-1932`, `BGS-TRACE-1967`, `BGS-TRACE-2005`, `BGS-TRACE-2010`, `BGS-TRACE-2015` | None registered | 0 |
| [BGS-TRACE-2018](../mathematics/fixed-map/native_fixed_threshold_spectral_thinning_and_inverse_obstructions.md) | proved | `BGS-FM-008`, `BGS-TRACE-1115`, `BGS-TRACE-2003`, `BGS-TRACE-2006`, `BGS-TRACE-2011`, `BGS-TRACE-434` | None registered | 2 |
| [BGS-TRACE-2019](../mathematics/fixed-map/native_reversible_memory_distributed_patch_signed_deletion.md) | proved | `BGS-TRACE-1911`, `BGS-TRACE-1964`, `BGS-TRACE-2002`, `BGS-TRACE-2007`, `BGS-TRACE-2012` | None registered | 1 |
| [BGS-TRACE-2020](../mathematics/fixed-map/native_parabola_sixth_rank_moment_cayley_window.md) | proved | `BGS-TRACE-2016` | None registered | 2 |
| [BGS-TRACE-2021](../mathematics/fixed-map/maximal_zero_prefix_four_clock_calibration_and_gap_obstruction.md) | proved | `BGS-FM-010`, `BGS-TRACE-2018`, `BGS-TRACE-364` | None registered | 0 |
| [BGS-TRACE-2022](../mathematics/fixed-map/native_reversible_memory_sparse_failure_locations.md) | proved | `BGS-TRACE-1964`, `BGS-TRACE-2002`, `BGS-TRACE-2007`, `BGS-TRACE-2019` | None registered | 0 |
| [BGS-TRACE-2023](../mathematics/fixed-map/native_fixed_alphabet_two_observer_density.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-1893`, `BGS-TRACE-1979`, `BGS-TRACE-2001` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-2024](../mathematics/fixed-map/native_jet_filtration_coupling_word_phase_diagram.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-993` | None registered | 3 |
| [BGS-TRACE-2025](../mathematics/fixed-map/native_marked_sine_fixed_aperture_clark_transport.md) | proved | `BGS-TRACE-017`, `BGS-TRACE-1004`, `BGS-TRACE-1884`, `BGS-TRACE-2011` | None registered | 7 |
| [BGS-TRACE-2026](../mathematics/fixed-map/native_subheisenberg_block_inertia_local_law.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2018` | None registered | 3 |
| [BGS-TRACE-2027](../mathematics/fixed-map/native_sparse_structural_packet_full_signed_factorial_transfer.md) | proved | `BGS-TRACE-001`, `BGS-TRACE-002`, `BGS-TRACE-003`, `BGS-TRACE-1132`, `BGS-TRACE-115`, `BGS-TRACE-116`, `BGS-TRACE-1249`, `BGS-TRACE-1921`, `BGS-TRACE-1950`, `BGS-TRACE-1962`, `BGS-TRACE-625`, `BGS-TRACE-768` | None registered | 1 |
| [BGS-TRACE-2028](../mathematics/fixed-map/native_fixed_cayley_marked_resolvents_and_pencil_ergodicity.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-1994`, `BGS-TRACE-2024`, `BGS-TRACE-993` | None registered | 0 |
| [BGS-TRACE-2029](../mathematics/fixed-map/native_seven_letter_exact_imprimitivity.md) | proved | `BGS-FM-001`, `BGS-FM-005`, `BGS-TRACE-2023` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-2030](../mathematics/fixed-map/native_block_global_factorial_crowding_alternative.md) | proved | `BGS-TRACE-002`, `BGS-TRACE-1914`, `BGS-TRACE-2011`, `BGS-TRACE-2026` | None registered | 1 |
| [BGS-TRACE-2031](../mathematics/fixed-map/native_prepared_opening_energy_calibration.md) | proved | `BGS-TRACE-1004`, `BGS-TRACE-2025`, `BGS-TRACE-981` | `EXT-ZS-2000` | 1 |
| [BGS-TRACE-2032](../mathematics/fixed-map/native_amenable_jet_strong_norm_limit.md) | proved | `BGS-FM-029`, `BGS-TRACE-2024` | None registered | 1 |
| [BGS-TRACE-2033](../mathematics/fixed-map/native_polylog_cross_block_all_spectrum_recovery.md) | proved | `BGS-TRACE-1914`, `BGS-TRACE-2011`, `BGS-TRACE-2026`, `BGS-TRACE-2030`, `BGS-TRACE-433` | None registered | 1 |
| [BGS-TRACE-2034](../mathematics/fixed-map/native_critical_jet_induced_symbol_strong_limit.md) | proved | `BGS-TRACE-106`, `BGS-TRACE-2024`, `BGS-TRACE-2032` | None registered | 0 |
| [BGS-TRACE-2035](../mathematics/fixed-map/native_short_clock_phase_krylov_spectral_recovery.md) | proved | `BGS-TRACE-1914`, `BGS-TRACE-2011`, `BGS-TRACE-2026`, `BGS-TRACE-2033`, `BGS-TRACE-433` | `EXT-TIKHOMIROV-2018-COVARIANCE` | 1 |
| [BGS-TRACE-2036](../mathematics/fixed-map/native_reversible_one_port_complex_resonance_law.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2025`, `BGS-TRACE-2031`, `BGS-TRACE-981` | `EXT-ZS-2000` | 5 |
| [BGS-TRACE-2037](../mathematics/fixed-map/native_seven_letter_third_observer_restoration.md) | proved | `BGS-FM-001`, `BGS-FM-005`, `BGS-FM-008`, `BGS-TRACE-2023`, `BGS-TRACE-2029` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2038](../mathematics/fixed-map/native_prepared_open_resonance_all_moment_anticrowding.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2025`, `BGS-TRACE-2036` | None registered | 1 |
| [BGS-TRACE-2039](../mathematics/fixed-map/native_short_record_polynomial_degree.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2035` | None registered | 0 |
| [BGS-TRACE-2040](../mathematics/fixed-map/native_all_degree_translation_group_rigidity.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1287`, `BGS-TRACE-1291`, `BGS-TRACE-659` | None registered | 9 |
| [BGS-TRACE-2041](../mathematics/fixed-map/native_broad_difference_phase_circulation_escape.md) | proved | `BGS-FM-008`, `BGS-TRACE-1801`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-1983`, `BGS-TRACE-939` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-2042](../mathematics/fixed-map/native_pressure_disk_open_resonance_universality.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2036`, `BGS-TRACE-2038`, `BGS-TRACE-632`, `BGS-TRACE-651`, `BGS-TRACE-981` | `EXT-ZS-2000` | 0 |
| [BGS-TRACE-2043](../mathematics/fixed-map/native_fixed_alphabet_adjacent_offset_quantum_gap.md) | proved | `BGS-FM-001`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-1979`, `BGS-TRACE-1999`, `BGS-TRACE-2000`, `BGS-TRACE-2001`, `BGS-TRACE-2005` | None registered | 6 |
| [BGS-TRACE-2044](../mathematics/fixed-map/native_unitarity_consistent_phase_completion_obstruction.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1894`, `BGS-TRACE-1921`, `BGS-TRACE-2027`, `BGS-TRACE-625`, `BGS-TRACE-651`, `BGS-TRACE-685` | None registered | 1 |
| [BGS-TRACE-2045](../mathematics/fixed-map/native_all_tower_joint_projective_charge_independence.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1295`, `BGS-TRACE-1474`, `BGS-TRACE-1475`, `BGS-TRACE-1743`, `BGS-TRACE-1793` | None registered | 3 |
| [BGS-TRACE-2046](../mathematics/fixed-map/native_adjacent_binary_polylog_closed_mark_design.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2003`, `BGS-TRACE-2006`, `BGS-TRACE-2011`, `BGS-TRACE-2043` | None registered | 6 |
| [BGS-TRACE-2047](../mathematics/fixed-map/native_classical_all_degree_total_character_uniform_gap.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-2005`, `BGS-TRACE-2040` | None registered | 5 |
| [BGS-TRACE-2048](../mathematics/fixed-map/native_exact_total_character_quantum_uniform_log_gap.md) | proved | `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1979`, `BGS-TRACE-2005`, `BGS-TRACE-2040`, `BGS-TRACE-2047` | None registered | 2 |
| [BGS-TRACE-2049](../mathematics/fixed-map/native_all_degree_quantum_exact_character_permutation_complement_gap.md) | proved | `BGS-TRACE-1262`, `BGS-TRACE-1287`, `BGS-TRACE-2040`, `BGS-TRACE-2047`, `BGS-TRACE-2048` | None registered | 20 |
| [BGS-TRACE-2050](../mathematics/fixed-map/native_all_tower_joint_full_secular_disjointness.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1474`, `BGS-TRACE-1475`, `BGS-TRACE-1743`, `BGS-TRACE-2045`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-2051](../mathematics/fixed-map/native_unavoidable_distinct_charge_heisenberg_near_resonances.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1474`, `BGS-TRACE-2045`, `BGS-TRACE-2050` | None registered | 0 |
| [BGS-TRACE-2052](../mathematics/fixed-map/native_mixed_tape_exact_character_uniform_quantum_gap.md) | proved | `BGS-TRACE-1964`, `BGS-TRACE-2040`, `BGS-TRACE-2041`, `BGS-TRACE-2049` | None registered | 6 |
| [BGS-TRACE-2053](../mathematics/fixed-map/native_one_axis_quantum_character_uniform_gap_and_logarithmic_bridge.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1287`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1967`, `BGS-TRACE-2003`, `BGS-TRACE-2040`, `BGS-TRACE-2046`, `BGS-TRACE-2047`, `BGS-TRACE-2049` | None registered | 16 |
| [BGS-TRACE-2054](../mathematics/fixed-map/native_bounded_cardinality_coherent_character_macro_pairing.md) | proved | `BGS-FM-001`, `BGS-FM-005`, `BGS-TRACE-2040`, `BGS-TRACE-2048`, `BGS-TRACE-2049` | None registered | 1 |
| [BGS-TRACE-2055](../mathematics/fixed-map/general_symplectic_torus_exact_character_gap.md) | proved | `BGS-TRACE-2040`, `BGS-TRACE-2047`, `BGS-TRACE-2049`, `BGS-TRACE-2054` | None registered | 0 |
| [BGS-TRACE-2056](../mathematics/fixed-map/native_adjacent_offset_constant_gap_and_quadratic_log_pulse.md) | proved | `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1999`, `BGS-TRACE-2005`, `BGS-TRACE-2011`, `BGS-TRACE-2043`, `BGS-TRACE-2046`, `BGS-TRACE-2049`, `BGS-TRACE-2053` | None registered | 3 |
| [BGS-TRACE-2057](../mathematics/fixed-map/native_full_character_history_signed_autocorrelation.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-1983`, `BGS-TRACE-2041`, `BGS-TRACE-2049`, `BGS-TRACE-2052`, `BGS-TRACE-2053` | None registered | 10 |
| [BGS-TRACE-2058](../mathematics/fixed-map/native_mixed_one_axis_character_gap_candidate.md) | proved | `BGS-FM-001`, `BGS-TRACE-1177`, `BGS-TRACE-2040`, `BGS-TRACE-2049`, `BGS-TRACE-2052`, `BGS-TRACE-2053` | None registered | 2 |
| [BGS-TRACE-2059](../mathematics/fixed-map/native_fixed_integer_weight_one_axis_gap_candidate.md) | proved | `BGS-TRACE-1999`, `BGS-TRACE-2049`, `BGS-TRACE-2052`, `BGS-TRACE-2053`, `BGS-TRACE-2058` | None registered | 4 |
| [BGS-TRACE-2060](../mathematics/fixed-map/native_full_vector_closed_history_logarithmic_design.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2049`, `BGS-TRACE-2053` | None registered | 1 |
| [BGS-TRACE-2061](../mathematics/fixed-map/native_coupled_autocorrelation_superplanck_obstruction.md) | proved | `BGS-TRACE-1347`, `BGS-TRACE-1511`, `BGS-TRACE-1946`, `BGS-TRACE-2044`, `BGS-TRACE-2049`, `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-2058`, `BGS-TRACE-2059`, `BGS-TRACE-651` | None registered | 5 |
| [BGS-TRACE-2062](../mathematics/fixed-map/native_full_padic_trace_divided_power_obstruction.md) | proved | `BGS-FM-001`, `BGS-TRACE-1458`, `BGS-TRACE-1778`, `BGS-TRACE-1779`, `BGS-TRACE-1973`, `BGS-TRACE-1977`, `BGS-TRACE-1998`, `BGS-TRACE-2061` | None registered | 0 |
| [BGS-TRACE-2063](../mathematics/fixed-map/native_dense_temporal_repetition_signed_deletion.md) | proved | `BGS-TRACE-1893`, `BGS-TRACE-1909`, `BGS-TRACE-1934`, `BGS-TRACE-1949`, `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-2059`, `BGS-TRACE-2061` | None registered | 3 |
| [BGS-TRACE-2064](../mathematics/fixed-map/native_complete_clean_force_signed_cancellation.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-476`, `BGS-TRACE-484`, `BGS-TRACE-485` | None registered | 17 |
| [BGS-TRACE-2065](../mathematics/fixed-map/native_regular_action_extensive_prouhet_phase_resonance.md) | proved | `BGS-FM-008`, `BGS-TRACE-1295`, `BGS-TRACE-1354`, `BGS-TRACE-1359`, `BGS-TRACE-1370`, `BGS-TRACE-1374`, `BGS-TRACE-1439`, `BGS-TRACE-1453`, `BGS-TRACE-1457` | None registered | 0 |
| [BGS-TRACE-2066](../mathematics/fixed-map/native_imprimitive_force_profile_complete_deletion.md) | proved | `BGS-TRACE-2057`, `BGS-TRACE-2063`, `BGS-TRACE-2064`, `BGS-TRACE-476`, `BGS-TRACE-484`, `BGS-TRACE-485` | None registered | 11 |
| [BGS-TRACE-2067](../mathematics/fixed-map/fixed_shape_sharp_half_prefix_reconstruction.md) | proved | `BGS-FM-008` | None registered | 2 |
| [BGS-TRACE-2068](../mathematics/fixed-map/native_random_vector_cmv_early_gaussian_and_terminal_entropy.md) | proved | `BGS-FM-008`, `BGS-FM-013`, `BGS-TRACE-2067` | None registered | 5 |
| [BGS-TRACE-2069](../mathematics/fixed-map/deterministic_inverse_exponential_diffuse_rotation_orbit_gap.md) | proved | `BGS-FM-008`, `BGS-TRACE-2068` | `EXT-CHHAIBI-NAJNUDEL-2026-CIRCULAR-GMC` | 1 |
| [BGS-TRACE-2070](../mathematics/fixed-map/deterministic_reciprocal_gamma_diffuse_rigidity_all_shapes.md) | proved | `BGS-TRACE-2068`, `BGS-TRACE-2069` | `EXT-BERTACCO-2023-SUBCRITICAL-GMC`, `EXT-CHHAIBI-NAJNUDEL-2026-CIRCULAR-GMC` | 0 |
| [BGS-TRACE-2071](../mathematics/fixed-map/inverse_secular_alternating_blocks_and_sharp_renyi.md) | proved | `BGS-FM-008`, `BGS-FM-013`, `BGS-TRACE-2068` | None registered | 5 |
| [BGS-TRACE-2072](../mathematics/fixed-map/odd_secular_inverse_coordinate_diffeomorphism.md) | proved | `BGS-FM-008`, `BGS-TRACE-2071` | None registered | 0 |
| [BGS-TRACE-2073](../mathematics/fixed-map/registration_trace_2073.md) | proved | `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-2059`, `BGS-TRACE-2063`, `BGS-TRACE-2064`, `BGS-TRACE-2066` | None registered | 3 |
| [BGS-TRACE-2074](../mathematics/fixed-map/registration_trace_2074.md) | proved | `BGS-TRACE-2049`, `BGS-TRACE-2057` | None registered | 1 |
| [BGS-TRACE-2075](../mathematics/fixed-map/registration_trace_2075.md) | proved | `BGS-TRACE-2071` | None registered | 0 |
| [BGS-TRACE-2076](../mathematics/fixed-map/registration_trace_2076.md) | proved | `BGS-FM-008`, `BGS-TRACE-1115` | None registered | 2 |
| [BGS-TRACE-2077](../mathematics/fixed-map/registration_trace_2077.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2053` | None registered | 1 |
| [BGS-TRACE-2078](../mathematics/fixed-map/registration_trace_2078.md) | proved | `BGS-FM-008`, `BGS-FM-013`, `BGS-TRACE-2068` | None registered | 0 |
| [BGS-TRACE-2079](../mathematics/fixed-map/registration_trace_2079.md) | proved | `BGS-TRACE-1287`, `BGS-TRACE-2040`, `BGS-TRACE-2047`, `BGS-TRACE-2049` | None registered | 0 |
| [BGS-TRACE-2080](../mathematics/fixed-map/registration_trace_2080.md) | proved | `BGS-TRACE-2053`, `BGS-TRACE-2064`, `BGS-TRACE-2073` | None registered | 2 |
| [BGS-TRACE-2081](../mathematics/fixed-map/registration_trace_2081.md) | proved | `BGS-TRACE-2064`, `BGS-TRACE-2073` | None registered | 0 |
| [BGS-TRACE-2082](../mathematics/fixed-map/registration_trace_2082.md) | proved | `BGS-TRACE-2059`, `BGS-TRACE-2064`, `BGS-TRACE-2080` | None registered | 0 |
| [BGS-TRACE-2083](../mathematics/fixed-map/registration_trace_2083.md) | proved | `BGS-FM-021`, `BGS-TRACE-2064`, `BGS-TRACE-473` | None registered | 2 |
| [BGS-TRACE-2084](../mathematics/fixed-map/registration_trace_2084.md) | proved | `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-557` | None registered | 1 |
| [BGS-TRACE-2085](../mathematics/fixed-map/registration_trace_2085.md) | proved | `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-2084`, `BGS-TRACE-557` | None registered | 0 |
| [BGS-TRACE-2086](../mathematics/fixed-map/registration_trace_2086.md) | proved | `BGS-TRACE-1784` | `EXT-BOURGADE-SODIN-ZEITOUNI-2026-EXCESS`, `EXT-BUFETOV-2019-EXCESS` | 1 |
| [BGS-TRACE-2087](../mathematics/fixed-map/registration_trace_2087.md) | proved | `BGS-FM-008`, `BGS-TRACE-2025`, `BGS-TRACE-2076` | None registered | 3 |
| [BGS-TRACE-2088](../mathematics/fixed-map/registration_trace_2088.md) | proved | `BGS-TRACE-2087` | None registered | 2 |
| [BGS-TRACE-2089](../mathematics/fixed-map/registration_trace_2089.md) | proved | `BGS-FM-021`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-2083`, `BGS-TRACE-473` | None registered | 0 |
| [BGS-TRACE-2090](../mathematics/fixed-map/registration_trace_2090.md) | proved | `BGS-FM-021`, `BGS-TRACE-2053`, `BGS-TRACE-2057`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-473`, `BGS-TRACE-557` | None registered | 1 |
| [BGS-TRACE-2091](../mathematics/fixed-map/registration_trace_2091.md) | proved | `BGS-FM-021`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-2080`, `BGS-TRACE-473`, `BGS-TRACE-476` | None registered | 1 |
| [BGS-TRACE-2092](../mathematics/fixed-map/registration_trace_2092.md) | proved | `BGS-TRACE-2087`, `BGS-TRACE-2088`, `BGS-TRACE-807` | None registered | 6 |
| [BGS-TRACE-2093](../mathematics/fixed-map/registration_trace_2093.md) | proved | `BGS-TRACE-2087`, `BGS-TRACE-2088` | None registered | 1 |
| [BGS-TRACE-2094](../mathematics/fixed-map/registration_trace_2094.md) | proved | `BGS-FM-008`, `BGS-TRACE-2076`, `BGS-TRACE-651` | None registered | 1 |
| [BGS-TRACE-2095](../mathematics/fixed-map/registration_trace_2095.md) | proved | `BGS-TRACE-2086` | None registered | 0 |
| [BGS-TRACE-2096](../mathematics/fixed-map/registration_trace_2096.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-1287`, `BGS-TRACE-2049`, `BGS-TRACE-2057`, `BGS-TRACE-2074` | None registered | 0 |
| [BGS-TRACE-2097](../mathematics/fixed-map/registration_trace_2097.md) | proved | `BGS-TRACE-2092`, `BGS-TRACE-2093`, `BGS-TRACE-834` | None registered | 0 |
| [BGS-TRACE-2098](../mathematics/fixed-map/registration_trace_2098.md) | proved | `BGS-FM-001`, `BGS-TRACE-2091` | None registered | 0 |
| [BGS-TRACE-2099](../mathematics/fixed-map/registration_trace_2099.md) | proved | `BGS-FM-021`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-473` | None registered | 2 |
| [BGS-TRACE-2100](../mathematics/fixed-map/registration_trace_2100.md) | proved | `BGS-FM-021`, `BGS-TRACE-2064`, `BGS-TRACE-2083`, `BGS-TRACE-2099`, `BGS-TRACE-473`, `BGS-TRACE-484` | None registered | 0 |
| [BGS-TRACE-2101](../mathematics/fixed-map/registration_trace_2101.md) | proved | `BGS-TRACE-2063`, `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-2073`, `BGS-TRACE-2090` | None registered | 0 |
| [BGS-TRACE-2102](../mathematics/fixed-map/registration_trace_2102.md) | proved | `BGS-FM-008` | None registered | 0 |
| [BGS-TRACE-2103](../mathematics/fixed-map/registration_trace_2103.md) | proved | `BGS-TRACE-1939`, `BGS-TRACE-2049`, `BGS-TRACE-2053`, `BGS-TRACE-2064`, `BGS-TRACE-557` | None registered | 0 |
| [BGS-TRACE-2104](../mathematics/fixed-map/registration_trace_2104.md) | proved | `BGS-FM-001`, `BGS-TRACE-1967`, `BGS-TRACE-2049`, `BGS-TRACE-2053`, `BGS-TRACE-2060`, `BGS-TRACE-2077` | None registered | 0 |
| [BGS-TRACE-2105](../mathematics/fixed-map/registration_trace_2105.md) | proved | `BGS-TRACE-2064`, `BGS-TRACE-478`, `BGS-TRACE-495` | None registered | 1 |
| [BGS-TRACE-2106](../mathematics/fixed-map/registration_trace_2106.md) | proved | `BGS-FM-021` | None registered | 1 |
| [BGS-TRACE-2107](../mathematics/fixed-map/registration_trace_2107.md) | proved | `BGS-TRACE-2064`, `BGS-TRACE-2066`, `BGS-TRACE-478`, `BGS-TRACE-495` | None registered | 3 |
| [BGS-TRACE-2108](../mathematics/fixed-map/registration_trace_2108.md) | proved | `BGS-TRACE-2107`, `BGS-TRACE-478`, `BGS-TRACE-495` | None registered | 0 |
| [BGS-TRACE-2109](../mathematics/fixed-map/registration_trace_2109.md) | proved | `BGS-FM-021`, `BGS-TRACE-2099` | None registered | 2 |
| [BGS-TRACE-2110](../mathematics/fixed-map/registration_trace_2110.md) | proved | `BGS-TRACE-2066`, `BGS-TRACE-2105`, `BGS-TRACE-484` | None registered | 0 |
| [BGS-TRACE-2111](../mathematics/fixed-map/registration_trace_2111.md) | proved | `BGS-FM-008`, `BGS-TRACE-1354`, `BGS-TRACE-1474`, `BGS-TRACE-2066` | None registered | 0 |
| [BGS-TRACE-2112](../mathematics/fixed-map/registration_trace_2112.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-2106` | None registered | 0 |
| [BGS-TRACE-2113](../mathematics/fixed-map/registration_trace_2113.md) | proved | `BGS-TRACE-1064`, `BGS-TRACE-1121` | None registered | 2 |
| [BGS-TRACE-2114](../mathematics/fixed-map/registration_trace_2114.md) | proved | `BGS-TRACE-1506`, `BGS-TRACE-1509`, `BGS-TRACE-2107`, `BGS-TRACE-2113` | None registered | 3 |
| [BGS-TRACE-2115](../mathematics/fixed-map/registration_trace_2115.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1212`, `BGS-TRACE-1217`, `BGS-TRACE-1221`, `BGS-TRACE-1249` | None registered | 3 |
| [BGS-TRACE-2116](../mathematics/fixed-map/registration_trace_2116.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1253`, `BGS-TRACE-1297`, `BGS-TRACE-1303`, `BGS-TRACE-1308`, `BGS-TRACE-1429` | None registered | 2 |
| [BGS-TRACE-2117](../mathematics/fixed-map/registration_trace_2117.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1297`, `BGS-TRACE-1303`, `BGS-TRACE-2116` | None registered | 1 |
| [BGS-TRACE-2118](../mathematics/fixed-map/registration_trace_2118.md) | proved | `BGS-TRACE-1506`, `BGS-TRACE-1509`, `BGS-TRACE-1535`, `BGS-TRACE-2113`, `BGS-TRACE-2114` | None registered | 0 |
| [BGS-TRACE-2119](../mathematics/fixed-map/registration_trace_2119.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-2120](../mathematics/fixed-map/registration_trace_2120.md) | proved | `BGS-TRACE-1254`, `BGS-TRACE-1255`, `BGS-TRACE-2107`, `BGS-TRACE-2114` | None registered | 3 |
| [BGS-TRACE-2121](../mathematics/fixed-map/registration_trace_2121.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1254`, `BGS-TRACE-1255`, `BGS-TRACE-1307`, `BGS-TRACE-1313`, `BGS-TRACE-2120` | None registered | 6 |
| [BGS-TRACE-2122](../mathematics/fixed-map/registration_trace_2122.md) | proved | `BGS-TRACE-2121` | None registered | 9 |
| [BGS-TRACE-2123](../mathematics/fixed-map/registration_trace_2123.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1522`, `BGS-TRACE-2122` | None registered | 4 |
| [BGS-TRACE-2124](../mathematics/fixed-map/registration_trace_2124.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1297`, `BGS-TRACE-1308`, `BGS-TRACE-2116`, `BGS-TRACE-2117`, `BGS-TRACE-2120`, `BGS-TRACE-2121`, `BGS-TRACE-2122`, `BGS-TRACE-2123` | None registered | 9 |
| [BGS-TRACE-2125](../mathematics/fixed-map/registration_trace_2125.md) | proved | `BGS-TRACE-2114`, `BGS-TRACE-2120`, `BGS-TRACE-2121`, `BGS-TRACE-2122`, `BGS-TRACE-2123` | None registered | 0 |
| [BGS-TRACE-2126](../mathematics/fixed-map/registration_trace_2126.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1308`, `BGS-TRACE-1878`, `BGS-TRACE-2122`, `BGS-TRACE-2124` | None registered | 3 |
| [BGS-TRACE-2127](../mathematics/fixed-map/registration_trace_2127.md) | proved | `BGS-TRACE-2123`, `BGS-TRACE-2126` | None registered | 0 |
| [BGS-TRACE-2128](../mathematics/fixed-map/registration_trace_2128.md) | proved | None registered | None registered | 1 |
| [BGS-TRACE-2129](../mathematics/fixed-map/registration_trace_2129.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1290` | None registered | 3 |
| [BGS-TRACE-2130](../mathematics/fixed-map/registration_trace_2130.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1212`, `BGS-TRACE-1217`, `BGS-TRACE-1221`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1256`, `BGS-TRACE-1521`, `BGS-TRACE-2115`, `BGS-TRACE-552`, `BGS-TRACE-625`, `BGS-TRACE-765` | None registered | 12 |
| [BGS-TRACE-2131](../mathematics/fixed-map/registration_trace_2131.md) | proved | `BGS-TRACE-1253` | None registered | 2 |
| [BGS-TRACE-2132](../mathematics/fixed-map/registration_trace_2132.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1296`, `BGS-TRACE-1297`, `BGS-TRACE-1308`, `BGS-TRACE-1878`, `BGS-TRACE-2121`, `BGS-TRACE-2122`, `BGS-TRACE-2124`, `BGS-TRACE-2129` | `EXT-ETINGOF-2026-COMPACT`, `EXT-MILNE-2018-REDUCTIVE` | 12 |
| [BGS-TRACE-2133](../mathematics/fixed-map/registration_trace_2133.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1270`, `BGS-TRACE-1425`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-2130`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022` | 9 |
| [BGS-TRACE-2134](../mathematics/fixed-map/registration_trace_2134.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1521`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-625`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-2135](../mathematics/fixed-map/registration_trace_2135.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1308`, `BGS-TRACE-2122`, `BGS-TRACE-2124`, `BGS-TRACE-2132` | `EXT-BECKER-MOSHEIFF-2018-PERMUTATIONS` | 4 |
| [BGS-TRACE-2136](../mathematics/fixed-map/registration_trace_2136.md) | proved | `BGS-TRACE-2135` | None registered | 2 |
| [BGS-TRACE-2137](../mathematics/fixed-map/registration_trace_2137.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2134`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022`, `EXT-MANE-1981`, `EXT-PP-1990`, `EXT-RUELLE-1978` | 5 |
| [BGS-TRACE-2138](../mathematics/fixed-map/registration_trace_2138.md) | proved | `BGS-TRACE-2128`, `BGS-TRACE-2129`, `BGS-TRACE-2132` | `EXT-ETINGOF-2026-COMPACT` | 0 |
| [BGS-TRACE-2139](../mathematics/fixed-map/registration_trace_2139.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1212`, `BGS-TRACE-1213`, `BGS-TRACE-1214`, `BGS-TRACE-1217`, `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-2115`, `BGS-TRACE-2130`, `BGS-TRACE-2133` | `EXT-DJN-2022` | 4 |
| [BGS-TRACE-2140](../mathematics/fixed-map/registration_trace_2140.md) | proved | `BGS-TRACE-2122`, `BGS-TRACE-2124`, `BGS-TRACE-2136` | None registered | 3 |
| [BGS-TRACE-2141](../mathematics/fixed-map/registration_trace_2141.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2137`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022` | 5 |
| [BGS-TRACE-2142](../mathematics/fixed-map/registration_trace_2142.md) | proved | `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2137`, `BGS-TRACE-2141`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022` | 4 |
| [BGS-TRACE-2143](../mathematics/fixed-map/registration_trace_2143.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1212`, `BGS-TRACE-1217`, `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-2115`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2137`, `BGS-TRACE-2139` | `EXT-DJN-2022` | 0 |
| [BGS-TRACE-2144](../mathematics/fixed-map/registration_trace_2144.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1521`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2137`, `BGS-TRACE-2141`, `BGS-TRACE-2142`, `BGS-TRACE-625`, `BGS-TRACE-765` | None registered | 3 |
| [BGS-TRACE-2145](../mathematics/fixed-map/registration_trace_2145.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2139`, `BGS-TRACE-2141`, `BGS-TRACE-2142`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022` | 2 |
| [BGS-TRACE-2146](../mathematics/fixed-map/registration_trace_2146.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1290`, `BGS-TRACE-1297`, `BGS-TRACE-1308`, `BGS-TRACE-2122`, `BGS-TRACE-2124`, `BGS-TRACE-2129`, `BGS-TRACE-2131`, `BGS-TRACE-2132` | None registered | 2 |
| [BGS-TRACE-2147](../mathematics/fixed-map/registration_trace_2147.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1257`, `BGS-TRACE-1522`, `BGS-TRACE-2131`, `BGS-TRACE-2146` | None registered | 1 |
| [BGS-TRACE-2148](../mathematics/fixed-map/registration_trace_2148.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1257`, `BGS-TRACE-1290`, `BGS-TRACE-1309`, `BGS-TRACE-1522`, `BGS-TRACE-2121`, `BGS-TRACE-2122`, `BGS-TRACE-2124`, `BGS-TRACE-2132`, `BGS-TRACE-2146`, `BGS-TRACE-2147` | None registered | 4 |
| [BGS-TRACE-2149](../mathematics/fixed-map/registration_trace_2149.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2139`, `BGS-TRACE-2141`, `BGS-TRACE-2142`, `BGS-TRACE-2144`, `BGS-TRACE-2145`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022` | 1 |
| [BGS-TRACE-2150](../mathematics/fixed-map/registration_trace_2150.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1253`, `BGS-TRACE-1308`, `BGS-TRACE-1878`, `BGS-TRACE-2126` | None registered | 3 |
| [BGS-TRACE-2151](../mathematics/fixed-map/registration_trace_2151.md) | proved | `BGS-TRACE-2135`, `BGS-TRACE-2136`, `BGS-TRACE-2140`, `BGS-TRACE-2150` | None registered | 2 |
| [BGS-TRACE-2152](../mathematics/fixed-map/registration_trace_2152.md) | proved | `BGS-TRACE-2135`, `BGS-TRACE-2140`, `BGS-TRACE-2151` | `EXT-CP-2014` | 1 |
| [BGS-TRACE-2153](../mathematics/fixed-map/registration_trace_2153.md) | proved | `BGS-TRACE-2123`, `BGS-TRACE-2135`, `BGS-TRACE-2140`, `BGS-TRACE-2151`, `BGS-TRACE-2152` | None registered | 0 |
| [BGS-TRACE-2154](../mathematics/fixed-map/registration_trace_2154.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1308`, `BGS-TRACE-2126`, `BGS-TRACE-2150` | None registered | 5 |
| [BGS-TRACE-2155](../mathematics/fixed-map/registration_trace_2155.md) | proved | `BGS-TRACE-2150`, `BGS-TRACE-2154` | `EXT-HLW-2006` | 0 |
| [BGS-TRACE-2156](../mathematics/fixed-map/registration_trace_2156.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1521`, `BGS-TRACE-1863`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2137`, `BGS-TRACE-2144` | None registered | 6 |
| [BGS-TRACE-2157](../mathematics/fixed-map/registration_trace_2157.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1257`, `BGS-TRACE-1290`, `BGS-TRACE-2132`, `BGS-TRACE-2148`, `BGS-TRACE-530`, `BGS-TRACE-537`, `BGS-TRACE-652`, `BGS-TRACE-655` | `EXT-BPR-QE` | 4 |
| [BGS-TRACE-2158](../mathematics/fixed-map/registration_trace_2158.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1430`, `BGS-TRACE-1431`, `BGS-TRACE-1521`, `BGS-TRACE-1958`, `BGS-TRACE-2130`, `BGS-TRACE-2133`, `BGS-TRACE-2139`, `BGS-TRACE-2141`, `BGS-TRACE-2142`, `BGS-TRACE-2144`, `BGS-TRACE-2145`, `BGS-TRACE-2149`, `BGS-TRACE-625`, `BGS-TRACE-765` | `EXT-DJN-2022` | 0 |
| [BGS-TRACE-2159](../mathematics/fixed-map/registration_trace_2159.md) | proved | `BGS-TRACE-1134`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2156` | None registered | 11 |
| [BGS-TRACE-2160](../mathematics/fixed-map/registration_trace_2160.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2159`, `BGS-TRACE-632` | None registered | 5 |
| [BGS-TRACE-2161](../mathematics/fixed-map/registration_trace_2161.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2156`, `BGS-TRACE-2159` | None registered | 0 |
| [BGS-TRACE-2162](../mathematics/fixed-map/registration_trace_2162.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2156` | None registered | 4 |
| [BGS-TRACE-2163](../mathematics/fixed-map/registration_trace_2163.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2156`, `BGS-TRACE-2159`, `BGS-TRACE-2162` | None registered | 2 |
| [BGS-TRACE-2164](../mathematics/fixed-map/registration_trace_2164.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1257`, `BGS-TRACE-1290`, `BGS-TRACE-2132`, `BGS-TRACE-2148`, `BGS-TRACE-2157`, `BGS-TRACE-530`, `BGS-TRACE-537`, `BGS-TRACE-567` | `EXT-BPR-QE` | 3 |
| [BGS-TRACE-2165](../mathematics/fixed-map/registration_trace_2165.md) | proved | `BGS-TRACE-2132`, `BGS-TRACE-2148`, `BGS-TRACE-2157`, `BGS-TRACE-2164` | `EXT-ZHU-2004-BIRKHOFF` | 2 |
| [BGS-TRACE-2166](../mathematics/fixed-map/registration_trace_2166.md) | proved | `BGS-TRACE-1076`, `BGS-TRACE-1308`, `BGS-TRACE-2154` | `EXT-AUDENAERT-2007` | 3 |
| [BGS-TRACE-2167](../mathematics/fixed-map/registration_trace_2167.md) | proved | `BGS-TRACE-1308`, `BGS-TRACE-2154`, `BGS-TRACE-2166` | None registered | 2 |
| [BGS-TRACE-2168](../mathematics/fixed-map/registration_trace_2168.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2159`, `BGS-TRACE-2160`, `BGS-TRACE-632` | None registered | 4 |
| [BGS-TRACE-2169](../mathematics/fixed-map/registration_trace_2169.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2159`, `BGS-TRACE-2160`, `BGS-TRACE-2168`, `BGS-TRACE-632` | None registered | 3 |
| [BGS-TRACE-2170](../mathematics/fixed-map/registration_trace_2170.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2156`, `BGS-TRACE-2162`, `BGS-TRACE-2163` | `EXT-PP-1990-PRESSURE-DERIVATIVE`, `EXT-RUELLE-1976-GENERALIZED-ZETA` | 1 |
| [BGS-TRACE-2171](../mathematics/fixed-map/registration_trace_2171.md) | proved | `BGS-TRACE-009`, `BGS-TRACE-1249`, `BGS-TRACE-1290`, `BGS-TRACE-2132`, `BGS-TRACE-2157`, `BGS-TRACE-2164`, `BGS-TRACE-2165`, `BGS-TRACE-530`, `BGS-TRACE-537`, `BGS-TRACE-567` | `EXT-BPR-QE`, `EXT-RAINS-2003` | 1 |
| [BGS-TRACE-2172](../mathematics/fixed-map/registration_trace_2172.md) | proved | `BGS-TRACE-1308`, `BGS-TRACE-2154`, `BGS-TRACE-2166`, `BGS-TRACE-2167` | `EXT-JUNGE-XU-2007`, `EXT-KRS-2009` | 1 |
| [BGS-TRACE-2173](../mathematics/fixed-map/registration_trace_2173.md) | proved | `BGS-TRACE-1308`, `BGS-TRACE-2154`, `BGS-TRACE-2166`, `BGS-TRACE-2167`, `BGS-TRACE-2172` | None registered | 0 |
| [BGS-TRACE-2174](../mathematics/fixed-map/registration_trace_2174.md) | proved | `BGS-TRACE-2160`, `BGS-TRACE-2168` | None registered | 2 |
| [BGS-TRACE-2175](../mathematics/fixed-map/registration_trace_2175.md) | proved | `BGS-TRACE-2160`, `BGS-TRACE-2168`, `BGS-TRACE-2169`, `BGS-TRACE-2174`, `BGS-TRACE-2178`, `BGS-TRACE-632` | None registered | 1 |
| [BGS-TRACE-2176](../mathematics/fixed-map/registration_trace_2176.md) | proved | `BGS-TRACE-1862`, `BGS-TRACE-2156`, `BGS-TRACE-2159`, `BGS-TRACE-2162`, `BGS-TRACE-2163`, `BGS-TRACE-2170`, `BGS-TRACE-652` | None registered | 0 |
| [BGS-TRACE-2177](../mathematics/fixed-map/registration_trace_2177.md) | proved | `BGS-TRACE-1239`, `BGS-TRACE-1253`, `BGS-TRACE-2132`, `BGS-TRACE-2157`, `BGS-TRACE-2164`, `BGS-TRACE-2165`, `BGS-TRACE-2171` | `EXT-BPR-QE` | 0 |
| [BGS-TRACE-2178](../mathematics/fixed-map/registration_trace_2178.md) | proved | `BGS-TRACE-1958`, `BGS-TRACE-2159`, `BGS-TRACE-2160`, `BGS-TRACE-2168`, `BGS-TRACE-2174` | None registered | 2 |
| [BGS-TRACE-2179](../mathematics/fixed-map/registration_trace_2179.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1950`, `BGS-TRACE-1958` | `EXT-PP-1990` | 2 |
| [BGS-TRACE-2180](../mathematics/fixed-map/registration_trace_2180.md) | proved | `BGS-TRACE-1343`, `BGS-TRACE-1917`, `BGS-TRACE-1931`, `BGS-TRACE-1932`, `BGS-TRACE-1939`, `BGS-TRACE-2005`, `BGS-TRACE-2023` | `EXT-DEWITT-DOLGOPYAT-ZHANG-2026` | 2 |
| [BGS-TRACE-2181](../mathematics/fixed-map/registration_trace_2181.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-1970` | None registered | 3 |
| [BGS-TRACE-2182](../mathematics/fixed-map/registration_trace_2182.md) | proved | `BGS-TRACE-1587`, `BGS-TRACE-1880`, `BGS-TRACE-1885` | `EXT-HOLCOMB-VALKO-2015-OVERCROWDING`, `EXT-KATO-ANALYTIC-EIGENBRANCHES`, `EXT-PEMANTLE-PERES-2014-DPP-CONCENTRATION` | 2 |
| [BGS-TRACE-2183](../mathematics/fixed-map/registration_trace_2183.md) | proved | `BGS-TRACE-2169`, `BGS-TRACE-2175`, `BGS-TRACE-2178`, `BGS-TRACE-632` | None registered | 1 |
| [BGS-TRACE-2184](../mathematics/fixed-map/registration_trace_2184.md) | proved | `BGS-TRACE-1380` | `EXT-GREEN-TAO-2012-WEYL` | 2 |
| [BGS-TRACE-2185](../mathematics/fixed-map/registration_trace_2185.md) | proved | `BGS-TRACE-2159`, `BGS-TRACE-2179` | None registered | 0 |
| [BGS-TRACE-2186](../mathematics/fixed-map/registration_trace_2186.md) | proved | `BGS-TRACE-2159` | None registered | 1 |
| [BGS-TRACE-2187](../mathematics/fixed-map/registration_trace_2187.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-2049`, `BGS-TRACE-2056`, `BGS-TRACE-2180` | `EXT-CHUNG-2020-STATIONARY-SURFACE` | 1 |
| [BGS-TRACE-2188](../mathematics/fixed-map/registration_trace_2188.md) | proved | `BGS-TRACE-2182` | `EXT-BOBKOV-LEDOUX-2000-CONVEX-VARIANCE`, `EXT-BRASCAMP-LIEB-1976-VARIANCE`, `EXT-FORRESTER-WARNAAR-2008-SELBERG`, `EXT-VV-2017` | 2 |
| [BGS-TRACE-2189](../mathematics/fixed-map/registration_trace_2189.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-2181` | None registered | 2 |
| [BGS-TRACE-2190](../mathematics/fixed-map/registration_trace_2190.md) | proved | `BGS-TRACE-2181` | `EXT-RAVICHANDRAN-SRIVASTAVA-2019-MULTIPAVING` | 1 |
| [BGS-TRACE-2191](../mathematics/fixed-map/registration_trace_2191.md) | proved | `BGS-TRACE-1932`, `BGS-TRACE-2043`, `BGS-TRACE-2046`, `BGS-TRACE-2049`, `BGS-TRACE-2180` | None registered | 1 |
| [BGS-TRACE-2192](../mathematics/fixed-map/registration_trace_2192.md) | proved | `BGS-TRACE-2159`, `BGS-TRACE-2169` | None registered | 2 |
| [BGS-TRACE-2193](../mathematics/fixed-map/registration_trace_2193.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-2184` | `EXT-GREEN-TAO-2012-WEYL` | 0 |
| [BGS-TRACE-2194](../mathematics/fixed-map/registration_trace_2194.md) | proved | `BGS-TRACE-1380`, `BGS-TRACE-2184`, `BGS-TRACE-2190` | `EXT-RAVICHANDRAN-SRIVASTAVA-2019-MULTIPAVING` | 0 |
| [BGS-TRACE-2195](../mathematics/fixed-map/registration_trace_2195.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1950`, `BGS-TRACE-1958`, `BGS-TRACE-2179` | `EXT-PP-1990-STATIONARY-CLT` | 2 |
| [BGS-TRACE-2196](../mathematics/fixed-map/registration_trace_2196.md) | proved | `BGS-TRACE-2195` | None registered | 1 |
| [BGS-TRACE-2197](../mathematics/fixed-map/registration_trace_2197.md) | proved | `BGS-TRACE-2188` | `EXT-BOBKOV-LEDOUX-2000-CONVEX-VARIANCE` | 0 |
| [BGS-TRACE-2198](../mathematics/fixed-map/registration_trace_2198.md) | proved | `BGS-TRACE-2182`, `BGS-TRACE-2188` | `EXT-MILNOR-1964-BETTI` | 1 |
| [BGS-TRACE-2199](../mathematics/fixed-map/registration_trace_2199.md) | proved | `BGS-TRACE-1917`, `BGS-TRACE-1932`, `BGS-TRACE-2043`, `BGS-TRACE-2046`, `BGS-TRACE-2049`, `BGS-TRACE-2056`, `BGS-TRACE-2187` | None registered | 1 |
| [BGS-TRACE-2200](../mathematics/fixed-map/registration_trace_2200.md) | proved | `BGS-TRACE-2183`, `BGS-TRACE-2192`, `BGS-TRACE-632` | None registered | 0 |
| [BGS-TRACE-2201](../mathematics/fixed-map/registration_trace_2201.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2043`, `BGS-TRACE-2046`, `BGS-TRACE-2049`, `BGS-TRACE-2056`, `BGS-TRACE-2191` | None registered | 8 |
| [BGS-TRACE-2202](../mathematics/fixed-map/registration_trace_2202.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-782` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-2203](../mathematics/fixed-map/registration_trace_2203.md) | proved | `BGS-TRACE-1140`, `BGS-TRACE-1913`, `BGS-TRACE-1967`, `BGS-TRACE-2046`, `BGS-TRACE-2201` | None registered | 3 |
| [BGS-TRACE-2204](../mathematics/fixed-map/registration_trace_2204.md) | proved | `BGS-TRACE-1516`, `BGS-TRACE-2202`, `BGS-TRACE-456` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2205](../mathematics/fixed-map/registration_trace_2205.md) | proved | `BGS-TRACE-1986`, `BGS-TRACE-1988`, `BGS-TRACE-2000`, `BGS-TRACE-2199` | None registered | 0 |
| [BGS-TRACE-2206](../mathematics/fixed-map/registration_trace_2206.md) | proved | `BGS-TRACE-1387`, `BGS-TRACE-2198` | None registered | 1 |
| [BGS-TRACE-2207](../mathematics/fixed-map/registration_trace_2207.md) | proved | `BGS-TRACE-019`, `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-2159`, `BGS-TRACE-2192`, `BGS-TRACE-632` | `EXT-DLMF-BESSEL-ZEROS-PRODUCT` | 1 |
| [BGS-TRACE-2208](../mathematics/fixed-map/registration_trace_2208.md) | proved | `BGS-TRACE-2181`, `BGS-TRACE-2189` | None registered | 2 |
| [BGS-TRACE-2209](../mathematics/fixed-map/registration_trace_2209.md) | proved | `BGS-FM-008`, `BGS-TRACE-1387`, `BGS-TRACE-2208` | `EXT-POPESCU-2023` | 3 |
| [BGS-TRACE-2210](../mathematics/fixed-map/registration_trace_2210.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2011`, `BGS-TRACE-2201`, `BGS-TRACE-2202`, `BGS-TRACE-2203` | `EXT-COLLINS-SNIADY-2004-UNITARY-WG`, `EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION` | 5 |
| [BGS-TRACE-2211](../mathematics/fixed-map/registration_trace_2211.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1884`, `BGS-TRACE-2206` | None registered | 0 |
| [BGS-TRACE-2212](../mathematics/fixed-map/registration_trace_2212.md) | proved | `BGS-TRACE-1967`, `BGS-TRACE-2201`, `BGS-TRACE-2203` | `EXT-RAINS-1998-UNITARY-TRACE-LIS` | 0 |
| [BGS-TRACE-2213](../mathematics/fixed-map/registration_trace_2213.md) | proved | `BGS-TRACE-2207` | `EXT-DLMF-BESSEL-ZEROS-PRODUCT` | 0 |
| [BGS-TRACE-2214](../mathematics/fixed-map/registration_trace_2214.md) | proved | `BGS-TRACE-1219`, `BGS-TRACE-1232`, `BGS-TRACE-1962`, `BGS-TRACE-625`, `BGS-TRACE-632` | None registered | 2 |
| [BGS-TRACE-2215](../mathematics/fixed-map/registration_trace_2215.md) | proved | `BGS-TRACE-2195`, `BGS-TRACE-2196` | None registered | 0 |
| [BGS-TRACE-2216](../mathematics/fixed-map/registration_trace_2216.md) | proved | `BGS-TRACE-2186` | None registered | 0 |
| [BGS-TRACE-2217](../mathematics/fixed-map/registration_trace_2217.md) | proved | `BGS-FM-001`, `BGS-FM-008`, `BGS-TRACE-1387`, `BGS-TRACE-2209` | `EXT-POPESCU-2023` | 4 |
| [BGS-TRACE-2218](../mathematics/fixed-map/registration_trace_2218.md) | proved | `BGS-FM-013`, `BGS-TRACE-1932`, `BGS-TRACE-2043`, `BGS-TRACE-2189`, `BGS-TRACE-2208` | None registered | 12 |
| [BGS-TRACE-2219](../mathematics/fixed-map/registration_trace_2219.md) | proved | `BGS-TRACE-2214` | None registered | 1 |
| [BGS-TRACE-2220](../mathematics/fixed-map/registration_trace_2220.md) | proved | `BGS-TRACE-2201`, `BGS-TRACE-2210` | `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE`, `EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION` | 2 |
| [BGS-TRACE-2221](../mathematics/fixed-map/registration_trace_2221.md) | proved | `BGS-TRACE-2201`, `BGS-TRACE-2210` | `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE`, `EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION` | 2 |
| [BGS-TRACE-2222](../mathematics/fixed-map/registration_trace_2222.md) | proved | `BGS-TRACE-2220`, `BGS-TRACE-2221` | `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE`, `EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION` | 1 |
| [BGS-TRACE-2223](../mathematics/fixed-map/registration_trace_2223.md) | proved | `BGS-TRACE-1962`, `BGS-TRACE-2214`, `BGS-TRACE-625`, `BGS-TRACE-632`, `BGS-TRACE-802` | None registered | 3 |
| [BGS-TRACE-2224](../mathematics/fixed-map/registration_trace_2224.md) | proved | `BGS-TRACE-2219`, `BGS-TRACE-2223` | `EXT-BROUWER-CLOSED-BALL` | 2 |
| [BGS-TRACE-2225](../mathematics/fixed-map/registration_trace_2225.md) | proved | `BGS-FM-006`, `BGS-TRACE-1249`, `BGS-TRACE-1250`, `BGS-TRACE-1962`, `BGS-TRACE-2223`, `BGS-TRACE-2224`, `BGS-TRACE-625` | `EXT-BROUWER-CLOSED-BALL` | 5 |
| [BGS-TRACE-2226](../mathematics/fixed-map/registration_trace_2226.md) | proved | `BGS-TRACE-2217` | `EXT-KONTOYIANNIS-HARREMOES-JOHNSON-2005-POISSON-ENTROPY` | 2 |
| [BGS-TRACE-2227](../mathematics/fixed-map/registration_trace_2227.md) | proved | `BGS-TRACE-2226` | None registered | 0 |
| [BGS-TRACE-2228](../mathematics/fixed-map/registration_trace_2228.md) | proved | `BGS-TRACE-2225` | None registered | 0 |
| [BGS-TRACE-2229](../mathematics/fixed-map/registration_trace_2229.md) | proved | `BGS-TRACE-1970`, `BGS-TRACE-2201`, `BGS-TRACE-2210`, `BGS-TRACE-437` | `EXT-RAINS-2003` | 3 |
| [BGS-TRACE-2230](../mathematics/fixed-map/registration_trace_2230.md) | proved | `BGS-TRACE-2210`, `BGS-TRACE-2229` | None registered | 1 |
| [BGS-TRACE-2231](../mathematics/fixed-map/registration_trace_2231.md) | proved | `BGS-TRACE-2203`, `BGS-TRACE-2210`, `BGS-TRACE-2220`, `BGS-TRACE-2221`, `BGS-TRACE-2222` | None registered | 0 |
| [BGS-TRACE-2232](../mathematics/fixed-map/registration_trace_2232.md) | proved | `BGS-TRACE-2218` | None registered | 1 |
| [BGS-TRACE-2233](../mathematics/fixed-map/registration_trace_2233.md) | proved | `BGS-TRACE-2218` | None registered | 0 |
| [BGS-TRACE-2234](../mathematics/fixed-map/registration_trace_2234.md) | proved | `BGS-FM-007`, `BGS-TRACE-1294`, `BGS-TRACE-2011`, `BGS-TRACE-2201`, `BGS-TRACE-437` | None registered | 2 |
| [BGS-TRACE-2235](../mathematics/fixed-map/registration_trace_2235.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1250`, `BGS-TRACE-2223`, `BGS-TRACE-2224`, `BGS-TRACE-2225` | `EXT-BOWEN-1975-GIBBS-ANOSOV` | 5 |
| [BGS-TRACE-2236](../mathematics/fixed-map/registration_trace_2236.md) | proved | `BGS-FM-008`, `BGS-TRACE-1115`, `BGS-TRACE-1387`, `BGS-TRACE-2209`, `BGS-TRACE-2217` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-2237](../mathematics/fixed-map/registration_trace_2237.md) | proved | `BGS-FM-001`, `BGS-TRACE-2217`, `BGS-TRACE-2218`, `BGS-TRACE-2226` | None registered | 0 |
| [BGS-TRACE-2238](../mathematics/fixed-map/registration_trace_2238.md) | proved | `BGS-FM-008`, `BGS-TRACE-1115`, `BGS-TRACE-1387`, `BGS-TRACE-2236` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2239](../mathematics/fixed-map/registration_trace_2239.md) | proved | `BGS-TRACE-2229`, `BGS-TRACE-2234` | None registered | 1 |
| [BGS-TRACE-2240](../mathematics/fixed-map/registration_trace_2240.md) | proved | `BGS-TRACE-2234`, `BGS-TRACE-2239` | None registered | 0 |
| [BGS-TRACE-2241](../mathematics/fixed-map/registration_trace_2241.md) | proved | `BGS-TRACE-1294`, `BGS-TRACE-1970`, `BGS-TRACE-2201`, `BGS-TRACE-2229`, `BGS-TRACE-2230`, `BGS-TRACE-437` | `EXT-CS-2006` | 9 |
| [BGS-TRACE-2242](../mathematics/fixed-map/registration_trace_2242.md) | proved | `BGS-FM-006`, `BGS-TRACE-2225`, `BGS-TRACE-2235` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 3 |
| [BGS-TRACE-2243](../mathematics/fixed-map/registration_trace_2243.md) | proved | `BGS-FM-008`, `BGS-TRACE-2071` | None registered | 4 |
| [BGS-TRACE-2244](../mathematics/fixed-map/registration_trace_2244.md) | proved | `BGS-FM-007`, `BGS-TRACE-1594`, `BGS-TRACE-2236`, `BGS-TRACE-2241`, `BGS-TRACE-651` | None registered | 1 |
| [BGS-TRACE-2245](../mathematics/fixed-map/registration_trace_2245.md) | proved | `BGS-TRACE-1295`, `BGS-TRACE-1354`, `BGS-TRACE-1474`, `BGS-TRACE-1743`, `BGS-TRACE-2050`, `BGS-TRACE-2071`, `BGS-TRACE-382`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2246](../mathematics/fixed-map/registration_trace_2246.md) | proved | `BGS-FM-006`, `BGS-TRACE-1249`, `BGS-TRACE-1915`, `BGS-TRACE-2225`, `BGS-TRACE-2235`, `BGS-TRACE-2242`, `BGS-TRACE-625` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 2 |
| [BGS-TRACE-2247](../mathematics/fixed-map/registration_trace_2247.md) | proved | `BGS-FM-006`, `BGS-TRACE-1109` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-NONNENMACHER-2010` | 5 |
| [BGS-TRACE-2248](../mathematics/fixed-map/registration_trace_2248.md) | proved | `BGS-FM-007`, `BGS-TRACE-1594`, `BGS-TRACE-2241`, `BGS-TRACE-2244`, `BGS-TRACE-651` | None registered | 3 |
| [BGS-TRACE-2249](../mathematics/fixed-map/registration_trace_2249.md) | proved | `BGS-TRACE-1388`, `BGS-TRACE-2218`, `BGS-TRACE-2232` | None registered | 1 |
| [BGS-TRACE-2250](../mathematics/fixed-map/registration_trace_2250.md) | proved | `BGS-TRACE-2247` | None registered | 0 |
| [BGS-TRACE-2251](../mathematics/fixed-map/registration_trace_2251.md) | proved | `BGS-TRACE-1109`, `BGS-TRACE-1953`, `BGS-TRACE-416`, `BGS-TRACE-420`, `BGS-TRACE-428`, `BGS-TRACE-647` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 2 |
| [BGS-TRACE-2252](../mathematics/fixed-map/registration_trace_2252.md) | proved | `BGS-FM-006`, `BGS-TRACE-1132`, `BGS-TRACE-1249`, `BGS-TRACE-1488`, `BGS-TRACE-1521`, `BGS-TRACE-2235`, `BGS-TRACE-2242`, `BGS-TRACE-2246`, `BGS-TRACE-406`, `BGS-TRACE-625` | `EXT-ADLER-1996`, `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-KALININ-2011`, `EXT-PP-1990` | 2 |
| [BGS-TRACE-2253](../mathematics/fixed-map/registration_trace_2253.md) | proved | `BGS-TRACE-1880`, `BGS-TRACE-2243` | `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2254](../mathematics/fixed-map/registration_trace_2254.md) | proved | `BGS-TRACE-2241`, `BGS-TRACE-2248` | None registered | 3 |
| [BGS-TRACE-2255](../mathematics/fixed-map/registration_trace_2255.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1521`, `BGS-TRACE-2235`, `BGS-TRACE-2242`, `BGS-TRACE-2246`, `BGS-TRACE-2252`, `BGS-TRACE-625`, `BGS-TRACE-629` | `EXT-ADLER-1996`, `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-KALININ-2011`, `EXT-PP-1990` | 2 |
| [BGS-TRACE-2256](../mathematics/fixed-map/registration_trace_2256.md) | proved | `BGS-FM-007`, `BGS-TRACE-1481`, `BGS-TRACE-1967`, `BGS-TRACE-1980`, `BGS-TRACE-2251`, `BGS-TRACE-416` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-DLMM-1985-SMOOTH-LIVSIC`, `EXT-DLW-2007-S1-LIVSIC`, `EXT-PP-1990` | 4 |
| [BGS-TRACE-2257](../mathematics/fixed-map/registration_trace_2257.md) | proved | `BGS-TRACE-2243`, `BGS-TRACE-2253` | `EXT-AGL-2000-CYCLIC-FACTOR` | 1 |
| [BGS-TRACE-2258](../mathematics/fixed-map/registration_trace_2258.md) | proved | `BGS-TRACE-2241`, `BGS-TRACE-2248`, `BGS-TRACE-2254` | `EXT-SOSH-2000` | 1 |
| [BGS-TRACE-2259](../mathematics/fixed-map/registration_trace_2259.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1249`, `BGS-TRACE-1256`, `BGS-TRACE-2225`, `BGS-TRACE-2252`, `BGS-TRACE-2255`, `BGS-TRACE-625`, `BGS-TRACE-629`, `BGS-TRACE-765` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 1 |
| [BGS-TRACE-2260](../mathematics/fixed-map/registration_trace_2260.md) | proved | `BGS-FM-001`, `BGS-TRACE-017`, `BGS-TRACE-1481`, `BGS-TRACE-2256` | None registered | 3 |
| [BGS-TRACE-2261](../mathematics/fixed-map/registration_trace_2261.md) | proved | `BGS-FM-007`, `BGS-TRACE-1594`, `BGS-TRACE-2218`, `BGS-TRACE-2249`, `BGS-TRACE-2254`, `BGS-TRACE-2256` | `EXT-CS-2006`, `EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION` | 4 |
| [BGS-TRACE-2262](../mathematics/fixed-map/registration_trace_2262.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2071`, `BGS-TRACE-2243`, `BGS-TRACE-2253`, `BGS-TRACE-2257` | `EXT-SOSH-2000` | 3 |
| [BGS-TRACE-2263](../mathematics/fixed-map/registration_trace_2263.md) | proved | `BGS-TRACE-2009`, `BGS-TRACE-2258`, `BGS-TRACE-672`, `BGS-TRACE-786`, `BGS-TRACE-807` | None registered | 4 |
| [BGS-TRACE-2264](../mathematics/fixed-map/registration_trace_2264.md) | proved | `BGS-FM-016`, `BGS-TRACE-2251`, `BGS-TRACE-2254`, `BGS-TRACE-2256`, `BGS-TRACE-2261` | None registered | 4 |
| [BGS-TRACE-2265](../mathematics/fixed-map/registration_trace_2265.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1223`, `BGS-TRACE-1883`, `BGS-TRACE-2259` | None registered | 4 |
| [BGS-TRACE-2266](../mathematics/fixed-map/registration_trace_2266.md) | proved | `BGS-TRACE-2256`, `BGS-TRACE-2260`, `BGS-TRACE-411` | `EXT-DLMM-1985-SMOOTH-LIVSIC`, `EXT-DLW-2007-S1-LIVSIC` | 2 |
| [BGS-TRACE-2267](../mathematics/fixed-map/registration_trace_2267.md) | proved | `BGS-FM-001`, `BGS-TRACE-113`, `BGS-TRACE-2241`, `BGS-TRACE-2260`, `BGS-TRACE-2261` | None registered | 7 |
| [BGS-TRACE-2268](../mathematics/fixed-map/registration_trace_2268.md) | proved | `BGS-TRACE-1600`, `BGS-TRACE-2009`, `BGS-TRACE-2020`, `BGS-TRACE-2262`, `BGS-TRACE-2263`, `BGS-TRACE-786`, `BGS-TRACE-807`, `BGS-TRACE-825` | `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2269](../mathematics/fixed-map/registration_trace_2269.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1208`, `BGS-TRACE-1229`, `BGS-TRACE-1237`, `BGS-TRACE-1249`, `BGS-TRACE-1879`, `BGS-TRACE-2262`, `BGS-TRACE-2265` | None registered | 5 |
| [BGS-TRACE-2270](../mathematics/fixed-map/registration_trace_2270.md) | proved | `BGS-TRACE-1295`, `BGS-TRACE-1354`, `BGS-TRACE-1474`, `BGS-TRACE-2009`, `BGS-TRACE-2255`, `BGS-TRACE-2263`, `BGS-TRACE-826` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-2271](../mathematics/fixed-map/registration_trace_2271.md) | proved | `BGS-FM-016`, `BGS-TRACE-2061`, `BGS-TRACE-2241`, `BGS-TRACE-2264`, `BGS-TRACE-2266`, `BGS-TRACE-2267` | None registered | 0 |
| [BGS-TRACE-2272](../mathematics/fixed-map/registration_trace_2272.md) | proved | `BGS-TRACE-1096`, `BGS-TRACE-1108`, `BGS-TRACE-2247`, `BGS-TRACE-2264` | None registered | 2 |
| [BGS-TRACE-2273](../mathematics/fixed-map/registration_trace_2273.md) | proved | `BGS-TRACE-1784`, `BGS-TRACE-2266`, `BGS-TRACE-411` | `EXT-DLMM-1985-SMOOTH-LIVSIC`, `EXT-DLW-2007-S1-LIVSIC` | 0 |
| [BGS-TRACE-2274](../mathematics/fixed-map/registration_trace_2274.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-113`, `BGS-TRACE-2061`, `BGS-TRACE-2262`, `BGS-TRACE-2268`, `BGS-TRACE-2269` | None registered | 4 |
| [BGS-TRACE-2275](../mathematics/fixed-map/registration_trace_2275.md) | proved | `BGS-TRACE-1096`, `BGS-TRACE-1506`, `BGS-TRACE-2264`, `BGS-TRACE-2272` | None registered | 2 |
| [BGS-TRACE-2276](../mathematics/fixed-map/registration_trace_2276.md) | proved | `BGS-FM-011`, `BGS-TRACE-1219`, `BGS-TRACE-1474`, `BGS-TRACE-2270` | `EXT-ROY-2016` | 5 |
| [BGS-TRACE-2277](../mathematics/fixed-map/registration_trace_2277.md) | proved | `BGS-TRACE-1784`, `BGS-TRACE-1984`, `BGS-TRACE-2009`, `BGS-TRACE-2263`, `BGS-TRACE-672`, `BGS-TRACE-939` | None registered | 1 |
| [BGS-TRACE-2278](../mathematics/fixed-map/registration_trace_2278.md) | proved | `BGS-TRACE-1984`, `BGS-TRACE-1998`, `BGS-TRACE-2009`, `BGS-TRACE-2020`, `BGS-TRACE-2263`, `BGS-TRACE-2268`, `BGS-TRACE-786`, `BGS-TRACE-807` | None registered | 1 |
| [BGS-TRACE-2279](../mathematics/fixed-map/registration_trace_2279.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1237`, `BGS-TRACE-1249`, `BGS-TRACE-1879`, `BGS-TRACE-2269`, `BGS-TRACE-2274`, `BGS-TRACE-768` | None registered | 7 |
| [BGS-TRACE-2280](../mathematics/fixed-map/registration_trace_2280.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2269`, `BGS-TRACE-2272`, `BGS-TRACE-2274`, `BGS-TRACE-2275` | None registered | 3 |
| [BGS-TRACE-2281](../mathematics/fixed-map/registration_trace_2281.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-113`, `BGS-TRACE-1474`, `BGS-TRACE-1475`, `BGS-TRACE-2267`, `BGS-TRACE-2274`, `BGS-TRACE-2276` | None registered | 4 |
| [BGS-TRACE-2282](../mathematics/fixed-map/registration_trace_2282.md) | proved | `BGS-TRACE-2267`, `BGS-TRACE-2277`, `BGS-TRACE-2278`, `BGS-TRACE-508` | None registered | 2 |
| [BGS-TRACE-2283](../mathematics/fixed-map/registration_trace_2283.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2061`, `BGS-TRACE-2274`, `BGS-TRACE-2276` | None registered | 0 |
| [BGS-TRACE-2284](../mathematics/fixed-map/registration_trace_2284.md) | proved | `BGS-TRACE-1227`, `BGS-TRACE-1229`, `BGS-TRACE-1230`, `BGS-TRACE-1237`, `BGS-TRACE-1249`, `BGS-TRACE-1315`, `BGS-TRACE-1784`, `BGS-TRACE-2217`, `BGS-TRACE-2264`, `BGS-TRACE-2265`, `BGS-TRACE-2281`, `BGS-TRACE-632` | None registered | 3 |
| [BGS-TRACE-2285](../mathematics/fixed-map/registration_trace_2285.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1829`, `BGS-TRACE-2276`, `BGS-TRACE-2281`, `BGS-TRACE-2284` | `EXT-SOSHNIKOV-2000-FINITE-CUE-KERNEL` | 3 |
| [BGS-TRACE-2286](../mathematics/fixed-map/registration_trace_2286.md) | proved | `BGS-TRACE-1563`, `BGS-TRACE-1564`, `BGS-TRACE-2276`, `BGS-TRACE-2281`, `BGS-TRACE-2285`, `BGS-TRACE-795` | None registered | 2 |
| [BGS-TRACE-2287](../mathematics/fixed-map/registration_trace_2287.md) | proved | `BGS-TRACE-2282`, `BGS-TRACE-487`, `BGS-TRACE-508`, `BGS-TRACE-509` | None registered | 0 |
| [BGS-TRACE-2288](../mathematics/fixed-map/registration_trace_2288.md) | proved | `BGS-TRACE-2269`, `BGS-TRACE-2275`, `BGS-TRACE-2279`, `BGS-TRACE-2280` | None registered | 1 |
| [BGS-TRACE-2289](../mathematics/fixed-map/registration_trace_2289.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1548`, `BGS-TRACE-1844`, `BGS-TRACE-1846`, `BGS-TRACE-2286`, `BGS-TRACE-795` | None registered | 0 |
| [BGS-TRACE-2290](../mathematics/fixed-map/registration_trace_2290.md) | proved | `BGS-TRACE-1474`, `BGS-TRACE-2284` | None registered | 2 |
| [BGS-TRACE-2291](../mathematics/fixed-map/registration_trace_2291.md) | proved | `BGS-TRACE-1129`, `BGS-TRACE-113`, `BGS-TRACE-2279`, `BGS-TRACE-2280` | None registered | 0 |
| [BGS-TRACE-2292](../mathematics/fixed-map/registration_trace_2292.md) | proved | `BGS-TRACE-1223`, `BGS-TRACE-1237`, `BGS-TRACE-1243`, `BGS-TRACE-2265` | None registered | 2 |
| [BGS-TRACE-2293](../mathematics/fixed-map/registration_trace_2293.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1223`, `BGS-TRACE-1237`, `BGS-TRACE-2265`, `BGS-TRACE-2292` | None registered | 0 |
| [BGS-TRACE-2294](../mathematics/fixed-map/registration_trace_2294.md) | proved | `BGS-TRACE-1129`, `BGS-TRACE-2269`, `BGS-TRACE-2279`, `BGS-TRACE-2288` | None registered | 0 |
| [BGS-TRACE-2295](../mathematics/fixed-map/registration_trace_2295.md) | proved | `BGS-TRACE-1506`, `BGS-TRACE-2284`, `BGS-TRACE-2290` | None registered | 1 |
| [BGS-TRACE-2296](../mathematics/fixed-map/registration_trace_2296.md) | proved | `BGS-FM-011`, `BGS-TRACE-113`, `BGS-TRACE-1764`, `BGS-TRACE-2276` | `EXT-ROY-2016` | 0 |
| [BGS-TRACE-2297](../mathematics/fixed-map/registration_trace_2297.md) | proved | `BGS-TRACE-1137`, `BGS-TRACE-1221`, `BGS-TRACE-2292`, `BGS-TRACE-594`, `BGS-TRACE-599`, `BGS-TRACE-629`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-2298](../mathematics/fixed-map/registration_trace_2298.md) | proved | `BGS-TRACE-1137`, `BGS-TRACE-1221`, `BGS-TRACE-1237`, `BGS-TRACE-1249`, `BGS-TRACE-2297`, `BGS-TRACE-632` | None registered | 4 |
| [BGS-TRACE-2299](../mathematics/fixed-map/registration_trace_2299.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-2162`, `BGS-TRACE-2298`, `BGS-TRACE-599` | None registered | 3 |
| [BGS-TRACE-2300](../mathematics/fixed-map/registration_trace_2300.md) | proved | `BGS-TRACE-1137`, `BGS-TRACE-1784`, `BGS-TRACE-2297`, `BGS-TRACE-2298`, `BGS-TRACE-768` | None registered | 1 |
| [BGS-TRACE-2301](../mathematics/fixed-map/registration_trace_2301.md) | proved | `BGS-TRACE-1506`, `BGS-TRACE-1784`, `BGS-TRACE-2281`, `BGS-TRACE-2282`, `BGS-TRACE-2290`, `BGS-TRACE-2295` | None registered | 0 |
| [BGS-TRACE-2302](../mathematics/fixed-map/registration_trace_2302.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-2298`, `BGS-TRACE-2299`, `BGS-TRACE-599` | None registered | 1 |
| [BGS-TRACE-2303](../mathematics/fixed-map/registration_trace_2303.md) | proved | `BGS-TRACE-1258`, `BGS-TRACE-2299`, `BGS-TRACE-599`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-2304](../mathematics/fixed-map/registration_trace_2304.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1223`, `BGS-TRACE-1883`, `BGS-TRACE-2300` | None registered | 0 |
| [BGS-TRACE-2305](../mathematics/fixed-map/registration_trace_2305.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1212`, `BGS-TRACE-1231` | None registered | 6 |
| [BGS-TRACE-2306](../mathematics/fixed-map/registration_trace_2306.md) | proved | `BGS-TRACE-2243`, `BGS-TRACE-2305`, `BGS-TRACE-632` | None registered | 2 |
| [BGS-TRACE-2307](../mathematics/fixed-map/registration_trace_2307.md) | proved | `BGS-TRACE-1258`, `BGS-TRACE-2303`, `BGS-TRACE-765` | None registered | 6 |
| [BGS-TRACE-2308](../mathematics/fixed-map/registration_trace_2308.md) | proved | `BGS-TRACE-1231`, `BGS-TRACE-2305` | None registered | 2 |
| [BGS-TRACE-2309](../mathematics/fixed-map/registration_trace_2309.md) | proved | `BGS-TRACE-2305`, `BGS-TRACE-2306`, `BGS-TRACE-632` | None registered | 6 |
| [BGS-TRACE-2310](../mathematics/fixed-map/registration_trace_2310.md) | proved | `BGS-TRACE-1258`, `BGS-TRACE-2303`, `BGS-TRACE-2307` | None registered | 7 |
| [BGS-TRACE-2311](../mathematics/fixed-map/registration_trace_2311.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-2298`, `BGS-TRACE-2299`, `BGS-TRACE-2302` | None registered | 0 |
| [BGS-TRACE-2312](../mathematics/fixed-map/registration_trace_2312.md) | proved | `BGS-TRACE-1231`, `BGS-TRACE-2305`, `BGS-TRACE-2308` | None registered | 1 |
| [BGS-TRACE-2313](../mathematics/fixed-map/registration_trace_2313.md) | proved | `BGS-TRACE-1212`, `BGS-TRACE-2305`, `BGS-TRACE-632` | None registered | 0 |
| [BGS-TRACE-2314](../mathematics/fixed-map/registration_trace_2314.md) | proved | `BGS-TRACE-2307`, `BGS-TRACE-2310`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 2 |
| [BGS-TRACE-2315](../mathematics/fixed-map/registration_trace_2315.md) | proved | `BGS-TRACE-2307`, `BGS-TRACE-2310`, `BGS-TRACE-2314`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 9 |
| [BGS-TRACE-2316](../mathematics/fixed-map/registration_trace_2316.md) | proved | `BGS-TRACE-2310`, `BGS-TRACE-2315`, `BGS-TRACE-765` | None registered | 3 |
| [BGS-TRACE-2317](../mathematics/fixed-map/registration_trace_2317.md) | proved | `BGS-TRACE-1258`, `BGS-TRACE-2307`, `BGS-TRACE-2310` | None registered | 8 |
| [BGS-TRACE-2318](../mathematics/fixed-map/registration_trace_2318.md) | proved | `BGS-TRACE-2310`, `BGS-TRACE-2315`, `BGS-TRACE-2317`, `BGS-TRACE-765` | None registered | 4 |
| [BGS-TRACE-2319](../mathematics/fixed-map/registration_trace_2319.md) | proved | `BGS-TRACE-2315`, `BGS-TRACE-2316`, `BGS-TRACE-2318` | None registered | 5 |
| [BGS-TRACE-2320](../mathematics/fixed-map/registration_trace_2320.md) | proved | `BGS-TRACE-2310`, `BGS-TRACE-2315`, `BGS-TRACE-2316`, `BGS-TRACE-765` | None registered | 3 |
| [BGS-TRACE-2321](../mathematics/fixed-map/registration_trace_2321.md) | proved | `BGS-TRACE-2306`, `BGS-TRACE-2309`, `BGS-TRACE-2320`, `BGS-TRACE-632`, `BGS-TRACE-765` | None registered | 0 |
| [BGS-TRACE-2322](../mathematics/fixed-map/registration_trace_2322.md) | proved | `BGS-TRACE-2317`, `BGS-TRACE-2318`, `BGS-TRACE-2319`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 3 |
| [BGS-TRACE-2323](../mathematics/fixed-map/registration_trace_2323.md) | proved | `BGS-TRACE-2315`, `BGS-TRACE-2317`, `BGS-TRACE-2318`, `BGS-TRACE-2319` | None registered | 2 |
| [BGS-TRACE-2324](../mathematics/fixed-map/registration_trace_2324.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-2315`, `BGS-TRACE-2318`, `BGS-TRACE-2323` | None registered | 1 |
| [BGS-TRACE-2325](../mathematics/fixed-map/registration_trace_2325.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-2307`, `BGS-TRACE-2310`, `BGS-TRACE-2317` | None registered | 5 |
| [BGS-TRACE-2326](../mathematics/fixed-map/registration_trace_2326.md) | proved | `BGS-TRACE-2314`, `BGS-TRACE-2325`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 2 |
| [BGS-TRACE-2327](../mathematics/fixed-map/registration_trace_2327.md) | proved | `BGS-TRACE-2315`, `BGS-TRACE-2325`, `BGS-TRACE-2326`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 9 |
| [BGS-TRACE-2328](../mathematics/fixed-map/registration_trace_2328.md) | proved | `BGS-TRACE-2315`, `BGS-TRACE-2327`, `BGS-TRACE-765`, `BGS-TRACE-766` | None registered | 8 |
| [BGS-TRACE-2329](../mathematics/fixed-map/registration_trace_2329.md) | proved | `BGS-TRACE-2316`, `BGS-TRACE-2320`, `BGS-TRACE-2327`, `BGS-TRACE-2328` | None registered | 3 |
| [BGS-TRACE-2330](../mathematics/fixed-map/registration_trace_2330.md) | proved | `BGS-TRACE-2323`, `BGS-TRACE-2324`, `BGS-TRACE-2327`, `BGS-TRACE-2328`, `BGS-TRACE-2329` | None registered | 2 |
| [BGS-TRACE-2331](../mathematics/fixed-map/registration_trace_2331.md) | proved | `BGS-TRACE-2320`, `BGS-TRACE-2328`, `BGS-TRACE-2329` | None registered | 2 |
| [BGS-TRACE-2332](../mathematics/fixed-map/registration_trace_2332.md) | proved | `BGS-TRACE-2305`, `BGS-TRACE-2325`, `BGS-TRACE-2326`, `BGS-TRACE-2327`, `BGS-TRACE-632` | None registered | 0 |
| [BGS-TRACE-2333](../mathematics/fixed-map/registration_trace_2333.md) | proved | `BGS-TRACE-2307`, `BGS-TRACE-2317`, `BGS-TRACE-2325` | None registered | 5 |
| [BGS-TRACE-2334](../mathematics/fixed-map/registration_trace_2334.md) | proved | `BGS-TRACE-2317`, `BGS-TRACE-2325`, `BGS-TRACE-2333`, `BGS-TRACE-599` | None registered | 9 |
| [BGS-TRACE-2335](../mathematics/fixed-map/registration_trace_2335.md) | proved | `BGS-TRACE-1703`, `BGS-TRACE-2327`, `BGS-TRACE-2328`, `BGS-TRACE-2334`, `BGS-TRACE-765` | None registered | 5 |
| [BGS-TRACE-2336](../mathematics/fixed-map/registration_trace_2336.md) | proved | `BGS-TRACE-1703`, `BGS-TRACE-2333`, `BGS-TRACE-2334`, `BGS-TRACE-899` | None registered | 5 |
| [BGS-TRACE-2337](../mathematics/fixed-map/registration_trace_2337.md) | proved | `BGS-TRACE-2328`, `BGS-TRACE-2331`, `BGS-TRACE-2334`, `BGS-TRACE-2335`, `BGS-TRACE-765` | None registered | 2 |
| [BGS-TRACE-2338](../mathematics/fixed-map/registration_trace_2338.md) | proved | `BGS-TRACE-2317`, `BGS-TRACE-2327`, `BGS-TRACE-2328`, `BGS-TRACE-2335` | None registered | 2 |
| [BGS-TRACE-2339](../mathematics/fixed-map/registration_trace_2339.md) | proved | `BGS-TRACE-2328`, `BGS-TRACE-2334`, `BGS-TRACE-2337`, `BGS-TRACE-2338` | None registered | 1 |
| [BGS-TRACE-2340](../mathematics/fixed-map/registration_trace_2340.md) | proved | `BGS-TRACE-2315`, `BGS-TRACE-2317`, `BGS-TRACE-2322`, `BGS-TRACE-765` | None registered | 0 |
| [BGS-TRACE-2341](../mathematics/fixed-map/registration_trace_2341.md) | proved | `BGS-TRACE-2319`, `BGS-TRACE-2327`, `BGS-TRACE-2329`, `BGS-TRACE-2331` | None registered | 0 |
| [BGS-TRACE-2342](../mathematics/fixed-map/registration_trace_2342.md) | proved | `BGS-TRACE-2319`, `BGS-TRACE-2322`, `BGS-TRACE-2327`, `BGS-TRACE-2330` | None registered | 1 |
| [BGS-TRACE-2343](../mathematics/fixed-map/registration_trace_2343.md) | proved | `BGS-TRACE-2328`, `BGS-TRACE-2337`, `BGS-TRACE-2338`, `BGS-TRACE-2339` | None registered | 0 |
| [BGS-TRACE-2344](../mathematics/fixed-map/registration_trace_2344.md) | proved | `BGS-TRACE-2319`, `BGS-TRACE-2322`, `BGS-TRACE-2327`, `BGS-TRACE-2330`, `BGS-TRACE-2342` | None registered | 0 |
| [BGS-TRACE-2345](../mathematics/fixed-map/registration_trace_2345.md) | proved | `BGS-TRACE-1023`, `BGS-TRACE-2335` | None registered | 3 |
| [BGS-TRACE-2346](../mathematics/fixed-map/registration_trace_2346.md) | proved | `BGS-TRACE-1023`, `BGS-TRACE-2335`, `BGS-TRACE-2345` | None registered | 1 |
| [BGS-TRACE-2347](../mathematics/fixed-map/registration_trace_2347.md) | proved | `BGS-TRACE-089`, `BGS-TRACE-2345`, `BGS-TRACE-2346`, `BGS-TRACE-614` | None registered | 3 |
| [BGS-TRACE-2348](../mathematics/fixed-map/registration_trace_2348.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1998`, `BGS-TRACE-993` | None registered | 2 |
| [BGS-TRACE-2349](../mathematics/fixed-map/registration_trace_2349.md) | proved | `BGS-TRACE-1370`, `BGS-TRACE-1371`, `BGS-TRACE-1391` | None registered | 1 |
| [BGS-TRACE-2350](../mathematics/fixed-map/registration_trace_2350.md) | proved | `BGS-TRACE-1371`, `BGS-TRACE-1372`, `BGS-TRACE-2349`, `BGS-TRACE-632` | None registered | 0 |
| [BGS-TRACE-2351](../mathematics/fixed-map/registration_trace_2351.md) | proved | `BGS-TRACE-105`, `BGS-TRACE-2025`, `BGS-TRACE-2036` | `EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY`, `EXT-CHHAIBI-NAJNUDEL-NIKEGHBALI-2014-MICROSCOPIC-CUE-ENTIRE` | 10 |
| [BGS-TRACE-2352](../mathematics/fixed-map/registration_trace_2352.md) | proved | `BGS-TRACE-2351` | `EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY` | 5 |
| [BGS-TRACE-2353](../mathematics/fixed-map/registration_trace_2353.md) | proved | `BGS-FM-008`, `BGS-TRACE-1354`, `BGS-TRACE-1474`, `BGS-TRACE-826` | None registered | 3 |
| [BGS-TRACE-2354](../mathematics/fixed-map/registration_trace_2354.md) | proved | `BGS-TRACE-1354`, `BGS-TRACE-1387`, `BGS-TRACE-2353`, `BGS-TRACE-386` | None registered | 0 |
| [BGS-TRACE-2355](../mathematics/fixed-map/registration_trace_2355.md) | proved | `BGS-TRACE-1480`, `BGS-TRACE-2351`, `BGS-TRACE-993` | `EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY` | 3 |
| [BGS-TRACE-2356](../mathematics/fixed-map/registration_trace_2356.md) | proved | `BGS-FM-008`, `BGS-TRACE-1458`, `BGS-TRACE-1867`, `BGS-TRACE-2353`, `BGS-TRACE-993` | None registered | 0 |
| [BGS-TRACE-2357](../mathematics/fixed-map/registration_trace_2357.md) | proved | `BGS-TRACE-1044`, `BGS-TRACE-993` | None registered | 1 |
| [BGS-TRACE-2358](../mathematics/fixed-map/registration_trace_2358.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1513`, `BGS-TRACE-1867`, `BGS-TRACE-2353` | None registered | 3 |
| [BGS-TRACE-2359](../mathematics/fixed-map/registration_trace_2359.md) | proved | `BGS-FM-029`, `BGS-TRACE-1480`, `BGS-TRACE-2355` | None registered | 3 |
| [BGS-TRACE-2360](../mathematics/fixed-map/registration_trace_2360.md) | proved | `BGS-TRACE-1042`, `BGS-TRACE-1380`, `BGS-TRACE-1419`, `BGS-TRACE-1785` | None registered | 0 |
| [BGS-TRACE-2361](../mathematics/fixed-map/registration_trace_2361.md) | proved | `BGS-TRACE-1370`, `BGS-TRACE-1371`, `BGS-TRACE-1391`, `BGS-TRACE-1393` | None registered | 0 |
| [BGS-TRACE-2362](../mathematics/fixed-map/registration_trace_2362.md) | proved | `BGS-TRACE-1023`, `BGS-TRACE-1492`, `BGS-TRACE-2345`, `BGS-TRACE-2347` | None registered | 2 |
| [BGS-TRACE-2363](../mathematics/fixed-map/registration_trace_2363.md) | proved | `BGS-TRACE-2335`, `BGS-TRACE-2347`, `BGS-TRACE-2362` | None registered | 1 |
| [BGS-TRACE-2364](../mathematics/fixed-map/registration_trace_2364.md) | proved | `BGS-TRACE-1168`, `BGS-TRACE-2109` | None registered | 1 |
| [BGS-TRACE-2365](../mathematics/fixed-map/registration_trace_2365.md) | proved | `BGS-TRACE-2358` | None registered | 0 |
| [BGS-TRACE-2366](../mathematics/fixed-map/registration_trace_2366.md) | proved | `BGS-TRACE-2351` | `EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY`, `EXT-COTLAR-COMEZ-2006` | 4 |
| [BGS-TRACE-2367](../mathematics/fixed-map/registration_trace_2367.md) | proved | `BGS-TRACE-1042`, `BGS-TRACE-1419`, `BGS-TRACE-1829`, `BGS-TRACE-1843`, `BGS-TRACE-2357`, `BGS-TRACE-993` | None registered | 0 |
| [BGS-TRACE-2368](../mathematics/fixed-map/registration_trace_2368.md) | proved | `BGS-FM-021`, `BGS-TRACE-1370`, `BGS-TRACE-1371`, `BGS-TRACE-1391`, `BGS-TRACE-1973`, `BGS-TRACE-2109`, `BGS-TRACE-2364`, `BGS-TRACE-447` | None registered | 0 |
| [BGS-TRACE-2369](../mathematics/fixed-map/registration_trace_2369.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1513`, `BGS-TRACE-2348`, `BGS-TRACE-2355`, `BGS-TRACE-2358`, `BGS-TRACE-2359` | `EXT-ZAGIER-1997` | 0 |
| [BGS-TRACE-2370](../mathematics/fixed-map/registration_trace_2370.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1419`, `BGS-TRACE-1829`, `BGS-TRACE-2261`, `BGS-TRACE-2267`, `BGS-TRACE-2285`, `BGS-TRACE-2351`, `BGS-TRACE-2359` | None registered | 7 |
| [BGS-TRACE-2371](../mathematics/fixed-map/registration_trace_2371.md) | proved | `BGS-TRACE-2347`, `BGS-TRACE-2362`, `BGS-TRACE-2363` | None registered | 0 |
| [BGS-TRACE-2372](../mathematics/fixed-map/registration_trace_2372.md) | proved | `BGS-TRACE-2351`, `BGS-TRACE-2352` | `EXT-AIZENMAN-WARZEL-2015-STATIONARY-CAUCHY` | 4 |
| [BGS-TRACE-2373](../mathematics/fixed-map/registration_trace_2373.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1419`, `BGS-TRACE-1513`, `BGS-TRACE-2261`, `BGS-TRACE-2267`, `BGS-TRACE-2285`, `BGS-TRACE-2348`, `BGS-TRACE-2355`, `BGS-TRACE-2358`, `BGS-TRACE-2359` | None registered | 0 |
| [BGS-TRACE-2374](../mathematics/fixed-map/registration_trace_2374.md) | proved | `BGS-TRACE-2351`, `BGS-TRACE-2352`, `BGS-TRACE-2372` | `EXT-POLETSKY-1992-JENSEN-DISKS` | 3 |
| [BGS-TRACE-2375](../mathematics/fixed-map/registration_trace_2375.md) | proved | `BGS-TRACE-2351`, `BGS-TRACE-2352`, `BGS-TRACE-2366`, `BGS-TRACE-2370`, `BGS-TRACE-2372`, `BGS-TRACE-2374` | `EXT-POLETSKY-1992-JENSEN-DISKS` | 4 |
| [BGS-TRACE-2376](../mathematics/fixed-map/registration_trace_2376.md) | proved | `BGS-FM-001`, `BGS-TRACE-1362`, `BGS-TRACE-2235`, `BGS-TRACE-2247`, `BGS-TRACE-394`, `BGS-TRACE-913` | None registered | 5 |
| [BGS-TRACE-2377](../mathematics/fixed-map/registration_trace_2377.md) | proved | `BGS-TRACE-2247`, `BGS-TRACE-2376`, `BGS-TRACE-394` | `EXT-PP-1990` | 5 |
| [BGS-TRACE-2378](../mathematics/fixed-map/registration_trace_2378.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1829`, `BGS-TRACE-2248`, `BGS-TRACE-2267`, `BGS-TRACE-2280`, `BGS-TRACE-365` | None registered | 2 |
| [BGS-TRACE-2379](../mathematics/fixed-map/registration_trace_2379.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1419`, `BGS-TRACE-2351`, `BGS-TRACE-2352`, `BGS-TRACE-2366`, `BGS-TRACE-2370`, `BGS-TRACE-2375` | None registered | 1 |
| [BGS-TRACE-2380](../mathematics/fixed-map/registration_trace_2380.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1829`, `BGS-TRACE-2267`, `BGS-TRACE-2370`, `BGS-TRACE-2378`, `BGS-TRACE-365` | None registered | 2 |
| [BGS-TRACE-2381](../mathematics/fixed-map/registration_trace_2381.md) | proved | `BGS-FM-001`, `BGS-TRACE-113`, `BGS-TRACE-1829`, `BGS-TRACE-2247`, `BGS-TRACE-2376`, `BGS-TRACE-2377`, `BGS-TRACE-394`, `BGS-TRACE-416`, `BGS-TRACE-418` | `EXT-PP-1990` | 3 |
| [BGS-TRACE-2382](../mathematics/fixed-map/registration_trace_2382.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1829`, `BGS-TRACE-2370`, `BGS-TRACE-2378`, `BGS-TRACE-2380`, `BGS-TRACE-365` | None registered | 1 |
| [BGS-TRACE-2383](../mathematics/fixed-map/registration_trace_2383.md) | proved | `BGS-TRACE-1042`, `BGS-TRACE-1044`, `BGS-TRACE-113`, `BGS-TRACE-1829`, `BGS-TRACE-2376`, `BGS-TRACE-2377`, `BGS-TRACE-2381`, `BGS-TRACE-416`, `BGS-TRACE-418`, `BGS-TRACE-969` | None registered | 5 |
| [BGS-TRACE-2384](../mathematics/fixed-map/registration_trace_2384.md) | proved | `BGS-TRACE-2351`, `BGS-TRACE-2352`, `BGS-TRACE-2372`, `BGS-TRACE-2374`, `BGS-TRACE-2375` | None registered | 1 |
| [BGS-TRACE-2385](../mathematics/fixed-map/registration_trace_2385.md) | proved | `BGS-TRACE-2370`, `BGS-TRACE-2379`, `BGS-TRACE-2380`, `BGS-TRACE-2382` | None registered | 1 |
| [BGS-TRACE-2386](../mathematics/fixed-map/registration_trace_2386.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1163`, `BGS-TRACE-386` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2387](../mathematics/fixed-map/registration_trace_2387.md) | proved | `BGS-TRACE-2376`, `BGS-TRACE-2377`, `BGS-TRACE-2381` | `EXT-BOWEN-1975-GIBBS-ANOSOV`, `EXT-PP-1990` | 1 |
| [BGS-TRACE-2388](../mathematics/fixed-map/registration_trace_2388.md) | proved | `BGS-TRACE-2377`, `BGS-TRACE-2383`, `BGS-TRACE-2387` | None registered | 3 |
| [BGS-TRACE-2389](../mathematics/fixed-map/registration_trace_2389.md) | proved | `BGS-TRACE-2377`, `BGS-TRACE-2383`, `BGS-TRACE-2388`, `BGS-TRACE-416`, `BGS-TRACE-420` | None registered | 1 |
| [BGS-TRACE-2390](../mathematics/fixed-map/registration_trace_2390.md) | proved | `BGS-TRACE-2388` | None registered | 2 |
| [BGS-TRACE-2391](../mathematics/fixed-map/registration_trace_2391.md) | proved | `BGS-TRACE-2390` | None registered | 0 |
| [BGS-TRACE-2392](../mathematics/fixed-map/registration_trace_2392.md) | proved | `BGS-TRACE-2351`, `BGS-TRACE-2375`, `BGS-TRACE-2383` | `EXT-KATO-ANALYTIC-EIGENBRANCHES` | 2 |
| [BGS-TRACE-2393](../mathematics/fixed-map/registration_trace_2393.md) | proved | `BGS-TRACE-2383`, `BGS-TRACE-2392`, `BGS-TRACE-416`, `BGS-TRACE-420` | None registered | 0 |
| [BGS-TRACE-2394](../mathematics/fixed-map/registration_trace_2394.md) | proved | `BGS-TRACE-2376`, `BGS-TRACE-2381` | None registered | 0 |
| [BGS-TRACE-2395](../mathematics/fixed-map/registration_trace_2395.md) | proved | `BGS-TRACE-2372`, `BGS-TRACE-2374`, `BGS-TRACE-2375`, `BGS-TRACE-2384` | `EXT-PICHORIDES-1972-HILBERT`, `EXT-POLETSKY-1992-JENSEN-DISKS` | 0 |
| [BGS-TRACE-2396](../mathematics/fixed-map/registration_trace_2396.md) | proved | `BGS-TRACE-1163`, `BGS-TRACE-1295`, `BGS-TRACE-1474`, `BGS-TRACE-2388`, `BGS-TRACE-382`, `BGS-TRACE-826`, `BGS-TRACE-899` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2397](../mathematics/fixed-map/registration_trace_2397.md) | proved | `BGS-TRACE-2389`, `BGS-TRACE-2390`, `BGS-TRACE-2392` | `EXT-KATO-ANALYTIC-EIGENBRANCHES` | 0 |
| [BGS-TRACE-2398](../mathematics/fixed-map/registration_trace_2398.md) | proved | `BGS-TRACE-2241`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-2399](../mathematics/fixed-map/registration_trace_2399.md) | proved | `BGS-TRACE-1846`, `BGS-TRACE-2241`, `BGS-TRACE-2398`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-2400](../mathematics/fixed-map/registration_trace_2400.md) | proved | `BGS-TRACE-2241`, `BGS-TRACE-2398`, `BGS-TRACE-2399`, `BGS-TRACE-651` | None registered | 0 |
| [BGS-TRACE-2401](../mathematics/fixed-map/registration_trace_2401.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-765`, `BGS-TRACE-847` | `EXT-DE-2001` | 2 |
| [BGS-TRACE-2402](../mathematics/fixed-map/registration_trace_2402.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2401`, `BGS-TRACE-625`, `BGS-TRACE-827` | None registered | 0 |
| [BGS-TRACE-2403](../mathematics/fixed-map/registration_trace_2403.md) | proved | `BGS-FM-007`, `BGS-FM-012`, `BGS-TRACE-1157`, `BGS-TRACE-376`, `BGS-TRACE-384` | `EXT-KURLBERG-RUDNICK-2001-ORDER` | 1 |
| [BGS-TRACE-2404](../mathematics/fixed-map/registration_trace_2404.md) | proved | `BGS-TRACE-007`, `BGS-TRACE-1138`, `BGS-TRACE-643`, `BGS-TRACE-795` | None registered | 6 |
| [BGS-TRACE-2405](../mathematics/fixed-map/registration_trace_2405.md) | proved | `BGS-TRACE-2286`, `BGS-TRACE-2404`, `BGS-TRACE-795` | None registered | 1 |
| [BGS-TRACE-2406](../mathematics/fixed-map/registration_trace_2406.md) | proved | `BGS-FM-001`, `BGS-TRACE-113`, `BGS-TRACE-125`, `BGS-TRACE-2260`, `BGS-TRACE-2404`, `BGS-TRACE-643`, `BGS-TRACE-765` | None registered | 0 |
| [BGS-TRACE-2407](../mathematics/fixed-map/registration_trace_2407.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-2279` | None registered | 2 |
| [BGS-TRACE-2408](../mathematics/fixed-map/registration_trace_2408.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-2407` | None registered | 2 |
| [BGS-TRACE-2409](../mathematics/fixed-map/registration_trace_2409.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-2408` | None registered | 1 |
| [BGS-TRACE-2410](../mathematics/fixed-map/registration_trace_2410.md) | proved | `BGS-TRACE-1004`, `BGS-TRACE-2404`, `BGS-TRACE-795` | None registered | 2 |
| [BGS-TRACE-2411](../mathematics/fixed-map/registration_trace_2411.md) | proved | `BGS-TRACE-2279`, `BGS-TRACE-2404`, `BGS-TRACE-2410` | None registered | 4 |
| [BGS-TRACE-2412](../mathematics/fixed-map/registration_trace_2412.md) | proved | `BGS-TRACE-1846`, `BGS-TRACE-1869`, `BGS-TRACE-2404`, `BGS-TRACE-2410`, `BGS-TRACE-2411` | None registered | 5 |
| [BGS-TRACE-2413](../mathematics/fixed-map/registration_trace_2413.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1846`, `BGS-TRACE-2404`, `BGS-TRACE-2405` | None registered | 4 |
| [BGS-TRACE-2414](../mathematics/fixed-map/registration_trace_2414.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1846`, `BGS-TRACE-2336`, `BGS-TRACE-2370`, `BGS-TRACE-2412`, `BGS-TRACE-2413` | None registered | 1 |
| [BGS-TRACE-2415](../mathematics/fixed-map/registration_trace_2415.md) | proved | `BGS-TRACE-1569`, `BGS-TRACE-1570`, `BGS-TRACE-1576`, `BGS-TRACE-1577`, `BGS-TRACE-1963` | `EXT-KUIJLAARS-MINA-DIAZ-2019` | 6 |
| [BGS-TRACE-2416](../mathematics/fixed-map/registration_trace_2416.md) | proved | `BGS-TRACE-1963`, `BGS-TRACE-2415`, `BGS-TRACE-876` | None registered | 8 |
| [BGS-TRACE-2417](../mathematics/fixed-map/registration_trace_2417.md) | proved | `BGS-TRACE-2412`, `BGS-TRACE-2415`, `BGS-TRACE-2416` | None registered | 10 |
| [BGS-TRACE-2418](../mathematics/fixed-map/registration_trace_2418.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-1221`, `BGS-TRACE-2407`, `BGS-TRACE-2408`, `BGS-TRACE-2409`, `BGS-TRACE-2416`, `BGS-TRACE-2417`, `BGS-TRACE-632` | None registered | 2 |
| [BGS-TRACE-2419](../mathematics/fixed-map/registration_trace_2419.md) | proved | `BGS-TRACE-1138`, `BGS-TRACE-1846`, `BGS-TRACE-2412` | None registered | 9 |
| [BGS-TRACE-2420](../mathematics/fixed-map/registration_trace_2420.md) | proved | `BGS-TRACE-2419` | None registered | 12 |
| [BGS-TRACE-2421](../mathematics/fixed-map/registration_trace_2421.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-2420` | None registered | 4 |
| [BGS-TRACE-2422](../mathematics/fixed-map/registration_trace_2422.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-2419`, `BGS-TRACE-2420`, `BGS-TRACE-2421` | None registered | 7 |
| [BGS-TRACE-2423](../mathematics/fixed-map/registration_trace_2423.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-2420`, `BGS-TRACE-2422` | None registered | 6 |
| [BGS-TRACE-2424](../mathematics/fixed-map/registration_trace_2424.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-1220`, `BGS-TRACE-1221`, `BGS-TRACE-1224`, `BGS-TRACE-1225`, `BGS-TRACE-2416`, `BGS-TRACE-2418` | None registered | 1 |
| [BGS-TRACE-2425](../mathematics/fixed-map/registration_trace_2425.md) | proved | `BGS-TRACE-2417` | None registered | 3 |
| [BGS-TRACE-2426](../mathematics/fixed-map/registration_trace_2426.md) | proved | `BGS-TRACE-1548`, `BGS-TRACE-2417`, `BGS-TRACE-2425` | None registered | 0 |
| [BGS-TRACE-2427](../mathematics/fixed-map/registration_trace_2427.md) | proved | `BGS-TRACE-2415`, `BGS-TRACE-2416`, `BGS-TRACE-2417` | None registered | 4 |
| [BGS-TRACE-2428](../mathematics/fixed-map/registration_trace_2428.md) | proved | `BGS-TRACE-1953`, `BGS-TRACE-1963`, `BGS-TRACE-2415`, `BGS-TRACE-2416`, `BGS-TRACE-2417`, `BGS-TRACE-2427` | None registered | 4 |
| [BGS-TRACE-2429](../mathematics/fixed-map/registration_trace_2429.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2412`, `BGS-TRACE-2413`, `BGS-TRACE-2414`, `BGS-TRACE-2417` | None registered | 0 |
| [BGS-TRACE-2430](../mathematics/fixed-map/registration_trace_2430.md) | proved | `BGS-TRACE-2415`, `BGS-TRACE-2416`, `BGS-TRACE-2427`, `BGS-TRACE-2428` | None registered | 1 |
| [BGS-TRACE-2431](../mathematics/fixed-map/registration_trace_2431.md) | proved | `BGS-TRACE-1576`, `BGS-TRACE-1577`, `BGS-TRACE-2415`, `BGS-TRACE-2416`, `BGS-TRACE-2427`, `BGS-TRACE-2428`, `BGS-TRACE-2430` | `EXT-COTLAR-COMEZ-2006`, `EXT-KUIJLAARS-MINA-DIAZ-2019` | 8 |
| [BGS-TRACE-2432](../mathematics/fixed-map/registration_trace_2432.md) | proved | `BGS-TRACE-2420`, `BGS-TRACE-2422`, `BGS-TRACE-2423` | None registered | 2 |
| [BGS-TRACE-2433](../mathematics/fixed-map/registration_trace_2433.md) | proved | `BGS-TRACE-2419`, `BGS-TRACE-2420` | None registered | 0 |
| [BGS-TRACE-2434](../mathematics/fixed-map/registration_trace_2434.md) | proved | `BGS-TRACE-2417`, `BGS-TRACE-2425`, `BGS-TRACE-2431` | None registered | 1 |
| [BGS-TRACE-2435](../mathematics/fixed-map/registration_trace_2435.md) | proved | `BGS-TRACE-1953`, `BGS-TRACE-2428`, `BGS-TRACE-2431` | None registered | 1 |
| [BGS-TRACE-2436](../mathematics/fixed-map/registration_trace_2436.md) | proved | `BGS-TRACE-2420`, `BGS-TRACE-2421`, `BGS-TRACE-2422`, `BGS-TRACE-2423`, `BGS-TRACE-2431`, `BGS-TRACE-2435` | None registered | 3 |
| [BGS-TRACE-2437](../mathematics/fixed-map/registration_trace_2437.md) | proved | `BGS-TRACE-2417`, `BGS-TRACE-2425`, `BGS-TRACE-2434` | None registered | 3 |
| [BGS-TRACE-2438](../mathematics/fixed-map/registration_trace_2438.md) | proved | `BGS-TRACE-2431`, `BGS-TRACE-2437` | None registered | 2 |
| [BGS-TRACE-2439](../mathematics/fixed-map/registration_trace_2439.md) | proved | `BGS-TRACE-2437`, `BGS-TRACE-2438` | None registered | 1 |
| [BGS-TRACE-2440](../mathematics/fixed-map/registration_trace_2440.md) | proved | `BGS-TRACE-2437`, `BGS-TRACE-2438`, `BGS-TRACE-2439` | None registered | 0 |
| [BGS-TRACE-2441](../mathematics/fixed-map/registration_trace_2441.md) | proved | `BGS-TRACE-2309`, `BGS-TRACE-2419`, `BGS-TRACE-2420`, `BGS-TRACE-2421` | None registered | 2 |
| [BGS-TRACE-2442](../mathematics/fixed-map/registration_trace_2442.md) | proved | `BGS-TRACE-2309`, `BGS-TRACE-2419`, `BGS-TRACE-2441` | None registered | 2 |
| [BGS-TRACE-2443](../mathematics/fixed-map/registration_trace_2443.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-2420`, `BGS-TRACE-2422`, `BGS-TRACE-2423` | None registered | 1 |
| [BGS-TRACE-2444](../mathematics/fixed-map/registration_trace_2444.md) | proved | `BGS-TRACE-1138`, `BGS-TRACE-2309`, `BGS-TRACE-2417`, `BGS-TRACE-2419`, `BGS-TRACE-2442` | None registered | 1 |
| [BGS-TRACE-2445](../mathematics/fixed-map/registration_trace_2445.md) | proved | `BGS-TRACE-2309`, `BGS-TRACE-2419`, `BGS-TRACE-2420`, `BGS-TRACE-2441`, `BGS-TRACE-2442`, `BGS-TRACE-2444` | None registered | 0 |
| [BGS-TRACE-2446](../mathematics/fixed-map/registration_trace_2446.md) | proved | `BGS-TRACE-2420`, `BGS-TRACE-2422`, `BGS-TRACE-2423`, `BGS-TRACE-2427`, `BGS-TRACE-2428`, `BGS-TRACE-2431`, `BGS-TRACE-2432`, `BGS-TRACE-2436` | None registered | 1 |
| [BGS-TRACE-2447](../mathematics/fixed-map/registration_trace_2447.md) | proved | `BGS-TRACE-1447`, `BGS-TRACE-2421`, `BGS-TRACE-2431`, `BGS-TRACE-2436` | None registered | 4 |
| [BGS-TRACE-2448](../mathematics/fixed-map/registration_trace_2448.md) | proved | `BGS-TRACE-1447`, `BGS-TRACE-2447` | None registered | 3 |
| [BGS-TRACE-2449](../mathematics/fixed-map/registration_trace_2449.md) | proved | `BGS-TRACE-1548`, `BGS-TRACE-2370` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2450](../mathematics/fixed-map/registration_trace_2450.md) | proved | `BGS-TRACE-1219`, `BGS-TRACE-1223`, `BGS-TRACE-1233`, `BGS-TRACE-632` | `EXT-BROUWER-CLOSED-BALL` | 1 |
| [BGS-TRACE-2451](../mathematics/fixed-map/registration_trace_2451.md) | proved | `BGS-TRACE-1223`, `BGS-TRACE-1233`, `BGS-TRACE-1235`, `BGS-TRACE-2450`, `BGS-TRACE-632` | `EXT-BROUWER-CLOSED-BALL` | 0 |
| [BGS-TRACE-2452](../mathematics/fixed-map/registration_trace_2452.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-2279`, `BGS-TRACE-2411` | `EXT-MOW-2009-REFLECTION` | 3 |
| [BGS-TRACE-2453](../mathematics/fixed-map/registration_trace_2453.md) | proved | `BGS-TRACE-2452` | `EXT-MOW-2009-REFLECTION` | 0 |
| [BGS-TRACE-2454](../mathematics/fixed-map/registration_trace_2454.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2403`, `BGS-TRACE-625`, `BGS-TRACE-827` | `EXT-BUMP-GAMBURD-2006-SCHUR` | 3 |
| [BGS-TRACE-2455](../mathematics/fixed-map/registration_trace_2455.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2309`, `BGS-TRACE-2454` | `EXT-BUMP-GAMBURD-2006-SCHUR` | 0 |
| [BGS-TRACE-2456](../mathematics/fixed-map/registration_trace_2456.md) | proved | `BGS-TRACE-2333`, `BGS-TRACE-2334`, `BGS-TRACE-2336` | `EXT-GREGORATTI-WERNER-2003-REVERSIBILITY`, `EXT-GREGORATTI-WERNER-2004-FEEDBACK` | 2 |
| [BGS-TRACE-2457](../mathematics/fixed-map/registration_trace_2457.md) | proved | `BGS-TRACE-2333`, `BGS-TRACE-2334`, `BGS-TRACE-2336`, `BGS-TRACE-2456` | None registered | 1 |
| [BGS-TRACE-2458](../mathematics/fixed-map/registration_trace_2458.md) | proved | `BGS-TRACE-2333`, `BGS-TRACE-2334`, `BGS-TRACE-2456`, `BGS-TRACE-2457` | None registered | 0 |
| [BGS-TRACE-2459](../mathematics/fixed-map/registration_trace_2459.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1224`, `BGS-TRACE-2418`, `BGS-TRACE-2424` | None registered | 0 |
| [BGS-TRACE-2460](../mathematics/fixed-map/registration_trace_2460.md) | proved | `BGS-FLOW-021`, `BGS-TRACE-2416`, `BGS-TRACE-2417`, `BGS-TRACE-2452` | None registered | 4 |
| [BGS-TRACE-2461](../mathematics/fixed-map/registration_trace_2461.md) | proved | `BGS-TRACE-1348`, `BGS-TRACE-1447`, `BGS-TRACE-2447`, `BGS-TRACE-2448`, `BGS-TRACE-356` | None registered | 1 |
| [BGS-TRACE-2462](../mathematics/fixed-map/registration_trace_2462.md) | proved | `BGS-TRACE-1447`, `BGS-TRACE-2447`, `BGS-TRACE-2448`, `BGS-TRACE-2461` | None registered | 1 |
| [BGS-TRACE-2463](../mathematics/fixed-map/registration_trace_2463.md) | proved | `BGS-TRACE-2383`, `BGS-TRACE-2447`, `BGS-TRACE-2448`, `BGS-TRACE-2462` | None registered | 0 |
| [BGS-TRACE-2464](../mathematics/fixed-map/registration_trace_2464.md) | proved | `BGS-TRACE-1129`, `BGS-TRACE-113`, `BGS-TRACE-1208`, `BGS-TRACE-2423` | None registered | 4 |
| [BGS-TRACE-2465](../mathematics/fixed-map/registration_trace_2465.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-2464` | None registered | 2 |
| [BGS-TRACE-2466](../mathematics/fixed-map/registration_trace_2466.md) | proved | `BGS-FM-021` | None registered | 6 |
| [BGS-TRACE-2467](../mathematics/fixed-map/registration_trace_2467.md) | proved | `BGS-FM-021`, `BGS-TRACE-1363`, `BGS-TRACE-1366`, `BGS-TRACE-1412` | None registered | 0 |
| [BGS-TRACE-2468](../mathematics/fixed-map/registration_trace_2468.md) | proved | `BGS-TRACE-027`, `BGS-TRACE-2466` | None registered | 1 |
| [BGS-TRACE-2469](../mathematics/fixed-map/registration_trace_2469.md) | proved | `BGS-FM-021`, `BGS-TRACE-027`, `BGS-TRACE-2466`, `BGS-TRACE-2468` | None registered | 0 |
| [BGS-TRACE-2470](../mathematics/fixed-map/registration_trace_2470.md) | proved | `BGS-TRACE-2422`, `BGS-TRACE-2452`, `BGS-TRACE-2464`, `BGS-TRACE-2465` | None registered | 4 |
| [BGS-TRACE-2471](../mathematics/fixed-map/registration_trace_2471.md) | proved | `BGS-FM-021`, `BGS-TRACE-113`, `BGS-TRACE-2466` | None registered | 2 |
| [BGS-TRACE-2472](../mathematics/fixed-map/registration_trace_2472.md) | proved | `BGS-TRACE-2471` | None registered | 0 |
| [BGS-TRACE-2473](../mathematics/fixed-map/registration_trace_2473.md) | proved | `BGS-FM-021`, `BGS-TRACE-088`, `BGS-TRACE-2471` | None registered | 0 |
| [BGS-TRACE-2474](../mathematics/fixed-map/registration_trace_2474.md) | proved | `BGS-FM-001`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-2475](../mathematics/fixed-map/registration_trace_2475.md) | proved | `BGS-FM-001`, `BGS-TRACE-2474`, `BGS-TRACE-765` | None registered | 1 |
| [BGS-TRACE-2476](../mathematics/fixed-map/registration_trace_2476.md) | proved | `BGS-FM-001`, `BGS-TRACE-2475`, `BGS-TRACE-765` | None registered | 3 |
| [BGS-TRACE-2477](../mathematics/fixed-map/registration_trace_2477.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-2312`, `BGS-TRACE-2460`, `BGS-TRACE-2470` | None registered | 10 |
| [BGS-TRACE-2478](../mathematics/fixed-map/registration_trace_2478.md) | proved | None registered | `EXT-VV-2009-CAROUSEL-TERMINAL` | 1 |
| [BGS-TRACE-2479](../mathematics/fixed-map/registration_trace_2479.md) | proved | `BGS-TRACE-2476` | None registered | 4 |
| [BGS-TRACE-2480](../mathematics/fixed-map/registration_trace_2480.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-1004`, `BGS-TRACE-1885`, `BGS-TRACE-2411`, `BGS-TRACE-2477` | None registered | 8 |
| [BGS-TRACE-2481](../mathematics/fixed-map/registration_trace_2481.md) | proved | `BGS-TRACE-2479` | `EXT-FAURE-TSUJII-2013-FIXED-MODE` | 4 |
| [BGS-TRACE-2482](../mathematics/fixed-map/registration_trace_2482.md) | proved | `BGS-TRACE-2477` | None registered | 7 |
| [BGS-TRACE-2483](../mathematics/fixed-map/registration_trace_2483.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2413`, `BGS-TRACE-2478` | None registered | 0 |
| [BGS-TRACE-2484](../mathematics/fixed-map/registration_trace_2484.md) | proved | `BGS-TRACE-2479`, `BGS-TRACE-695`, `BGS-TRACE-696`, `BGS-TRACE-748` | None registered | 6 |
| [BGS-TRACE-2485](../mathematics/fixed-map/registration_trace_2485.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1218`, `BGS-TRACE-2308`, `BGS-TRACE-2480` | None registered | 4 |
| [BGS-TRACE-2486](../mathematics/fixed-map/registration_trace_2486.md) | proved | `BGS-FLOW-009`, `BGS-FLOW-014`, `BGS-FLOW-018`, `BGS-TRACE-113`, `BGS-TRACE-1953`, `BGS-TRACE-1978`, `BGS-TRACE-2413` | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG` | 4 |
| [BGS-TRACE-2487](../mathematics/fixed-map/registration_trace_2487.md) | proved | `BGS-FLOW-007`, `BGS-FLOW-014`, `BGS-TRACE-113`, `BGS-TRACE-2401`, `BGS-TRACE-2486` | None registered | 1 |
| [BGS-TRACE-2488](../mathematics/fixed-map/registration_trace_2488.md) | proved | `BGS-TRACE-2460`, `BGS-TRACE-2470`, `BGS-TRACE-2477`, `BGS-TRACE-2482` | None registered | 10 |
| [BGS-TRACE-2489](../mathematics/fixed-map/registration_trace_2489.md) | proved | `BGS-TRACE-2480`, `BGS-TRACE-2482`, `BGS-TRACE-2485`, `BGS-TRACE-2488` | None registered | 7 |
| [BGS-TRACE-2490](../mathematics/fixed-map/registration_trace_2490.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-1128`, `BGS-TRACE-113`, `BGS-TRACE-1132`, `BGS-TRACE-2477`, `BGS-TRACE-2480`, `BGS-TRACE-2486`, `BGS-TRACE-765` | `EXT-BREZIN-HIKAMI-1998-FINITE-EXTERNAL-SOURCE` | 12 |
| [BGS-TRACE-2491](../mathematics/fixed-map/registration_trace_2491.md) | proved | `BGS-TRACE-2488`, `BGS-TRACE-2489` | None registered | 3 |
| [BGS-TRACE-2492](../mathematics/fixed-map/registration_trace_2492.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1208`, `BGS-TRACE-2422`, `BGS-TRACE-2423`, `BGS-TRACE-2432`, `BGS-TRACE-2464`, `BGS-TRACE-2477`, `BGS-TRACE-2488` | None registered | 1 |
| [BGS-TRACE-2493](../mathematics/fixed-map/registration_trace_2493.md) | proved | `BGS-TRACE-2419`, `BGS-TRACE-2460`, `BGS-TRACE-2470`, `BGS-TRACE-2489` | None registered | 4 |
| [BGS-TRACE-2494](../mathematics/fixed-map/registration_trace_2494.md) | proved | `BGS-TRACE-2218`, `BGS-TRACE-2334`, `BGS-TRACE-2336`, `BGS-TRACE-2476`, `BGS-TRACE-2479`, `BGS-TRACE-2481` | None registered | 3 |
| [BGS-TRACE-2495](../mathematics/fixed-map/registration_trace_2495.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2480`, `BGS-TRACE-2486`, `BGS-TRACE-2489` | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG`, `EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN`, `EXT-TRACY-WIDOM-1994-FINITE-HERMITE-PROJECTION` | 4 |
| [BGS-TRACE-2496](../mathematics/fixed-map/registration_trace_2496.md) | proved | `BGS-TRACE-2470`, `BGS-TRACE-2493` | None registered | 0 |
| [BGS-TRACE-2497](../mathematics/fixed-map/registration_trace_2497.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-TRACE-556` | None registered | 5 |
| [BGS-TRACE-2498](../mathematics/fixed-map/registration_trace_2498.md) | proved | `BGS-TRACE-2218`, `BGS-TRACE-2334`, `BGS-TRACE-2336`, `BGS-TRACE-2479`, `BGS-TRACE-2481`, `BGS-TRACE-2484`, `BGS-TRACE-2494` | None registered | 6 |
| [BGS-TRACE-2499](../mathematics/fixed-map/registration_trace_2499.md) | proved | `BGS-TRACE-2497` | None registered | 2 |
| [BGS-TRACE-2500](../mathematics/fixed-map/registration_trace_2500.md) | proved | `BGS-TRACE-2497` | None registered | 2 |
| [BGS-TRACE-2501](../mathematics/fixed-map/registration_trace_2501.md) | proved | `BGS-TRACE-556` | None registered | 1 |
| [BGS-TRACE-2502](../mathematics/fixed-map/registration_trace_2502.md) | proved | `BGS-TRACE-2419`, `BGS-TRACE-2420`, `BGS-TRACE-2493` | None registered | 3 |
| [BGS-TRACE-2503](../mathematics/fixed-map/registration_trace_2503.md) | proved | `BGS-TRACE-2420`, `BGS-TRACE-2502` | None registered | 0 |
| [BGS-TRACE-2504](../mathematics/fixed-map/registration_trace_2504.md) | proved | `BGS-TRACE-2476`, `BGS-TRACE-2481`, `BGS-TRACE-2494` | None registered | 1 |
| [BGS-TRACE-2505](../mathematics/fixed-map/registration_trace_2505.md) | proved | `BGS-TRACE-1004`, `BGS-TRACE-113`, `BGS-TRACE-2218`, `BGS-TRACE-2385`, `BGS-TRACE-2495` | None registered | 1 |
| [BGS-TRACE-2506](../mathematics/fixed-map/registration_trace_2506.md) | proved | `BGS-TRACE-1419`, `BGS-TRACE-2497`, `BGS-TRACE-2500` | None registered | 1 |
| [BGS-TRACE-2507](../mathematics/fixed-map/registration_trace_2507.md) | proved | `BGS-FM-013`, `BGS-TRACE-1005`, `BGS-TRACE-2501`, `BGS-TRACE-556` | None registered | 3 |
| [BGS-TRACE-2508](../mathematics/fixed-map/registration_trace_2508.md) | proved | `BGS-FM-013`, `BGS-TRACE-2218`, `BGS-TRACE-2484`, `BGS-TRACE-556` | None registered | 8 |
| [BGS-TRACE-2509](../mathematics/fixed-map/registration_trace_2509.md) | proved | `BGS-TRACE-2092`, `BGS-TRACE-2489`, `BGS-TRACE-2502`, `BGS-TRACE-807`, `BGS-TRACE-832` | None registered | 1 |
| [BGS-TRACE-2510](../mathematics/fixed-map/registration_trace_2510.md) | proved | `BGS-TRACE-2486`, `BGS-TRACE-2495`, `BGS-TRACE-2505` | `EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE`, `EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE`, `EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL`, `EXT-LINDVALL-1999-STRASSEN-ORDER-COUPLING`, `EXT-LYONS-2014-DPP-DOMINATION` | 0 |
| [BGS-TRACE-2511](../mathematics/fixed-map/registration_trace_2511.md) | proved | `BGS-TRACE-2497`, `BGS-TRACE-2506` | None registered | 1 |
| [BGS-TRACE-2512](../mathematics/fixed-map/registration_trace_2512.md) | proved | `BGS-TRACE-2218`, `BGS-TRACE-2484`, `BGS-TRACE-2508` | None registered | 0 |
| [BGS-TRACE-2513](../mathematics/fixed-map/registration_trace_2513.md) | proved | `BGS-TRACE-2494`, `BGS-TRACE-2504` | None registered | 0 |
| [BGS-TRACE-2514](../mathematics/fixed-map/registration_trace_2514.md) | proved | `BGS-TRACE-2092`, `BGS-TRACE-2488`, `BGS-TRACE-2509`, `BGS-TRACE-807` | None registered | 0 |
| [BGS-TRACE-2515](../mathematics/fixed-map/registration_trace_2515.md) | proved | `BGS-FM-013`, `BGS-TRACE-1005`, `BGS-TRACE-2507`, `BGS-TRACE-556` | None registered | 2 |
| [BGS-TRACE-2516](../mathematics/fixed-map/registration_trace_2516.md) | proved | `BGS-TRACE-2218`, `BGS-TRACE-2484`, `BGS-TRACE-2508` | None registered | 1 |
| [BGS-TRACE-2517](../mathematics/fixed-map/registration_trace_2517.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1506`, `BGS-TRACE-2497`, `BGS-TRACE-2507` | None registered | 0 |
| [BGS-TRACE-2518](../mathematics/fixed-map/registration_trace_2518.md) | proved | `BGS-TRACE-2511` | None registered | 0 |
| [BGS-TRACE-2519](../mathematics/fixed-map/registration_trace_2519.md) | proved | `BGS-FM-013`, `BGS-TRACE-1005`, `BGS-TRACE-2460`, `BGS-TRACE-2507`, `BGS-TRACE-556` | None registered | 15 |
| [BGS-TRACE-2520](../mathematics/fixed-map/registration_trace_2520.md) | proved | `BGS-TRACE-2508`, `BGS-TRACE-2516` | None registered | 0 |
| [BGS-TRACE-2521](../mathematics/fixed-map/registration_trace_2521.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-2218`, `BGS-TRACE-2484`, `BGS-TRACE-2508`, `BGS-TRACE-765` | None registered | 5 |
| [BGS-TRACE-2522](../mathematics/fixed-map/registration_trace_2522.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-2443`, `BGS-TRACE-2485`, `BGS-TRACE-2489`, `BGS-TRACE-2493` | None registered | 2 |
| [BGS-TRACE-2523](../mathematics/fixed-map/registration_trace_2523.md) | proved | `BGS-TRACE-2519` | None registered | 0 |
| [BGS-TRACE-2524](../mathematics/fixed-map/registration_trace_2524.md) | proved | `BGS-TRACE-2515`, `BGS-TRACE-2519` | `EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION` | 3 |
| [BGS-TRACE-2525](../mathematics/fixed-map/registration_trace_2525.md) | proved | `BGS-TRACE-1449`, `BGS-TRACE-2508`, `BGS-TRACE-786`, `BGS-TRACE-813` | None registered | 1 |
| [BGS-TRACE-2526](../mathematics/fixed-map/registration_trace_2526.md) | proved | `BGS-TRACE-1324`, `BGS-TRACE-1325`, `BGS-TRACE-1328` | None registered | 4 |
| [BGS-TRACE-2527](../mathematics/fixed-map/registration_trace_2527.md) | proved | `BGS-TRACE-1324`, `BGS-TRACE-1325`, `BGS-TRACE-1328`, `BGS-TRACE-2508`, `BGS-TRACE-2521`, `BGS-TRACE-2526` | None registered | 0 |
| [BGS-TRACE-2528](../mathematics/fixed-map/registration_trace_2528.md) | proved | `BGS-TRACE-2526` | None registered | 0 |
| [BGS-TRACE-2529](../mathematics/fixed-map/registration_trace_2529.md) | proved | `BGS-TRACE-2485`, `BGS-TRACE-2488`, `BGS-TRACE-2489`, `BGS-TRACE-2491`, `BGS-TRACE-2493`, `BGS-TRACE-2522` | None registered | 2 |
| [BGS-TRACE-2530](../mathematics/fixed-map/registration_trace_2530.md) | proved | `BGS-FM-013`, `BGS-TRACE-1013`, `BGS-TRACE-1458`, `BGS-TRACE-2519`, `BGS-TRACE-556`, `BGS-TRACE-807` | None registered | 2 |
| [BGS-TRACE-2531](../mathematics/fixed-map/registration_trace_2531.md) | proved | `BGS-FM-013`, `BGS-TRACE-1005`, `BGS-TRACE-2519`, `BGS-TRACE-2524`, `BGS-TRACE-556` | None registered | 11 |
| [BGS-TRACE-2532](../mathematics/fixed-map/registration_trace_2532.md) | proved | `BGS-TRACE-2519`, `BGS-TRACE-2521`, `BGS-TRACE-2524`, `BGS-TRACE-2531` | None registered | 0 |
| [BGS-TRACE-2533](../mathematics/fixed-map/registration_trace_2533.md) | proved | `BGS-FM-013`, `BGS-TRACE-1013`, `BGS-TRACE-1458`, `BGS-TRACE-2515`, `BGS-TRACE-2519`, `BGS-TRACE-2524`, `BGS-TRACE-556`, `BGS-TRACE-807` | `EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION` | 0 |
| [BGS-TRACE-2534](../mathematics/fixed-map/registration_trace_2534.md) | proved | `BGS-FLOW-014`, `BGS-FM-017`, `BGS-TRACE-2488`, `BGS-TRACE-632` | None registered | 2 |
| [BGS-TRACE-2535](../mathematics/fixed-map/registration_trace_2535.md) | proved | `BGS-TRACE-1002`, `BGS-TRACE-1013`, `BGS-TRACE-1458`, `BGS-TRACE-1998`, `BGS-TRACE-2508`, `BGS-TRACE-2525`, `BGS-TRACE-813` | None registered | 0 |
| [BGS-TRACE-2536](../mathematics/fixed-map/registration_trace_2536.md) | proved | `BGS-TRACE-1109` | None registered | 3 |
| [BGS-TRACE-2537](../mathematics/fixed-map/registration_trace_2537.md) | proved | `BGS-TRACE-2536` | None registered | 2 |
| [BGS-TRACE-2538](../mathematics/fixed-map/registration_trace_2538.md) | proved | `BGS-FM-001`, `BGS-FM-013`, `BGS-TRACE-2521`, `BGS-TRACE-2531` | None registered | 3 |
| [BGS-TRACE-2539](../mathematics/fixed-map/registration_trace_2539.md) | proved | `BGS-FM-013`, `BGS-TRACE-1005`, `BGS-TRACE-1208`, `BGS-TRACE-2499`, `BGS-TRACE-2530`, `BGS-TRACE-501`, `BGS-TRACE-556`, `BGS-TRACE-695`, `BGS-TRACE-696` | None registered | 1 |
| [BGS-TRACE-2540](../mathematics/fixed-map/registration_trace_2540.md) | proved | `BGS-TRACE-2482`, `BGS-TRACE-2485`, `BGS-TRACE-2502`, `BGS-TRACE-2522`, `BGS-TRACE-2529` | None registered | 1 |
| [BGS-TRACE-2541](../mathematics/fixed-map/registration_trace_2541.md) | proved | `BGS-TRACE-2531`, `BGS-TRACE-2538`, `BGS-TRACE-425`, `BGS-TRACE-426` | None registered | 0 |
| [BGS-TRACE-2542](../mathematics/fixed-map/registration_trace_2542.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-2529`, `BGS-TRACE-2534`, `BGS-TRACE-2540` | None registered | 2 |
| [BGS-TRACE-2543](../mathematics/fixed-map/registration_trace_2543.md) | proved | `BGS-FM-007`, `BGS-TRACE-1013`, `BGS-TRACE-1017`, `BGS-TRACE-1848`, `BGS-TRACE-2530`, `BGS-TRACE-980`, `BGS-TRACE-997` | None registered | 4 |
| [BGS-TRACE-2544](../mathematics/fixed-map/registration_trace_2544.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1806`, `BGS-TRACE-2536`, `BGS-TRACE-2537` | None registered | 1 |
| [BGS-TRACE-2545](../mathematics/fixed-map/registration_trace_2545.md) | proved | `BGS-TRACE-2498`, `BGS-TRACE-2519`, `BGS-TRACE-2521`, `BGS-TRACE-2531`, `BGS-TRACE-2538` | None registered | 3 |
| [BGS-TRACE-2546](../mathematics/fixed-map/registration_trace_2546.md) | proved | `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2545` | None registered | 1 |
| [BGS-TRACE-2547](../mathematics/fixed-map/registration_trace_2547.md) | proved | `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2545`, `BGS-TRACE-2546` | None registered | 5 |
| [BGS-TRACE-2548](../mathematics/fixed-map/registration_trace_2548.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-1005`, `BGS-TRACE-1847`, `BGS-TRACE-2534`, `BGS-TRACE-632` | None registered | 5 |
| [BGS-TRACE-2549](../mathematics/fixed-map/registration_trace_2549.md) | proved | `BGS-TRACE-1806`, `BGS-TRACE-2536`, `BGS-TRACE-2537`, `BGS-TRACE-2544` | None registered | 0 |
| [BGS-TRACE-2550](../mathematics/fixed-map/registration_trace_2550.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-2482`, `BGS-TRACE-2542` | None registered | 1 |
| [BGS-TRACE-2551](../mathematics/fixed-map/registration_trace_2551.md) | proved | `BGS-FM-013`, `BGS-TRACE-2499`, `BGS-TRACE-2500`, `BGS-TRACE-2539`, `BGS-TRACE-501`, `BGS-TRACE-556`, `BGS-TRACE-690`, `BGS-TRACE-695` | None registered | 3 |
| [BGS-TRACE-2552](../mathematics/fixed-map/registration_trace_2552.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-2543`, `BGS-TRACE-501`, `BGS-TRACE-625`, `BGS-TRACE-690`, `BGS-TRACE-899`, `BGS-TRACE-980` | None registered | 7 |
| [BGS-TRACE-2553](../mathematics/fixed-map/registration_trace_2553.md) | proved | `BGS-TRACE-2498`, `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2545`, `BGS-TRACE-2547` | None registered | 6 |
| [BGS-TRACE-2554](../mathematics/fixed-map/registration_trace_2554.md) | proved | `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2547`, `BGS-TRACE-2553` | None registered | 2 |
| [BGS-TRACE-2555](../mathematics/fixed-map/registration_trace_2555.md) | proved | `BGS-TRACE-1013`, `BGS-TRACE-2543`, `BGS-TRACE-2551`, `BGS-TRACE-2552`, `BGS-TRACE-501`, `BGS-TRACE-690`, `BGS-TRACE-899`, `BGS-TRACE-980` | None registered | 4 |
| [BGS-TRACE-2556](../mathematics/fixed-map/registration_trace_2556.md) | proved | `BGS-TRACE-2508`, `BGS-TRACE-2521` | None registered | 0 |
| [BGS-TRACE-2557](../mathematics/fixed-map/registration_trace_2557.md) | proved | `BGS-TRACE-2551`, `BGS-TRACE-2552`, `BGS-TRACE-2555`, `BGS-TRACE-690`, `BGS-TRACE-899`, `BGS-TRACE-980` | None registered | 7 |
| [BGS-TRACE-2558](../mathematics/fixed-map/registration_trace_2558.md) | proved | `BGS-TRACE-114`, `BGS-TRACE-1599`, `BGS-TRACE-2498`, `BGS-TRACE-2519`, `BGS-TRACE-2547`, `BGS-TRACE-2553`, `BGS-TRACE-632` | None registered | 2 |
| [BGS-TRACE-2559](../mathematics/fixed-map/registration_trace_2559.md) | proved | `BGS-FM-013`, `BGS-TRACE-1177`, `BGS-TRACE-2526`, `BGS-TRACE-2538` | None registered | 1 |
| [BGS-TRACE-2560](../mathematics/fixed-map/registration_trace_2560.md) | proved | `BGS-TRACE-2548`, `BGS-TRACE-632` | None registered | 2 |
| [BGS-TRACE-2561](../mathematics/fixed-map/registration_trace_2561.md) | proved | `BGS-TRACE-2498`, `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2553`, `BGS-TRACE-2554`, `BGS-TRACE-2558` | None registered | 2 |
| [BGS-TRACE-2562](../mathematics/fixed-map/registration_trace_2562.md) | proved | `BGS-TRACE-2552`, `BGS-TRACE-2555`, `BGS-TRACE-2557`, `BGS-TRACE-501`, `BGS-TRACE-690`, `BGS-TRACE-899`, `BGS-TRACE-980` | None registered | 6 |
| [BGS-TRACE-2563](../mathematics/fixed-map/registration_trace_2563.md) | proved | `BGS-TRACE-1177`, `BGS-TRACE-2484`, `BGS-TRACE-2498`, `BGS-TRACE-2526`, `BGS-TRACE-2559` | None registered | 0 |
| [BGS-TRACE-2564](../mathematics/fixed-map/registration_trace_2564.md) | proved | `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2547`, `BGS-TRACE-2553`, `BGS-TRACE-2554`, `BGS-TRACE-2558`, `BGS-TRACE-2561` | None registered | 2 |
| [BGS-TRACE-2565](../mathematics/fixed-map/registration_trace_2565.md) | proved | `BGS-TRACE-2498`, `BGS-TRACE-2553`, `BGS-TRACE-2561`, `BGS-TRACE-2564` | None registered | 0 |
| [BGS-TRACE-2566](../mathematics/fixed-map/registration_trace_2566.md) | proved | `BGS-TRACE-1910`, `BGS-TRACE-1958`, `BGS-TRACE-2555`, `BGS-TRACE-2557`, `BGS-TRACE-2562`, `BGS-TRACE-501`, `BGS-TRACE-899`, `BGS-TRACE-980` | None registered | 1 |
| [BGS-TRACE-2567](../mathematics/fixed-map/registration_trace_2567.md) | proved | `BGS-TRACE-2552`, `BGS-TRACE-2557`, `BGS-TRACE-2562`, `BGS-TRACE-690`, `BGS-TRACE-899`, `BGS-TRACE-980` | None registered | 3 |
| [BGS-TRACE-2568](../mathematics/fixed-map/registration_trace_2568.md) | proved | `BGS-TRACE-1558`, `BGS-TRACE-2548`, `BGS-TRACE-2560`, `BGS-TRACE-632`, `BGS-TRACE-651` | None registered | 2 |
| [BGS-TRACE-2569](../mathematics/fixed-map/registration_trace_2569.md) | proved | `BGS-TRACE-2482`, `BGS-TRACE-2550` | None registered | 0 |
| [BGS-TRACE-2570](../mathematics/fixed-map/registration_trace_2570.md) | proved | `BGS-TRACE-2552`, `BGS-TRACE-2555`, `BGS-TRACE-2557`, `BGS-TRACE-2562`, `BGS-TRACE-2566`, `BGS-TRACE-899` | None registered | 0 |
| [BGS-TRACE-2571](../mathematics/fixed-map/registration_trace_2571.md) | proved | `BGS-TRACE-2552`, `BGS-TRACE-2557`, `BGS-TRACE-2562`, `BGS-TRACE-2567`, `BGS-TRACE-980` | None registered | 1 |
| [BGS-TRACE-2572](../mathematics/fixed-map/registration_trace_2572.md) | proved | `BGS-TRACE-2557`, `BGS-TRACE-2562`, `BGS-TRACE-2567`, `BGS-TRACE-2571`, `BGS-TRACE-980` | None registered | 0 |
| [BGS-TRACE-2573](../mathematics/fixed-map/registration_trace_2573.md) | proved | `BGS-TRACE-2519`, `BGS-TRACE-2531`, `BGS-TRACE-2547`, `BGS-TRACE-2553`, `BGS-TRACE-2564` | None registered | 0 |
| [BGS-TRACE-2574](../mathematics/fixed-map/registration_trace_2574.md) | proved | `BGS-TRACE-2551`, `BGS-TRACE-2552`, `BGS-TRACE-2557`, `BGS-TRACE-2562`, `BGS-TRACE-2567`, `BGS-TRACE-690`, `BGS-TRACE-980` | None registered | 0 |
| [BGS-TRACE-2575](../mathematics/fixed-map/registration_trace_2575.md) | proved | `BGS-FLOW-014`, `BGS-TRACE-2542`, `BGS-TRACE-2548` | None registered | 2 |
| [BGS-TRACE-2576](../mathematics/fixed-map/registration_trace_2576.md) | proved | `BGS-TRACE-1861`, `BGS-TRACE-1862`, `BGS-TRACE-1972` | None registered | 2 |
| [BGS-TRACE-2577](../mathematics/fixed-map/registration_trace_2577.md) | proved | `BGS-TRACE-1862`, `BGS-TRACE-2576` | None registered | 0 |
| [BGS-TRACE-2578](../mathematics/fixed-map/registration_trace_2578.md) | proved | `BGS-TRACE-1703`, `BGS-TRACE-1972` | None registered | 3 |
| [BGS-TRACE-2579](../mathematics/fixed-map/registration_trace_2579.md) | proved | `BGS-TRACE-2366`, `BGS-TRACE-2548` | None registered | 3 |
| [BGS-TRACE-2580](../mathematics/fixed-map/registration_trace_2580.md) | proved | `BGS-TRACE-2495`, `BGS-TRACE-2579` | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG` | 1 |
| [BGS-TRACE-2581](../mathematics/fixed-map/registration_trace_2581.md) | proved | `BGS-TRACE-2366`, `BGS-TRACE-2579` | `EXT-DHLM-2021-SINE-BETA-CANONICAL-DLR` | 2 |
| [BGS-TRACE-2582](../mathematics/fixed-map/registration_trace_2582.md) | proved | `BGS-TRACE-2581` | None registered | 4 |
| [BGS-TRACE-2583](../mathematics/fixed-map/registration_trace_2583.md) | proved | `BGS-TRACE-2579`, `BGS-TRACE-2581`, `BGS-TRACE-2582` | `EXT-DHLM-2021-SINE-BETA-CANONICAL-DLR` | 0 |
| [BGS-TRACE-2584](../mathematics/fixed-map/registration_trace_2584.md) | proved | `BGS-TRACE-2092`, `BGS-TRACE-2582`, `BGS-TRACE-786`, `BGS-TRACE-807` | None registered | 1 |
| [BGS-TRACE-2585](../mathematics/fixed-map/registration_trace_2585.md) | proved | `BGS-TRACE-2495`, `BGS-TRACE-2580` | None registered | 0 |
| [BGS-TRACE-2586](../mathematics/fixed-map/registration_trace_2586.md) | proved | `BGS-TRACE-1703`, `BGS-TRACE-1972`, `BGS-TRACE-1974` | None registered | 1 |
| [BGS-TRACE-2587](../mathematics/fixed-map/registration_trace_2587.md) | proved | `BGS-TRACE-1703`, `BGS-TRACE-1972`, `BGS-TRACE-2586` | None registered | 0 |
| [BGS-TRACE-2588](../mathematics/fixed-map/registration_trace_2588.md) | proved | `BGS-TRACE-1703`, `BGS-TRACE-1972`, `BGS-TRACE-2578` | None registered | 1 |
| [BGS-TRACE-2589](../mathematics/fixed-map/registration_trace_2589.md) | proved | `BGS-TRACE-1972`, `BGS-TRACE-2578`, `BGS-TRACE-2588` | None registered | 0 |
| [BGS-TRACE-2590](../mathematics/fixed-map/registration_trace_2590.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2446`, `BGS-TRACE-2466` | None registered | 0 |
| [BGS-TRACE-2591](../mathematics/fixed-map/registration_trace_2591.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2436` | None registered | 2 |
| [BGS-TRACE-2592](../mathematics/fixed-map/registration_trace_2592.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2591` | None registered | 1 |
| [BGS-TRACE-2593](../mathematics/fixed-map/registration_trace_2593.md) | proved | `BGS-TRACE-1558`, `BGS-TRACE-2568`, `BGS-TRACE-2592`, `BGS-TRACE-651` | None registered | 0 |
| [BGS-TRACE-2594](../mathematics/fixed-map/registration_trace_2594.md) | proved | `BGS-TRACE-2548`, `BGS-TRACE-2560`, `BGS-TRACE-2568`, `BGS-TRACE-2591` | None registered | 0 |
| [BGS-TRACE-2595](../mathematics/fixed-map/registration_trace_2595.md) | proved | `BGS-TRACE-1295`, `BGS-TRACE-1354`, `BGS-TRACE-826` | None registered | 1 |
| [BGS-TRACE-2596](../mathematics/fixed-map/registration_trace_2596.md) | proved | `BGS-TRACE-2045`, `BGS-TRACE-2595` | None registered | 0 |
| [BGS-TRACE-2597](../mathematics/fixed-map/registration_trace_2597.md) | proved | `BGS-TRACE-2582`, `BGS-TRACE-2584` | None registered | 0 |
| [BGS-TRACE-2598](../mathematics/fixed-map/registration_trace_2598.md) | proved | `BGS-TRACE-2209`, `BGS-TRACE-2582` | None registered | 0 |
| [BGS-TRACE-2599](../mathematics/fixed-map/registration_trace_2599.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2431` | None registered | 4 |
| [BGS-TRACE-2600](../mathematics/fixed-map/registration_trace_2600.md) | proved | `BGS-TRACE-2480`, `BGS-TRACE-2488`, `BGS-TRACE-2489`, `BGS-TRACE-2490`, `BGS-TRACE-2491` | None registered | 0 |
| [BGS-TRACE-2601](../mathematics/fixed-map/registration_trace_2601.md) | proved | `BGS-TRACE-1128`, `BGS-TRACE-113`, `BGS-TRACE-1132`, `BGS-TRACE-2488`, `BGS-TRACE-2491`, `BGS-TRACE-765` | None registered | 0 |
| [BGS-TRACE-2602](../mathematics/fixed-map/registration_trace_2602.md) | proved | `BGS-TRACE-2466`, `BGS-TRACE-556` | None registered | 1 |
| [BGS-TRACE-2603](../mathematics/fixed-map/registration_trace_2603.md) | proved | `BGS-FM-013`, `BGS-TRACE-2466`, `BGS-TRACE-2602`, `BGS-TRACE-556` | None registered | 0 |
| [BGS-TRACE-2604](../mathematics/fixed-map/registration_trace_2604.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1317`, `BGS-TRACE-1613`, `BGS-TRACE-1700`, `BGS-TRACE-1703`, `BGS-TRACE-1806`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-2576`, `BGS-TRACE-2578` | None registered | 0 |
| [BGS-TRACE-2605](../mathematics/fixed-map/registration_trace_2605.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-2399`, `BGS-TRACE-2411`, `BGS-TRACE-2431` | None registered | 3 |
| [BGS-TRACE-2606](../mathematics/fixed-map/registration_trace_2606.md) | proved | `BGS-TRACE-2480`, `BGS-TRACE-2487`, `BGS-TRACE-2490`, `BGS-TRACE-2492` | None registered | 2 |
| [BGS-TRACE-2607](../mathematics/fixed-map/registration_trace_2607.md) | proved | `BGS-TRACE-2490`, `BGS-TRACE-2575` | None registered | 7 |
| [BGS-TRACE-2608](../mathematics/fixed-map/registration_trace_2608.md) | proved | `BGS-TRACE-2490`, `BGS-TRACE-2575`, `BGS-TRACE-2606`, `BGS-TRACE-2607` | None registered | 5 |
| [BGS-TRACE-2609](../mathematics/fixed-map/registration_trace_2609.md) | proved | `BGS-TRACE-2003`, `BGS-TRACE-2006`, `BGS-TRACE-2490`, `BGS-TRACE-2605`, `BGS-TRACE-2607` | None registered | 15 |
| [BGS-TRACE-2610](../mathematics/fixed-map/registration_trace_2610.md) | proved | `BGS-TRACE-2477`, `BGS-TRACE-2482`, `BGS-TRACE-2490`, `BGS-TRACE-2607`, `BGS-TRACE-2608`, `BGS-TRACE-2609` | None registered | 3 |
| [BGS-TRACE-2611](../mathematics/fixed-map/registration_trace_2611.md) | proved | `BGS-TRACE-2067`, `BGS-TRACE-2068`, `BGS-TRACE-2607`, `BGS-TRACE-2609`, `BGS-TRACE-2610` | None registered | 2 |
| [BGS-TRACE-2612](../mathematics/fixed-map/registration_trace_2612.md) | proved | `BGS-TRACE-2477`, `BGS-TRACE-2482`, `BGS-TRACE-2490`, `BGS-TRACE-2606`, `BGS-TRACE-2608`, `BGS-TRACE-2609` | None registered | 8 |
| [BGS-TRACE-2613](../mathematics/fixed-map/registration_trace_2613.md) | proved | `BGS-TRACE-2477`, `BGS-TRACE-2612` | None registered | 2 |
| [BGS-TRACE-2614](../mathematics/fixed-map/registration_trace_2614.md) | proved | `BGS-TRACE-2477`, `BGS-TRACE-2490`, `BGS-TRACE-2605`, `BGS-TRACE-2608`, `BGS-TRACE-2612`, `BGS-TRACE-2613` | None registered | 5 |
| [BGS-TRACE-2615](../mathematics/fixed-map/registration_trace_2615.md) | proved | `BGS-TRACE-2490`, `BGS-TRACE-2607`, `BGS-TRACE-2608`, `BGS-TRACE-2609`, `BGS-TRACE-2610`, `BGS-TRACE-2611`, `BGS-TRACE-2612`, `BGS-TRACE-2614` | None registered | 4 |
| [BGS-TRACE-2616](../mathematics/fixed-map/registration_trace_2616.md) | proved | `BGS-TRACE-2612`, `BGS-TRACE-2613`, `BGS-TRACE-2614`, `BGS-TRACE-2615` | None registered | 0 |
| [BGS-TRACE-2617](../mathematics/fixed-map/registration_trace_2617.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1253`, `BGS-TRACE-1290`, `BGS-TRACE-1551`, `BGS-TRACE-1820`, `BGS-TRACE-1921`, `BGS-TRACE-2124`, `BGS-TRACE-2481`, `BGS-TRACE-765` | None registered | 12 |
| [BGS-TRACE-2618](../mathematics/fixed-map/registration_trace_2618.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1551`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-2617` | None registered | 3 |
| [BGS-TRACE-2619](../mathematics/fixed-map/registration_trace_2619.md) | proved | `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-2124`, `BGS-TRACE-2617`, `BGS-TRACE-2618` | None registered | 2 |
| [BGS-TRACE-2620](../mathematics/fixed-map/registration_trace_2620.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-1551`, `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-2617`, `BGS-TRACE-2618`, `BGS-TRACE-2619` | None registered | 1 |
| [BGS-TRACE-2621](../mathematics/fixed-map/registration_trace_2621.md) | proved | None registered | None registered | 6 |
| [BGS-TRACE-2622](../mathematics/fixed-map/registration_trace_2622.md) | proved | `BGS-TRACE-1112`, `BGS-TRACE-1380`, `BGS-TRACE-1970`, `BGS-TRACE-1978`, `BGS-TRACE-934` | None registered | 0 |
| [BGS-TRACE-2623](../mathematics/fixed-map/registration_trace_2623.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1255`, `BGS-TRACE-1297`, `BGS-TRACE-1303`, `BGS-TRACE-1304`, `BGS-TRACE-1307`, `BGS-TRACE-1889`, `BGS-TRACE-1892`, `BGS-TRACE-2121`, `BGS-TRACE-2124`, `BGS-TRACE-2617` | None registered | 1 |
| [BGS-TRACE-2624](../mathematics/fixed-map/registration_trace_2624.md) | proved | None registered | None registered | 0 |
| [BGS-TRACE-2625](../mathematics/fixed-map/registration_trace_2625.md) | proved | `BGS-TRACE-2617`, `BGS-TRACE-2618`, `BGS-TRACE-2619`, `BGS-TRACE-2620` | None registered | 3 |
| [BGS-TRACE-2626](../mathematics/fixed-map/registration_trace_2626.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1035` | `EXT-VDD-MILLER-1996-OMINIMAL-UNIFORM-FIBERS` | 2 |
| [BGS-TRACE-2627](../mathematics/fixed-map/registration_trace_2627.md) | proved | `BGS-TRACE-2049`, `BGS-TRACE-2052` | None registered | 2 |
| [BGS-TRACE-2628](../mathematics/fixed-map/registration_trace_2628.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1079`, `BGS-TRACE-2052`, `BGS-TRACE-2626`, `BGS-TRACE-2627` | None registered | 1 |
| [BGS-TRACE-2629](../mathematics/fixed-map/registration_trace_2629.md) | proved | `BGS-TRACE-1027`, `BGS-TRACE-1974`, `BGS-TRACE-2052`, `BGS-TRACE-2626`, `BGS-TRACE-2627`, `BGS-TRACE-2628` | None registered | 0 |
| [BGS-TRACE-2630](../mathematics/fixed-map/registration_trace_2630.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-2617` | None registered | 2 |
| [BGS-TRACE-2631](../mathematics/fixed-map/registration_trace_2631.md) | proved | `BGS-TRACE-1257`, `BGS-TRACE-1522`, `BGS-TRACE-2617` | None registered | 2 |
| [BGS-TRACE-2632](../mathematics/fixed-map/registration_trace_2632.md) | proved | `BGS-TRACE-1290`, `BGS-TRACE-2617`, `BGS-TRACE-2631` | None registered | 0 |
| [BGS-TRACE-2633](../mathematics/fixed-map/registration_trace_2633.md) | proved | `BGS-TRACE-2617`, `BGS-TRACE-2630`, `BGS-TRACE-2631` | None registered | 0 |
| [BGS-TRACE-2634](../mathematics/fixed-map/registration_trace_2634.md) | proved | None registered | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG`, `EXT-LYONS-2014-DPP-NA` | 3 |
| [BGS-TRACE-2635](../mathematics/fixed-map/registration_trace_2635.md) | proved | `BGS-TRACE-2621`, `BGS-TRACE-2634` | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG`, `EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN` | 3 |
| [BGS-TRACE-2636](../mathematics/fixed-map/registration_trace_2636.md) | proved | `BGS-TRACE-2623`, `BGS-TRACE-2625` | None registered | 8 |
| [BGS-TRACE-2637](../mathematics/fixed-map/registration_trace_2637.md) | proved | `BGS-TRACE-1972`, `BGS-TRACE-1974` | None registered | 2 |
| [BGS-TRACE-2638](../mathematics/fixed-map/registration_trace_2638.md) | proved | `BGS-TRACE-2490` | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG` | 1 |
| [BGS-TRACE-2639](../mathematics/fixed-map/registration_trace_2639.md) | proved | `BGS-TRACE-2490`, `BGS-TRACE-2621`, `BGS-TRACE-2635`, `BGS-TRACE-2638` | None registered | 1 |
| [BGS-TRACE-2640](../mathematics/fixed-map/registration_trace_2640.md) | proved | `BGS-TRACE-2634`, `BGS-TRACE-2635` | `EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG`, `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE` | 4 |
| [BGS-TRACE-2641](../mathematics/fixed-map/registration_trace_2641.md) | proved | `BGS-FLOW-014`, `BGS-FM-007`, `BGS-TRACE-2488`, `BGS-TRACE-2621`, `BGS-TRACE-2635`, `BGS-TRACE-2639` | `EXT-ERDOS-TURAN-1948-DISCREPANCY`, `EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN`, `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2642](../mathematics/fixed-map/registration_trace_2642.md) | proved | `BGS-TRACE-2488`, `BGS-TRACE-2641` | None registered | 2 |
| [BGS-TRACE-2643](../mathematics/fixed-map/registration_trace_2643.md) | proved | `BGS-TRACE-2634`, `BGS-TRACE-2641`, `BGS-TRACE-2642` | None registered | 0 |
| [BGS-TRACE-2644](../mathematics/fixed-map/registration_trace_2644.md) | proved | `BGS-TRACE-1972`, `BGS-TRACE-1974`, `BGS-TRACE-2637` | None registered | 1 |
| [BGS-TRACE-2645](../mathematics/fixed-map/registration_trace_2645.md) | proved | `BGS-TRACE-2637`, `BGS-TRACE-2644` | None registered | 0 |
| [BGS-TRACE-2646](../mathematics/fixed-map/registration_trace_2646.md) | proved | `BGS-TRACE-2625`, `BGS-TRACE-2636` | None registered | 6 |
| [BGS-TRACE-2647](../mathematics/fixed-map/registration_trace_2647.md) | proved | `BGS-TRACE-2625`, `BGS-TRACE-2646` | None registered | 3 |
| [BGS-TRACE-2648](../mathematics/fixed-map/registration_trace_2648.md) | proved | `BGS-TRACE-2647` | None registered | 1 |
| [BGS-TRACE-2649](../mathematics/fixed-map/registration_trace_2649.md) | proved | `BGS-TRACE-2647`, `BGS-TRACE-2648` | None registered | 0 |
| [BGS-TRACE-2650](../mathematics/fixed-map/registration_trace_2650.md) | proved | `BGS-TRACE-2636`, `BGS-TRACE-2646` | None registered | 11 |
| [BGS-TRACE-2651](../mathematics/fixed-map/registration_trace_2651.md) | proved | `BGS-TRACE-2636`, `BGS-TRACE-2650` | None registered | 1 |
| [BGS-TRACE-2652](../mathematics/fixed-map/registration_trace_2652.md) | proved | `BGS-TRACE-2646`, `BGS-TRACE-2650` | None registered | 2 |
| [BGS-TRACE-2653](../mathematics/fixed-map/registration_trace_2653.md) | proved | `BGS-TRACE-2650`, `BGS-TRACE-2651`, `BGS-TRACE-2652` | None registered | 0 |
| [BGS-TRACE-2654](../mathematics/fixed-map/registration_trace_2654.md) | proved | `BGS-TRACE-2636`, `BGS-TRACE-2650` | None registered | 2 |
| [BGS-TRACE-2655](../mathematics/fixed-map/registration_trace_2655.md) | proved | `BGS-TRACE-2650`, `BGS-TRACE-2654` | None registered | 2 |
| [BGS-TRACE-2656](../mathematics/fixed-map/registration_trace_2656.md) | proved | `BGS-TRACE-2646`, `BGS-TRACE-2650`, `BGS-TRACE-2655` | None registered | 2 |
| [BGS-TRACE-2657](../mathematics/fixed-map/registration_trace_2657.md) | proved | `BGS-TRACE-2656` | None registered | 0 |
| [BGS-TRACE-2658](../mathematics/fixed-map/registration_trace_2658.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2640` | `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE`, `EXT-GHANMI-2017`, `EXT-KANNO-2006-RATIONAL-UNITARY-CHARACTER` | 5 |
| [BGS-TRACE-2659](../mathematics/fixed-map/registration_trace_2659.md) | proved | `BGS-TRACE-2658` | `EXT-JOHANSSON-LAMBERT-2021-MULTIVARIATE-HAAR-TRACES` | 2 |
| [BGS-TRACE-2660](../mathematics/fixed-map/registration_trace_2660.md) | proved | `BGS-TRACE-2640` | `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE` | 3 |
| [BGS-TRACE-2661](../mathematics/fixed-map/registration_trace_2661.md) | proved | `BGS-TRACE-2659`, `BGS-TRACE-2660` | None registered | 0 |
| [BGS-TRACE-2662](../mathematics/fixed-map/registration_trace_2662.md) | proved | `BGS-TRACE-2640`, `BGS-TRACE-2642` | `EXT-FORRESTER-1996` | 1 |
| [BGS-TRACE-2663](../mathematics/fixed-map/registration_trace_2663.md) | proved | `BGS-TRACE-2658`, `BGS-TRACE-2662` | None registered | 0 |
| [BGS-TRACE-2664](../mathematics/fixed-map/registration_trace_2664.md) | proved | `BGS-TRACE-2640`, `BGS-TRACE-2658` | `EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN` | 0 |
| [BGS-TRACE-2665](../mathematics/fixed-map/registration_trace_2665.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2454`, `BGS-TRACE-2658`, `BGS-TRACE-2660`, `BGS-TRACE-827` | `EXT-DIACONIS-SHAHSHAHANI-1994-UNITARY-TRACE`, `EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN` | 1 |
| [BGS-TRACE-2666](../mathematics/fixed-map/registration_trace_2666.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-2454`, `BGS-TRACE-2658`, `BGS-TRACE-2659`, `BGS-TRACE-2660`, `BGS-TRACE-2665`, `BGS-TRACE-827` | None registered | 0 |
| [BGS-TRACE-2667](../mathematics/fixed-map/registration_trace_2667.md) | proved | `BGS-TRACE-2630` | None registered | 2 |
| [BGS-TRACE-2668](../mathematics/fixed-map/registration_trace_2668.md) | proved | `BGS-TRACE-2617`, `BGS-TRACE-2667` | None registered | 1 |
| [BGS-TRACE-2669](../mathematics/fixed-map/registration_trace_2669.md) | proved | `BGS-TRACE-2667`, `BGS-TRACE-2668` | None registered | 0 |
| [BGS-TRACE-2670](../mathematics/fixed-map/registration_trace_2670.md) | proved | `BGS-TRACE-2636`, `BGS-TRACE-2646`, `BGS-TRACE-2650`, `BGS-TRACE-2652`, `BGS-TRACE-2654` | None registered | 6 |
| [BGS-TRACE-2671](../mathematics/fixed-map/registration_trace_2671.md) | proved | `BGS-TRACE-2670` | None registered | 1 |
| [BGS-TRACE-2672](../mathematics/fixed-map/registration_trace_2672.md) | proved | `BGS-TRACE-2647`, `BGS-TRACE-2671` | None registered | 2 |
| [BGS-TRACE-2673](../mathematics/fixed-map/registration_trace_2673.md) | proved | `BGS-TRACE-2650`, `BGS-TRACE-2670`, `BGS-TRACE-2672` | None registered | 4 |
| [BGS-TRACE-2674](../mathematics/fixed-map/registration_trace_2674.md) | proved | `BGS-TRACE-2673` | `EXT-BARNUM-GRAYDON-WILCE-2020-JORDAN-STRUCTURE` | 1 |
| [BGS-TRACE-2675](../mathematics/fixed-map/registration_trace_2675.md) | proved | `BGS-TRACE-2617`, `BGS-TRACE-2636` | None registered | 2 |
| [BGS-TRACE-2676](../mathematics/fixed-map/registration_trace_2676.md) | proved | `BGS-TRACE-2646`, `BGS-TRACE-2650`, `BGS-TRACE-2656`, `BGS-TRACE-2675` | None registered | 1 |
| [BGS-TRACE-2677](../mathematics/fixed-map/registration_trace_2677.md) | proved | `BGS-TRACE-2636`, `BGS-TRACE-2655`, `BGS-TRACE-2675`, `BGS-TRACE-2676` | None registered | 0 |
| [BGS-TRACE-2683](../mathematics/fixed-map/registration_trace_2683.md) | proved | `BGS-TRACE-2480`, `BGS-TRACE-2490`, `BGS-TRACE-2607`, `BGS-TRACE-2608`, `BGS-TRACE-2609`, `BGS-TRACE-2610`, `BGS-TRACE-2611` | `EXT-KLZF-2022` | 5 |
| [BGS-TRACE-2684](../mathematics/fixed-map/registration_trace_2684.md) | proved | `BGS-TRACE-2607`, `BGS-TRACE-2609`, `BGS-TRACE-2683` | `EXT-NAJNUDEL-VIRAG-2021-BEAD`, `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2693](../mathematics/fixed-map/registration_trace_2693.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2684` | `EXT-NAJNUDEL-VIRAG-2021-BEAD` | 1 |
| [BGS-TRACE-2695](../mathematics/fixed-map/registration_trace_2695.md) | proved | `BGS-TRACE-2693` | `EXT-COTLAR-COMEZ-2006`, `EXT-NAJNUDEL-VIRAG-2021-BEAD` | 4 |
| [BGS-TRACE-2696](../mathematics/fixed-map/registration_trace_2696.md) | proved | `BGS-TRACE-2412`, `BGS-TRACE-2695` | None registered | 0 |
| [BGS-TRACE-2703](../mathematics/fixed-map/registration_trace_2703.md) | proved | `BGS-TRACE-2695` | None registered | 0 |
| [BGS-TRACE-2713](../mathematics/fixed-map/registration_trace_2713.md) | proved | `BGS-TRACE-2477`, `BGS-TRACE-2480`, `BGS-TRACE-2609`, `BGS-TRACE-2683`, `BGS-TRACE-2695` | `EXT-KLZF-2022` | 4 |
| [BGS-TRACE-2714](../mathematics/fixed-map/registration_trace_2714.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2713` | None registered | 1 |
| [BGS-TRACE-2715](../mathematics/fixed-map/registration_trace_2715.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2025`, `BGS-TRACE-2609`, `BGS-TRACE-2713`, `BGS-TRACE-2714` | None registered | 1 |
| [BGS-TRACE-2716](../mathematics/fixed-map/registration_trace_2716.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2683`, `BGS-TRACE-2713` | `EXT-KLZF-2022` | 2 |
| [BGS-TRACE-2717](../mathematics/fixed-map/registration_trace_2717.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2716` | None registered | 1 |
| [BGS-TRACE-2718](../mathematics/fixed-map/registration_trace_2718.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1879`, `BGS-TRACE-1898`, `BGS-TRACE-625`, `BGS-TRACE-684` | None registered | 2 |
| [BGS-TRACE-2719](../mathematics/fixed-map/registration_trace_2719.md) | proved | `BGS-TRACE-1249`, `BGS-TRACE-1879`, `BGS-TRACE-1950`, `BGS-TRACE-2718`, `BGS-TRACE-609`, `BGS-TRACE-625` | None registered | 1 |
| [BGS-TRACE-2720](../mathematics/fixed-map/registration_trace_2720.md) | proved | `BGS-TRACE-1950`, `BGS-TRACE-2718`, `BGS-TRACE-2719` | None registered | 1 |
| [BGS-TRACE-2721](../mathematics/fixed-map/registration_trace_2721.md) | proved | `BGS-TRACE-1239`, `BGS-TRACE-1249`, `BGS-TRACE-1972`, `BGS-TRACE-2279`, `BGS-TRACE-2720`, `BGS-TRACE-502`, `BGS-TRACE-522`, `BGS-TRACE-684` | None registered | 1 |
| [BGS-TRACE-2722](../mathematics/fixed-map/registration_trace_2722.md) | proved | `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1249`, `BGS-TRACE-1950`, `BGS-TRACE-2464`, `BGS-TRACE-2465`, `BGS-TRACE-2721` | None registered | 1 |
| [BGS-TRACE-2723](../mathematics/fixed-map/registration_trace_2723.md) | proved | `BGS-TRACE-2612`, `BGS-TRACE-2683` | `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2724](../mathematics/fixed-map/registration_trace_2724.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2615`, `BGS-TRACE-2723` | `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2725](../mathematics/fixed-map/registration_trace_2725.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2612`, `BGS-TRACE-2614`, `BGS-TRACE-2724` | None registered | 0 |
| [BGS-TRACE-2726](../mathematics/fixed-map/registration_trace_2726.md) | proved | `BGS-TRACE-2609`, `BGS-TRACE-2612`, `BGS-TRACE-2614`, `BGS-TRACE-2615`, `BGS-TRACE-2683`, `BGS-TRACE-2716`, `BGS-TRACE-2717`, `BGS-TRACE-2723`, `BGS-TRACE-2724` | None registered | 0 |
| [BGS-TRACE-2727](../mathematics/fixed-map/registration_trace_2727.md) | proved | `BGS-TRACE-2612`, `BGS-TRACE-2614`, `BGS-TRACE-2615` | `EXT-SOSH-2000` | 0 |
| [BGS-TRACE-2728](../mathematics/fixed-map/registration_trace_2728.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-1256`, `BGS-TRACE-1485`, `BGS-TRACE-1486`, `BGS-TRACE-1490`, `BGS-TRACE-1492`, `BGS-TRACE-1495`, `BGS-TRACE-1500`, `BGS-TRACE-1589`, `BGS-TRACE-599`, `BGS-TRACE-768`, `BGS-TRACE-772` | None registered | 5 |
| [BGS-TRACE-2729](../mathematics/fixed-map/registration_trace_2729.md) | proved | `BGS-TRACE-1486`, `BGS-TRACE-1490`, `BGS-TRACE-1495`, `BGS-TRACE-1500`, `BGS-TRACE-2728` | `EXT-MARIN-2011-HOOK`, `EXT-RAM-REMMEL-1997-FROBENIUS` | 2 |
| [BGS-TRACE-2730](../mathematics/fixed-map/registration_trace_2730.md) | proved | `BGS-TRACE-1132`, `BGS-TRACE-1208`, `BGS-TRACE-1210`, `BGS-TRACE-1249`, `BGS-TRACE-1256`, `BGS-TRACE-1397`, `BGS-TRACE-1486`, `BGS-TRACE-1508`, `BGS-TRACE-1523`, `BGS-TRACE-2728`, `BGS-TRACE-2729`, `BGS-TRACE-768` | `EXT-MARIN-2011-HOOK`, `EXT-RAM-REMMEL-1997-FROBENIUS` | 5 |
| [BGS-TRACE-2731](../mathematics/fixed-map/registration_trace_2731.md) | proved | `BGS-TRACE-1221`, `BGS-TRACE-1249`, `BGS-TRACE-1486`, `BGS-TRACE-2728`, `BGS-TRACE-2730`, `BGS-TRACE-625` | None registered | 4 |
| [BGS-TRACE-2732](../mathematics/fixed-map/registration_trace_2732.md) | proved | `BGS-TRACE-1210`, `BGS-TRACE-1249`, `BGS-TRACE-2730`, `BGS-TRACE-2731` | None registered | 3 |
| [BGS-TRACE-2733](../mathematics/fixed-map/registration_trace_2733.md) | proved | `BGS-TRACE-2730`, `BGS-TRACE-2731`, `BGS-TRACE-2732` | None registered | 2 |
| [BGS-TRACE-2734](../mathematics/fixed-map/registration_trace_2734.md) | proved | `BGS-TRACE-1490`, `BGS-TRACE-1495`, `BGS-TRACE-2728`, `BGS-TRACE-2729`, `BGS-TRACE-2730`, `BGS-TRACE-2731`, `BGS-TRACE-2732`, `BGS-TRACE-2733` | None registered | 1 |
| [BGS-TRACE-2735](../mathematics/fixed-map/registration_trace_2735.md) | proved | `BGS-TRACE-112`, `BGS-TRACE-1249`, `BGS-TRACE-1256`, `BGS-TRACE-1486`, `BGS-TRACE-1523`, `BGS-TRACE-2728`, `BGS-TRACE-2730`, `BGS-TRACE-2731`, `BGS-TRACE-2732`, `BGS-TRACE-2733`, `BGS-TRACE-2734`, `BGS-TRACE-765`, `BGS-TRACE-768` | None registered | 0 |
| [BGS-TRACE-2736](../mathematics/fixed-map/registration_trace_2736.md) | proved | `BGS-TRACE-2132`, `BGS-TRACE-2672`, `BGS-TRACE-2673`, `BGS-TRACE-2674` | `EXT-ETINGOF-2024-TYPEA-DIMENSION`, `EXT-ETINGOF-2026-COMPACT` | 3 |
| [BGS-TRACE-2737](../mathematics/fixed-map/registration_trace_2737.md) | proved | `BGS-TRACE-2132`, `BGS-TRACE-2673`, `BGS-TRACE-2736` | None registered | 2 |
| [BGS-TRACE-2738](../mathematics/fixed-map/registration_trace_2738.md) | proved | `BGS-TRACE-2670`, `BGS-TRACE-2736`, `BGS-TRACE-2737` | `EXT-ETINGOF-2024-TYPEA-DIMENSION` | 1 |
| [BGS-TRACE-2739](../mathematics/fixed-map/registration_trace_2739.md) | proved | `BGS-TRACE-2722`, `BGS-TRACE-434`, `BGS-TRACE-435` | None registered | 0 |
| [BGS-TRACE-2740](../mathematics/fixed-map/registration_trace_2740.md) | proved | `BGS-TRACE-433`, `BGS-TRACE-732`, `BGS-TRACE-823`, `BGS-TRACE-824` | None registered | 0 |
| [BGS-TRACE-2741](../mathematics/fixed-map/registration_trace_2741.md) | proved | `BGS-TRACE-1458`, `BGS-TRACE-1992`, `BGS-TRACE-2092`, `BGS-TRACE-2094`, `BGS-TRACE-2684`, `BGS-TRACE-2695`, `BGS-TRACE-825`, `BGS-TRACE-832`, `BGS-TRACE-994` | `EXT-NAJNUDEL-VIRAG-2021-BEAD` | 0 |
| [BGS-TRACE-2742](../mathematics/fixed-map/registration_trace_2742.md) | proved | `BGS-TRACE-2011`, `BGS-TRACE-2713`, `BGS-TRACE-2715`, `BGS-TRACE-434` | `EXT-SOSH-2000` | 0 |
| [BGS-TRACE-2743](../mathematics/fixed-map/registration_trace_2743.md) | proved | `BGS-TRACE-1599`, `BGS-TRACE-2011`, `BGS-TRACE-2036`, `BGS-TRACE-2092`, `BGS-TRACE-832` | None registered | 3 |
| [BGS-TRACE-2744](../mathematics/fixed-map/registration_trace_2744.md) | proved | `BGS-TRACE-1599`, `BGS-TRACE-2011`, `BGS-TRACE-2025`, `BGS-TRACE-2036`, `BGS-TRACE-2743` | None registered | 0 |
| [BGS-TRACE-2745](../mathematics/fixed-map/registration_trace_2745.md) | proved | `BGS-TRACE-1600`, `BGS-TRACE-1891`, `BGS-TRACE-2543`, `BGS-TRACE-2743`, `BGS-TRACE-807` | None registered | 0 |
| [BGS-TRACE-2746](../mathematics/fixed-map/registration_trace_2746.md) | proved | `BGS-TRACE-2599`, `BGS-TRACE-2621` | `EXT-SOSH-2000` | 2 |
| [BGS-TRACE-2747](../mathematics/fixed-map/registration_trace_2747.md) | proved | `BGS-TRACE-1600`, `BGS-TRACE-1891`, `BGS-TRACE-2543`, `BGS-TRACE-786`, `BGS-TRACE-832`, `BGS-TRACE-846` | `EXT-LYONS-2014-DPP-NA`, `EXT-SOSH-2000` | 0 |
| [BGS-TRACE-2748](../mathematics/fixed-map/registration_trace_2748.md) | proved | `BGS-TRACE-2599`, `BGS-TRACE-2605`, `BGS-TRACE-2621`, `BGS-TRACE-2746` | `EXT-SOSH-2000` | 1 |
| [BGS-TRACE-2749](../mathematics/fixed-map/registration_trace_2749.md) | proved | `BGS-TRACE-1868`, `BGS-TRACE-824` | None registered | 1 |
| [BGS-TRACE-2750](../mathematics/fixed-map/registration_trace_2750.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1115`, `BGS-TRACE-2743`, `BGS-TRACE-2749` | None registered | 4 |
| [BGS-TRACE-2751](../mathematics/fixed-map/registration_trace_2751.md) | proved | `BGS-FM-008`, `BGS-FM-038`, `BGS-TRACE-1005`, `BGS-TRACE-1115`, `BGS-TRACE-2750`, `BGS-TRACE-457` | `EXT-POPESCU-2023` | 13 |
| [BGS-TRACE-2752](../mathematics/fixed-map/registration_trace_2752.md) | proved | `BGS-TRACE-2750`, `BGS-TRACE-2751`, `BGS-TRACE-433` | None registered | 1 |
| [BGS-TRACE-2753](../mathematics/fixed-map/registration_trace_2753.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1115`, `BGS-TRACE-2750`, `BGS-TRACE-2751`, `BGS-TRACE-2752` | None registered | 2 |
| [BGS-TRACE-2754](../mathematics/fixed-map/registration_trace_2754.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1115`, `BGS-TRACE-2751`, `BGS-TRACE-2753`, `BGS-TRACE-824` | None registered | 2 |
| [BGS-TRACE-2755](../mathematics/fixed-map/registration_trace_2755.md) | proved | `BGS-TRACE-2132`, `BGS-TRACE-2670`, `BGS-TRACE-2673`, `BGS-TRACE-2736`, `BGS-TRACE-2737`, `BGS-TRACE-2738` | `EXT-ETINGOF-2024-TYPEA-DIMENSION`, `EXT-ETINGOF-2026-COMPACT` | 0 |
| [BGS-TRACE-2756](../mathematics/fixed-map/registration_trace_2756.md) | proved | `BGS-TRACE-1258`, `BGS-TRACE-2751`, `BGS-TRACE-433`, `BGS-TRACE-434` | None registered | 2 |
| [BGS-TRACE-2757](../mathematics/fixed-map/registration_trace_2757.md) | proved | None registered | `EXT-MARIN-2011-HOOK`, `EXT-RAM-REMMEL-1997-FROBENIUS` | 0 |
| [BGS-TRACE-2758](../mathematics/fixed-map/registration_trace_2758.md) | proved | `BGS-TRACE-2599`, `BGS-TRACE-2621`, `BGS-TRACE-2746` | None registered | 1 |
| [BGS-TRACE-2759](../mathematics/fixed-map/registration_trace_2759.md) | proved | `BGS-TRACE-2599`, `BGS-TRACE-2748`, `BGS-TRACE-2758` | None registered | 0 |
| [BGS-TRACE-2760](../mathematics/fixed-map/registration_trace_2760.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1115`, `BGS-TRACE-2751`, `BGS-TRACE-2753`, `BGS-TRACE-2754`, `BGS-TRACE-824` | None registered | 1 |
| [BGS-TRACE-2761](../mathematics/fixed-map/registration_trace_2761.md) | proved | `BGS-FM-008`, `BGS-TRACE-2751`, `BGS-TRACE-2754`, `BGS-TRACE-2760` | `EXT-POPESCU-2023` | 1 |
| [BGS-TRACE-2762](../mathematics/fixed-map/registration_trace_2762.md) | proved | `BGS-FM-008`, `BGS-TRACE-2751`, `BGS-TRACE-2761` | `EXT-POPESCU-2023` | 2 |
| [BGS-TRACE-2763](../mathematics/fixed-map/registration_trace_2763.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1258`, `BGS-TRACE-2751`, `BGS-TRACE-2756`, `BGS-TRACE-433`, `BGS-TRACE-434` | None registered | 1 |
| [BGS-TRACE-2764](../mathematics/fixed-map/registration_trace_2764.md) | proved | `BGS-TRACE-2650`, `BGS-TRACE-2670` | None registered | 1 |
| [BGS-TRACE-2765](../mathematics/fixed-map/registration_trace_2765.md) | proved | `BGS-TRACE-2650`, `BGS-TRACE-2670`, `BGS-TRACE-2764` | None registered | 0 |
| [BGS-TRACE-2766](../mathematics/fixed-map/registration_trace_2766.md) | proved | `BGS-TRACE-1005`, `BGS-TRACE-1115`, `BGS-TRACE-2750`, `BGS-TRACE-2751`, `BGS-TRACE-2762` | None registered | 1 |
| [BGS-TRACE-2767](../mathematics/fixed-map/registration_trace_2767.md) | proved | `BGS-FM-008`, `BGS-TRACE-1743`, `BGS-TRACE-2751`, `BGS-TRACE-2762`, `BGS-TRACE-2766` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2768](../mathematics/fixed-map/registration_trace_2768.md) | proved | `BGS-TRACE-1743`, `BGS-TRACE-2050`, `BGS-TRACE-2751` | None registered | 1 |
| [BGS-TRACE-2769](../mathematics/fixed-map/registration_trace_2769.md) | proved | `BGS-TRACE-113`, `BGS-TRACE-1258`, `BGS-TRACE-2751`, `BGS-TRACE-2756`, `BGS-TRACE-2763`, `BGS-TRACE-433`, `BGS-TRACE-434` | None registered | 0 |
| [BGS-TRACE-2770](../mathematics/fixed-map/registration_trace_2770.md) | proved | `BGS-FM-008`, `BGS-TRACE-1005`, `BGS-TRACE-1354`, `BGS-TRACE-1743`, `BGS-TRACE-2050`, `BGS-TRACE-2751`, `BGS-TRACE-2768` | `EXT-POPESCU-2023` | 0 |
| [BGS-TRACE-2771](../mathematics/fixed-map/registration_trace_2771.md) | proved | None registered | `EXT-SOSH-2000` | 1 |
| [BGS-TRACE-2772](../mathematics/fixed-map/registration_trace_2772.md) | proved | `BGS-TRACE-2771` | `EXT-DLMF-GAMMA-COMMON-POWERS`, `EXT-DLMF-ZETA-COMMON-POWERS` | 0 |
| [BGS-TRACE-2773](../mathematics/fixed-map/registration_trace_2773.md) | proved | `BGS-TRACE-2617` | None registered | 1 |
| [BGS-TRACE-2774](../mathematics/fixed-map/registration_trace_2774.md) | proved | `BGS-TRACE-1253`, `BGS-TRACE-1308`, `BGS-TRACE-1878`, `BGS-TRACE-2148`, `BGS-TRACE-2636`, `BGS-TRACE-2773` | None registered | 0 |
| [BGS-TRACE-2780](../mathematics/fixed-map/registration_trace_2780.md) | proved | `BGS-FM-001`, `BGS-TRACE-113` | None registered | 1 |
| [BGS-TRACE-2781](../mathematics/fixed-map/registration_trace_2781.md) | proved | `BGS-FM-001`, `BGS-TRACE-113`, `BGS-TRACE-2780` | None registered | 0 |
