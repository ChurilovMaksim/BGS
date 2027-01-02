#!/usr/bin/env python3
"""Execute maintained Python/C++ verifiers with source and log hashes.

Execution coverage is not a proof audit. Generated evidence stays below --logs.
Both certificate replays run after their respective producers have completed.
"""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.metadata
import json
import os
import shutil
from pathlib import Path
import platform
import re
import shlex
import signal
import stat
import subprocess
import sys
import time
import tempfile

from workspace_sources import git_root, read_manifest, validate
from workspace_sharding import digest as plan_digest, make_plan, owner

ROOT=Path(__file__).resolve().parents[2]

# These replays expose durable evidence modes. Keep their fresh outputs under
# --logs so the CI artifact upload preserves new results even after failure.
REPLAY_ARTIFACT_OPTIONS = {
    'verify_groth_20270101_bead_uniform_h_and_broad_tail_finite_controls': '--output',
    'verify_groth_20270101_finite_bead_signed_abel_drop_identities': '--output',
    'verify_groth_20270101_general_weight_bead_finite_controls': '--output',
    'verify_groth_20270101_single_phase_bead_finite_controls': '--output',
    'intermediate_old_layers_certificates': '--replay-output-dir',
    'charge_strengthening_replay': '--output-dir',
    'balanced_pair_schur': '--output-dir',
    'research_checkpoint_replay': '--output-dir',
    'wave2_portable_replay': '--output-dir',
    'wave3_checked_replay': '--output-dir',
    'fractional_hamming_replay': '--output-dir',
    'fractional_hamming_full_end_2_1': '--output-dir',
    'fractional_hamming_full_end_2_2': '--output-dir',
    'fractional_hamming_full_end_2_3': '--output-dir',
    'fractional_hamming_full_end_3_2': '--output-dir',
    'fractional_hamming_top_gram': '--output-dir',
    'fractional_hamming_torus': '--output-dir',
    'fractional_hamming_network': '--output-dir',
    'fractional_hamming_offcharge_bound': '--output-dir',
}


# Only explicit dispatcher output contracts are checked. A stdout-only
# verifier is not required to write a file. For directory-producing routes,
# name the concrete artifacts their maintained entrypoints promise.
OUTPUT_DIRECTORY_FILES = {
    'actual_algebra_check': ('actual_algebra_results.json',),
    'actual_factor_check': ('actual_factor_results.json',),
    'actual_field_check': ('actual_field_results.json',),
    'actual_casoratian_check': ('actual_casoratian_results.json',),
    'frozen_antireversor': ('certificate_result.json', 'certificate_polynomial.csv', 'certificate_polynomial_7.csv'),
    'replay_spectral_corpus': ('receipt.json',),
    'intermediate_old_layers_certificates': tuple(f'{i}/actual.json' for i in range(6)),
    'balanced_pair_schur': ('execution_manifest.json', 'comparison.json'),
    'charge_strengthening_replay': ('replay_manifest.json',),
    'research_checkpoint_replay': ('replay_manifest.json',),
    'wave2_portable_replay': ('replay_manifest.json',),
    'wave3_checked_replay': ('replay_manifest.json',),
    **{name: ('execution_receipt.json',) for name in REPLAY_ARTIFACT_OPTIONS
       if name.startswith('fractional_hamming_')},
}


def required_output_files(name: str, command: list[str]) -> list[Path]:
    """Return only concrete files promised by this dispatched invocation."""
    paths = []
    for option in ('--output', '--output-dir', '--replay-output-dir', '--replay'):
        if option not in command:
            continue
        target = Path(command[command.index(option)+1])
        if name in OUTPUT_DIRECTORY_FILES and option != '--replay':
            paths.extend(target / rel for rel in OUTPUT_DIRECTORY_FILES[name])
        elif option in ('--output-dir', '--replay-output-dir'):
            raise ValueError(f'No named output-artifact contract for {name}: {option}')
        else:
            paths.append(target)
    return paths


def artifact_fingerprint(path: Path, logs: Path) -> tuple | None:
    """Reject symlink/nonregular targets and symlink ancestors before reading.

    A missing file is allowed before execution. A returned fingerprint includes
    both content and file identity/timestamps so untouched stale output is not
    accepted as newly produced, even if its bytes look valid.
    """
    path = path.absolute()
    logs = logs.absolute()
    if not path.is_relative_to(logs):
        raise ValueError(f'Declared output must be under logs: {path}')
    for q in (path, *path.parents):
        if q == logs:
            break
        if q.is_symlink():
            raise ValueError(f'Declared output is a symlink or has a symlink ancestor: {q}')
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(info.st_mode):
        raise ValueError(f'Declared output is not a regular file: {path}')
    h = sha256(path)
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns, h)


# One unchanged exact N4 packet now has a declared 600 CPU / 660 wall budget.
# Keep its aggregate watchdog finite with room for the other packet controls.
CHECK_TIMEOUT_SECONDS = {'research_checkpoint_replay': 900}


def check_timeout_seconds(name):
    return CHECK_TIMEOUT_SECONDS.get(name, 360)


def run_bounded_command(cmd, *, cwd, env, stream, timeout):
    """Preserve the exit contract; on POSIX kill the verifier's process group.

    subprocess.run(timeout=...) kills the direct child only. A verifier may
    dispatch other subprocesses; if it times out, those ordinary descendants
    must not continue writing artifacts or consuming the next worker's budget.
    Detached sessions are outside this watchdog's scope. Non-POSIX execution
    retains the prior direct-child behavior.
    """
    kwargs = dict(cwd=cwd, env=env, stdout=stream, stderr=subprocess.STDOUT)
    if os.name != 'posix':
        try:
            return subprocess.run(cmd, **kwargs, timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            return 124
    with subprocess.Popen(cmd, **kwargs, start_new_session=True) as proc:
        try:
            return proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                # The entire group exited between timeout and kill.
                pass
            finally:
                proc.wait()
            return 124


def progress_event(stream, event, **fields):
    """Append one parseable receipt record; never imply whole-run success."""
    stream.write(json.dumps({'event': event, **fields}, ensure_ascii=False) + '\n')
    stream.flush()


def collect_checks(items, check, workers, progress):
    """Immediate completion receipts, deterministic original order in final data."""
    rows = [None] * len(items)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(check, item): i for i, item in enumerate(items)}
        for future in as_completed(futures):
            i = futures[future]
            try:
                row = future.result()
            except Exception as exc:
                progress_event(progress, 'runner_error', index=i, name=items[i][0],
                               error_type=type(exc).__name__, detail=str(exc))
                raise
            rows[i] = row
            progress_event(progress, 'check_completed', index=i, row=row)
    if any(row is None for row in rows):
        raise RuntimeError('Missing verifier completion receipt')
    return rows


def replay_artifact_args(name: str, certificate_directory: Path) -> list[str]:
    option = REPLAY_ARTIFACT_OPTIONS.get(name)
    return [option, str(certificate_directory / name)] if option else []


# These exact reviewed handoff programs are executable top-level scripts:
# they deliberately have no __main__ sentinel. Explicitly include them rather
# than allowing the discovery heuristic to silently omit new scientific checks.
HILBERT_STANDALONE_CHECKS = frozenset({
    'check_bandlimited_winding_highpass',
    'check_critical_prefix_transport',
    'check_multi_arc_quotient_entropy',
    'check_native_clean_high_power',
    'check_native_clean_twenty_one',
    'check_native_topological_cluster_entropy',
    'check_regularized_clark_transfer',
    'check_whole_geometric_cluster_pairs',
    'check_winding_variance_interpolation',
    'replay_clean_high_power',
    'replay_counting_staircase',
    'replay_primitive_log_clark',
    'verify_native_explicit_stretched_log_signed_row_raw_congruence_deletion',
    'verify_native_explicit_stretched_log_alphabet_filtered_growing_echo_design',
    'verify_native_independent_generator_phase_optimal_linear_factorial_rate',
    'verify_native_general_cyclotomic_displacement_total_seam_and_exact_nonvanishing',
    'verify_native_antiperiodic_displacement_total_seam_and_exact_nonvanishing',
    'verify_native_independent_generator_phase_all_order_log_transport',
    'verify_native_broad_difference_plateau_wiener_cost_barrier',
    'verify_native_multitime_plateau_wiener_tensor_dual_barrier',
    'verify_native_prime_power_unique_center_and_signed_static_difference_seam',
    'verify_native_quantitative_generator_phase_weak_transfer',
    'verify_native_eigenvector_overlap_abel',
    'verify_native_super_planck_weighted_overlap_obstruction',
    'verify_arbitrary_weighted_soft_marker_nuclear_deletion',
    'verify_native_proper_period_displacement_exact_cyclic_difference_fold',
    'verify_native_equal_clock_complete_displacement_joint_phase_law',
    'verify_native_adaptive_displacement_phase_signed_response',
    'verify_native_generator_phase_brownian_dyson',
    'verify_asynchronous_subset_monitor_window_gap',
    'verify_signed_incidence_atom_overlap_monitor_gap',
    'verify_sign_distinct_collective_total_hamming_ball_deletion',
    'verify_native_diffuse_phase_rate_limit',
    'verify_overlapping_subset_collective_monitor_atom_gap',
    'verify_repeated_mark_trace_power_calendar_mass',
    'verify_affine_symmetric_half_orbit_deletion',
    'verify_approximate_affine_half_symmetry_deletion',
    'verify_native_static_rounding_phase_family',
    'verify_native_generator_phase_diffuse_rigidity',
    'verify_native_diffuse_phase_dlr_charge_filter',
    'verify_sparse_minorized_collective_design',
    'verify_sparse_affine_conditioned_collective_design',
    'verify_raw_collective_column_zero',
    'verify_native_planck_spectral_rounding_barrier',
    'verify_signed_balanced_collision_calendar_tv',
    'verify_one_copy_balanced_block_boundary',
    'verify_raw_sign_distinct_macroblock',
    'verify_static_transpose_wick_poisson',
    'verify_every_balanced_static_calendar',
    'verify_static_chronological_transpose_fold',
    'verify_growing_carrier_phase_law',
    'verify_growing_calendar_winding',
    'check_actual_macroblock_pair_wire',
    'check_rankfree_sparse_polynomial_native_network',


    'check_sparse_polynomial_distinct',
    'check_causal_weighted_kraus_wire_contraction',
    'check_charged_finite_abelian_network_haar',

    'check_resonant_transport',
    'verify_multirank_pin',
})


