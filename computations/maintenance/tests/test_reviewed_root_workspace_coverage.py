"""Regression for bounded reviewed top-level root entrypoints omitted by main-sentinel discovery."""
import json
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/maintenance'))
from verify_workspace import REVIEWED_ROOT_STANDALONE_CHECKS, is_root_python_check

class ReviewedRootCoverage(unittest.TestCase):
    def test_exact_reviewed_linked_entries_are_discovered(self):
        expected = {'native_all_rank_tail_transfer_exact', 'native_all_vertical_midpoint_exact',
                    'native_caustic_echo_arithmetic_exact','native_far_generic_green_exact',
                    'native_fine_block_residue_exact','native_four_cycle_spline_cutoff_exact',
                    'native_near_block_noise_kinetic_exact','native_principal_caustic_slopes_exact',
                    'native_uncharged_full_cue_limit','native_uncharged_hall_littlewood_exact',
                    'native_vertical_caustic_fejer_exact','verify_native_green_optimal_lie',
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
                    }
        self.assertTrue(expected <= REVIEWED_ROOT_STANDALONE_CHECKS)
        registry=json.loads((ROOT/'record/claims.json').read_text())
        linked={rel for row in registry['claims'] for rel in row['verifiers']}
        for name in expected:
            rel = 'computations/verification/'+name+'.py'
            p=ROOT/rel
            self.assertTrue(p.is_file(),rel)
            self.assertIn(rel,linked)
            self.assertTrue(is_root_python_check(p),rel)

    def test_profile_replay_default_root_is_cwd_independent(self):
        script = ROOT/'computations/verification/verify_neumann_profile_rigidity_independent.py'
        with tempfile.TemporaryDirectory() as cwd:
            default = subprocess.run([sys.executable, str(script)], cwd=cwd, capture_output=True, timeout=30)
            explicit = subprocess.run([sys.executable, str(script), str(ROOT)], cwd=cwd, capture_output=True, timeout=30)
            invalid = subprocess.run([sys.executable, str(script), cwd], cwd=cwd, capture_output=True, timeout=30)
        self.assertEqual(default.returncode, 0, default.stderr)
        self.assertEqual(explicit.returncode, 0, explicit.stderr)
        self.assertEqual(default.stdout, explicit.stdout)
        self.assertIn(b'PASS: all independent finite controls.', default.stdout)
        self.assertNotEqual(invalid.returncode, 0)

if __name__=='__main__': unittest.main()
