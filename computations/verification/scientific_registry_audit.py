#!/usr/bin/env python3
"""Fail-closed consistency audit for BGS scientific metadata.

This validates repository governance and cross-layer references. It does not
prove mathematical claims and must never be reported as such.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAIMS = ROOT / "record" / "claims.json"
LEDGER = ROOT / "record" / "claim_ledger.md"
DEPS = ROOT / "record" / "scientific_dependencies.json"
EXTERNAL = ROOT / "literature" / "external_dependencies.json"
GENERATED = ROOT / "record" / "generated_sources.json"
EVIDENCE = ROOT / "evidence" / "index.json"
ENVIRONMENT = ROOT / "environment" / "runtime-manifest.json"
PAPERS = ROOT / "papers"
TOPICS = ROOT / "record" / "mathematics_topics.json"

ERRATA_RE = re.compile(r"^ERR-[0-9]{3}$")
CLAIM_RE = re.compile(r"^BGS-[A-Z]+-(?:[0-9]{3}|[1-9][0-9]{3})$")
LEDGER_ID_RE = re.compile(r"(?<![A-Z0-9-])BGS-[A-Z]+-(?:[0-9]{3}|[1-9][0-9]{3})(?![0-9])")
EXTERNAL_RE = re.compile(r"^EXT-[A-Z0-9]+-[A-Z0-9-]+$")
ALLOWED_STATES = {"proved", "conditional", "open", "verification-pending", "refuted"}

def fail(message: str) -> None:
    raise SystemExit("scientific-registry-audit: " + message)

def load(path: Path) -> dict:
    if not path.is_file():
        fail(f"missing required JSON: {path.relative_to(ROOT)}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"invalid JSON {path.relative_to(ROOT)}: {exc}")

def require_path(rel: str, *, allow_build: bool = False) -> None:
    # Registered evidence must be reproducible from this repository, not a
    # machine-specific absolute path or a path escaping the checked source tree.
    if not isinstance(rel, str) or not rel or Path(rel).is_absolute():
        fail(f"registered path must be relative to repository: {rel!r}")
    canonical = rel[:-1] if rel.endswith("/") else rel
    if any(part in {"", ".", ".."} for part in canonical.split("/")) or "\\" in rel:
        fail(f"registered path is not a canonical POSIX repository path: {rel!r}")
    path = ROOT / rel
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT.resolve()) or path != resolved:
        fail(f"registered path escapes repository or uses a noncanonical alias: {rel}")
    if allow_build and rel.startswith("build/"):
        return
    if not path.exists():
        fail(f"registered path does not exist: {rel}")

# The literal import grammar is shared with the repository and results audits.
sys.path.insert(0, str(ROOT / "computations" / "maintenance"))
from lean_source_graph import LeanSourceError, active_lean_paths as shared_lean_paths


def active_lean_paths(root: Path) -> set[Path]:
    try:
        return shared_lean_paths(root)
    except LeanSourceError as exc:
        fail(str(exc))


def require_distinct_path_list(values, field: str, cid: str) -> list[str]:
    """Receipt/link multiplicities must be semantic, not retry duplicates."""
    if not isinstance(values, list) or any(not isinstance(rel, str) for rel in values):
        fail(f"{cid}: {field} must be a list of repository paths")
    if len(set(values)) != len(values):
        fail(f"{cid}: duplicate path in {field}")
    return values


def require_lean_path(rel: str, active: set[Path], cid: str) -> None:
    if (not isinstance(rel, str) or not rel.startswith("formalization/")
            or Path(rel).suffix != ".lean"):
        fail(f"{cid}: formalization link must be a .lean file under formalization: {rel!r}")
    path = ROOT / rel
    resolved = path.resolve()
    if (not resolved.is_relative_to((ROOT / "formalization").resolve())
            or not path.is_file() or resolved not in active):
        fail(f"{cid}: formalization link is outside the active Lean import closure: {rel}")
    # Do not use symlinks or alternate relative paths to disguise a link.
    if path != resolved or rel != resolved.relative_to(ROOT.resolve()).as_posix():
        fail(f"{cid}: formalization link must use its canonical repository path: {rel}")

def audit_claims() -> tuple[dict[str, dict], set[str]]:
    data = load(CLAIMS)
    if not data.get("registry_scope"):
        fail("record/claims.json is missing registry_scope")
    rows = data.get("claims")
    if not isinstance(rows, list) or not rows:
        fail("record/claims.json has no claims")
    by_id: dict[str, dict] = {}
    active_lean: set[Path] | None = None
    for row in rows:
        cid = row.get("id")
        if not isinstance(cid, str) or not CLAIM_RE.fullmatch(cid):
            fail(f"invalid claim id: {cid!r}")
        if cid in by_id:
            fail(f"duplicate claim id: {cid}")
        by_id[cid] = row
        if row.get("state") not in ALLOWED_STATES:
            fail(f"{cid}: invalid state {row.get('state')!r}")
        if not row.get("ledger_status"):
            fail(f"{cid}: missing ledger_status")
        # ledger_status is historical prose, not a machine-readable theorem
        # classification (SOURCE_OF_TRUTH.md). In particular, "NOT EXTERNALLY
        # REFEREED" says nothing about the proof's external dependencies.
        external = row.get("external_dependencies", [])
        if (not isinstance(external, list)
                or any(not isinstance(eid, str) or not EXTERNAL_RE.fullmatch(eid)
                       for eid in external)
                or len(set(external)) != len(external)):
            fail(f"{cid}: external_dependencies must be a list of distinct external IDs")
        source = row.get("source")
        if not isinstance(source, str):
            fail(f"{cid}: missing source")
        require_path(source)
        source_text = (ROOT / source).read_text(encoding="utf-8", errors="replace")
        if cid not in source_text:
            fail(f"{cid}: stable claim id is not anchored in source {source}")
        for field in ("evidence", "verifiers", "formalization", "manuscript", "proof_dependencies"):
            values = require_distinct_path_list(row.get(field, []), field, cid)
            for rel in values:
                if field == "formalization":
                    if active_lean is None:
                        active_lean = active_lean_paths(ROOT)
                    require_lean_path(rel, active_lean, cid)
                else:
                    require_path(rel)
        if row["state"] == "open" and not row.get("closure_condition"):
            fail(f"{cid}: open claim lacks closure_condition")
        if not row.get("boundary"):
            fail(f"{cid}: missing boundary")
    if by_id.get("BGS-BGS-001", {}).get("state") != "open":
        fail("BGS-BGS-001 must remain OPEN unless the claim ledger is deliberately revised")
    return by_id, set(by_id)

# From TRACE-938 onward, a newly proved frontier claim needs a visible
# identifier in the active manuscript, not just a declared file reference.
# Earlier references remain covered by the generated claim appendix.
FRONTIER_START = 938
FRONTIER_TEX = "manuscript/unified_sections/fixed_map_frontier.tex"
FRONTIER_TRACE_RE = re.compile(
    r"(?<![A-Z0-9])(?:BGS-)?TRACE-((?:[0-9]{3}|[1-9][0-9]{3}))(?![0-9])"
    r"(?:\s*--\s*(?:BGS-TRACE-)?((?:[0-9]{3}|[1-9][0-9]{3}))(?![0-9]))?"
)


def inline_trace_numbers(tex: str) -> set[int]:
    numbers: set[int] = set()
    for line in tex.splitlines():
        # A commented-out identifier does not count as a manuscript link.
        body = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for match in FRONTIER_TRACE_RE.finditer(body):
            start = int(match[1])
            end = int(match[2]) if match[2] else start
            numbers.update(range(start, end + 1))
    return numbers


WINDING_W6_TEX = "manuscript/unified_sections/winding_w6_2135_2140.tex"
WINDING_W6_RANGE = frozenset(range(2135, 2141))
ITINERARY_W6_TEX = "manuscript/unified_sections/w6_itinerary_networks_2141_2144.tex"
ITINERARY_W6_RANGE = frozenset(range(2141, 2145))
CURVATURE_W6_TEX = "manuscript/unified_sections/coupled_w6_curvature_2145_2148.tex"
CURVATURE_W6_RANGE = frozenset(range(2145, 2149))
CHARGE_ENTROPY_TEX = "manuscript/unified_sections/charge_blocks_entropy_2149_2153.tex"
CHARGE_ENTROPY_RANGE = frozenset(range(2149, 2154))
CHARGE_ACTIVATION_TEX = "manuscript/unified_sections/charge_schmidt_activation_compatible_2154_2157.tex"
CHARGE_ACTIVATION_RANGE = frozenset(range(2154, 2158))
SWITCHING_TEX = "manuscript/unified_sections/switching_matching_activation_2158_2162.tex"
SWITCHING_RANGE = frozenset(range(2158, 2163))
RARE_HISTORY_TEX = "manuscript/unified_sections/rare_matching_harmonic_histories_2163_2167.tex"
RARE_HISTORY_RANGE = frozenset(range(2163, 2168))
TURNING_PRESSURE_TEX = "manuscript/unified_sections/turning_pressure_tower_occupancy_2168_2172.tex"
TURNING_PRESSURE_RANGE = frozenset(range(2168, 2173))
RECOVERED_STAGE11_TEX = "manuscript/unified_sections/charge_airy_radical_towers_2173_2178.tex"
RECOVERED_STAGE11_RANGE = frozenset(range(2173, 2179))
HILBERT_RESUMED_TEX = "manuscript/unified_sections/negative_index_gap_quantization_polynomial_2179_2184.tex"
HILBERT_RESUMED_RANGE = frozenset(range(2179, 2185))
HILBERT_THIRD_TEX = "manuscript/unified_sections/hard_match_ordinal_que_beta_joint_variation_2185_2192.tex"
HILBERT_THIRD_RANGE = frozenset(range(2185, 2193))
HILBERT_FOURTH_TEX = "manuscript/unified_sections/weighted_poly_brownian_mesoscopic_cleanpair_pressure_2193_2200.tex"
HILBERT_FOURTH_RANGE = frozenset(range(2193, 2201))
HILBERT_FIFTH_TEX = "manuscript/unified_sections/fixed_alphabet_native_pin_hard_bessel_register_2201_2208.tex"
HILBERT_FIFTH_RANGE = frozenset(range(2201, 2209))
HILBERT_SIXTH_TEX = "manuscript/unified_sections/schur_signed_channel_packet_surgery_all_order_pin_2209_2217.tex"
HILBERT_SIXTH_RANGE = frozenset(range(2209, 2218))
HILBERT_SEVENTH_TEX = "manuscript/unified_sections/forward_mixed_channels_and_spiral_pressure_2218_2225.tex"
HILBERT_SEVENTH_RANGE = frozenset(range(2218, 2226))
HILBERT_EIGHTH_TEX = "manuscript/unified_sections/late_clock_poisson_jensen_response_fluctuations_2226_2234.tex"
HILBERT_EIGHTH_RANGE = frozenset(range(2226, 2235))
HILBERT_NINTH_TEX = "manuscript/unified_sections/fullspark_confluent_sine_path_and_conditioned_orbit_ldp_2235_2242.tex"
HILBERT_NINTH_RANGE = frozenset(range(2235, 2243))
DIRAC_RESUMED_TEX = "manuscript/unified_sections/dirac_reciprocal_pulse_charge_w6_entropy_2243_2247.tex"
DIRAC_RESUMED_RANGE = frozenset(range(2243, 2248))
DIRAC_SECOND_TEX = "manuscript/unified_sections/dirac_nyquist_coherent_scar_smooth_w6_reciprocal_2248_2253.tex"
DIRAC_SECOND_RANGE = frozenset(range(2248, 2254))
DIRAC_THIRD_TEX = "manuscript/unified_sections/dirac_crystal_w6_character_reciprocal_innovation_2254_2258.tex"
DIRAC_THIRD_RANGE = frozenset(range(2254, 2259))
DIRAC_FOURTH_TEX = "manuscript/unified_sections/dirac_planck_tomography_obstruction_parity_transport_2259_2263.tex"
DIRAC_FOURTH_RANGE = frozenset(range(2259, 2264))
DIRAC_FIFTH_TEX = "manuscript/unified_sections/dirac_topology_sparse_euler_controlled_inverse_native_tests_2264_2268.tex"
DIRAC_FIFTH_RANGE = frozenset(range(2264, 2269))
DIRAC_SIXTH_TEX = "manuscript/unified_sections/dirac_full_parity_pin_hermite_static_local_bloch_2269_2273.tex"
DIRAC_SIXTH_RANGE = frozenset(range(2269, 2274))
DIRAC_SEVENTH_TEX = "manuscript/unified_sections/dirac_parity_curvature_weyl_radial_effective_prime_2274_2278.tex"
DIRAC_SEVENTH_RANGE = frozenset(range(2274, 2279))
DIRAC_EIGHTH_TEX = "manuscript/unified_sections/dirac_quadratic_abel_void_path_parity_2279_2283.tex"
DIRAC_EIGHTH_RANGE = frozenset(range(2279, 2284))
VOID_PROFILE_TEX = "manuscript/unified_sections/grothendieck_void_profile_bragg_crossover_2284_2287.tex"
VOID_PROFILE_RANGE = frozenset(range(2284,2288))
RECOVERED_DIRAC_SINGLE_TEX = "manuscript/unified_sections/dirac_single_void_signed_moment_2288.tex"
RECOVERED_DIRAC_SINGLE_RANGE = frozenset({2288})
DIRAC_LATE_TEX = "manuscript/unified_sections/dirac_radial_bragg_jet_cocycle_2289_2292.tex"
DIRAC_LATE_RANGE = frozenset(range(2289,2293))
DIRAC_NIGHT_TEX = "manuscript/unified_sections/dirac_pressure_poisson_angular_arith_2293_2296.tex"
DIRAC_NIGHT_RANGE = frozenset(range(2293,2298))
DIRAC_COMPENSATION_TEX = "manuscript/unified_sections/dirac_native_polynomial_internal_protected_response_2298_2301.tex"
DIRAC_COMPENSATION_RANGE = frozenset(range(2298,2302))
DIRAC_GLOBAL_TEX = "manuscript/unified_sections/dirac_global_secular_poisson_aperture_2302_2305.tex"
DIRAC_GLOBAL_RANGE = frozenset(range(2302,2307))
DIRAC_CRITICAL_TEX = "manuscript/unified_sections/dirac_critical_aperture_characters_schur_partition_2307_2309.tex"
DIRAC_CRITICAL_RANGE = frozenset(range(2307,2310))
DIRAC_ORDER_ONE_TEX = "manuscript/unified_sections/dirac_order_one_escape_casimir_angular_2310_2313.tex"
DIRAC_ORDER_ONE_RANGE = frozenset(range(2310,2314))
DIRAC_MARK_TEX = "manuscript/unified_sections/dirac_signed_smooth_mark_transfer_2314_2315.tex"
DIRAC_MARK_RANGE = frozenset(range(2314,2317))
DIRAC_AUTOMATON_TEX = "manuscript/unified_sections/dirac_moving_language_automaton_abel_2317_2321.tex"
DIRAC_AUTOMATON_RANGE = frozenset(range(2317,2322))
DIRAC_FULL_PAIR_TEX = "manuscript/unified_sections/dirac_half_expansion_repeated_full_language_pair_2322_2326.tex"
DIRAC_FULL_PAIR_RANGE = frozenset(range(2322,2329))
DIRAC_LOSSLESS_TEX = "manuscript/unified_sections/dirac_aligned_graded_far_lossless_gap_2329_2334.tex"
DIRAC_LOSSLESS_RANGE = frozenset(range(2329,2336))
DIRAC_SCALAR_TEX = "manuscript/unified_sections/dirac_scalar_survival_unbalanced_overlap_2336_2339.tex"
DIRAC_SCALAR_RANGE = frozenset(range(2336,2343))
HILBERT_RECOVERED_TEX = "manuscript/unified_sections/hilbert_recovered_dirac_balanced_sewing_2343_2345.tex"
HILBERT_RECOVERED_RANGE = frozenset(range(2343,2346))
HILBERT_GRAND_TEX = "manuscript/unified_sections/hilbert_grand_balanced_sewings_2346_2347.tex"
HILBERT_GRAND_RANGE = frozenset(range(2346,2348))
HILBERT_UNMEASURED_TEX = "manuscript/unified_sections/hilbert_unmeasured_secular_signed_2348_2355.tex"
HILBERT_UNMEASURED_RANGE = frozenset(range(2348,2356))
HILBERT_PHYSICAL_FUSION_TEX = "manuscript/unified_sections/hilbert_physical_fusion_2356_2365.tex"
HILBERT_PHYSICAL_FUSION_RANGE = frozenset(range(2356,2366))
HILBERT_GENERAL_FRONTIER_TEX = "manuscript/unified_sections/hilbert_general_frontier_2366_2373.tex"
HILBERT_GENERAL_FRONTIER_RANGE = frozenset(range(2366,2374))
HILBERT_JENSEN_PHYSICAL_TEX = "manuscript/unified_sections/hilbert_jensen_physical_2374_2380.tex"
HILBERT_JENSEN_PHYSICAL_RANGE = frozenset(range(2374,2381))
HILBERT_SIGNED_DEFECT_TEX = "manuscript/unified_sections/hilbert_signed_defect_2381_2386.tex"
HILBERT_SIGNED_DEFECT_RANGE = frozenset(range(2381,2387))
GROTH_RECOVERED_HILBERT_TEX = "manuscript/unified_sections/grothendieck_recovered_hilbert_2387_2397.tex"
GROTH_RECOVERED_HILBERT_RANGE = frozenset(range(2387,2398))
GROTH_OWN_RECOVERED_TEX = "manuscript/unified_sections/grothendieck_gaussian_echo_discriminant_2398_2406.tex"
GROTH_OWN_RECOVERED_RANGE = frozenset(range(2398,2407))
GROTH_WARD_TEX = "manuscript/unified_sections/grothendieck_ward_energy_2407_2418.tex"
GROTH_WARD_RANGE = frozenset(range(2407,2419))
GROTH_POSITIVE_TEX = "manuscript/unified_sections/grothendieck_positive_ratio_2419_2429.tex"
GROTH_POSITIVE_RANGE = frozenset(range(2419,2430))
GROTH_MIXTURE_TEX = "manuscript/unified_sections/grothendieck_bounded_ward_mixture_2430_2436.tex"
GROTH_MIXTURE_RANGE = frozenset(range(2430,2437))
GROTH_RIGIDITY_TEX = "manuscript/unified_sections/grothendieck_rigidity_ratio_2437_2446.tex"
GROTH_RIGIDITY_RANGE = frozenset(range(2437,2447))
GROTH_ANOVA_TEX = "manuscript/unified_sections/grothendieck_native_anova_2447_2448.tex"
GROTH_ANOVA_RANGE = frozenset(range(2447,2449))
GROTH_LEGACY_TEX = "manuscript/unified_sections/grothendieck_reviewed_legacy_2449_2461.tex"
GROTH_LEGACY_RANGE = frozenset(range(2449,2462))
GROTH_TWO_PORT_TEX = "manuscript/unified_sections/grothendieck_native_two_port_anova_2462.tex"
GROTH_TWO_PORT_RANGE = frozenset(range(2462,2463))
GROTH_MARKED_NATIVE_TEX = "manuscript/unified_sections/grothendieck_native_marked_two_port_2463.tex"
GROTH_MARKED_NATIVE_RANGE = frozenset(range(2463,2464))
GROTH_ALL_ODD_SCHUR_TEX = "manuscript/unified_sections/grothendieck_native_all_odd_schur_triangular_2464_2465.tex"
GROTH_ALL_ODD_SCHUR_RANGE = frozenset(range(2464,2466))
GROTH_EDGE_FERMIONIC_TEX = "manuscript/unified_sections/grothendieck_native_edge_polymer_fermionic_2466_2468.tex"
GROTH_EDGE_FERMIONIC_RANGE = frozenset(range(2466,2469))
GROTH_CRITICAL_EULERIAN_TEX = "manuscript/unified_sections/grothendieck_native_critical_eulerian_2469.tex"
GROTH_CRITICAL_EULERIAN_RANGE = frozenset(range(2469,2470))
GROTH_RATIO_CHARACTER_TEX = "manuscript/unified_sections/grothendieck_unmeasured_ratio_character_2470.tex"
GROTH_RATIO_CHARACTER_RANGE = frozenset(range(2470,2471))
GROTH_PLANE_GRAPH_TEX = "manuscript/unified_sections/grothendieck_native_plane_graph_pair_2471.tex"
GROTH_PLANE_GRAPH_RANGE = frozenset(range(2471,2472))
GROTH_COMPOSITE_PAIR_TEX = "manuscript/unified_sections/grothendieck_native_composite_pair_2472.tex"
GROTH_COMPOSITE_PAIR_RANGE = frozenset(range(2472,2473))
GROTH_BRANCH_CARTAN_TEX = "manuscript/unified_sections/grothendieck_native_branch_cartan_2473_2474.tex"
GROTH_BRANCH_CARTAN_RANGE = frozenset(range(2473,2475))
GROTH_LEVEL_COPRODUCT_TEX = "manuscript/unified_sections/grothendieck_native_level_coproduct_2475.tex"
GROTH_LEVEL_COPRODUCT_RANGE = frozenset(range(2475,2476))
GROTH_SIGNED_COPRODUCT_TEX = "manuscript/unified_sections/grothendieck_native_signed_coproduct_2476.tex"
GROTH_SIGNED_COPRODUCT_RANGE = frozenset(range(2476,2477))
GROTH_HEAT_CMV_GAUSSIAN_TEX = "manuscript/unified_sections/grothendieck_heat_cmv_gaussian_2477_2479.tex"
GROTH_HEAT_CMV_GAUSSIAN_RANGE = frozenset(range(2477,2480))
GROTH_RETROSPECTIVE_TEX = "manuscript/unified_sections/grothendieck_fixed_micro_retrospective_2480.tex"
GROTH_RETROSPECTIVE_RANGE = frozenset(range(2480,2481))
GROTH_FIXED_ECHO_HEAT_TEX = "manuscript/unified_sections/grothendieck_fixed_echo_heat_cmv_2481_2486.tex"
GROTH_FIXED_ECHO_HEAT_RANGE = frozenset(range(2481,2487))
GROTH_HEATED_POISSON_TRANSPORT_TEX = "manuscript/unified_sections/grothendieck_heated_poisson_transport_2487_2489.tex"
GROTH_HEATED_POISSON_TRANSPORT_RANGE = frozenset(range(2487,2490))
NEUMANN_FORWARD_HEAT_TEX = "manuscript/unified_sections/neumann_forward_heat_2490_2492.tex"
NEUMANN_FORWARD_HEAT_RANGE = frozenset(range(2490,2493))
NEUMANN_REVIEWED_FRONTIER_TEX = "manuscript/unified_sections/neumann_reviewed_frontier_2493_2498.tex"
NEUMANN_REVIEWED_FRONTIER_RANGE = frozenset(range(2493,2499))
NEUMANN_NEW_PACK_TEX = "manuscript/unified_sections/neumann_native_perturbation_and_heat_frontier_2499_2507.tex"
NEUMANN_NEW_PACK_RANGE = frozenset(range(2499,2508))
NEUMANN_DYSON_RESONANCE_TEX = "manuscript/unified_sections/neumann_native_resonance_dyson_resolvent_2508_2512.tex"
NEUMANN_DYSON_RESONANCE_RANGE = frozenset(range(2508,2513))
NEUMANN_THERMAL_NOISE_TEX = "manuscript/unified_sections/neumann_thermal_noise_resonance_2513_2517.tex"
NEUMANN_THERMAL_NOISE_RANGE = frozenset(range(2513,2518))
NEUMANN_FACTORIAL_CONTROL_TEX = "manuscript/unified_sections/neumann_factorial_diffusion_control_2518_2525.tex"
NEUMANN_FACTORIAL_CONTROL_RANGE = frozenset(range(2518,2526))
NEUMANN_RECOVERED_2541_TEX = "manuscript/unified_sections/neumann_refereed_native_and_positive_heat_2526_2541.tex"
NEUMANN_RECOVERED_2541_RANGE = frozenset(range(2526,2542))
NEUMANN_FREE_2548_TEX = "manuscript/unified_sections/neumann_free_shift_and_density_2542_2548.tex"
NEUMANN_FREE_2548_RANGE = frozenset(range(2542,2549))
NEUMANN_APERTURE_2565_TEX = "manuscript/unified_sections/neumann_aperture_rigidity_and_native_primitive_2549_2565.tex"
NEUMANN_APERTURE_2565_RANGE = frozenset(range(2549,2566))


def winding_w6_anchors(root: Path, previous: str = FRONTIER_TEX, chapter: str = WINDING_W6_TEX) -> set[int]:
    """A reviewed continuation must genuinely follow its literal predecessor."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "maintenance"))
    from tex_source_graph import literal_input_names
    master = root / "manuscript/BGS_unified.tex"
    primary = previous.removeprefix("manuscript/")
    continuation = chapter.removeprefix("manuscript/")
    if not master.is_file() or not (root / chapter).is_file():
        fail("missing literal reviewed W6 continuation")
    links = literal_input_names(master.read_text(encoding="utf-8"), master)
    if (links.count(primary) != 1 or links.count(continuation) != 1
            or links.index(continuation) != links.index(primary) + 1):
        fail("reviewed W6 continuation must be included exactly once after its predecessor")
    return inline_trace_numbers((root / chapter).read_text(encoding="utf-8"))


