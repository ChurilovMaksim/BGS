# Integration review: second Pell marked trace and coupling band

30 November 2026. Prepared against BGS main at
`8f119836bf255061ec9a3631609ea52c4e04fbff`. This is a local overlay, not a
checkout, commit, push, independent-referee report, or complete workspace build.

## Proposed maintained source classification

| Source | New content in the stated scope | Prior content or open boundary |
|---|---|---|
| [Smooth insertions in the second Pell return](../../../mathematics/fixed-map/pell_cyclic_marked_trace_20261130.md) | Exact odd-sector insertion with a fixed number of fixed smooth marks at arbitrary placements in the growing \(2s\)-cycle; reflection controls the first marked term at order \(h\); pressure makes the normalized remainder vanish; a finite complex joining describes two jointly marked weak limits. | TRACE-109 already has the exact single-edge multiplier and the one-step marked trace. The explicit affine check is an interface check, not a new affine trace theorem. The normalized unmarked return and its possible scalar weak limit are not evaluated. |
| [Coupling scale and signed action velocity](../../../mathematics/fixed-map/pell_coupling_band_20261130.md) | The derivative peak scale, a bounded complex normal family on that scale at the literal pin, and a signed action-velocity Fourier–Laplace representation with fixed data at that pin. | FM-002 already gives the stronger near-zero Gaussian crossover; TRACE-125 supplies the exact bare orbit overlap. The peak-interval lower bound is a corollary plus an elementary alternate proof. No average of the required size on a coupling interval separated from zero is obtained. |

If the maintainer registers either proof, proposed core dependency links are
`BGS-TRACE-109`, `BGS-TRACE-113`, `BGS-FM-001`, and `BGS-FM-006`
for the marked trace; add `BGS-TRACE-018`, `BGS-TRACE-125`, and
`BGS-FM-002` for the coupling note's additional uses. The notes cite their
unregistered component proofs directly. The two are independent modules;
no newly proposed claim ID is assumed here. The maintained notes may also be
added as unregistered supporting proof sources in the fixed-map topic view,
according to the repository's procedure. No generated registry or TeX file
was modified by this package.

Neither note should change the status of `BGS-BGS-001` or `BGS-TRACE-005`.
In particular the high-frequency homoclinic marker is not a fixed smooth
insertion, and a result at shrinking coupling is not an asymptotic estimate
at the fixed nonzero pin.

## Dependency source check

Relevant local source bytes were read at the following exact Git blob IDs.
All nine matched the corresponding pinned GitHub contents responses.

| File | Blob ID |
|---|---|
| `mathematics/fixed-map/fixed_map_path_model.md` | `705974f89c96b01f3c6de90cdb4b895c5b287981` |
| `mathematics/fixed-map/literal_kick_phase_law.md` | `15b187d8c18dd3bae11d82813f65e93345fc3a2a` |
| `mathematics/fixed-map/nonlinear_bracket_pressure.md` | `86f66048a574199348d565c4a39a05e97f925512` |
| `mathematics/fixed-map/winding_defect_locality.md` | `320382048135379135012b32622b536922de3c58` |
| `mathematics/fixed-map/uniform_orbit_overlap.md` | `975290c3500465d0606a118e1b703aaad306b129` |
| `research_continuation_2026_10_20/exact_amplitude.md` | `3dccefb25d6c1fc84fca2918a477f43b29a7e0ed` |
| `research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md` | `e0390d85cc0a9829ef2976c453c82a1349545c91` |
| `research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md` | `e64f2d99e4ab19412497a324175f84253806aa6e` |
| `research_round14_2026_10_21/signed_sum/r14_inserted_trace_and_two_copy_coboundary.md` | `c12ccd4ec10a4ba36e31ea508a90532cd9dcf22e` |

The last four paths are relative to `mathematics/spectral_research/proofs/`.
The live entries for TRACE-109, TRACE-113, weighted periodic
equidistribution, and FM-002 were also confirmed at the pinned revision.
The presence of any prior external dependency, including the
Parry–Pollicott input already pinned by weighted periodic equidistribution,
does not imply this continuation received external review.

## Checks performed

The [affine replay](../../../computations/verification/pell_affine_mark_replay.py)
ran with integers and `fractions.Fraction`, without network, floating point,
or third-party packages. Standard and optimized Python gave byte-identical output; the replay explicitly raises on failed checks and does not rely on `assert`. It passed 1,458 affine-phase checks, 8,748 deck
checks, 1,458 midpoint sign checks, and 31 odd-Pell matrix congruences
(\(3\le s\le63\)). The fixed finite lists include both signs and labels
larger than the modulus. This does not test nonlinear stationary phase,
the infinite-dimensional rank decomposition, pressure, the positive
operator-valued measure's weak limit, or any asymptotic result.
Relative Markdown links and balanced inline/display math delimiters in the
two maintained files passed a local overlay check. The full registry,
manuscript, and Lean builds were not run on this addition-only package.

## 2 December integration scope

The original 30 November section above records the overlay review. In this
integration the proof notes, exact replay and generated topic view are
included without changing the configured GitHub Actions workflow. The
proposed standalone Actions step stays separate. Run the exact replay with
`python3 -B computations/verification/pell_affine_mark_replay.py`; it also
runs under optimized Python. This replay is not a certificate for any
long-time estimate. Neither note adds a Lean theorem, changes a claim
status, or determines the physical signed residue.
