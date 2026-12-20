# Finite replay of the exact native kick tangent

The replay uses Node.js BigInt fixed-point decimal arithmetic, with
no packages or network access. It prints one JSON record and exits
nonzero if a check fails.

```sh
node --check computations/verification/replay_native_kick_tangent.js
node computations/verification/replay_native_kick_tangent.js --quick
node computations/verification/replay_native_kick_tangent.js --native
```

The quick control is independent of the native map: a deterministic
Hermitian generator and Fourier unitary in dimension 3, at the three
clocks 2, 3 and 7. It compares cyclic differentiation with independent
five-point central differences in both scales and verifies that the
wrong sign and the omitted clock multiplier do not pass.

The native control uses the original zero-character dimension 41
matrix, the literal decimal coupling \(10^{-80}\), 220 decimal
places, and all 20 active clock samples. It constructs the generator
in two independent ways and uses a central step \(10^{-81}\) in the
scaled variable \(s=N^2(t-\tau)\), a physical step smaller than the
literal coupling. It detects the differences between the bare value
and the native value, rather than silently rounding the coupling to
zero. Both matrices also pass the numerical unitarity check. The
reported \(8.62\times10^{-138}\) discrepancy is between this
finite-difference value and the direct trace formula.

This is a numerical reproducibility control, not an interval certificate,
a finite exact W6-mask enumeration, or a proof of an asymptotic limit.
The exact algebraic result and the analytic frozen-mask estimates
have independent proofs.

## Scope records

- [BGS-TRACE-968](../../../mathematics/fixed-map/native_frozen_mask_power_window.md): On the literal native map and with masks frozen at the pin, the smooth Gaussian canonical subtotal and both relevant same-cube estimates persist uniformly for |N²(t−τ)|≤N^.9. The rotation-saturated smooth complement stays −4+o(1); this is not a bound for the full band or new masks selected at displaced coupling. For the exterior of the same unrotated sparse family, the exact band is V_N−4+o(1), so its target −4/3 remains open.
- [BGS-TRACE-969](../../../mathematics/fixed-map/native_canonical_kick_tangent.md): For the covered finite odd levels not divisible by seven and a nonempty active clock band, all positive-order derivatives of the canonical sum at any nonzero algebraic coupling are transcendental. The method is the order-zero extreme-frequency argument of TRACE-383; it supplies no uniform derivative magnitude or asymptotic sign.
- [BGS-TRACE-970](../../../mathematics/fixed-map/native_outer_kick_response.md): In the exact trace expansion the original scaled coupling derivative is carried up to o(1) by the complement of the frozen Gaussian and same-cube masks, including exceptional pairs. A persistent order-one tangent would force outer oscillation on every sufficiently small power window by bounded frequency support. Neither an order-one lower bound nor the exterior fixed-coupling value is proved.
- [BGS-TRACE-971](../../../mathematics/fixed-map/native_kick_tangent_occupancy_criterion.md): Bounded square bin occupancy plus an order-one tangent requires positive normalized square mass in polynomially crowded bins; square-uniform integrability would force flatness. A separate diagonal family shows bounded second moment and pressure alone do not suffice. The relevant asymptotic premises and the full form factor for the native map remain open.

## Reproducible finite controls

- [quick_replay.json](quick_replay.json): `0edc674a1f0644ec056e2f7f6678a16b9ddb0f623576085e5383889344e2ce64`.
- [native_replay.json](native_replay.json): `7cad5d78befc0aa250096dbf7dd9b6b377dad2d3b1ae7eb1bfb44ae21235ad80`.

Independent internal mathematical checks cover the frozen-mask scope,
clock extremal frequencies, the marked-energy bound and the diagonal
counterexample. No new Lean certification or external acceptance is asserted.

## Unified manuscript build

Tectonic built 682 A4 pages from unchanged source files with no
forbidden diagnostics. PDF SHA-256: `492a4e96469f4bcc0669be6c27f670753e08c38d3607447cc70c51560265f7fe`.
All 1,035 named scope destinations resolved; every page
contained extractable text with word boxes inside the page to a 1 pt tolerance.
The title, sector text and new scope entries were visually sampled on
pages 1, 337, 338, 663. These are build checks, not mathematical certification.

Exact integrated proof-source SHA-256 values:

- TRACE-968: `dcacb3f232cfa8e09bd137dd51663992737f29f56cedb05d39282094fd803a97`.
- TRACE-969: `8529ec4d39b531edb95f5c0e0991fb57b2ef59dcc491cc9e5404e83fc47351a1`.
- TRACE-970: `5518d68c11c748adb225c183b789408dc14f3d6420f650e9c2e3fa82a4e89d4f`.
- TRACE-971: `0931d367dcfaf96a33e2f217c80e8b4ce506881ea42739cee8ed7e7a31d31fe1`.