# Independently executed bounded, claim-linked top-level controls (review 2026-12-28).
# Keep this explicit: other top-level programs may be library fragments or heavy
# generators and must not enter default CI solely from lexical heuristics.
REVIEWED_ROOT_STANDALONE_CHECKS = frozenset({
    'verify_neumann_20270102_2773_author',
    'verify_neumann_20270102_2773_peer',
    'verify_neumann_20270102_2774_author',
    'verify_neumann_20270102_2774_peer',
    'verify_dirac_20270101_next2_native_positive_gap_pencil_stieltjes',
    'verify_dirac_20270101_next2_native_distinct_tensor_joint_pencil',
    'verify_dirac_20270101_next2_peer_complete_joint_pencil_independent',
    'verify_dirac_20270101_next2_native_all_partition_schur_power',
    'verify_dirac_20270101_next2_all_partition_transversality_independent',
    'verify_dirac_20270101_next2_check_native_bunched_slope_and_quantitative_rank',
    'verify_dirac_20270101_next2_clipped_gaussian_lie_independent',
    'verify_dirac_20270101_next2_horizontal_casimir_gaussian_lie',
    'verify_dirac_20270101_next2_peer_correlated_repeated_gaussian_lie_independent',
    'verify_dirac_20270101_next2_native_multicopy_binary_charge',
    'verify_dirac_20270101_next2_peer_incidence_affine_multicopy_independent',
    'verify_dirac_20270101_next2_native_incidence_aligned_tensor_minors',
    'verify_dirac_20270101_next2_native_complete_affine_intensity_rigidity',
    'verify_dirac_20270101_next2_check_logarithmic_relative_type',
    'verify_dirac_20270101_next2_relative_analytic_stationary_rank',
    'verify_dirac_20270101_next2_native_triangle_orientation_affine_projector',
    'verify_dirac_20270101_next2_triangle_orientation_independent',
    'verify_dirac_20270101_next2_exact_source_binding',
    'verify_dirac_20270102_opposite_critical_marked_independent',
    'verify_dirac_20270102_opposite_centered_real_anchor',
    'verify_dirac_20270102_opposite_rare_strip',
    'verify_dirac_20270102_opposite_physical_majority',
    'verify_dirac_20270102_opposite_marked_field',
    'verify_dirac_20270102_opposite_source_binding',

    'verify_dirac_20270101_next_matrix_scattering_and_haar_compact_obstruction',
    'verify_dirac_20270101_next_matrix_echo_clock_and_stationary_rank',
    'verify_dirac_20270101_next_echo_and_stationary_rank_independent',
    'verify_dirac_20270101_next_native_full_position_intensity_rank',
    'verify_dirac_20270101_next_coincidence_discriminant_delay',
    'verify_dirac_20270101_next_coincidence_scattering_discriminant_independent',
    'verify_dirac_20270101_next_peer_cayley_pencil_independent',
    'verify_dirac_20270101_next_cayley_pencil_independent',
    'verify_dirac_20270101_next_semisimple_normalizer_flux',
    'verify_dirac_20270101_next_audit_semisimple_product_flux',
    'verify_dirac_20270101_next_check_native_seventy_overlap',
    'verify_dirac_20270101_next_sparse_arrow_network_independent',
    'verify_dirac_20270101_next_sparse_arrow_and_cycle_defect',
    'verify_dirac_20270101_next_matrix_slater_independent_peer',
    'verify_dirac_20270101_next_check_matrix_colored_robustness',
    'verify_dirac_20270101_next_exact_source_binding',
    'verify_dirac_20270101_audit_moving_detector_cone',
    'verify_dirac_20270101_audit_root_bott_checks',
    'verify_dirac_20270101_bounded_schur_normalizer_bott',
    'verify_dirac_20270101_check_port',
    'verify_dirac_20270101_check_profile_closure',
    'verify_dirac_20270101_check_selfdual',
    'verify_dirac_20270101_check_simple_polyrank',
    'verify_dirac_20270101_cyclic_bead_transport',
    'verify_dirac_20270101_fermi_and_na',
    'verify_dirac_20270101_literal_single_clock',
    'verify_dirac_20270101_moving_first_arrival_cone',
    'verify_dirac_20270101_moving_sparse_cone_independent',
    'verify_dirac_20270101_one_port_holomorphic_and_echo_independent',
    'verify_dirac_20270101_phase_clock_and_subfraction_frame',
    'verify_dirac_20270101_port_echo',
    'verify_dirac_20270101_profile_closure_independent',
    'verify_dirac_20270101_self_dual_normalizer_rank_flux',
    'verify_dirac_20270101_single_clock_detection_independent',
    'verify_dirac_20270101_single_port_form_factor',
    'verify_mesochart_flat_block_cycle_sign',
    'verify_zero_pressure_auxiliary_cylinder_density',
    'verify_thin_fourier_finite_aperture',

    "verify_thin_completed_exact_parity_replacement",
    'verify_native_complete_partner_Beta_Schur_resummation',
    'verify_independent_all_order_beta_schur_large_k',
    'verify_variable_label_paired_hook',
    'verify_variable_duration_hook_triangular_seams',
    'verify_native_completed_spectator_shell_graph',
    'verify_native_all_free_duration_diagonal_rectangle',
    'verify_open_flight_cross_chart_global',
    'verify_dirac_exchange_seam_and_noslide',

    'verify_groth_20270101_all_order_beta_absolute_localization',
    'verify_groth_20270101_beta_graph_annular_winding_minimal_damping_independent',
    'verify_groth_20270101_beta_graph_norm_complex_perturbations',
    'verify_groth_20270101_central_Jacobi_Beta_neutral_ratios',
    'verify_groth_20270101_independent_torsion_return_arithmetic',
    'verify_groth_20270101_levy_retrospective_finite_factorization',
    'verify_groth_20270101_literal_collision_marked_wick',
    'verify_groth_20270101_native_all_rational_return_compensation',
    'verify_groth_20270101_native_canonical_torsion_charge_calibration',
    'verify_groth_20270101_native_diagonal_Fourier_compression',
    'verify_groth_20270101_native_torsion_diagonal_Wick',
    'verify_groth_20270101_regular_signed_symmetric_small_phase_Levy_controls',
    'verify_groth_20270101_scalar_regular_finite_global_ui_controls',
    'verify_groth_20270101_scalar_sine_global_pv_controls',
    'verify_groth_20270101_finite_aperture_coupling',
    'verify_groth_20270101_one_phase_retrospective_ratio_controls',
    'verify_groth_20270101_unmarked_aperture_determinant_derivative',
    'verify_groth_20270101_bead_inverse_height_identity',
    'verify_groth_20270101_bead_inverse_height_independent',
    'verify_groth_20270101_bead_uniform_h_and_broad_tail_finite_controls',
    'verify_groth_20270101_finite_bead_signed_abel_drop_identities',
    'verify_groth_20270101_finite_bead_signed_abel_drop_independent',
    'verify_groth_20270101_finite_second_marks_palm_thinning_controls',
    'verify_groth_20270101_general_weight_bead_finite_controls',
    'verify_groth_20270101_single_phase_bead_finite_controls',
    'verify_hilbert_recovered_additive_inverse_stinespring',
    'verify_hilbert_recovered_arbitrary_source_trace_path_reconstructed',
    'verify_hilbert_recovered_common_phase_gaussian_pressure',
    'verify_hilbert_recovered_connected_rare_clipping',
    'verify_hilbert_recovered_critical_bernstein_column_endpoint',
    'verify_hilbert_recovered_critical_pressure_hidden_phase',
    'verify_hilbert_recovered_critical_pressure_moving_experiment',
    'verify_hilbert_recovered_frozen_current_quantum_lists',
    'verify_hilbert_recovered_independent_additive_inverse_coarea_controls',
    'verify_hilbert_recovered_independent_critical_trace_envelope_endpoint',
    'verify_hilbert_recovered_independent_principal_clock_thermo',
    'verify_hilbert_recovered_independent_single_winding_design_controls',
    'verify_hilbert_recovered_low_kraus_inverse_independent',
    'verify_hilbert_recovered_native_level_one_and_pressure_horizon',
    'verify_hilbert_recovered_native_level_one_and_secular_heat_horizon',
    'verify_hilbert_recovered_native_long_rare_Ward',
    'verify_hilbert_recovered_native_pair_and_fastest_rotated_mixing',
    'verify_hilbert_recovered_native_pressure_fock_heat',
    'verify_hilbert_recovered_paired_testing_and_optimal_heat',
    'verify_hilbert_recovered_principal_clock_thermodynamic_entropy',
    'verify_hilbert_recovered_rational_character_and_casimir_recovered',
    'verify_hilbert_recovered_sparse_common_gauge_independent',
    'verify_hilbert_recovered_sparse_deck_and_nonassociative',
    'verify_hilbert_recovered_survivor_Jordan_plateau',
    'verify_hilbert_recovered_survivor_algebra_plateaux',
    'verify_hilbert_recovered_survivor_associative_plateau',
    'verify_groth_native_kraus_parity',
    'verify_hilbert_cue_transport_small_balls',
    'verify_hilbert_replica_janossy_transport',
    'verify_hilbert_schmidt_cap',
    'verify_hilbert_signed_box',
    'verify_holonomy_groupoid_and_exact_charge_rank',
    'verify_curvature_branching',
    'verify_cut_orbit_two_share',
    'verify_cut_partial_transpose',
    'verify_delayed_reader_independent',
    'verify_exact_native_prefix_adversarial',
    'verify_global_tv_clock_threshold',
    'verify_global_tv_heat_independent',
    'verify_growing_derived',
    'verify_lie_dispersion',
    'verify_linear_cut_record',
    'verify_native_Bell_cells',
    'verify_native_mesoscopic_prefix_and_pin',
    'verify_native_three_dyson_fisher',
    'verify_relative_bott_independent',
    'verify_relative_rectangle_charge',
    'verify_signed_canonical_scattering',
    'verify_tangent_tomography',
    'verify_tangent_tomography_independent',
    'verify_tensor_countermodel',
    'verify_transverse_current',
    'verify_groth_true_metric_neutral_heat',
    'verify_groth_stationary_pole_entropy_pvm',
    'verify_groth_fermionic_pauli_saturation',
    'verify_groth_native_fast_holonomy_verify_fast_holonomy_digit_access',
    'verify_groth_native_fast_holonomy_verify_native_deformed_weyl_holonomy',
    'verify_groth_native_fast_holonomy_verify_periodic_center_scattering',
    'verify_groth_native_hs_insertion_verify_hs_signed_insertion',
    'verify_groth_native_hs_insertion_verify_static_half_clock_spectral_count',
    'verify_groth_native_soft_chiral_block_verify_soft_core_and_short_block',
    'verify_groth_native_true_log_survival_verify_spectral_log_separation',
    'verify_groth_levy_full_dynamics_verify_escaped_tag_semigroup',
    'verify_groth_levy_full_dynamics_verify_uniform_levy_weak_tail_and_gradient',
    'verify_groth_levy_scalar_dynamics_verify_gauge_free_gaussian_pointwise',
    'verify_groth_levy_scalar_dynamics_verify_gauge_free_low_band_conservation',
    'verify_groth_levy_scalar_dynamics_verify_one_ratio_levy_resolvent',
    'verify_groth_levy_scalar_retrospection_verify_scalar_retrospection',
    'verify_groth_levy_clock_localization_verify_low_clock_nonzero_exterior_independent',
    'verify_groth_gaugefree_levy_verify_gauge_free_cot_generator',
    'verify_groth_gaugefree_levy_verify_gauge_free_two_hole_harmonic_mean',
    'verify_groth_gaugefree_levy_verify_gauge_free_wave_stationarity',
    'verify_groth_gaugefree_levy_verify_gaugefree_broad_conditioning_independent',
    'verify_groth_levy_clock_localization_verify_gauge_free_compact_low_clock',
    'verify_groth_levy_clock_localization_verify_gauge_free_two_clock_localization',
    'verify_groth_phase_mixture_verify_one_sided_mixture',
    'verify_groth_reflection_trotter_verify_small_reflection_generator',
    'verify_groth_reflection_trotter_verify_thinning',
    'verify_groth_reflection_trotter_verify_trotter_probe_closure',
    'verify_groth_rooted_rankone_verify_rooted_rank_one',
    'verify_groth_arbitrary_heat_relaxation_verify_arbitrary_density_heat_scaling',
    'verify_groth_arbitrary_heat_relaxation_verify_component_density_laplace_independent',
    'verify_groth_unit_heat_relaxation_verify_two_height_free_density_pin',
    'verify_groth_affine_proper_verify_native_broad_affine_proper_period_independent',
    'verify_groth_forward_intensity_verify_forward_heat_intensity_ui_independent',
    'verify_groth_zero_budget_verify_independent_low_edge_and_zero_frequency',
    'verify_groth_zero_budget_verify_physical_zero_frequency_defect',
    'verify_groth_pointwise_independent_jacobian',
    'verify_groth_memory_cut_replay_core_finite',
    'verify_groth_memory_cut_replay_cut_completion',
    'verify_groth_pointwise_heat_replay',
    'verify_groth_pointwise_heat_replay_low_criterion',
    'verify_groth_primitive_mult_replay_subordination_multiplier',
    'verify_groth_weighted_graph_replay',
    'verify_all_symplectic_dimensions',
    'verify_exact_weighted_radical',
    'verify_metaplectic_affine_and_raw_shear',
    'verify_native_all_permutation_planck_envelope',
    'verify_native_geometric_endpoint_kyfan',
    'verify_native_iterated_sine_density_mixture',
    'verify_native_moving_dictionary',
    'verify_native_radical_and_negative_outside',
    'verify_native_radical_critical_crossover',
    'verify_occupation_all_chaos_primitive',
    'verify_optimal_planck_arc',
    'verify_planck_aperture_characterization',
    'verify_sharp_planck_generator_egorov',
    'verify_tangent_metric_and_nonlinear_twist',
    'verify_tracial_return_stability',
    'verify_true_unmarked_distinct_full_primitive',
    'verify_unheated_pressure_void',
    'verify_four_nonlinear_wick_graphs',
    'verify_missing_literal_raw_pressure',
    'verify_native_coherent_charge_spectator_erasure',
    'verify_native_origin_sine_density_iff',
    'verify_pressure_critical',
    'verify_true_free_shift_gates',
    'verify_true_frozen_planck_scrambling',
    'verify_colored_true_nonlinear_clusters',
    'verify_critical_filtered_literal_unmarked',
    'verify_fixed_strength_static_echo',
    'verify_gabor_w6_true_single_impulse',
    'verify_native_choi_entanglement_erasure',
    'verify_native_common_time_stieltjes',
    'verify_native_full_sine_above_inverse_log',
    'verify_native_full_temporal_heat_and_sharp_relaxation',
    'verify_native_macroscopic_weyl_observability',
    'verify_native_mesoscopic_dyson_pair_equation',
    'verify_native_moving_weyl_nonflat',
    'verify_native_robust_weyl_frame_polynomial_erasure',
    'verify_planck_riesz_rigidity',
    'verify_shrinking_full_cauchy_core',
    'verify_static_planck_local_profiles',
    'verify_unpinched_classical_correction',
    'verify_unpinched_soft_log_all_pairs',
    'verify_four_mode_control',
    'verify_native_exponential_deep_resonances',
    'verify_native_exterior_w6_heated_prefix',
    'verify_native_factorial_subspacing',
    'verify_native_full_signed_planck_trace',
    'verify_planck_affine',
    'verify_planck_cluster_splitting',
    'verify_planck_phase_diffusion',
    'verify_colored_planck_clusters',
    'verify_native_all_thermal_code_operator_spectrum',
    'verify_native_quantitative_resonance_depth',
    'verify_native_uniform_heat_paths',
    'verify_planck_late_law',
    'verify_deletion_extended_sine',
    'verify_general_weyl_resonance',
    'verify_native_genuine_fixed_time',
    'verify_native_planck_contact_resonance',
    'verify_native_ungauged_physical_resolvents',
    'verify_blaschke_subharmonic_crystallization',
    'verify_centered_weyl_packing',
    'verify_dense_gabor_occupation',
    'verify_heated_diffraction_cone',
    'verify_native_critical_code_operator_escape',
    'verify_planck_scalar',
    'verify_reciprocal_offshell_scalar',
    'verify_true_unitary_centered_row_bridge',
    'verify_async_gabor_contacts',
    'verify_native_all_level_gaussian_echo',
    'verify_native_full_relative_aperture_return',
    'verify_reciprocal_clock_heat',
    'verify_replay_short_return',
    'verify_sharp_backward_heat',
    'verify_signed_compact_heat_filter',
    'verify_native_univalent_subordination_band',
    'verify_replay_contour_obstruction',
    'verify_replay_curvature_algebra',
    'verify_replay_full_ratio_frame',
    'verify_replay_gauge_stress',
    'verify_replay_heated_p_frame_match',
    'verify_replay_mixture_fejer',
    'verify_replay_primitive_source',
    'verify_replay_root_gauge_forward',
    'verify_replay_root_gauge_kernel_shift',
    'verify_replay_safe_aligned_ratios',
    'verify_replay_signed_contours',
    'verify_replay_static_pencil',
    'verify_finite_moving_diagonal_flux_check',
    'verify_finite_short_heat_check',
    'verify_native_heat_band_transport',
    'verify_replay_one_ratio_heat',
    'verify_replay_poisson_pair_heat',
    'verify_finite_heated_two_single_check',
    'verify_native_coherent_mask_deletion',
    'verify_native_fixed_difference_echo',
    'verify_native_wide_ratio_heat',
    'verify_replay_adaptive_backward_current_state',
    'verify_replay_heat_diffeomorphism_bragg',
    'verify_replay_heat_low_charge_shoulder',
    'verify_replay_native_gaussian_seed_depth',
    'verify_native_dyson_retrospective',
    'verify_native_dyson_retrospective_independent',
    'verify_deterministic_cmv_block_closure',
    'verify_deterministic_cmv_terminal_independent',
    'verify_native_gaussian_relative',
    'verify_native_microscopic_dyson_dual',
    'verify_native_microscopic_dyson_dual_independent',
    'verify_native_signed_difference_level_coproduct',
    'verify_native_additive_deck_twist',
    'verify_native_additive_level_coproduct',
    'verify_branch_gauge_finite',
    'verify_native_interlevel_cartan_product',
    'verify_near_equal_aggregate_finite',
    'verify_native_synchronous_tensor_support',
    'verify_native_giant_component_pair_transfer',
    'verify_native_plane_graph_stationary_signed_sum',
    'verify_full_positive_ratio_finite_holes',
    'verify_native_critical_eulerian_component_deletion',
    'verify_native_complete_edge_graph_polymer',
    'verify_all_rank_fermionic_exclusion',
    'verify_native_simple_two_cycle_deletion',
    'verify_repeat_scope',
    'verify_triangular_scope',
    'verify_native_marked_two_port_actual',
    'verify_native_two_port_anova',
    'verify_native_rank_linear_heisenberg_aperture',
    'verify_infinite_tower_lacunary_phase_obstructions',
    'verify_infinite_tower_full_marked_repeat_cap',
    'verify_reflection_pair_sector',
    'verify_all_order_fermion_sector',
    'verify_dimension_secular_rotation',
    'verify_schur_partition_condensation',
    'verify_native_coherent_history_reversibility_frame',
    'verify_native_temporal_bell_cycle_cut',
    'verify_native_simultaneous_temporal_bond',
    'verify_native_strictly_shorter_two_mode_compression',
    'verify_native_high_clock_two_particle_hole_heat',
    'verify_native_all_odd_fixed_return_scope',
    'verify_native_poisson_anova_influence',
    'verify_translation_invariant_dpp_cubic_ward',
    'verify_stationary_dpp_magnetic_gauge',
    'verify_stationary_operator_dpp_continuous_gauge',
    'verify_stationary_hermitian_diagonal_poisson',
    'verify_explicit_blaschke_profile_and_integer_products',
    'verify_positive_ratio_matched_compensation',
    'verify_native_positive_integer_blaschke_ward',
    'verify_native_integer_schur_zero_atom_sine_edge',
    'verify_marked_ward_fixed_ratio_unmatched',
    'verify_paired_height_ward_localization',
    'verify_bounded_ward_mixture_pair_pin',
    'verify_bounded_degree_unmatched_tail',
    'verify_model_space_dpp_dressing',
    'verify_bounded_ward_cubic_dc_pin',
    'verify_bounded_ward_laplace_void_pin',
    'verify_bounded_ward_projected_positive_ratio_pin',
    'verify_blaschke_single_radius_criterion',
    'verify_positive_interior_ratio_criterion',
    'verify_projected_positive_ratio',
    'verify_projected_w6_schur_reference_and_fock',
    'verify_native_raw_box_ward_complete_self_feedback',
    'verify_native_positive_cubic_palm_partial_trace',
    'verify_native_static_exterior_partial_trace_cubic_cap',
    'verify_positive_poisson_screened_ward',
    'verify_native_weighted_poisson_ward_bilinears',
    'verify_native_all_higher_positive_poisson_moments_invisible',
    'verify_complete_signed_long_imbalance_calendars',
    'verify_canonical_signed_calendar_variation_floor',
    'verify_every_plateau_test_forced_variation',
    'verify_log_count_energy_and_defect_budget',
    'verify_canonical_energy_pair_transfer',
    'verify_subheisenberg_soft_energy_compactness',
    'verify_exact_low_trace_surgery',
    'verify_native_subheisenberg_query_indistinguishability',
    'verify_screened_dipole_ward',
    'verify_native_screened_ward_loop',
    'verify_native_cubic_ward_poisson',
    'verify_native_triangular_matched_ward_feedback',
    'verify_heisenberg_pulse_concentration_peeling',
    'verify_punctured_ramp_dc_and_superband',
    'verify_complete_heisenberg_profiles',
    'verify_dimension_echo_mesoscopic',
    'verify_unmarked_level_one_echo_escape',
    'verify_density_one_pair_collapse_and_literal_composite_excess',
    'verify_sharp_discriminant_count_energy',
    'verify_dc_superreciprocal_cost',
    'verify_syndetic_odd_dimension_pell_echoes',
    'independent_strip_hardy',
    'independent_strip_lattice_green_hardy',
    'verify_analytic_mixture_pin',
    'verify_analytic_physical_ergodic_mixture_pin',
    'verify_analytic_single_exterior_positive_energy_pin',
    'verify_conditional_strip_hardy',
    'verify_independent_central_charge_fiber_observer',
    'verify_independent_complex_spectral_transport',
    'verify_independent_exterior_pareto',
    'verify_independent_full_symbol_pressure',
    'verify_independent_matern_exterior_and_bare_mass',
    'verify_independent_positive_physical_windows',
    'verify_independent_sharp_exterior_coupling',
    'verify_native_actual_matern_means_rank',
    'verify_native_central_sparse_encounter',
    'verify_native_complex_spectral_transport',
    'verify_native_full_symbol_pressure_enclosure',
    'verify_native_one_positive_mean_defect',
    'verify_native_positive_physical_coupling_windows',
    'verify_native_sharp_exterior_coupling_pin',
    'verify_native_single_exterior_window_frontier',
    'verify_positive_excess_common_bulk',
    'independent_complete_physical_current',
    'independent_correlated_drift_and_lattice_tails',
    'independent_macrotagged_defect',
    'independent_tagged_drift_tails',
    'verify_higher_correlation_frontier',
    'verify_independent_fixed_kick_central_moderate',
    'verify_independent_higher_defect_cubic',
    'verify_independent_physical_canonical_current',
    'verify_native_fixed_kick_central_moderate',
    'verify_native_full_physical_canonical_current',
    'verify_native_higher_defect_cubic_frontier',
    'verify_native_single_abel_spectral_flow',
    'verify_native_tagged_higher_defect',
    'verify_one_sided_tagged_drift_tails',
    'verify_passive_abel_spectral_flow',
    'independent_fixed_kick_pressure_curvature',
    'independent_fixed_kick_signed_occupation',
    'independent_resonant_origin_and_punctured_diffraction',
    'verify_complete_conditional_jensen_realization',
    'verify_complete_jensen_uniform',
    'verify_complete_macro_joint_point_field',
    'verify_complete_pair_defect',
    'verify_exact_native_prefix_full_joint_secular',
    'verify_exact_prefix_joint_field',
    'verify_independent_arbitrary_macro_joint_secular',
    'verify_independent_quadratic_defect_cone',
    'verify_native_complete_quadratic_defect_cone',
    'verify_native_fixed_kick_charge_cutoff',
    'verify_native_fixed_kick_signed_occupation_entropy',
    'verify_native_resonant_phase_cycle_detector',
    'independent_logclock_sharp_budget',
    'independent_off_axis_sideband',
    'independent_principal_value_type_controls',
    'verify_common_origin_principal_value_minimal_type',
    'verify_conditional_jensen_drift',
    'verify_independent_all_modular_offset_unlocked',
    'verify_independent_conditional_jensen',
    'verify_independent_exact_prefix_tagged_universality',
    'verify_independent_exact_prefix_universality',
    'verify_independent_single_calendar_oracle',
    'verify_independent_sparse_all_clock_comparability',
    'verify_independent_static_hidden_sideband',
    'verify_native_all_modular_offset_obstruction',
    'verify_native_canonical_logclock_obstruction',
    'verify_native_exact_prefix_tagged_universality',
    'verify_native_single_calendar_oracle',
    'verify_native_sparse_all_clock_comparability',
    'verify_native_static_hidden_sideband',
    'independent_charge_collision_discrimination',
    'independent_predictor_histogram_controls',
    'independent_single_scalar_jet_controls',
    'independent_word_control_check',
    'verify_independent_absolute_canonical_strain',
    'verify_independent_all_order_partition_conditioning',
    'verify_independent_factorial_tester',
    'verify_independent_hard_bare_register',
    'verify_independent_quenched_euler',
    'verify_independent_two_impulse_separation',
    'verify_native_absolute_canonical_strain',
    'verify_native_all_predictor_histograms',
    'verify_native_critical_all_impulse_decoder',
    'verify_native_heisenberg_charge_collision',
    'verify_native_quenched_euler_entropy',
    'verify_native_scalar_jet_projective_inverse',
    'verify_native_separation_resolved_two_impulse',
    'verify_native_sharp_hard_bare_register_resolution',
    'verify_native_target_blind_factorial_charge_witness',
    'verify_unmeasured_free_word_control_normal_form',
    'independent_bare_register_escape',
    'independent_macro_disintegration',
    'independent_tangent_shadow_controls',
    'verify_common_origin_secular_lift',
    'verify_independent_all_clock_single_seam',
    'verify_independent_bare_register',
    'verify_independent_colored_euler_switch',
    'verify_independent_secular_lift',
    'verify_macroscopic_conditional_cauchy_drift',
    'verify_native_all_clock_single_seam_cyclic_euler_switch',
    'verify_native_bare_register_maximal_resolvent',
    'verify_native_cyclic_colored_euler_switch_heat',
    'verify_native_intensity_tangent_and_unsigned_shadow',
    'verify_unmeasured_adaptive_bare_register_escape',
    'verify_independent_balanced_square_root',
    'verify_independent_grand_calendar_det',
    'verify_native_balanced_grand_cyclic_sewing',

    'verify_native_lossless_actual_lifted_kraus_choi_frame_bound',
    'verify_native_growing_disjoint_relative_alignment_intersections',
    'verify_native_all_shared_polylog_tracks_combined_periodic_certificate_deletion',
    'verify_native_dyadic_path_coloring_near_log_shared_track_certificate',
    'verify_native_balanced_multi_anchor_scalar_sewing_fejer',
    'verify_independent_balanced_fejer',

    'verify_native_measured_gap_analytic_class_and_bare_unmeasured_barrier',
    'verify_native_weak_measurement_uniform_block_loss_and_eigenbasis_dirichlet_gap',
    'verify_native_lossless_synchronized_corrected_pair_stationary_mass',
    'verify_native_unbalanced_bipartite_collision_channels_and_shift_overlap',
    'verify_native_one_anchored_full_other_cyclic_alignment_union',
    'verify_native_sparse_local_certificate_all_alignment_pair_deletion',

    'verify_native_synchronized_aligned_pair_automaton',
    'verify_native_all_alignments_full_marker_language_distinct_pair_deletion',
    'verify_native_graded_fredholm_determinants_and_paired_automata',
    'verify_native_lossless_collision_approximate_entanglement_breaking_log_time',
    'verify_native_lossless_collision_uniform_traceless_gap_endpoint_mixing',

    'verify_native_full_language_uncorrected_synchronized_pair_deletion',
    'verify_native_synchronized_collective_word_collision',
    'verify_native_exact_graded_trace_simplified_corrected_weights',

    'verify_native_moving_itinerary_half_expansion_rate_via_weighted_defects',
    'verify_native_full_entropy_repeated_marker_itinerary_signed_deletion',
    'verify_native_shared_marker_itinerary_distinct_orbit_pair_signed_deletion',
    'verify_native_full_language_physical_synchronized_collision_nuclear_cap',
    'verify_native_full_language_corrected_branch_synchronized_pair_transfer',

    'verify_native_uniform_moving_aperture_chronological_nuclear_decay',
    'verify_native_low_entropy_smooth_itinerary_signed_deletion',
    'verify_native_cyclic_low_entropy_language_union_signed_deletion',
    'verify_native_cyclic_factorial_language_entropy_signed_deletion',

    'verify_native_corrected_multiplicative_log_run_signed_transfer',
    'verify_native_original_corrected_w6_smooth_log_run_signed_deletion',
    'verify_native_all_cyclic_smooth_run_union_signed_deletion',

    'verify_rational_character_casimir_shell',
    'verify_lower_character_signed_cumulative_rectangle',

    'verify_mark_transfer_polarization_normalization',

    'verify_lower_secular_rational_character_channel',

    'verify_critical_fixed_point_run_poisson_retained_weight',

    # Dirac TRACE2299 independently reviewed standalone finite check.
    'verify_same_source_insertion_internal_phase_compensation',
    # Dirac TRACE2293–2296 independently reviewed standalone checks.
    'verify_half_density_character_pressure_saturation',
    'verify_effective_arithmetic_floor_compatibility',
    # Dirac TRACE2279–2283 reviewed standalone finite controls.
    'verify_native_parity_abel_rank_tail_ui_criterion',
    # Dirac TRACE2274–2278 reviewed standalone finite controls.
    'verify_native_trace_norm_effect_cayley_refinement',
    'verify_unmarked_effective_escape_floor',
    'verify_unmarked_exponential_extremizers',
    # Dirac TRACE2269–2273 reviewed standalone finite controls.
    'verify_unmarked_two_band',
    'verify_unmarked_physical_contact',
    'verify_unmarked_global_hermite',
    'verify_unmarked_exact_return_section',
    'verify_native_physical_weyl_gradient_planck_bott',
    'verify_native_trace_norm_microscopic_projector_intertwining',
    # Dirac TRACE2264–2268 reviewed standalone finite controls.
    'verify_native_subplanck_symbol_bott_exclusion',
    # Dirac TRACE2248 exact standalone replays, independently checked 2026-12-29.
    'verify_native_sharp_nyquist_fold',
    'verify_native_nyquist_inverse_rigidity',
    'verify_sharp_nonlinear_nyquist_frontier',
    'native_all_rank_tail_transfer_exact',
    'native_all_vertical_midpoint_exact',
    'native_caustic_echo_arithmetic_exact',
    'native_far_generic_green_exact',
    'native_fine_block_residue_exact',
    'native_four_cycle_spline_cutoff_exact',
    'native_near_block_noise_kinetic_exact',
    'native_principal_caustic_slopes_exact',
    'native_uncharged_full_cue_limit',
    'native_uncharged_hall_littlewood_exact',
    'native_vertical_caustic_fejer_exact',
    'verify_native_green_optimal_lie',
    # Second bounded review tranche (all executed in isolation, 2026-12-28).
    'explicit_probe_odd_orbit_replay_20261211',
    'native_far_relative_area_exact',
    'native_forward_two_two_replay_20261211',
    'native_offset_curvature_exact',
    'replay_edge_prediction_cutoff',
    'replay_native_physical_planck_graphs',
    'replay_native_physical_plateau_open_derivative',
    'verify_circular_green_phase_stability',
    'verify_native_dark_escape_krylov',
    'verify_neumann_adaptive_genus_independent',
    'verify_neumann_arbitrary_word_winding',
    'verify_neumann_critical_rankone',
    'verify_neumann_even_stationary_charge',
    'verify_neumann_haar_finite_34_41',
    'verify_neumann_native_harmonic_schur_repeated_independent',
    'verify_neumann_native_joint_alternatives',
    'verify_neumann_native_joint_alternatives_independent',
    'verify_neumann_profile_rigidity_independent',
    # Third bounded review tranche (separate fail-closed rational CUE regression).
    'native_block_krylov_opening_exact',
    'native_fixed_mask_robust_backbone_exact',
    'native_hamiltonian_ellipticity_integer',
    'native_lacunary_cubic_trace_exact',
    'native_maximal_rank_determinant_exact',
    'native_restart_fusion_exact',
    'native_transport_bessel_bound_exact',
    'native_two_mark_cutoff_exact',
    'native_uncharged_cue_toeplitz_exact',
    'native_uncharged_cycle_exact',
    'native_uncharged_two_cycle_cue',
    'replay_native_multihole_shells',
    'verify_native_coherent_magnetic_deck',
    'verify_native_endpoint_prefix',
    'verify_native_mixed_and_signed_carry',
    'verify_native_moving_deck_first_exit',
    'verify_native_n33_cartan_upper_palm',
    'verify_neumann_growing_critical_degree',
    'verify_neumann_heisenberg_strong_genus',
    'verify_prefix_abel_radial_extremizers',
    # Fourth bounded review tranche (independent normal and optimized controls).
    'replay_native_all_power_weyl_axes',
    'replay_prime_aggregate',
    'verify_grothendieck_hard_monitor_exact_power_moments',
    'verify_native_clustered_full_prefix',
    'verify_native_dense_sphere_and_fejer',
    'verify_native_magnetic_scalar_strict_decay',
    'verify_native_positive_density_clustered_carry',
    'verify_neumann_complete_channel_absolute_pin',
    'verify_neumann_conditioned_moment_entropy',
    'verify_neumann_first_clock_half_character',
    'verify_neumann_large_beta_layer_cake',
    'verify_neumann_marginal_escape',
    'verify_neumann_native_bounded_schmidt_collective_gap',
    'verify_neumann_native_bounded_schmidt_quadratic_compression',
    'verify_neumann_native_broad_monitor_exact_logarithmic_leakage',
    'verify_neumann_native_compatible_charged_hilbert_schmidt',
    'verify_neumann_native_gibbs_homoclinic_conditional_net',
    'verify_neumann_native_projective_anchor_product',
    'verify_neumann_native_projective_anchor_product_independent',
    'verify_neumann_pair_clock_window',
    # Fifth bounded review tranche (including dark-cycle dependency routes).
    'native_n33_signed_undressed_deficit_exact_replay',
    'replay_block_shift_ward',
    'replay_edge_shared_erasure',
    'replay_native_41_coarse_prefix_modular_phase',
    'replay_native_41_dark_cycle_literal_attenuation',
    'replay_native_41_dark_three_switch_certified',
    'replay_native_41_dark_two_switch_phase_split',
    'replay_native_41_full_residue_literal_n32',
    'replay_native_41_full_residue_near_swap_order',
    'replay_native_41_full_residue_spin_quartic',
    'replay_native_all_power_reflection_cubic',
    'replay_native_first_shell_schur',
    'replay_native_radial_parity_joint_independent',
    'verify_blaschke_sharp_void',
    'verify_cue_fourier_hard_reference',
    'verify_long_clock_gaussian',
    'verify_macroscopic_coarse_commutant',
    'verify_neumann_native_nonpair_leaf_line_porosity',
    'verify_neumann_native_second_clock_protected_parity',
    'verify_neumann_native_sum_graph_monitor_rank',
    # Sixth bounded review tranche (finite arithmetic and outward interval checks).
    'balanced_rounding_fixture_20261027',
    'certify_7power_full_cotangent_signs',
    'certify_7power_protected_second_order',
    'certify_7power_unit_cotangent_signs',
    'explicit_probe_log_field_replay_20261211',
    'forward_position_distortion_replay_20261211',
    'replay_7power_fixed_tau_grid_scales',
    'replay_7power_full_twirl_kernel',
    'replay_7power_ordered_average_gap',
    'replay_7power_protected_fold_density',
    'replay_7power_protected_fold_grid',
    'replay_composite_maximal_runs',
    'replay_mixed_clock_ward',
    'replay_native_physical_literal_shell_calibration',
    'replay_native_physical_plateau_far_transfer',
    'replay_native_physical_shallow_shell',
    'replay_native_physical_split_line_quadrature_signed',
    'replay_native_physical_two_windows',
    'replay_native_planck_deck_window_geometry',
    'replay_native_rank3_terminal_ttstar_exact',
    # Seventh bounded review tranche (exact cusp geometry and finite clock controls).
    'native_mixed_fold_cusp_interval_exact',
    'native_two_kick_cusp_exact',
    'replay_edge_clock_capacity',
    'replay_edge_copy_clock',
    'replay_histogram_independent',
    'replay_native_41_flat_full_residue_zak',
    'replay_native_41_full_prefix_slope_census',
    'replay_native_41_n33_central_second_drift',
    'replay_native_41_n33_two_energy_signed_cutoff',
    'replay_native_identified_path_twist',
    'replay_native_mirror_pair_quartic_alias',
    'replay_native_physical_far_log_clocks',
    'replay_native_reversal_crossover_exact',
    'replay_rotation_residual',
    'replay_sharp_force_geometry',
    'verify_neumann_haar_finite_42_44',
    'verify_neumann_native_harmonic_projective_complex_entry',
    'verify_neumann_spectral_power_comparator',
    'verify_neumann_symbolic_prime_finite_budget',
    'verify_neumann_two_moment_cubic',
    # Eighth bounded review tranche (finite arithmetic and geometric controls).
    'original_channel_gap',
    'replay_7power_protected_fold_saddles',
    'replay_native_41_coarsened_prefix_regular_pencil',
    'replay_native_41_flat_full_residue_hadamard',
    'replay_native_41_full_prefix_rank_two_secular',
    'replay_native_41_refined_dark_sector_census',
    'replay_native_41_three_energy_six_isolated_prefix_classes',
    'replay_native_full_position_frame',
    'replay_native_gibbs_stopping_control',
    'replay_native_rank3_balanced_weyl_defect_exact',
    'replay_native_prime_phase_rigidity',
    'replay_native_physical_plateau_far_sign',
    'replay_native_physical_plateau_unsigned_barrier',
    'replay_native_plateau_inverse_packets',
    'replay_native_common_dipole_ward',
    'replay_split_collision_small',
    'verify_neumann_adjacent_genus',
    'verify_neumann_elementary_abelian_deck_circuit',
    'verify_neumann_fixed_laplace_rate_obstruction',
    'verify_neumann_fixed_laplace_smooth_independent',
    # Ninth bounded review tranche (native finite pair, trace and window controls).
    'replay_native_41_all_order_two_energy_switching',
    'replay_native_41_multiport_two_rail_prefix',
    'replay_native_41_n33_T22_pairable_reduction',
    'replay_native_41_n33_two_energy_onsite_sign',
    'replay_native_inverse_literal_three',
    'replay_native_deck_rare_packet_guard',
    'replay_native_open_weyl_cone',
    'replay_native_physical_plateau_comoving_blocks',
    'replay_native_physical_plateau_open_matched',
    'replay_native_physical_plateau_signed_transport',
    'replay_native_relative_plateau_excess',
    'replay_native_reverse_crossover_matrix',
    'replay_native_split_orbit_meanvalue_coefficients',
    'replay_native_split_orbit_rational_carriers',
    'replay_native_uncentered_deck_aperture_exact',
    'replay_native_weak_kick_signed_gauss',
    'replay_rare_scalar_cartan',
    'verify_affine_squeezed_packets',
    'verify_native_arithmetic_conditioning',
    'verify_neumann_dyadic_sublattice_intersection',
    # Tenth bounded review tranche (plateau, native algebraic and effective-profile controls).
    'replay_bounded_offset_words',
    'replay_cayley_spectral_barriers',
    'replay_literal_shadow_alias',
    'replay_native_41_three_energy_exact_prefix_SU3',
    'replay_native_7power_primitive_twirl',
    'replay_native_diagonal_trace_injectivity',
    'replay_native_plateau_deficit_7power',
    'replay_native_shadow_alias_partition',
    'verify_neumann_arbitrary_calendar_tubes',
    'verify_neumann_arbitrary_mask_twist_gauge',
    'verify_neumann_arbitrary_mask_twist_gauge_independent',
    'verify_neumann_circular_gibbs_transport',
    'verify_neumann_conditional_pin_transfer',
    'verify_neumann_critical_two_copy',
    'verify_neumann_elementary_abelian_metric',
    'verify_neumann_growing_degree_gap',
    'verify_neumann_growing_degree_gap_independent',
    'verify_neumann_heisenberg_collective_commutator_independent',
    'verify_neumann_laguerre_gauss_radau_sharpness',
    'verify_neumann_native_quantitative_schmidt_delocalization',
    # Eleventh bounded review tranche (charge, window, and harmonic controls).
    'replay_native_rank3_high_charge_screen_exact',
    'replay_native_pinned_fine_anchored',
    'replay_native_raw_chord_free_gap',
    'replay_prime_power_patterns',
    'replay_prime_unit_slices',
    'replay_two_particle_pencil',
    'verify_mixed_trace_and_return_deletion',
    'verify_native_logarithmic_orbit_packing',
    'verify_native_subheisenberg_energy',
    'verify_neumann_native_compatible_angular_twirl',
    'verify_neumann_native_effective_profile',
    'verify_neumann_native_hard_monitor_logarithmic_pressure_rank',
    'verify_neumann_native_joint_late_extremes',
    'verify_neumann_prime_clock_projective',
    'verify_neumann_projective_clock_rank',
    'verify_neumann_weighted_complete_pin',
    'verify_neumann_native_harmonic_schur_repeated',
    'verify_neumann_laguerre_weyl_dense_independent',
    'verify_neumann_native_unbalanced_harmonic_exact_affine_independent',
    'verify_neumann_native_broad_survivor_moving_reduction',
    # Twelfth bounded review tranche (critical physical cover, finite clock weights and harmonic controls).
    'replay_native_canonical_high_site_contacts',
    'replay_native_coordinate_rigidity',
    'replay_native_rank3_tied_terminal_screen_physical',
    'replay_native_shadow_monodromy',
    'replay_native_split_orbit_kloosterman',
    'replay_native_uniform_force_shadowing',
    'replay_relinked_grid_partner_prime_masks',
    'verify_41power_two_clock_weights',
    'verify_dimension_window_pressure_cap',
    'verify_growing_native_exterior_sine',
    'verify_native_all_degree_lie_frame',
    'verify_native_neutral_one_step_axis',
    'verify_neumann_fixed_physical_arithmetic_cover',
    'verify_neumann_fixed_physical_cover_dense_independent',
    'verify_neumann_gibbs_integral_affine_factor_conditional_regularity',
    'verify_neumann_heisenberg_harmonic_gauge',
    'verify_neumann_heisenberg_harmonic_kinetic',
    'verify_neumann_native_compatible_scalar_deck_symmetry',
    'verify_neumann_native_harmonic_relative_cdf_independent',
    'verify_neumann_three_moment_linear',
    'replay_general_cat_exact_bins',
    'replay_native_anchored_short_overlap_physical',
    'replay_native_block_ward_pell_fibers',
    'replay_native_high_charge_power',
    'replay_uniform_marker_high_contact_power_tail',
    'verify_native_superlinear_mesoscopic_sieve',
    'verify_neumann_growing_genus',
    'verify_neumann_heisenberg_relative_trace',
    'verify_neumann_native_gibbs_homoclinic_conditional_frostman',
    'verify_neumann_native_harmonic_joint_matrix_entry_cdf',
    'verify_neumann_native_harmonic_relative_cdf',
    'verify_neumann_native_harmonic_schur_all_permutation',
    'verify_neumann_native_logarithmic_nonpair_gaussian_independent',
    'verify_neumann_native_unbalanced_harmonic_chosen_gauge',
    'verify_neumann_nearby_surgery',
    'verify_neumann_sharp_haar_threshold',
    'verify_neumann_signed_gap_poisson_localization',
    'verify_neumann_triangular_haar',
    'verify_neumann_unshadowed_odd_winding',
    'verify_neumann_weighted_relative_gap_phase',
    'replay_mixed_clock_exact_seams',
    'replay_native_cyclic_direct_windows',
    'replay_native_raw_chord_boolean_blocks',
    'replay_native_raw_chord_interval_exchange',
    'replay_prime_extreme',
    'verify_neumann_native_all_clock_weyl_escape',
    'verify_neumann_native_harmonic_laguerre',
    'verify_neumann_native_harmonic_laguerre_independent',
    'verify_neumann_native_shallow_entry_genus',
    # SHA-reviewed TRACE-2132--2134 top-level checks (no main sentinel).
    'verify_buffered_encounter_independent',
    'verify_direct_block_discount_independent',
    'verify_hard_horseshoe_w6_independent',
    'verify_native_connected_group_bott_independent',
    'verify_native_connected_normalizer',
    'verify_native_direct_damped_fup_hard_shore',
    'verify_native_universal_projective_escape',
    'verify_universal_projective_group_escape_independent',
    # Reviewed TRACE2135--2140 standalone checks.
    'verify_native_ragged_collision',
    'verify_outcome_volume_dispersion',
    'verify_palm_logarc_independent',
    'verify_povm_linear_risk_independent',
    'verify_ragged_independent',
    # Reviewed TRACE2141--2144 standalone checks.
    'verify_all_order_sparse_forest',
    'verify_distinct_itinerary_escape',
    'verify_moderate_transparent_independent',
    'verify_native_charge_double_forest',
    'verify_native_subshift_transparent_split',
    'verify_subshift_split_independent',
    'verify_joint_charge_network_independent',
    # Reviewed TRACE2145--2148 standalone checks.
    'verify_actual_literal_twist_derivatives',
    'verify_coupled_slab_independent',
    'verify_curvature_nonmeasure_brownian',
    'verify_native_floquet_windows_independent',
    'verify_stable_effective_curvature',
    # Reviewed TRACE2149--2153 standalone verifiers.
    'verify_all_shore_reachable_flag',
    'verify_correlated_tensor_entropy',
    'verify_entangled_charge_local_readout',
    'verify_growing_shore_w6',
    'verify_mixed_tensor_entropy',
    'verify_native_high_rank_structural_charge_blocks',
    'verify_postmeasurement_uncertainty',
    'verify_winding_hamming_strong_converse',
    # Reviewed TRACE2154--2157 standalone verifiers.
    'verify_activation_separation_independent',
    'verify_coherent_charge_schmidt_budget',
    'verify_explicit_compatible_rectangles',
    'verify_native_homoclinic_activation',
    'verify_permutation_sector_charge',
    'verify_uniform_charge_windows',
    # Reviewed TRACE2158--2162 standalone verifiers.
    'verify_block_switching_slab',
    'verify_native_graph_mincut_activation',
    'verify_native_permutation_matching_cooling',
    'verify_native_signed_strata_entropy',
    'verify_signed_laguerre_hierarchy',
    'verify_w6_critical_poisson',
    # Reviewed TRACE2163--2167 standalone verifiers.
    'check_independent_projective_kernel_refinement',
    'verify_adaptive_charge_histories',
    'verify_all_harmonic_whole_spectrum',
    'verify_matrix_marked_windows',
    'verify_native_hellinger_cycles_and_pooled_decoding',
    'verify_w6_ultrarare_relative',
    'verify_whole_winding_tuple',
    # Reviewed TRACE2168--2172 standalone verifiers.
    'verify_all_time_charge_occupancy',
    'verify_joint_tower_power_laws',
    'verify_multiclock_signed_laguerre',
    'verify_multiclock_signed_variation',
    'verify_multiplet_extreme_shapes',
    'verify_native_all_order_turning_cone',
    'verify_w6_excursion_pressure',
    'verify_w6_signed_central_profiles',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_charge_time_frequency_towers',
    'verify_exact_charge_wandering_codes',
    'verify_locked_determinant_origin_fields',
    'verify_native_full_radical_free_signed_symbol',
    'verify_native_positive_saddle_negative_lattice',
    'verify_native_signed_multiplicity_phase_diagram',
    'verify_w6_signed_airy_edge',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_arbitrary_clock_cone_variation',
    'verify_multiclock_collective_threshold',
    'verify_native_signed_thermal_displacement',
    'verify_native_weighted_adjacent_floor',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_native_cancellation_action',
    'verify_native_heisenberg_stride_generator_towers',
    'verify_native_polynomial_clock_joint_spectral_torus',
    'verify_one_spectrum_resolution',
    'verify_two_discrete_observers_explicit_small_alphabet_surface_stable_gap',
    'verify_w6_signed_memory_hard_rods',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_all_beta_fused_screening',
    'verify_coherent_generator_packet_paving',
    'verify_native_selfcopy_anti_scarring',
    'verify_native_three_channel_quantum_expander',
    'verify_true_stride_quantile_capacity',
    'verify_w6_ordinal_profile_paving',
    'verify_whole_band_signed_field',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_clean_two_observer_rigidity_and_probes',
    'verify_cyclic_brownian_projection',
    'verify_joint_polynomial_clock_packets',
    'verify_mesoscopic_fused_screening',
    'verify_native_band_pressure_action',
    'verify_native_small_port_capacity',
    'verify_partial_memory_spectrum',
    'verify_polynomial_demodulated_diagonal_transport',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_clean_sparse_filtered_quantum_echo',
    'verify_exact_near_full_time_register',
    'verify_joint_private_primitive_sign',
    'verify_native_discrete_poisson_and_symmetric_square',
    'verify_native_fixed41_w6_pulse_cost',
    'verify_native_no_weyl_mark_deletion',
    'verify_native_revival_scalar_rigidity',
    'verify_native_small_phase_all_order_bootstrap',
    'verify_optimal_fixed_port_surgery',
    'verify_w6_bessel_birthday',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_broken_stick_spectral_type',
    'verify_critical_digits_and_dini_rotation',
    'verify_immutable_ordinal_address',
    'verify_native_all_order_nonresonance',
    'verify_native_bessel_edgeworth',
    'verify_native_interval_erasure_cutoff',
    'verify_native_secular_register_defect',
    'verify_native_signed_prefix_frame',
    'verify_optimal_four_packet_surgery',
    'verify_optimal_pulse_conditioning',
    'verify_optimal_signed_channel',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_native_all_charge_hermite_prefix',
    'verify_native_exact_period_vector_rotation',
    'verify_native_forward_weyl_spreading',
    'verify_optimal_all_copy_channels',
    'verify_sparse_dictionary_angular_gamma',
    'verify_w6_actual_spiral_pair',
    'verify_w6_binary_vector_steering',
    'verify_w6_resolved_local_action',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_forward_polarization_sparse_spectra',
    'verify_heterogeneous_clock_transition',
    'verify_native_convex_susceptibility',
    'verify_native_global_band_fluctuations',
    'verify_native_late_weyl_uncertainty',
    'verify_native_polynomial_clock_poisson',
    'verify_true_modulus_multiplex',
    'verify_uniform_response_process',
    'verify_universal_far_pulse_dictionary',
    # Prior independently reviewed stage11 finite verifiers.
    'verify_native_complex_waveform_and_positive_jump',
    'verify_native_confluent_spectral_uncertainty',
    'verify_native_dependent_clock_clusters',
    'verify_native_diagonal_quadratic_and_sine_path',
    'verify_native_full_spark_clock_uncertainty',
    'verify_single_occupancy_calibration',
    'verify_true_w6_level_two_conditioning',
    'verify_true_w6_path_moderate',
    # TRACE2771/2772: two scoped author kernels and their distinct independent implementation.
    'verify_genuine_power_sieve',
    'verify_common_power_cone',
    'independent_genuine_power_hierarchy',
})