def audit_recent_frontier(claims: dict[str, dict]) -> None:
    numbers = inline_trace_numbers((ROOT / FRONTIER_TEX).read_text(encoding="utf-8"))
    winding_numbers = None
    itinerary_numbers = None
    curvature_numbers = None
    charge_numbers = None
    activation_numbers = None
    switching_numbers = None
    history_numbers = None
    turning_numbers = None
    stage11_numbers = None
    hilbert_numbers = None
    hilbert_third_numbers = None
    hilbert_fourth_numbers = None
    hilbert_fifth_numbers = None
    hilbert_sixth_numbers = None
    hilbert_seventh_numbers = None
    hilbert_eighth_numbers = None
    hilbert_ninth_numbers = None
    dirac_resumed_numbers = None
    dirac_second_numbers = None
    dirac_third_numbers = None
    dirac_fourth_numbers = None
    dirac_fifth_numbers = None
    dirac_sixth_numbers = None
    dirac_seventh_numbers = None
    void_profile_numbers = None
    recovered_dirac_single_numbers = None
    dirac_late_numbers = None
    dirac_night_numbers = None
    dirac_compensation_numbers = None
    dirac_global_numbers = None
    dirac_critical_numbers = None
    dirac_order_one_numbers = None
    dirac_mark_numbers = None
    dirac_automaton_numbers = None
    dirac_full_pair_numbers = None
    dirac_lossless_numbers = None
    dirac_scalar_numbers = None
    hilbert_recovered_numbers = None
    hilbert_grand_numbers = None
    hilbert_unmeasured_numbers = None
    hilbert_physical_fusion_numbers = None
    hilbert_general_frontier_numbers = None
    hilbert_jensen_physical_numbers = None
    hilbert_signed_defect_numbers = None
    groth_heated_poisson_transport_numbers = None
    neumann_forward_heat_numbers = None
    neumann_reviewed_frontier_numbers = None
    neumann_new_pack_numbers = None
    neumann_dyson_resonance_numbers = None
    neumann_thermal_noise_numbers = None
    neumann_factorial_control_numbers = None
    neumann_recovered_2541_numbers = None
    neumann_free_2548_numbers = None
    dirac_native_2575_numbers = None
    dirac_signed_2584_numbers = None
    dirac_geo_2599_numbers = None
    groth_heat_memory_2603_numbers = None
    groth_affine_zero_2606_numbers = None
    groth_heat_relaxation_2608_numbers = None
    groth_rankone_mixture_2611_numbers = None
    groth_levy_compact_2613_numbers = None
    groth_full_levy_2616_numbers = None
    groth_native_hs_2620_numbers = None
    groth_pauli_2621_numbers = None
    groth_pole_entropy_2622_numbers = None
    groth_heat_metric_2624_numbers = None
    groth_kraus_parity_2626_numbers = None
    recovered_holonomy_2630_numbers = None
    hilbert_rate_2634_numbers = None
    hilbert_heat_2640_numbers = None
    hilbert_recovered_2658_numbers = None
    groth_general_bead_20270101_numbers = None
    groth_retrospective_20270101_numbers = None
    groth_levy_core_20270101_numbers = None
    neumann_aperture_2565_numbers = None
    groth_fixed_echo_heat_numbers = None
    groth_retrospective_numbers = None
    groth_heat_cmv_gaussian_numbers = None
    groth_signed_coproduct_numbers = None
    groth_level_coproduct_numbers = None
    groth_branch_cartan_numbers = None
    groth_composite_pair_numbers = None
    groth_plane_graph_numbers = None
    groth_ratio_character_numbers = None
    groth_critical_eulerian_numbers = None
    groth_edge_fermionic_numbers = None
    groth_all_odd_schur_numbers = None
    groth_marked_native_numbers = None
    groth_two_port_numbers = None
    groth_legacy_numbers = None
    groth_anova_numbers = None
    groth_rigidity_numbers = None
    groth_mixture_numbers = None
    groth_positive_numbers = None
    groth_ward_numbers = None
    groth_own_recovered_numbers = None
    groth_recovered_hilbert_numbers = None
    dirac_eighth_numbers = None
    for cid, row in claims.items():
        if not cid.startswith("BGS-TRACE-") or row["state"] != "proved":
            continue
        i = int(cid.rsplit("-", 1)[1])
        if i in WINDING_W6_RANGE:
            if winding_numbers is None:
                winding_numbers = winding_w6_anchors(ROOT)
            if WINDING_W6_TEX not in row["manuscript"] or i not in winding_numbers:
                fail(f"{cid}: reviewed winding-W6 chapter lacks its own inline manuscript anchor")
            continue
        if i in ITINERARY_W6_RANGE:
            if itinerary_numbers is None:
                # The earlier reviewed link must also remain reachable.
                if winding_numbers is None:
                    winding_numbers = winding_w6_anchors(ROOT)
                itinerary_numbers = winding_w6_anchors(ROOT, WINDING_W6_TEX, ITINERARY_W6_TEX)
            if ITINERARY_W6_TEX not in row["manuscript"] or i not in itinerary_numbers:
                fail(f"{cid}: reviewed W6 itinerary chapter lacks its own inline manuscript anchor")
            continue
        if i in CURVATURE_W6_RANGE:
            if curvature_numbers is None:
                if winding_numbers is None:
                    winding_numbers = winding_w6_anchors(ROOT)
                if itinerary_numbers is None:
                    itinerary_numbers = winding_w6_anchors(ROOT, WINDING_W6_TEX, ITINERARY_W6_TEX)
                curvature_numbers = winding_w6_anchors(ROOT, ITINERARY_W6_TEX, CURVATURE_W6_TEX)
            if CURVATURE_W6_TEX not in row["manuscript"] or i not in curvature_numbers:
                fail(f"{cid}: reviewed coupled slab and curvature chapter lacks its own inline manuscript anchor")
            continue
        if i in CHARGE_ENTROPY_RANGE:
            if charge_numbers is None:
                # The actual literal master must contain the entire reviewed order, including all earlier links.
                chain = (FRONTIER_TEX, WINDING_W6_TEX, ITINERARY_W6_TEX, CURVATURE_W6_TEX, CHARGE_ENTROPY_TEX)
                for previous, chapter in zip(chain, chain[1:]):
                    charge_numbers = winding_w6_anchors(ROOT, previous, chapter)
            if CHARGE_ENTROPY_TEX not in row["manuscript"] or i not in charge_numbers:
                fail(f"{cid}: reviewed charge and entropy chapter lacks its own inline manuscript anchor")
            continue
        if i in CHARGE_ACTIVATION_RANGE:
            if activation_numbers is None:
                chain = (FRONTIER_TEX, WINDING_W6_TEX, ITINERARY_W6_TEX, CURVATURE_W6_TEX, CHARGE_ENTROPY_TEX, CHARGE_ACTIVATION_TEX)
                for previous, chapter in zip(chain, chain[1:]):
                    activation_numbers = winding_w6_anchors(ROOT, previous, chapter)
            if CHARGE_ACTIVATION_TEX not in row["manuscript"] or i not in activation_numbers:
                fail(f"{cid}: reviewed spectral and activation chapter lacks its own inline manuscript anchor")
            continue
        if i in SWITCHING_RANGE:
            if switching_numbers is None:
                chain = (FRONTIER_TEX, WINDING_W6_TEX, ITINERARY_W6_TEX, CURVATURE_W6_TEX, CHARGE_ENTROPY_TEX, CHARGE_ACTIVATION_TEX, SWITCHING_TEX)
                for previous, chapter in zip(chain, chain[1:]):
                    switching_numbers = winding_w6_anchors(ROOT, previous, chapter)
            if SWITCHING_TEX not in row["manuscript"] or i not in switching_numbers:
                fail(f"{cid}: reviewed switching and matching chapter lacks its own inline manuscript anchor")
            continue
        if i in RARE_HISTORY_RANGE:
            if history_numbers is None:
                chain = (FRONTIER_TEX, WINDING_W6_TEX, ITINERARY_W6_TEX, CURVATURE_W6_TEX, CHARGE_ENTROPY_TEX, CHARGE_ACTIVATION_TEX, SWITCHING_TEX, RARE_HISTORY_TEX)
                for previous, chapter in zip(chain, chain[1:]):
                    history_numbers = winding_w6_anchors(ROOT, previous, chapter)
            if RARE_HISTORY_TEX not in row["manuscript"] or i not in history_numbers:
                fail(f"{cid}: reviewed rare matching and spectral histories chapter lacks its own inline manuscript anchor")
            continue
        if i in TURNING_PRESSURE_RANGE:
            if turning_numbers is None:
                chain = (FRONTIER_TEX, WINDING_W6_TEX, ITINERARY_W6_TEX, CURVATURE_W6_TEX, CHARGE_ENTROPY_TEX, CHARGE_ACTIVATION_TEX, SWITCHING_TEX, RARE_HISTORY_TEX, TURNING_PRESSURE_TEX)
                for previous, chapter in zip(chain, chain[1:]):
                    turning_numbers = winding_w6_anchors(ROOT, previous, chapter)
            if TURNING_PRESSURE_TEX not in row["manuscript"] or i not in turning_numbers:
                fail(f"{cid}: reviewed turning, pressure, tower and occupancy chapter lacks its own inline manuscript anchor")
            continue
        if i in RECOVERED_STAGE11_RANGE:
            if stage11_numbers is None:
                chain = (FRONTIER_TEX, WINDING_W6_TEX, ITINERARY_W6_TEX, CURVATURE_W6_TEX, CHARGE_ENTROPY_TEX, CHARGE_ACTIVATION_TEX, SWITCHING_TEX, RARE_HISTORY_TEX, TURNING_PRESSURE_TEX, RECOVERED_STAGE11_TEX)
                for previous, chapter in zip(chain, chain[1:]):
                    stage11_numbers = winding_w6_anchors(ROOT, previous, chapter)
            if RECOVERED_STAGE11_TEX not in row["manuscript"] or i not in stage11_numbers:
                fail(f"{cid}: recovered stage11 lacks its own inline manuscript anchor")
            continue
        if i in HILBERT_RESUMED_RANGE:
            if hilbert_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX)
                for previous,chapter in zip(chain,chain[1:]):
                    hilbert_numbers = winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_RESUMED_TEX not in row['manuscript'] or i not in hilbert_numbers:
                fail(f'{cid}: new Hilbert continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_THIRD_RANGE:
            if hilbert_third_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX)
                for previous,chapter in zip(chain,chain[1:]):
                    hilbert_third_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_THIRD_TEX not in row['manuscript'] or i not in hilbert_third_numbers:
                fail(f'{cid}: new Hilbert third continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_FOURTH_RANGE:
            if hilbert_fourth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_fourth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_FOURTH_TEX not in row['manuscript'] or i not in hilbert_fourth_numbers:fail(f'{cid}: new Hilbert fourth continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_FIFTH_RANGE:
            if hilbert_fifth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_fifth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_FIFTH_TEX not in row['manuscript'] or i not in hilbert_fifth_numbers:fail(f'{cid}: new Hilbert fifth continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_SIXTH_RANGE:
            if hilbert_sixth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_sixth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_SIXTH_TEX not in row['manuscript'] or i not in hilbert_sixth_numbers:fail(f'{cid}: new Hilbert sixth continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_SEVENTH_RANGE:
            if hilbert_seventh_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_seventh_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_SEVENTH_TEX not in row['manuscript'] or i not in hilbert_seventh_numbers:fail(f'{cid}: new Hilbert seventh continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_EIGHTH_RANGE:
            if hilbert_eighth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_eighth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_EIGHTH_TEX not in row['manuscript'] or i not in hilbert_eighth_numbers:fail(f'{cid}: new Hilbert eighth continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_NINTH_RANGE:
            if hilbert_ninth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_ninth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_NINTH_TEX not in row['manuscript'] or i not in hilbert_ninth_numbers:fail(f'{cid}: new Hilbert ninth continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_RESUMED_RANGE:
            if dirac_resumed_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_resumed_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_RESUMED_TEX not in row['manuscript'] or i not in dirac_resumed_numbers:fail(f'{cid}: new Dirac continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_SECOND_RANGE:
            if dirac_second_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_second_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_SECOND_TEX not in row['manuscript'] or i not in dirac_second_numbers:fail(f'{cid}: new Dirac second continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_THIRD_RANGE:
            if dirac_third_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_third_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_THIRD_TEX not in row['manuscript'] or i not in dirac_third_numbers:fail(f'{cid}: new Dirac third continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_FOURTH_RANGE:
            if dirac_fourth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_fourth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_FOURTH_TEX not in row['manuscript'] or i not in dirac_fourth_numbers:fail(f'{cid}: new Dirac fourth continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_FIFTH_RANGE:
            if dirac_fifth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_fifth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_FIFTH_TEX not in row['manuscript'] or i not in dirac_fifth_numbers:fail(f'{cid}: new Dirac fifth continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_SIXTH_RANGE:
            if dirac_sixth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_sixth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_SIXTH_TEX not in row['manuscript'] or i not in dirac_sixth_numbers:fail(f'{cid}: new Dirac sixth continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_SEVENTH_RANGE:
            if dirac_seventh_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_seventh_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_SEVENTH_TEX not in row['manuscript'] or i not in dirac_seventh_numbers:fail(f'{cid}: new Dirac seventh continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_EIGHTH_RANGE:
            if dirac_eighth_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_eighth_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_EIGHTH_TEX not in row['manuscript'] or i not in dirac_eighth_numbers:fail(f'{cid}: new Dirac eighth continuation lacks its own inline manuscript anchor')
            continue
        if i in VOID_PROFILE_RANGE:
            if void_profile_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX)
                for previous,chapter in zip(chain,chain[1:]):void_profile_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if VOID_PROFILE_TEX not in row['manuscript'] or i not in void_profile_numbers:fail(f'{cid}: new void/profile continuation lacks its own inline manuscript anchor')
            continue
        if i in RECOVERED_DIRAC_SINGLE_RANGE:
            if recovered_dirac_single_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX)
                for previous,chapter in zip(chain,chain[1:]):recovered_dirac_single_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if RECOVERED_DIRAC_SINGLE_TEX not in row['manuscript'] or i not in recovered_dirac_single_numbers:fail(f'{cid}: recovered single-void continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_LATE_RANGE:
            if dirac_late_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_late_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_LATE_TEX not in row['manuscript'] or i not in dirac_late_numbers:fail(f'{cid}: late Dirac continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_NIGHT_RANGE:
            if dirac_night_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_night_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_NIGHT_TEX not in row['manuscript'] or i not in dirac_night_numbers:fail(f'{cid}: night Dirac continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_COMPENSATION_RANGE:
            if dirac_compensation_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_compensation_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_COMPENSATION_TEX not in row['manuscript'] or i not in dirac_compensation_numbers:fail(f'{cid}: Dirac compensation continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_GLOBAL_RANGE:
            if dirac_global_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_global_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_GLOBAL_TEX not in row['manuscript'] or i not in dirac_global_numbers:fail(f'{cid}: Dirac global continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_CRITICAL_RANGE:
            if dirac_critical_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_critical_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_CRITICAL_TEX not in row['manuscript'] or i not in dirac_critical_numbers:fail(f'{cid}: Dirac critical continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_ORDER_ONE_RANGE:
            if dirac_order_one_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_order_one_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_ORDER_ONE_TEX not in row['manuscript'] or i not in dirac_order_one_numbers:fail(f'{cid}: Dirac order-one continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_MARK_RANGE:
            if dirac_mark_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_mark_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_MARK_TEX not in row['manuscript'] or i not in dirac_mark_numbers:fail(f'{cid}: Dirac mark continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_AUTOMATON_RANGE:
            if dirac_automaton_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_automaton_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_AUTOMATON_TEX not in row['manuscript'] or i not in dirac_automaton_numbers:fail(f'{cid}: Dirac automaton continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_FULL_PAIR_RANGE:
            if dirac_full_pair_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_full_pair_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_FULL_PAIR_TEX not in row['manuscript'] or i not in dirac_full_pair_numbers:fail(f'{cid}: Dirac full pair continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_LOSSLESS_RANGE:
            if dirac_lossless_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_lossless_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_LOSSLESS_TEX not in row['manuscript'] or i not in dirac_lossless_numbers:fail(f'{cid}: Dirac lossless continuation lacks its own inline manuscript anchor')
            continue
        if i in DIRAC_SCALAR_RANGE:
            if dirac_scalar_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX)
                for previous,chapter in zip(chain,chain[1:]):dirac_scalar_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if DIRAC_SCALAR_TEX not in row['manuscript'] or i not in dirac_scalar_numbers:fail(f'{cid}: Dirac scalar continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_RECOVERED_RANGE:
            if hilbert_recovered_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_recovered_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_RECOVERED_TEX not in row['manuscript'] or i not in hilbert_recovered_numbers:fail(f'{cid}: Hilbert recovered continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_GRAND_RANGE:
            if hilbert_grand_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_grand_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_GRAND_TEX not in row['manuscript'] or i not in hilbert_grand_numbers:fail(f'{cid}: Hilbert grand continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_UNMEASURED_RANGE:
            if hilbert_unmeasured_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_unmeasured_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_UNMEASURED_TEX not in row['manuscript'] or i not in hilbert_unmeasured_numbers:fail(f'{cid}: Hilbert grand continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_PHYSICAL_FUSION_RANGE:
            if hilbert_physical_fusion_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_physical_fusion_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_PHYSICAL_FUSION_TEX not in row['manuscript'] or i not in hilbert_physical_fusion_numbers:fail(f'{cid}: Hilbert grand continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_GENERAL_FRONTIER_RANGE:
            if hilbert_general_frontier_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_general_frontier_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_GENERAL_FRONTIER_TEX not in row['manuscript'] or i not in hilbert_general_frontier_numbers:fail(f'{cid}: Hilbert grand continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_JENSEN_PHYSICAL_RANGE:
            if hilbert_jensen_physical_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_jensen_physical_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_JENSEN_PHYSICAL_TEX not in row['manuscript'] or i not in hilbert_jensen_physical_numbers:fail(f'{cid}: Hilbert grand continuation lacks its own inline manuscript anchor')
            continue
        if i in HILBERT_SIGNED_DEFECT_RANGE:
            if hilbert_signed_defect_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX)
                for previous,chapter in zip(chain,chain[1:]):hilbert_signed_defect_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if HILBERT_SIGNED_DEFECT_TEX not in row['manuscript'] or i not in hilbert_signed_defect_numbers:fail(f'{cid}: Hilbert grand continuation lacks its own inline manuscript anchor')
            continue
        if i in GROTH_RECOVERED_HILBERT_RANGE:
            if groth_recovered_hilbert_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_recovered_hilbert_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_RECOVERED_HILBERT_TEX not in row['manuscript'] or i not in groth_recovered_hilbert_numbers:fail(f'{cid}: recovered Hilbert physical continuation lacks its own inline manuscript anchor')
            continue
        if i in GROTH_OWN_RECOVERED_RANGE:
            if groth_own_recovered_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_own_recovered_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_OWN_RECOVERED_TEX not in row['manuscript'] or i not in groth_own_recovered_numbers:fail(f'{cid}: recovered Grothendieck frontier continuation lacks its own inline manuscript anchor')
            continue
        if i in GROTH_WARD_RANGE:
            if groth_ward_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_ward_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_WARD_TEX not in row['manuscript'] or i not in groth_ward_numbers:fail(f'{cid}: Grothendieck signed Ward frontier lacks its own inline manuscript anchor')
            continue
        if i in GROTH_POSITIVE_RANGE:
            if groth_positive_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_positive_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_POSITIVE_TEX not in row['manuscript'] or i not in groth_positive_numbers:fail(f'{cid}: Grothendieck positive determinant ratio frontier lacks its own inline manuscript anchor')
            continue
        if i in GROTH_MIXTURE_RANGE:
            if groth_mixture_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_mixture_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_MIXTURE_TEX not in row['manuscript'] or i not in groth_mixture_numbers:fail(f'{cid}: Grothendieck bounded Ward mixture frontier lacks its own inline manuscript anchor')
            continue
        if i in GROTH_RIGIDITY_RANGE:
            if groth_rigidity_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_rigidity_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_RIGIDITY_TEX not in row['manuscript'] or i not in groth_rigidity_numbers:fail(f'{cid}: Grothendieck stationary DPP and signed projected Ward frontier lacks its own inline manuscript anchor')
            continue
        if i in GROTH_ANOVA_RANGE:
            if groth_anova_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_anova_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_ANOVA_TEX not in row['manuscript'] or i not in groth_anova_numbers:fail(f'{cid}: Grothendieck literal native Poisson influence frontier lacks its own inline manuscript anchor')
            continue
        if i in GROTH_LEGACY_RANGE:
            if groth_legacy_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_legacy_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_LEGACY_TEX not in row['manuscript'] or i not in groth_legacy_numbers:fail(f'{cid}: Grothendieck previous reviewed and all-odd native frontier lacks its own inline manuscript anchor')
            continue
        if i in GROTH_TWO_PORT_RANGE:
            if groth_two_port_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_two_port_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_TWO_PORT_TEX not in row['manuscript'] or i not in groth_two_port_numbers:fail(f'{cid}: Grothendieck actual all-odd two-port corrections lacks its own inline manuscript anchor')
            continue
        if i in GROTH_MARKED_NATIVE_RANGE:
            if groth_marked_native_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_marked_native_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_MARKED_NATIVE_TEX not in row['manuscript'] or i not in groth_marked_native_numbers:fail(f'{cid}: Grothendieck actual marked two-port and ratio-damped equality lacks its own inline manuscript anchor')
            continue
        if i in GROTH_ALL_ODD_SCHUR_RANGE:
            if groth_all_odd_schur_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_all_odd_schur_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_ALL_ODD_SCHUR_TEX not in row['manuscript'] or i not in groth_all_odd_schur_numbers:fail(f'{cid}: Grothendieck actual all-odd full finite projected matched Schur transfer lacks its own inline manuscript anchor')
            continue
        if i in GROTH_EDGE_FERMIONIC_RANGE:
            if groth_edge_fermionic_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_edge_fermionic_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_EDGE_FERMIONIC_TEX not in row['manuscript'] or i not in groth_edge_fermionic_numbers:fail(f'{cid}: Grothendieck actual edge graph polymer and measured fermionic mixing lacks its own inline manuscript anchor')
            continue
        if i in GROTH_CRITICAL_EULERIAN_RANGE:
            if groth_critical_eulerian_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_critical_eulerian_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_CRITICAL_EULERIAN_TEX not in row['manuscript'] or i not in groth_critical_eulerian_numbers:fail(f'{cid}: Grothendieck actual fixed critical Eulerian component signed deletion lacks its own inline manuscript anchor')
            continue
        if i in GROTH_RATIO_CHARACTER_RANGE:
            if groth_ratio_character_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_ratio_character_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_RATIO_CHARACTER_TEX not in row['manuscript'] or i not in groth_ratio_character_numbers:fail(f'{cid}: Grothendieck exact full unmeasured finite-hole character hierarchy lacks its own inline manuscript anchor')
            continue
        if i in GROTH_PLANE_GRAPH_RANGE:
            if groth_plane_graph_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_plane_graph_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_PLANE_GRAPH_TEX not in row['manuscript'] or i not in groth_plane_graph_numbers:fail(f'{cid}: Grothendieck unified plane graph stationary bound and actual Abel pair deletion lacks its own inline manuscript anchor')
            continue
        if i in GROTH_COMPOSITE_PAIR_RANGE:
            if groth_composite_pair_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_composite_pair_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_COMPOSITE_PAIR_TEX not in row['manuscript'] or i not in groth_composite_pair_numbers:fail(f'{cid}: Grothendieck actual synchronous composite position support deletion lacks its own inline manuscript anchor')
            continue
        if i in GROTH_BRANCH_CARTAN_RANGE:
            if groth_branch_cartan_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_branch_cartan_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_BRANCH_CARTAN_TEX not in row['manuscript'] or i not in groth_branch_cartan_numbers:fail(f'{cid}: Grothendieck actual branch-gauge signed selection and canonical theta Cartan nonintertwining lacks its own inline manuscript anchor')
            continue
        if i in GROTH_LEVEL_COPRODUCT_RANGE:
            if groth_level_coproduct_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_level_coproduct_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_LEVEL_COPRODUCT_TEX not in row['manuscript'] or i not in groth_level_coproduct_numbers:fail(f'{cid}: Grothendieck exact additive level center-relative coproduct and twisted deck trace decomposition lacks its own inline manuscript anchor')
            continue
        if i in GROTH_SIGNED_COPRODUCT_RANGE:
            if groth_signed_coproduct_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_signed_coproduct_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_SIGNED_COPRODUCT_TEX not in row['manuscript'] or i not in groth_signed_coproduct_numbers:fail(f'{cid}: Grothendieck exact signed difference level coproduct and invariant Bell erasure lacks its own inline manuscript anchor')
            continue
        if i in GROTH_HEAT_CMV_GAUSSIAN_RANGE:
            if groth_heat_cmv_gaussian_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_heat_cmv_gaussian_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_HEAT_CMV_GAUSSIAN_TEX not in row['manuscript'] or i not in groth_heat_cmv_gaussian_numbers:fail(f'{cid}: Grothendieck microscopic heat, deterministic CMV terminal and Gaussian relative mark lacks its own inline manuscript anchor')
            continue
        if i in GROTH_RETROSPECTIVE_RANGE:
            if groth_retrospective_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_retrospective_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_RETROSPECTIVE_TEX not in row['manuscript'] or i not in groth_retrospective_numbers:fail(f'{cid}: Grothendieck fixed positive microscopic Dyson-time retrospective Sine and moment transfer lacks its own inline manuscript anchor')
            continue
        if i in GROTH_FIXED_ECHO_HEAT_RANGE:
            if groth_fixed_echo_heat_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_fixed_echo_heat_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_FIXED_ECHO_HEAT_TEX not in row['manuscript'] or i not in groth_fixed_echo_heat_numbers:fail(f'{cid}: Grothendieck fixed-difference echo, heat and CMV depth lacks its own inline manuscript anchor')
            continue
        if i in GROTH_HEATED_POISSON_TRANSPORT_RANGE:
            if groth_heated_poisson_transport_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX)
                for previous,chapter in zip(chain,chain[1:]):groth_heated_poisson_transport_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if GROTH_HEATED_POISSON_TRANSPORT_TEX not in row['manuscript'] or i not in groth_heated_poisson_transport_numbers:fail(f'{cid}: Grothendieck heated separation, Poisson pair and moving diagonal transport lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_FORWARD_HEAT_RANGE:
            if neumann_forward_heat_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_forward_heat_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_FORWARD_HEAT_TEX not in row['manuscript'] or i not in neumann_forward_heat_numbers:fail(f'{cid}: Forward heat, pointwise band and matched hierarchy lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_REVIEWED_FRONTIER_RANGE:
            if neumann_reviewed_frontier_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_reviewed_frontier_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_REVIEWED_FRONTIER_TEX not in row['manuscript'] or i not in neumann_reviewed_frontier_numbers:fail(f'{cid}: Reciprocal heat, sharp thresholds, contact erasure and native aperture returns lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_NEW_PACK_RANGE:
            if neumann_new_pack_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_new_pack_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_NEW_PACK_TEX not in row['manuscript'] or i not in neumann_new_pack_numbers:fail(f'{cid}: Reciprocal heat, sharp thresholds, contact erasure and native aperture returns lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_DYSON_RESONANCE_RANGE:
            if neumann_dyson_resonance_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX,NEUMANN_DYSON_RESONANCE_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_dyson_resonance_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_DYSON_RESONANCE_TEX not in row['manuscript'] or i not in neumann_dyson_resonance_numbers:fail(f'{cid}: Reciprocal heat, sharp thresholds, contact erasure and native aperture returns lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_THERMAL_NOISE_RANGE:
            if neumann_thermal_noise_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX,NEUMANN_DYSON_RESONANCE_TEX,NEUMANN_THERMAL_NOISE_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_thermal_noise_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_THERMAL_NOISE_TEX not in row['manuscript'] or i not in neumann_thermal_noise_numbers:fail(f'{cid}: Reciprocal heat, sharp thresholds, contact erasure and native aperture returns lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_FACTORIAL_CONTROL_RANGE:
            if neumann_factorial_control_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX,NEUMANN_DYSON_RESONANCE_TEX,NEUMANN_THERMAL_NOISE_TEX,NEUMANN_FACTORIAL_CONTROL_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_factorial_control_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_FACTORIAL_CONTROL_TEX not in row['manuscript'] or i not in neumann_factorial_control_numbers:fail(f'{cid}: Reciprocal heat, sharp thresholds, contact erasure and native aperture returns lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_RECOVERED_2541_RANGE:
            if neumann_recovered_2541_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX,NEUMANN_DYSON_RESONANCE_TEX,NEUMANN_THERMAL_NOISE_TEX,NEUMANN_FACTORIAL_CONTROL_TEX,NEUMANN_RECOVERED_2541_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_recovered_2541_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_RECOVERED_2541_TEX not in row['manuscript'] or i not in neumann_recovered_2541_numbers:fail(f'{cid}: Recovered native heat, observability and marked-profile chapter lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_FREE_2548_RANGE:
            if neumann_free_2548_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX,NEUMANN_DYSON_RESONANCE_TEX,NEUMANN_THERMAL_NOISE_TEX,NEUMANN_FACTORIAL_CONTROL_TEX,NEUMANN_RECOVERED_2541_TEX,NEUMANN_FREE_2548_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_free_2548_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_FREE_2548_TEX not in row['manuscript'] or i not in neumann_free_2548_numbers:fail(f'{cid}: Native marked free shift, density and finite pressure chapter lacks its own inline manuscript anchor')
            continue
        if i in NEUMANN_APERTURE_2565_RANGE:
            if neumann_aperture_2565_numbers is None:
                chain = (FRONTIER_TEX,WINDING_W6_TEX,ITINERARY_W6_TEX,CURVATURE_W6_TEX,CHARGE_ENTROPY_TEX,CHARGE_ACTIVATION_TEX,SWITCHING_TEX,RARE_HISTORY_TEX,TURNING_PRESSURE_TEX,RECOVERED_STAGE11_TEX,HILBERT_RESUMED_TEX,HILBERT_THIRD_TEX,HILBERT_FOURTH_TEX,HILBERT_FIFTH_TEX,HILBERT_SIXTH_TEX,HILBERT_SEVENTH_TEX,HILBERT_EIGHTH_TEX,HILBERT_NINTH_TEX,DIRAC_RESUMED_TEX,DIRAC_SECOND_TEX,DIRAC_THIRD_TEX,DIRAC_FOURTH_TEX,DIRAC_FIFTH_TEX,DIRAC_SIXTH_TEX,DIRAC_SEVENTH_TEX,DIRAC_EIGHTH_TEX,VOID_PROFILE_TEX,RECOVERED_DIRAC_SINGLE_TEX,DIRAC_LATE_TEX,DIRAC_NIGHT_TEX,DIRAC_COMPENSATION_TEX,DIRAC_GLOBAL_TEX,DIRAC_CRITICAL_TEX,DIRAC_ORDER_ONE_TEX,DIRAC_MARK_TEX,DIRAC_AUTOMATON_TEX,DIRAC_FULL_PAIR_TEX,DIRAC_LOSSLESS_TEX,DIRAC_SCALAR_TEX,HILBERT_RECOVERED_TEX,HILBERT_GRAND_TEX,HILBERT_UNMEASURED_TEX,HILBERT_PHYSICAL_FUSION_TEX,HILBERT_GENERAL_FRONTIER_TEX,HILBERT_JENSEN_PHYSICAL_TEX,HILBERT_SIGNED_DEFECT_TEX,GROTH_RECOVERED_HILBERT_TEX,GROTH_OWN_RECOVERED_TEX,GROTH_WARD_TEX,GROTH_POSITIVE_TEX,GROTH_MIXTURE_TEX,GROTH_RIGIDITY_TEX,GROTH_ANOVA_TEX,GROTH_LEGACY_TEX,GROTH_TWO_PORT_TEX,GROTH_MARKED_NATIVE_TEX,GROTH_ALL_ODD_SCHUR_TEX,GROTH_EDGE_FERMIONIC_TEX,GROTH_CRITICAL_EULERIAN_TEX,GROTH_RATIO_CHARACTER_TEX,GROTH_PLANE_GRAPH_TEX,GROTH_COMPOSITE_PAIR_TEX,GROTH_BRANCH_CARTAN_TEX,GROTH_LEVEL_COPRODUCT_TEX,GROTH_SIGNED_COPRODUCT_TEX,GROTH_HEAT_CMV_GAUSSIAN_TEX,GROTH_RETROSPECTIVE_TEX,GROTH_FIXED_ECHO_HEAT_TEX,GROTH_HEATED_POISSON_TRANSPORT_TEX,NEUMANN_FORWARD_HEAT_TEX,NEUMANN_REVIEWED_FRONTIER_TEX,NEUMANN_NEW_PACK_TEX,NEUMANN_DYSON_RESONANCE_TEX,NEUMANN_THERMAL_NOISE_TEX,NEUMANN_FACTORIAL_CONTROL_TEX,NEUMANN_RECOVERED_2541_TEX,NEUMANN_FREE_2548_TEX,NEUMANN_APERTURE_2565_TEX)
                for previous,chapter in zip(chain,chain[1:]):neumann_aperture_2565_numbers=winding_w6_anchors(ROOT,previous,chapter)
            if NEUMANN_APERTURE_2565_TEX not in row['manuscript'] or i not in neumann_aperture_2565_numbers:fail(f'{cid}: Native aperture, positive heat and primitive sectors chapter lacks its own inline manuscript anchor')
            continue
        if 2566 <= i <= 2575:
            if dirac_native_2575_numbers is None:
                before='manuscript/unified_sections/dirac_raw_midpoint_gauge_erratum.tex'
                winding_w6_anchors(ROOT,NEUMANN_APERTURE_2565_TEX,before)
                dirac_native_2575_numbers=winding_w6_anchors(ROOT,before,'manuscript/unified_sections/dirac_native_charge_and_circular_heat_2566_2575.tex')
            if 'manuscript/unified_sections/dirac_native_charge_and_circular_heat_2566_2575.tex' not in row['manuscript'] or i not in dirac_native_2575_numbers:
                fail(f'{cid}: new native and circular-heat chapter lacks its own inline anchor')
            continue
        if 2576 <= i <= 2584:
            if dirac_signed_2584_numbers is None:
                dirac_signed_2584_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/dirac_native_charge_and_circular_heat_2566_2575.tex','manuscript/unified_sections/dirac_signed_and_integrated_mean_secular_2576_2584.tex')
            if 'manuscript/unified_sections/dirac_signed_and_integrated_mean_secular_2576_2584.tex' not in row['manuscript'] or i not in dirac_signed_2584_numbers:
                fail(f'{cid}: signed mean secular chapter lacks its own inline anchor')
            continue
        if 2585 <= i <= 2599:
            if dirac_geo_2599_numbers is None:
                dirac_geo_2599_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/dirac_signed_and_integrated_mean_secular_2576_2584.tex','manuscript/unified_sections/dirac_signed_geometry_and_positive_budget_2585_2599.tex')
            if 'manuscript/unified_sections/dirac_signed_geometry_and_positive_budget_2585_2599.tex' not in row['manuscript'] or i not in dirac_geo_2599_numbers:
                fail(f'{cid}: signed geometry positive budget chapter lacks its own inline anchor')
            continue
        if 2600 <= i <= 2603:
            if groth_heat_memory_2603_numbers is None:
                groth_heat_memory_2603_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/dirac_signed_geometry_and_positive_budget_2585_2599.tex','manuscript/unified_sections/grothendieck_pointwise_heat_and_memory_cut_2600_2603.tex')
            if 'manuscript/unified_sections/grothendieck_pointwise_heat_and_memory_cut_2600_2603.tex' not in row['manuscript'] or i not in groth_heat_memory_2603_numbers:
                fail(f'{cid}: pointwise heat and common memory chapter lacks its own inline anchor')
            continue
        if 2604 <= i <= 2606:
            if groth_affine_zero_2606_numbers is None:
                groth_affine_zero_2606_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_pointwise_heat_and_memory_cut_2600_2603.tex','manuscript/unified_sections/grothendieck_affine_proper_zero_intensity_2604_2606.tex')
            if 'manuscript/unified_sections/grothendieck_affine_proper_zero_intensity_2604_2606.tex' not in row['manuscript'] or i not in groth_affine_zero_2606_numbers:
                fail(f'{cid}: affine proper period, zero-frequency and forward intensity chapter lacks its own inline anchor')
            continue
        if 2607 <= i <= 2608:
            if groth_heat_relaxation_2608_numbers is None:
                groth_heat_relaxation_2608_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_affine_proper_zero_intensity_2604_2606.tex','manuscript/unified_sections/grothendieck_full_heat_relaxation_2607_2608.tex')
            if 'manuscript/unified_sections/grothendieck_full_heat_relaxation_2607_2608.tex' not in row['manuscript'] or i not in groth_heat_relaxation_2608_numbers:
                fail(f'{cid}: full heat relaxation chapter lacks its own inline anchor')
            continue
        if 2609 <= i <= 2611:
            if groth_rankone_mixture_2611_numbers is None:
                groth_rankone_mixture_2611_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_full_heat_relaxation_2607_2608.tex','manuscript/unified_sections/grothendieck_rankone_trotter_mixture_2609_2611.tex')
            if 'manuscript/unified_sections/grothendieck_rankone_trotter_mixture_2609_2611.tex' not in row['manuscript'] or i not in groth_rankone_mixture_2611_numbers:
                fail(f'{cid}: rank-one reflection and Trotter chapter lacks its own inline anchor')
            continue
        if 2612 <= i <= 2613:
            if groth_levy_compact_2613_numbers is None:
                groth_levy_compact_2613_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_rankone_trotter_mixture_2609_2611.tex','manuscript/unified_sections/grothendieck_levy_harmonic_compact_clocks_2612_2613.tex')
            if 'manuscript/unified_sections/grothendieck_levy_harmonic_compact_clocks_2612_2613.tex' not in row['manuscript'] or i not in groth_levy_compact_2613_numbers:
                fail(f'{cid}: gauge-free Levy harmonic and compact clock chapter lacks its own inline anchor')
            continue
        if 2614 <= i <= 2616:
            if groth_full_levy_2616_numbers is None:
                groth_full_levy_2616_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_levy_harmonic_compact_clocks_2612_2613.tex','manuscript/unified_sections/grothendieck_full_levy_dynamics_2614_2616.tex')
            if 'manuscript/unified_sections/grothendieck_full_levy_dynamics_2614_2616.tex' not in row['manuscript'] or i not in groth_full_levy_2616_numbers:
                fail(f'{cid}: full weak Levy dynamics chapter lacks its own inline anchor')
            continue
        if 2617 <= i <= 2620:
            if groth_native_hs_2620_numbers is None:
                groth_native_hs_2620_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_full_levy_dynamics_2614_2616.tex','manuscript/unified_sections/grothendieck_native_holonomy_hs_chiral_2617_2620.tex')
            if 'manuscript/unified_sections/grothendieck_native_holonomy_hs_chiral_2617_2620.tex' not in row['manuscript'] or i not in groth_native_hs_2620_numbers:
                fail(f'{cid}: native holonomy HS chiral chapter lacks its own inline anchor')
            continue
        if i == 2621:
            if groth_pauli_2621_numbers is None:
                groth_pauli_2621_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_native_holonomy_hs_chiral_2617_2620.tex','manuscript/unified_sections/grothendieck_fermionic_pauli_saturation_2621.tex')
            if 'manuscript/unified_sections/grothendieck_fermionic_pauli_saturation_2621.tex' not in row['manuscript'] or i not in groth_pauli_2621_numbers:
                fail(f'{cid}: fermionic Pauli saturation chapter lacks its own inline anchor')
            continue
        if i in (2622, 2623):
            if groth_pole_entropy_2622_numbers is None:
                groth_pole_entropy_2622_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_fermionic_pauli_saturation_2621.tex','manuscript/unified_sections/grothendieck_stationary_pole_entropy_2622_2623.tex')
            if 'manuscript/unified_sections/grothendieck_stationary_pole_entropy_2622_2623.tex' not in row['manuscript'] or i not in groth_pole_entropy_2622_numbers:
                fail(f'{cid}: stationary pole / entropy PVM chapter lacks its own inline anchor')
            continue
        if i in (2624, 2625):
            if groth_heat_metric_2624_numbers is None:
                groth_heat_metric_2624_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_stationary_pole_entropy_2622_2623.tex','manuscript/unified_sections/grothendieck_anisotropic_heat_true_metric_2624_2625.tex')
            if 'manuscript/unified_sections/grothendieck_anisotropic_heat_true_metric_2624_2625.tex' not in row['manuscript'] or i not in groth_heat_metric_2624_numbers:
                fail(f'{cid}: anisotropic heat / true metric chapter lacks its own inline anchor')
            continue
        if i in (2626, 2627, 2628, 2629):
            if groth_kraus_parity_2626_numbers is None:
                groth_kraus_parity_2626_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_anisotropic_heat_true_metric_2624_2625.tex','manuscript/unified_sections/grothendieck_native_kraus_parity_2626_2629.tex')
            if 'manuscript/unified_sections/grothendieck_native_kraus_parity_2626_2629.tex' not in row['manuscript'] or i not in groth_kraus_parity_2626_numbers:
                fail(f'{cid}: native Kraus parity chapter lacks its own inline anchor')
            continue
        if 2630 <= i <= 2633:
            if recovered_holonomy_2630_numbers is None:
                recovered_holonomy_2630_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_native_kraus_parity_2626_2629.tex','manuscript/unified_sections/grothendieck_reconstructed_holonomy_2630_2633.tex')
            if 'manuscript/unified_sections/grothendieck_reconstructed_holonomy_2630_2633.tex' not in row['manuscript'] or i not in recovered_holonomy_2630_numbers:
                fail(f'{cid}: reconstructed holonomy chapter lacks its own inline anchor')
            continue
        if 2634 <= i <= 2639:
            if hilbert_rate_2634_numbers is None:
                hilbert_rate_2634_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_reconstructed_holonomy_2630_2633.tex','manuscript/unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex')
            if 'manuscript/unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex' not in row['manuscript'] or i not in hilbert_rate_2634_numbers:
                fail(f'{cid}: Hilbert rate-distortion and frame chapter lacks its own inline anchor')
            continue
        if 2640 <= i <= 2657:
            if hilbert_heat_2640_numbers is None:
                hilbert_heat_2640_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex','manuscript/unified_sections/hilbert_global_heat_current_lie_2640_2657.tex')
            if 'manuscript/unified_sections/hilbert_global_heat_current_lie_2640_2657.tex' not in row['manuscript'] or i not in hilbert_heat_2640_numbers:
                fail(f'{cid}: Hilbert global heat and current chapter lacks its own inline anchor')
            continue
        if 2658 <= i <= 2677:
            if hilbert_recovered_2658_numbers is None:
                hilbert_recovered_2658_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/hilbert_global_heat_current_lie_2640_2657.tex','manuscript/unified_sections/grothendieck_recovered_hilbert_2658_2677.tex')
            if 'manuscript/unified_sections/grothendieck_recovered_hilbert_2658_2677.tex' not in row['manuscript'] or i not in hilbert_recovered_2658_numbers:
                fail(f'{cid}: reconstructed Hilbert relay chapter lacks its own inline anchor')
            continue
        if i in {2683, 2684, 2693, 2695, 2696, 2703}:
            if groth_general_bead_20270101_numbers is None:
                groth_general_bead_20270101_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_recovered_hilbert_2658_2677.tex','manuscript/unified_sections/grothendieck_20270101_2683_2703.tex')
            if 'manuscript/unified_sections/grothendieck_20270101_2683_2703.tex' not in row['manuscript'] or i not in groth_general_bead_20270101_numbers:
                fail(f'{cid}: exact selected general bead chapter lacks its own inline anchor')
            continue
        if i in {2713, 2714, 2715}:
            if groth_retrospective_20270101_numbers is None:
                groth_retrospective_20270101_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_20270101_2683_2703.tex','manuscript/unified_sections/grothendieck_20270101_2713_2715.tex')
            if 'manuscript/unified_sections/grothendieck_20270101_2713_2715.tex' not in row['manuscript'] or i not in groth_retrospective_20270101_numbers:
                fail(f'{cid}: exact selected retrospective chapter lacks its own inline anchor')
            continue
        if i in {2716, 2717, 2718, 2719, 2720, 2721, 2722, 2723, 2724, 2725, 2726, 2727}:
            if groth_levy_core_20270101_numbers is None:
                groth_levy_core_20270101_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_20270101_2713_2715.tex','manuscript/unified_sections/grothendieck_20270101_2716_2727.tex')
            if 'manuscript/unified_sections/grothendieck_20270101_2716_2727.tex' not in row['manuscript'] or i not in groth_levy_core_20270101_numbers:
                fail(f'{cid}: exact selected combined Levy core chapter lacks its own inline anchor')
            continue
        if i in {2771, 2772}:
            power_tex = 'manuscript/unified_sections/neumann_20270102_genuine_power_hierarchy.tex'
            power_numbers = winding_w6_anchors(ROOT, 'manuscript/general_spectra.tex', power_tex)
            if power_tex not in row['manuscript'] or i not in power_numbers:
                fail(f'{cid}: full genuine power proof lacks its own inline anchor')
            continue
        if i in {2773, 2774}:
            anti_tex = 'manuscript/unified_sections/neumann_20270102_antiroot_2773_2774.tex'
            anti_numbers = winding_w6_anchors(ROOT, 'manuscript/unified_sections/grothendieck_20270101_2716_2727.tex', anti_tex)
            if anti_tex not in row['manuscript'] or i not in anti_numbers:
                fail(f'{cid}: exact native anti-root proof lacks its own inline anchor')
            continue
        if 2728 <= i <= 2735:
            prev='manuscript/unified_sections/neumann_20270102_antiroot_2773_2774.tex'
            chapter='manuscript/unified_sections/dirac_20270101_reserved_eight.tex'
            if chapter not in row['manuscript'] or i not in winding_w6_anchors(ROOT,prev,chapter):
                fail(f'{cid}: reserved relay chapter lacks its own inline anchor')
            continue
        if 2736 <= i <= 2748:
            prev='manuscript/unified_sections/dirac_20270101_reserved_eight.tex'
            chapter='manuscript/unified_sections/dirac_20270101_native_frontier_2736_2748.tex'
            if chapter not in row['manuscript'] or i not in winding_w6_anchors(ROOT,prev,chapter):
                fail(f'{cid}: Dirac native frontier chapter lacks its own inline anchor')
            continue
        if 2749 <= i <= 2759:
            prev='manuscript/unified_sections/dirac_20270101_native_frontier_2736_2748.tex'
            chapter='manuscript/unified_sections/dirac_20270101_native_frontier_2749_2759.tex'
            if chapter not in row['manuscript'] or i not in winding_w6_anchors(ROOT,prev,chapter):
                fail(f'{cid}: Dirac next audited chapter lacks its own inline anchor')
            continue
        if i in {2780, 2781}:
            chapter='manuscript/unified_sections/dirac_20270102_critical_opposite_2780_2781.tex'
            if chapter not in row['manuscript'] or i not in winding_w6_anchors(ROOT,'manuscript/unified_sections/dirac_20270101_native_frontier_2760_2770.tex',chapter):
                fail(f'{cid}: critical native cot chapter lacks its own inline anchor')
            continue
        if 2760 <= i <= 2770:
            prev='manuscript/unified_sections/dirac_20270101_native_frontier_2749_2759.tex'
            chapter='manuscript/unified_sections/dirac_20270101_native_frontier_2760_2770.tex'
            if chapter not in row['manuscript'] or i not in winding_w6_anchors(ROOT,prev,chapter):
                fail(f'{cid}: Dirac complete positive criterion chapter lacks its own inline anchor')
            continue
        if i >= FRONTIER_START and (FRONTIER_TEX not in row["manuscript"] or i not in numbers):
            fail(f"{cid}: proved recent frontier claim lacks an inline manuscript anchor")


def audit_ledger_consistency(claim_ids: set[str]) -> None:
    # The ledger coverage rule is documented in record/claims.json
    # ("registry_scope") and in SOURCE_OF_TRUTH.md: the registry controls
    # registered statuses, and the ledger is a dated narrative that
    # explains dated changes and must be consistent with the registry.
    # The ledger may describe additional scoped results *without* a
    # stable core ID, and a claim or status absent from the ledger is
    # not thereby absent from the registry: coverage is deliberately
    # not 1:1, so no completeness direction is checked here. The
    # checkable direction is ledger -> registry: every stable claim ID
    # the ledger uses must resolve to a registered claim. An
    # unregistered ID in the ledger is a ledger/registry divergence.
    if not LEDGER.is_file():
        fail("missing required file: record/claim_ledger.md")
    text = LEDGER.read_text(encoding="utf-8", errors="replace")
    mentioned = set(LEDGER_ID_RE.findall(text))
    unknown = sorted(mentioned - claim_ids)
    if unknown:
        fail(
            "claim ledger references unregistered claim id(s): "
            + ", ".join(unknown)
        )

def audit_external(claims: dict[str, dict]) -> set[str]:
    data = load(EXTERNAL)
    rows = data.get("dependencies")
    if not isinstance(rows, list):
        fail("external dependency registry is malformed")
    ids: set[str] = set()
    for row in rows:
        eid = row.get("id")
        if not isinstance(eid, str) or not EXTERNAL_RE.fullmatch(eid):
            fail(f"invalid external dependency id: {eid!r}")
        if eid in ids:
            fail(f"duplicate external dependency id: {eid}")
        ids.add(eid)
        for key in ("title", "identifier", "pinned_version", "locator", "checked_on", "mapping"):
            if not row.get(key):
                fail(f"{eid}: missing {key}")
        for rel in row.get("project_sources", []):
            require_path(rel)
    for cid, row in claims.items():
        for eid in row.get("external_dependencies", []):
            if eid not in ids:
                fail(f"{cid}: unknown external dependency {eid}")
    return ids

def audit_graph(claims: dict[str, dict]) -> None:
    ids = set(claims)
    expected: set[tuple[str, str, str]] = set()
    graph: dict[str, list[str]] = {cid: [] for cid in ids}
    for cid, row in claims.items():
        for dep in row.get("dependencies", []):
            if dep not in ids:
                fail(f"{cid}: unknown claim dependency {dep}")
            if dep == cid:
                fail(f"{cid}: self dependency")
            expected.add((dep, cid, "scientific-prerequisite"))
            graph[dep].append(cid)

    data = load(DEPS)
    nodes = data.get("nodes")
    if (not isinstance(nodes, list) or not all(isinstance(n, str) for n in nodes)
            or len(nodes) != len(set(nodes)) or set(nodes) != ids):
        fail("scientific_dependencies.json nodes do not match registered claims exactly")
    actual = {
        (edge.get("from"), edge.get("to"), edge.get("type"))
        for edge in data.get("edges", [])
    }
    if actual != expected:
        fail("scientific_dependencies.json edges do not match record/claims.json")

    visiting: set[str] = set()
    visited: set[str] = set()
    def dfs(node: str) -> None:
        if node in visiting:
            fail(f"cycle in scientific dependency graph at {node}")
        if node in visited:
            return
        visiting.add(node)
        for nxt in graph[node]:
            dfs(nxt)
        visiting.remove(node)
        visited.add(node)
    for node in sorted(ids):
        dfs(node)

def audit_nonproved_dependency_edges(claims: dict[str, dict]) -> None:
    """Require explicit adjudication of every proved-to-nonproved edge.

    This metadata check does not prove that the declared scope is correct.
    """
    data = load(ROOT / "record/reviewed_nonproved_dependencies.json")
    if data.get("schema") != "bgs-reviewed-nonproved-dependency-v1" or not data.get("scope"):
        fail("nonproved dependency review schema/scope invalid")
    observed = {(row["id"], dep): claims[dep]["state"]
                for row in claims.values() if row["state"] == "proved"
                for dep in row.get("dependencies", [])
                if claims[dep]["state"] != "proved"}
    reviewed = {}
    allowed = {"definition_only", "context_only", "discharged_or_proved_constituent"}
    for row in data.get("edges", []):
        edge = (row.get("claim"), row.get("dependency"))
        if edge in reviewed:
            fail(f"duplicate nonproved dependency review: {edge}")
        if row.get("classification") not in allowed or not isinstance(row.get("scope"), str) or not row["scope"].strip():
            fail(f"missing explicit nonproved dependency classification/scope: {edge}")
        review = row.get("review")
        if not isinstance(review, str):
            fail(f"missing nonproved dependency review source: {edge}")
        source = (ROOT / review).resolve()
        if not source.is_relative_to(ROOT.resolve()) or not source.is_file():
            fail(f"missing or unsafe nonproved dependency review source: {edge}")
        reviewed[edge] = row.get("dependency_state")
    if reviewed != observed:
        missing = sorted(observed.keys() - reviewed.keys())
        stale = sorted(reviewed.keys() - observed.keys())
        changed = sorted(k for k in observed.keys() & reviewed.keys() if observed[k] != reviewed[k])
        fail(f"nonproved dependency edges need scoped review: missing={missing}, stale={stale}, changed={changed}")

def audit_partial_review_dependency_edges(claims: dict[str, dict], partial: dict[str, dict]) -> None:
    """Keep archived partial-audit dependencies distinct from registry proof state.

    An explicitly classified edge is still not an independent mathematical proof.
    Even a currently open/conditional consumer must not silently lose its scope.
    """
    data = load(ROOT / "record/reviewed_partial_audit_dependencies.json")
    if data.get("schema") != "bgs-reviewed-partial-audit-dependency-v1" or not data.get("scope"):
        fail("partial-audit dependency review schema/scope invalid")
    if data.get("partial_review_claims") != partial:
        fail("partial-audit claim census changed; review its dependencies explicitly")
    observed = {(row["id"], dep): (row["state"], claims[dep]["state"])
                for row in claims.values() for dep in row.get("dependencies", [])
                if dep in partial}
    reviewed = {}
    allowed = {"conditional_historical_premise", "open_inherited_premise",
               "independent_fresh_replacement", "arithmetic_input_only",
               "archived_finite_evidence_only"}
    for row in data.get("edges", []):
        edge = (row.get("claim"), row.get("dependency"))
        if edge in reviewed:
            fail(f"duplicate partial-audit dependency review: {edge}")
        if row.get("classification") not in allowed or not isinstance(row.get("scope"), str) or not row["scope"].strip():
            fail(f"missing explicit partial-audit dependency classification/scope: {edge}")
        reviews = row.get("reviews")
        if not isinstance(reviews, list) or not reviews or any(not isinstance(rel, str) for rel in reviews):
            fail(f"missing partial-audit dependency review sources: {edge}")
        for rel in reviews:
            require_path(rel)
            if not (ROOT / rel).is_file():
                fail(f"partial-audit dependency review source is not a file: {rel}")
        reviewed[edge] = (row.get("consumer_state"), row.get("dependency_state"))
    if reviewed != observed:
        missing = sorted(observed.keys() - reviewed.keys())
        stale = sorted(reviewed.keys() - observed.keys())
        changed = sorted(k for k in observed.keys() & reviewed.keys() if observed[k] != reviewed[k])
        fail(f"partial-audit dependency edges need scoped review: missing={missing}, stale={stale}, changed={changed}")

def audit_papers(claims_by_id: dict[str, dict], claim_ids: set[str], external_ids: set[str]) -> None:
    if not PAPERS.is_dir():
        fail("papers/ is missing")
    manifests = sorted(PAPERS.glob("*/paper.json"))
    if len(manifests) < 4:
        fail("expected at least four focused publication manifests")
    for path in manifests:
        data = load(path)
        if data.get("status") != "candidate-scope":
            fail(f"{path.relative_to(ROOT)}: unexpected status")
        for cid in data.get("claims", []):
            if cid not in claim_ids:
                fail(f"{path.relative_to(ROOT)}: unknown claim {cid}")
            if claims_by_id[cid]["state"] == "open":
                fail(f"{path.relative_to(ROOT)}: OPEN claim {cid} cannot be listed as an included result")
        for cid in data.get("excluded_open_claims", []):
            if cid not in claim_ids:
                fail(f"{path.relative_to(ROOT)}: unknown excluded claim {cid}")
        for eid in data.get("external_dependencies", []):
            if eid not in external_ids:
                fail(f"{path.relative_to(ROOT)}: unknown external dependency {eid}")
        for rel in data.get("authoritative_sources", []):
            require_path(rel)
        if not (path.parent / "README.md").is_file():
            fail(f"{path.parent.relative_to(ROOT)}: missing README.md")
        if not (path.parent / "OUTLINE.md").is_file():
            fail(f"{path.parent.relative_to(ROOT)}: missing OUTLINE.md")

def audit_python_pins() -> None:
    req = ROOT / "requirements.txt"
    require_path("requirements.txt")
    lines = [
        line.strip() for line in req.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    bad = [line for line in lines if not re.fullmatch(r"[A-Za-z0-9_.-]+==[^<>=!~; ]+", line)]
    if bad:
        fail("requirements.txt contains non-exact runtime pin(s): " + ", ".join(bad))
    python_version = (ROOT / ".python-version").read_text(encoding="utf-8").strip()
    env = load(ENVIRONMENT)
    if python_version != str(env["python"]["ci"]):
        fail(".python-version and runtime-manifest Python version disagree")

def audit_claim_inventory() -> None:
    """Check current metadata only; never treat evidence or Lean links as proofs."""
    registry = load(CLAIMS)
    inventory = load(ROOT / "record" / "claim_verification_inventory.json")
    rows = registry["claims"]
    recorded = inventory.get("claims", [])
    current = {row["id"]: row for row in rows}
    if len(recorded) != len(rows) or {x.get("id") for x in recorded} != set(current):
        fail("claim verification inventory ID set does not match claims.json")
    raw = CLAIMS.read_bytes()
    # Git records a blob as SHA1("blob <size>\\0" || payload); this is not
    # the ordinary SHA1 of the JSON bytes.
    blob_sha = hashlib.sha1(
        b"blob " + str(len(raw)).encode("ascii") + bytes([0]) + raw
    ).hexdigest()
    if inventory.get("source_blob_sha") != blob_sha:
        fail("claim verification inventory source blob is stale")
    for item in recorded:
        claim = current[item["id"]]
        for key in ("title", "state", "ledger_status", "boundary",
                    "evidence", "verifiers", "formalization"):
            if item.get(key) != claim.get(key):
                fail("claim verification inventory metadata drift: " + item["id"] + "." + key)
        for key in ("evidence", "verifiers", "formalization"):
            if item.get("receipt_counts", {}).get(key) != len(claim[key]):
                fail("claim verification inventory link count drift: " + item["id"] + "." + key)
        has_links = any(claim[k] for k in ("evidence", "verifiers", "formalization"))
        if item.get("unevidenced") != (claim["state"] == "open" or not has_links):
            fail("claim verification inventory unevidenced flag drift: " + item["id"])
        methods = item.get("methods", [])
        if not isinstance(methods, list):
            fail("claim verification inventory methods invalid: " + item["id"])
        if claim["state"] == "open":
            # TRACE-005 has a Lean *statement* with no proof. Do not
            # misclassify a proposition declaration as a proved method.
            if methods != ["unevidenced"]:
                fail("open claim must remain unevidenced: " + item["id"])
        elif bool(claim["formalization"]) != ("lean_formalization" in methods):
            fail("claim verification inventory Lean tag drift: " + item["id"])

def audit_publication_source_contracts(data: dict) -> None:
    """Check path/authority contracts, not semantic equality of proof texts."""
    produced: set[str] = set()
    for rule in data.get("rules", []):
        if rule.get("hand_edited_tex_canonical"):
            fail("TeX-canonical publication source falsely listed as generated")
        require_path(rule["producer"])
        for rel in rule.get("generated", []):
            if rel in produced:
                fail("duplicate generated publication surface: " + rel)
            produced.add(rel)
            require_path(rel, allow_build=True)
        for rel in rule.get("authoritative_sources", []):
            require_path(rel)

    curated = data.get("curated_publication_surfaces")
    if not isinstance(curated, list) or not curated:
        fail("missing curated TeX-canonical publication contracts")
    seen: set[str] = set()
    for item in curated:
        if (item.get("authority") != "TeX"
                or item.get("verification") !=
                    "manual-theorem-and-hypothesis-concordance"):
            fail("invalid TeX-canonical publication contract")
        files = item.get("canonical_files")
        if not isinstance(files, list) or not files:
            fail("curated TeX contract has no canonical files")
        script = item.get("legacy_sync_script")
        if not isinstance(script, str):
            fail("curated TeX contract missing legacy synchronizer")
        require_path(script)
        related = item.get("related_proof_sources")
        if not isinstance(related, list) or not related:
            fail("curated TeX contract missing related proof sources")
        for rel in related:
            require_path(rel)
        for rel in files:
            if (not isinstance(rel, str)
                    or not rel.startswith("manuscript/")
                    or not rel.endswith(".tex")):
                fail("invalid curated TeX publication file")
            if rel in produced:
                fail("publication surface both generated and TeX-canonical: " + rel)
            if rel in seen:
                fail("duplicate curated TeX publication file: " + rel)
            seen.add(rel)
            require_path(rel)


def audit_generated_and_environment() -> None:
    pointer=load(ROOT / "literature" / "metadata_audit.json")
    for key in ("cache","digest","review"):
        require_path(pointer[key])
    data = load(GENERATED)
    audit_publication_source_contracts(data)

    env = load(ENVIRONMENT)
    require_path(env["python"]["requirements"])
    require_path(env["lean"]["toolchain_file"])
    require_path(env["lean"]["manifest"])
    require_path(env["manuscript"]["builder"])

    evidence = load(EVIDENCE)
    for item in evidence.get("classes", {}).values():
        prefix = item.get("canonical_prefix") or item.get("future_prefix")
        if prefix:
            require_path(prefix.rstrip("/"))
        for field in ("legacy_paths", "historical_paths"):
            for rel in item.get(field, []):
                require_path(rel.rstrip("/"))

def audit_errata() -> None:
    data=load(ROOT / "record" / "errata.json")
    rows=data.get("entries")
    if not isinstance(rows,list) or not rows:
        fail("record/errata.json has no entries")
    ids=set()
    for row in rows:
        eid=row.get("id")
        if not isinstance(eid,str) or not ERRATA_RE.fullmatch(eid):
            fail(f"invalid erratum id: {eid!r}")
        if eid in ids:
            fail(f"duplicate erratum id: {eid}")
        ids.add(eid)
        for key in ("title","disposition","downstream","authority"):
            if not row.get(key):
                fail(f"{eid}: missing {key}")
        require_path(row["authority"])

def audit_topics() -> None:
    data = load(TOPICS)
    topics = data.get("topics")
    if not isinstance(topics, dict) or not topics:
        fail("mathematics topic map is missing")
    registered: set[str] = set()
    for name, paths in topics.items():
        if not isinstance(paths, list) or not paths:
            fail(f"mathematics topic {name!r} is empty")
        topic_readme = ROOT / "mathematics" / "topics" / name / "README.md"
        if not topic_readme.is_file():
            fail(f"missing topic README: {topic_readme.relative_to(ROOT)}")
        for rel in paths:
            require_path(rel)
            registered.add(rel)
    mathdir = ROOT / "mathematics"
    # Phase-2 topical reorganization: maintained proof notes also live in
    # topical home directories below mathematics/; the reading views
    # (topics/) and the spectral edition subtree are not proof notes.
    maintained = {
        str(path.relative_to(ROOT))
        for path in mathdir.rglob("*.md")
        if "topics" not in path.relative_to(mathdir).parts[:-1]
        and "spectral_research" not in path.relative_to(mathdir).parts[:-1]
        and not (
            path.parent == mathdir
            and path.name in {"README.md", "results.md", "results_20260907_addendum.md", "open_questions.md"}
        )
    }
    if registered != maintained:
        missing = sorted(maintained - registered)
        stale = sorted(registered - maintained)
        fail(f"mathematics topic map mismatch; missing={missing}, stale={stale}")

def audit_governance_surface() -> None:
    required = [
        "CITATION.cff", "CONTRIBUTING.md", "REVIEWING.md", "SOURCE_OF_TRUTH.md",
        "RESEARCH.md", "RELEASES.md", "CHANGELOG.md", "ERRATA.md",
        "LICENSE_POLICY.md", ".zenodo.json", ".github/CODEOWNERS",
        ".github/pull_request_template.md", ".github/main-branch-policy.json",
        "docs/branch_protection_policy.md", "record/scientific_dependency_graph.md",
        "archive/history/2026/INDEX.md", "evidence/executions/README.md",
        "environment/README.md", "papers/README.md", "mathematics/topics/README.md",
        "record/claim_registry.md", "computations/maintenance/render_claim_registry.py",
        "record/errata.json", "computations/maintenance/render_errata.py",
        ".github/ISSUE_TEMPLATE/proof-obligation.yml",
        ".github/ISSUE_TEMPLATE/correction.yml",
        ".github/ISSUE_TEMPLATE/config.yml",
    ]
    for rel in required:
        require_path(rel)

def main() -> int:
    # Reject undeclared external sources before the expensive registry checks.
    # This is the same sealed-epoch gate used by the integration replay;
    # the independent bibliographic metadata audit remains mandatory.
    from wave2_integration_audit import check_external_epoch
    try:
        check_external_epoch(ROOT, load(ROOT / "record" / "claim_integration_epochs.json"))
    except (RuntimeError, ValueError, KeyError, TypeError) as exc:
        fail(f"external dependency epoch: {exc}")
    claims, claim_ids = audit_claims()
    audit_recent_frontier(claims)
    audit_ledger_consistency(claim_ids)
    external_ids = audit_external(claims)
    audit_graph(claims)
    audit_nonproved_dependency_edges(claims)
    audit_papers(claims, claim_ids, external_ids)
    audit_python_pins()
    audit_generated_and_environment()
    audit_claim_inventory()
    audit_errata()
    audit_topics()
    audit_governance_surface()
    # Keep historical review freshness distinct from theorem truth and allow
    # later additions without treating unaudited new IDs as reviewed.
    from legacy_audit_coverage import coverage, reviewed_snapshot_issues
    legacy = coverage(ROOT)
    issues = reviewed_snapshot_issues(legacy)
    if any(issues.values()):
        fail("historical audited claim source/contract drift: " + json.dumps(issues, ensure_ascii=False))
    audit_partial_review_dependency_edges(claims, legacy["partial_review_claims"])
    print(
        f"scientific-registry-audit: OK "
        f"({len(claim_ids)} claims, {len(external_ids)} external dependencies)"
    )
    return 0

if __name__ == "__main__":
    sys.exit(main())