def is_root_python_check(path: Path) -> bool:
    return (path.stem in HILBERT_STANDALONE_CHECKS
            or path.stem in REVIEWED_ROOT_STANDALONE_CHECKS
            or '__main__' in path.read_text(encoding='utf-8'))


MOMENTUM_REPLAY = 'momentum_phase_cue'
MOMENTUM_STDOUT = Path('evidence/executions/20261029/momentum-phase-cue/python_stdout.json')


def stage_momentum_replay(source: Path, stage: Path) -> tuple[Path, Path]:
    """Keep the hash-pinned verifier's hard-wired output outside maintained sources."""
    staged = stage / 'computations' / 'verification' / source.name
    staged.parent.mkdir(parents=True)
    shutil.copyfile(source, staged)
    return staged, stage / MOMENTUM_STDOUT

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def git_status(*, include_untracked: bool=True) -> list[str]:
    mode='all' if include_untracked else 'no'
    result=subprocess.run(
        ['git','status','--porcelain=v1',f'--untracked-files={mode}'],
        cwd=ROOT,text=True,capture_output=True,check=True)
    return [line for line in result.stdout.splitlines() if line]

def source_manifest() -> dict[str,str]:
    raw=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT)
    rels=[item.decode('utf-8') for item in raw.split(b'\0') if item]
    manifest={}
    for rel in sorted(set(rels)):
        path=ROOT/rel
        if path.is_symlink() or not path.is_file():
            raise RuntimeError(f'Tracked path is not a regular file: {rel}')
        manifest[rel]=sha256(path)
    return manifest

def validate_output_locations(root: Path, paths: list[Path], manifest: dict[str, str],
                              archive_manifest: Path | None = None) -> None:
    """Reject source/output overlap before execution, including the final receipt."""
    root = root.resolve()
    maintained = [(root / rel).resolve() for rel in manifest]
    if archive_manifest is not None:
        maintained.append(archive_manifest.resolve())
    for raw in paths:
        path = raw.resolve()
        if any(source == path or source.is_relative_to(path) for source in maintained):
            raise ValueError(f'Output overlaps maintained source: {raw}')
        if path.is_relative_to(root):
            parts = path.relative_to(root).parts
            if not parts or parts[0] != 'build':
                raise ValueError(f'Output must be outside source or under its build/ directory: {raw}')


def manifest_digest(manifest: dict[str,str]) -> str:
    payload=json.dumps(manifest,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(payload).hexdigest()

def command_version(command: str) -> str | None:
    words=shlex.split(command)
    if not words:return None
    exe=shutil.which(words[0])
    if not exe:return None
    try:
        output=subprocess.check_output([exe,*words[1:],'--version'],text=True,stderr=subprocess.STDOUT,timeout=10)
    except Exception:
        return None
    return output.splitlines()[0] if output else None

def package_versions() -> dict[str,str | None]:
    out={}
    for name in ('numpy','sympy','mpmath','matplotlib','scipy','python-flint','threadpoolctl'):
        try:out[name]=importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:out[name]=None
    return out

def boost_probe(compiler: str, include: Path | None = None) -> dict:
    """Read Boost macros using the declared compiler and its actual include search.

    This verifies header availability, not the provenance of prebuilt binaries.
    The command and include-affecting environment are retained for reproduction.
    """
    command = shlex.split(compiler)
    if include is not None:
        command += ['-I', str(include.resolve())]
    command += ['-dM', '-E', '-x', 'c++', '-']
    result = {'command': command, 'include': str(include.resolve()) if include else None,
              'environment': {key: os.environ.get(key) for key in
                              ('CPATH', 'CPLUS_INCLUDE_PATH', 'C_INCLUDE_PATH')},
              'version': None, 'error': None}
    try:
        process = subprocess.run(command, input='#include <boost/version.hpp>\n',
                                 text=True, capture_output=True, timeout=15)
        if process.returncode:
            result['error'] = process.stderr[-4000:]
            return result
        match = re.search(r'^#define BOOST_LIB_VERSION "([0-9]+(?:_[0-9]+)+)"$',
                          process.stdout, re.MULTILINE)
        numeric = re.search(r'^#define BOOST_VERSION ([0-9]+)$', process.stdout, re.MULTILINE)
        if not match or not numeric:
            result['error'] = 'Boost version macros missing or malformed'
            return result
        parts = [int(value) for value in match.group(1).split('_')]
        expected = parts[0] * 100000 + parts[1] * 100 + (parts[2] if len(parts) == 3 else 0)
        if len(parts) not in (2, 3) or int(numeric.group(1)) != expected:
            result['error'] = 'Boost numeric and string version macros disagree'
            return result
        result['version'] = match.group(1)
    except (OSError, subprocess.TimeoutExpired) as exc:
        result['error'] = str(exc)
    return result


def validate_versions(toolchain: dict, requirements: Path, *, need_cpp: bool, need_git: bool) -> list[str]:
    errors=[]
    for line in requirements.read_text(encoding='utf-8').splitlines():
        line=line.strip()
        if not line or line.startswith('#'):continue
        if line.count('==') != 1:
            errors.append('Unsupported requirements pin: '+line)
            continue
        name,expected=line.split('==')
        actual=toolchain['packages'].get(name)
        if actual != expected:
            errors.append(f'{name}: expected {expected}, observed {actual!r} (missing/unknown is not verified)')
    for name in (['git'] if need_git else []) + (['cmake','cxx','boost_lib_version'] if need_cpp else []):
        value=toolchain.get(name)
        if not value or not any(c.isdigit() for c in value):
            errors.append(f'{name}: missing or unknown version')
    return errors

def dependent_replay(item, producer_name: str, artifact: Path, rows: list[dict],
                     check, logs: Path) -> dict:
    """Gate a replay on its producer and a regular output in this run's fresh directory."""
    producer = next((row for row in rows if row['name'] == producer_name), None)
    reason = None
    if producer is None or producer['exit_code'] != 0:
        reason = f'Producer {producer_name} missing or failed; replay not executed.'
    elif artifact.is_symlink() or not artifact.is_file():
        reason = f'Producer {producer_name} supplied no fresh regular artifact; replay not executed.'
    if reason is not None:
        name, command, source = item
        log = logs / (name + '.log')
        log.write_text(reason + '\n')
        print(name, 'BLOCKED', reason, flush=True)
        return {'name': name, 'source': str(source.relative_to(ROOT)),
                'sha256': sha256(source) if source.is_file() else None,
                'source_unchanged': None, 'command': command, 'exit_code': 126,
                'execution_status': 'blocked', 'blocked_reason': reason,
                'executable_sha256': None, 'seconds': 0,
                'log_sha256': sha256(log), 'producer': producer_name,
                'input_artifact': str(artifact), 'input_artifact_sha256': None}
    before = sha256(artifact)
    row = check(item)
    unchanged = (artifact.is_file() and not artifact.is_symlink()
                 and sha256(artifact) == before)
    row.update(producer=producer_name, input_artifact=str(artifact),
               input_artifact_sha256=before, input_artifact_unchanged=unchanged)
    if not unchanged:
        row['exit_code'] = 125
        row['execution_status'] = 'failed_input_mutation'
    return row


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build',type=Path,required=True)
    parser.add_argument('--logs',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('--boost-include',type=Path,
                        help='Boost header root used by the C++ build; probed with CXX and recorded.')
    parser.add_argument('--archive-manifest',type=Path,
                        help='Explicit SHA-256 manifest for a source archive without Git.')
    parser.add_argument('--allow-dirty',action='store_true',
                        help='Record but do not reject a dirty initial Git worktree.')
    parser.add_argument('--only',action='append',default=[],
                        help='Run only named checks; repeat for a focused verification group.')
    parser.add_argument('--shard-count',type=int)
    parser.add_argument('--shard-index',type=int)
    parser.add_argument('--plan-only',action='store_true',
                        help='Write the complete portable invocation plan, NOT a verification receipt.')
    args=parser.parse_args()
    sharded=args.shard_count is not None or args.shard_index is not None
    if sharded and (args.shard_count is None or args.shard_index is None
                    or args.shard_count < 1 or not 0 <= args.shard_index < args.shard_count):
        parser.error('Supply a positive shard count and an in-range shard index together.')
    if (sharded or args.plan_only) and args.only:
        parser.error('A complete plan or shard cannot be combined with --only.')
    if sharded and args.plan_only:
        parser.error('--plan-only does not execute a shard.')
    if args.workers<1:parser.error('--workers must be positive')
    archive_mode=args.archive_manifest is not None
    if archive_mode and git_root(ROOT):
        parser.error('--archive-manifest requires a non-Git archive; use Git mode in a checkout')
    if not archive_mode and not git_root(ROOT):
        parser.error('No Git checkout: supply --archive-manifest (see REPRODUCE_unified.md)')
    if archive_mode and args.allow_dirty:
        parser.error('--allow-dirty cannot bypass archive manifest validation')
    try:
        expected=read_manifest(args.archive_manifest) if archive_mode else None
        source_manifest_before=validate(ROOT,expected) if archive_mode else source_manifest()
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))
    try:
        validate_output_locations(ROOT,[args.logs,args.output],source_manifest_before,args.archive_manifest)
    except ValueError as exc:
        parser.error(str(exc))
    archive_manifest_hash=sha256(args.archive_manifest) if archive_mode else None
    input_commit=None if archive_mode else subprocess.check_output(
        ['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    initial_status=None if archive_mode else git_status(include_untracked=True)
    if initial_status and not args.allow_dirty:
        parser.error('Git worktree is not clean; commit/stash changes or pass --allow-dirty')
    source_tree_sha256_before=manifest_digest(source_manifest_before)
    compiler=os.environ.get('CXX','c++')
    boost=boost_probe(compiler,args.boost_include)
    toolchain={
        'platform':platform.platform(),
        'python':platform.python_version(),
        'python_parent_optimization_level':sys.flags.optimize,
        'python_executable':sys.executable,
        'packages':package_versions(),
        'git':command_version('git'),
        'cmake':command_version('cmake'),
        'cxx':command_version(compiler),
        # Observed versions, not new requirements or implied execution.
        'node':command_version('node'),
        'pandoc':command_version('pandoc'),
        'pdflatex':command_version('pdflatex'),
        'lean':command_version('lean'),
        'lake':command_version('lake'),
        'runner_image':{key:os.environ.get(key) for key in ('ImageOS','ImageVersion','RUNNER_OS','RUNNER_ARCH')},
        'thread_settings':{key:os.environ.get(key) for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS')},
        'installed_distributions':sorted({(str(d.metadata.get('Name') or 'unknown'), str(d.version or 'unknown')) for d in importlib.metadata.distributions()}),
        'boost_lib_version':boost['version'],
        'boost_probe':boost,
        'requirements_sha256':sha256(ROOT/'requirements.txt'),
        'cmake_lists_sha256':sha256(ROOT/'CMakeLists.txt'),
        'verify_workspace_sha256':sha256(Path(__file__).resolve()),
    }
    args.build=args.build.resolve();args.logs=args.logs.resolve();args.output=args.output.resolve()
    args.logs.mkdir(parents=True,exist_ok=True)
    # A fresh exclusive directory makes stale certificates impossible to reuse,
    # while retaining all earlier producer artifacts for inspection.
    certificate_directory=Path(tempfile.mkdtemp(prefix='certificates-',dir=args.logs))
    resonance_certificate=certificate_directory/'resonance_nondegeneracy_radius8.json'
    extremal_replay=certificate_directory/'extremal.replay'
    deferred_checker=None
    extremal_producer=False
    items=[]
    temporal={'temporal_soft_modes','temporal_quantum_variance','spectral_module_regression',
              'general_symbol_covariance','quantum_cyclic_module','quantum_phase_completion',
              'cayley_scaling_rigidity'}
    return_checks={'return_local_limits','return_trace_obstruction','analytic_kick_return_gas','even_period_spin_resonance',
                   'fixed_harmonic_return_gas','general_cat_return_laws',
                   'hyperbolic_return_pressure','pell_resonance_lattice','pell_harmonic_returns',
                   'periodic_point_trace_comparison','phase_space_return_gas'}
    verification_dir=ROOT/'computations/verification'
    missing_hilbert=sorted(n for n in HILBERT_STANDALONE_CHECKS if not (verification_dir/(n+'.py')).is_file())
    if missing_hilbert:
        parser.error('Missing explicit Hilbert standalone verifiers: '+', '.join(missing_hilbert))
    missing_reviewed=sorted(n for n in REVIEWED_ROOT_STANDALONE_CHECKS if not (verification_dir/(n+'.py')).is_file())
    if missing_reviewed:
        parser.error('Missing explicit reviewed root standalone verifiers: '+', '.join(missing_reviewed))
    for p in sorted(verification_dir.glob('*.py')):
        if not is_root_python_check(p):continue
        if p.stem=='check_resonance_certificate':
            deferred_checker=p
            continue
        cmd=[sys.executable,str(p)]
        cmd += replay_artifact_args(p.stem, certificate_directory)
        if p.stem=='wave2_checked_replay':
            # The archived v1 wrapper is SHA-sealed by BOTH Wave2 and Wave3.
            # Recheck its original source closure through the portable v2
            # authenticator: v1's own loader hashes the three governance
            # files (AGENTS.md, SOURCE_OF_TRUTH.md and
            # record/repository_conventions.md) at their live paths, where
            # they editorially evolved after the seal, while the portable
            # loader verifies the identical 70-file closure against the
            # identical sealed digests, resolving exactly those three to
            # their archived sealed copies via the bindings' reviewed
            # historical_resolutions. The portable v2 entry below
            # independently executes ALL eight old tasks with the same
            # authenticated adapter and a four-field basis-invariant policy.
            # v1's historical exact-reference replay remains runnable
            # manually, but cannot be a cross-CPU scientific release gate.
            cmd=[sys.executable,str(p.with_name('wave2_portable_replay.py')),'--check-sources']
        if p.stem=='run_curated_legacy_light':
            # This newly added opt-in replay lane has a separate pinned Flint
            # environment. Default CI validates its exact manifest selection;
            # the unit suite checks both manifests and fail-closed mutations.
            # Full optional runs are archived separately, not silently launched
            # under the ordinary requirements or substituted for other gates.
            cmd+=['--list']
        elif p.stem=='legacy_receipt_replay':
            # No selectors merely prints help with exit zero. Validate the
            # complete archived replay selection without executing the raw jobs.
            cmd+=['--all','--list']
        elif p.stem=='pell_floquet_regression':
            cmd+=['--cpp',str(args.build/'pell_pair_orthogonality')]
        elif p.stem in {'actual_algebra_check', 'actual_factor_check', 'actual_field_check', 'actual_casoratian_check'}:
            cmd+=['--output',str(args.logs/'actual_commutant')]
        elif p.stem=='pell_pair_obstruction':
            cmd+=['--output',str(args.logs/'pell_pair_obstruction.json')]
        elif p.stem=='resonance_nondegeneracy_certificate':
            cmd+=['--radius','8','--output',str(resonance_certificate)]
        elif p.stem=='resonance_nondegeneracy_margin':
            # Declared args (phase-5 G8 fix): the margin compiler requires a
            # certificate positional and --output. It replays the DEPOSITED
            # radius-eight certificate (ND.10 closure); its own asserts pin
            # the content (status CERTIFICATE, remaining [], equation SHA).
            # Missing certificate fails loudly here, never silently skips.
            margin_certificate=ROOT/'evidence/executions/20261006/corpus-revision/final/checks/certificates-mpuvq_28/resonance_nondegeneracy_radius8.json'
            if not margin_certificate.is_file():
                parser.error('Missing deposited radius-eight certificate for resonance_nondegeneracy_margin: '+str(margin_certificate))
            cmd+=[str(margin_certificate),'--output',str(args.logs/'resonance_nondegeneracy_margin.json')]
        elif p.stem=='replay_spectral_corpus':
            # Declared args (phase-5 G8 fix): --output-dir is required; the
            # script creates the directory. Output stays under --logs.
            cmd+=['--output-dir',str(args.logs/'replay_spectral_corpus')]
        elif p.stem=='resonance_hessian_obstruction':
            cmd+=['--output',str(args.logs/'resonance_hessian_obstruction.json')]
        elif p.stem=='resonance_quantum_variance':
            cmd+=['--output',str(args.logs/'resonance_quantum_variance.json')]
        elif p.stem=='finite_orbit_resonance':
            cmd+=['--output',str(args.logs/'finite_orbit_resonance.json')]
        elif p.stem=='frozen_antireversor':
            cmd+=['--output-dir',str(args.logs/'frozen_antireversor')]
        elif p.stem in {'frozen_full_lag_gap', 'frozen_kick_rank',
                        'nonlinear_pressure_variance', 'frozen_seven_cut',
                        'frozen_total_minors', 'frozen_arithmetic_traces',
                        'quadratic_noise_dynamics', 'quadratic_noise_clock',
                        'coboundary_mobius_diffusion', 'coboundary_joint_limit',
                        'coboundary_polynomial_limit', 'coboundary_general_start',
                        'circular_dyson_relaxation', 'microscopic_noise_removal',
                        'local_moment_transport',
                        'clock_structure_and_heat_projection',
                        'growing_degree_trace_projection',
                        'heisenberg_pair_heat_formula',
                        'frozen_operator_transfer_coercivity',
                        'collective_diffusion_gap',
                        'heisenberg_note_audit', 'prime_resonant_audit',
                        'signed_heisenberg_audit', 'resonant_density_audit',
                        'folded_quadratic_audit', 'expansion_wavepacket_audit'}:
            cmd+=['--output',str(args.logs/(p.stem+'.json'))]
        elif p.stem=='extremal_resonance':
            extremal_producer=True
            cmd+=['--cases','1000','--max-lag','10','--algebra-cases','20',
                  '--output',str(args.logs/'extremal.json'),'--replay',str(extremal_replay)]
        elif p.stem in return_checks:
            cmd+=['--output',str(args.logs/(p.stem+'.json'))]
        elif p.stem in temporal:
            cmd+=['--output',str(args.logs/(p.stem+'.json'))]
            if p.stem in {'quantum_cyclic_module','cayley_scaling_rigidity'}:
                cmd+=['--prime-limit','251']
            elif p.stem=='quantum_phase_completion':cmd+=['--prime-limit','131']
        items.append((p.stem,cmd,p))
    p=ROOT/'computations/analysis/spectral_diagnostics.py'
    items.append(('spectral_diagnostics_verify',[sys.executable,str(p),'verify'],p))
    for p in sorted((ROOT/'computations/cpp').glob('*.cpp')):
        cmd=[str(args.build/p.stem)]
        if p.stem=='cat_map_order':cmd+=['verify']
        # Declared args (phase-5 G8 fix): the replay requires a radius;
        # 8 is the ND.10 radius-eight certificate radius.
        if p.stem=='resonance_complex_replay':cmd+=['8']
        items.append(('cpp_'+p.stem,cmd,p))
    # Define the two dependent commands once, for both complete and sharded execution.
    dependencies=[]
    if not args.only:
        if deferred_checker is None or not extremal_producer:
            parser.error('A required certificate producer/checker is missing.')
        cmd=[sys.executable,str(deferred_checker),str(resonance_certificate),
             '--output',str(certificate_directory/'resonance_certificate_replay.json')]
        dependencies.append((('check_resonance_certificate',cmd,deferred_checker),
                             'resonance_nondegeneracy_certificate',resonance_certificate))
        source=ROOT/'computations/cpp/extremal_resonance_replay.cpp'
        dependencies.append((('extremal_independent_replay',
                             [str(args.build/'extremal_resonance_replay'),str(extremal_replay)],source),
                             'extremal_resonance',extremal_replay))
    anchors={'root':str(ROOT),'build':str(args.build),'logs':str(args.logs),
             'certificates':str(certificate_directory),'python':sys.executable}
    complete_plan=make_plan(items,dependencies,anchors)
    complete_plan_sha256=plan_digest(complete_plan)
    if args.plan_only:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps({'kind':'workspace-plan-only-not-verification',
            'input_commit':input_commit,'source_manifest':source_manifest_before,
            'source_tree_sha256':source_tree_sha256_before,'plan':complete_plan,
            'complete_plan_sha256':complete_plan_sha256},indent=2)+'\n')
        return
    if sharded:
        items=[item for item in items if owner(item[0],args.shard_count)==args.shard_index]
        dependencies=[entry for entry in dependencies if
                      owner(entry[0][0],args.shard_count,entry[1])==args.shard_index]
    selection=({'mode':'workspace-shard','index':args.shard_index,'count':args.shard_count}
               if sharded else args.only or 'complete Python/C++ surface')
    if args.only:
        missing=set(args.only)-{item[0] for item in items}
        if missing:parser.error('Unknown checks: '+', '.join(sorted(missing)))
        items=[item for item in items if item[0] in args.only]
        # The complete run below owns the dependent certificate replays.
        if any(item[0] in {'resonance_nondegeneracy_certificate','extremal_resonance'}
               for item in items):
            parser.error('Dependent certificate producers require a complete run.')
    preflight=validate_versions(toolchain,ROOT/'requirements.txt',
                                need_cpp=any(name.startswith('cpp_') or name=='pell_floquet_regression' for name,_,_ in items),
                                need_git=not archive_mode)
    if preflight:parser.error('Dependency/version preflight failed: '+ '; '.join(preflight))
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MPLBACKEND='Agg',
             PYTHONOPTIMIZE='0')
    def check(item):
        name,cmd,source=item;start=time.monotonic();log=args.logs/(name+'.log')
        source_hash=sha256(source)
        staged = fresh = None
        if name == MOMENTUM_REPLAY:
            staged, fresh = stage_momentum_replay(source, certificate_directory / name)
            if sha256(staged) != source_hash:
                raise RuntimeError('Staged momentum verifier differs from its source')
            cmd = [cmd[0], str(staged), *cmd[2:]]
        executable=Path(cmd[0])
        executable_hash=sha256(executable) if executable.is_file() else None
        expected_outputs = required_output_files(name, cmd)
        if fresh is not None:
            expected_outputs.append(fresh)
        output_records = []
        output_error = None
        with log.open('w') as stream:
            try:
                before_outputs = {p: artifact_fingerprint(p, args.logs) for p in expected_outputs}
            except (ValueError, OSError) as exc:
                output_error = str(exc)
                stream.write(output_error+'\n');code=125
            else:
                try:
                    code=run_bounded_command(cmd,cwd=ROOT,env=env,stream=stream,
                                             timeout=check_timeout_seconds(name))
                except OSError as exc:
                    stream.write(str(exc)+'\n');code=127
                # Preserve the producer's nonzero/timeout status. Only a would-be
                # successful run is additionally gated on its declared outputs.
                if code == 0:
                    try:
                        for p, before in before_outputs.items():
                            after=artifact_fingerprint(p, args.logs)
                            if after is None or after[2] == 0 or after == before:
                                raise ValueError(f'Missing, empty, or untouched stale declared output: {p}')
                            output_records.append({'path':str(p),'bytes':after[2],'sha256':after[-1]})
                    except (ValueError, OSError) as exc:
                        output_error=str(exc)
                        stream.write(output_error+'\n');code=125
        unchanged=source.is_file() and source_hash==sha256(source)
        staged_unchanged = (staged is None or (staged.is_file() and not staged.is_symlink()
                                              and sha256(staged) == source_hash))
        fresh_regular = fresh is not None and fresh.is_file() and not fresh.is_symlink()
        if not unchanged or not staged_unchanged or (staged is not None and code == 0 and not fresh_regular):
            code=125
        row={'name':name,'source':str(source.relative_to(ROOT)),'sha256':source_hash,
             'source_unchanged':unchanged,'command':cmd,'exit_code':code,
             'execution_status':'passed' if code==0 else 'failed',
             'executable_sha256':executable_hash,
             'seconds':round(time.monotonic()-start,3),
             'declared_wall_timeout_seconds':check_timeout_seconds(name),
             'log_sha256':sha256(log)}
        if expected_outputs:
            row.update(declared_output_artifacts=output_records, output_artifact_error=output_error)
        if staged is not None:
            row.update(staged_source=str(staged), staged_source_unchanged=staged_unchanged,
                       output_artifact=str(fresh),
                       output_artifact_sha256=sha256(fresh) if fresh_regular else None)
        print(name,code,flush=True)
        if code:print(log.read_text(errors='replace')[-4000:],flush=True)
        return row
    progress_path = certificate_directory / 'workspace_progress.jsonl'
    with progress_path.open('x', encoding='utf-8') as progress:
        progress_event(progress, 'run_started', input_commit=input_commit,
                       source_tree_sha256=source_tree_sha256_before,
                       selection=selection,
                       workers=args.workers, checks=[item[0] for item in items])
        rows=collect_checks(items,check,args.workers,progress)
        for item,producer,artifact in dependencies:
            rows.append(dependent_replay(item,producer,artifact,rows,check,args.logs))
            progress_event(progress, 'check_completed', index=len(rows)-1, row=rows[-1])
    source_error=None
    try:
        source_manifest_after=validate(ROOT,expected) if archive_mode else source_manifest()
    except (ValueError, OSError, RuntimeError) as exc:
        source_manifest_after={}
        source_error=str(exc)
    source_tree_sha256_after=manifest_digest(source_manifest_after)
    source_tree_unchanged=source_tree_sha256_before==source_tree_sha256_after
    final_status=None if archive_mode else git_status(include_untracked=True)
    final_commit=None if archive_mode else subprocess.check_output(
        ['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    if final_commit != input_commit:
        source_tree_unchanged=False
        source_error='Git HEAD changed during execution'
    if archive_mode and (not args.archive_manifest.is_file() or sha256(args.archive_manifest)!=archive_manifest_hash):
        source_tree_unchanged=False
        source_error='Archive manifest changed during execution'
    with progress_path.open('a', encoding='utf-8') as progress:
        progress_event(progress, 'checks_finished', source_tree_unchanged=source_tree_unchanged,
                       source_validation_error=source_error, git_status_after=final_status,
                       passed=sum(r['exit_code']==0 for r in rows), total=len(rows),
                       checks_and_source_pass=(source_tree_unchanged and (args.allow_dirty or not final_status)
                                       and all(r['exit_code']==0 for r in rows)))
    data={'producer':'computations/maintenance/verify_workspace.py',
          'scope':'Executable Python/C++ coverage with sequential certificate replays and environment/source fingerprints; not a complete proof audit. Lean and TeX are separate.',
          'input_commit':input_commit,
          'upstream_commit':None,
          'source_mode':'archive' if archive_mode else 'git',
          'archive_manifest_sha256':archive_manifest_hash,
          'source_validation_error':source_error,
          'git_status_before':initial_status,
          'git_status_after':final_status,
          'allow_dirty':args.allow_dirty,
          'toolchain':toolchain,
          'source_manifest':source_manifest_before,
          'source_tree_sha256_before':source_tree_sha256_before,
          'source_tree_sha256_after':source_tree_sha256_after,
          'source_tree_unchanged':source_tree_unchanged,
          'python':platform.python_version(),
          'python_parent_optimization_level':sys.flags.optimize,'checks':rows,
          'certificate_directory':str(certificate_directory),
          'progress_receipt':str(progress_path),
          'progress_receipt_sha256':sha256(progress_path),
          'progress_receipt_scope':'Partial/completed check and source events only; final receipt and process exit remain mandatory.',
          'selection':selection,
          'complete_plan_sha256':complete_plan_sha256,
          'path_anchors':anchors,
          'python_assertions':'Child PYTHONOPTIMIZE=0; verifier assert statements enabled.',
          'cpp_build_provenance':'Prebuilt executable hashes are recorded; this runner does not establish source-to-binary correspondence.',
          'passed':sum(r['exit_code']==0 for r in rows),'total':len(rows),
          'repository_mutation_policy':'Generated verifier outputs stay below --logs; committed evidence is not rewritten.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+'\n')
    if not source_tree_unchanged:
        raise SystemExit('Verification mutated a maintained source/dependency file.')
    if not args.allow_dirty and final_status:
        raise SystemExit('Verification left the Git worktree dirty; inspect generated paths.')
    if data['passed']!=data['total']:raise SystemExit('Verification failed; inspect saved logs.')

if __name__=='__main__':main()
