# Native charges with no unit components

[Scoped proof](../../../../mathematics/fixed-map/physical_native_no_unit_charge.md).
Run the exact and high-precision replay from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/replay_native_no_unit_charge.py
cd formalization
lake env lean Bgs/NativeNoUnitChargeGuard.lean
```

Finite results and Lean limits: the proof uses the existing analytic radial theorem, not a fully Lean-formalized asymptotic argument.

# Finite verification: no unit occupation discrepancy

Run `python3 replay_native_no_unit_charge.py` (mpmath is used only for the literal matrices). Five small Gaussian-integer path matrices tested the unweighted charge selector against a completely different evaluation: partition actual positive/negative slots, compute their joint cumulants by a two-color recurrence, and distribute the cumulants over all pair/one-attachment refinements. Across these cases 19,234 eligible partitions included 11,858 having odd blocks, yielding 355,650 refinements and 129,543 explicit nonzero label assignments. Purely oriented base terms matched the factorial-weighted Wick sum, not the physical zero charge. The unnormalized selected sums before any denominator were respectively 4, −810, −6014, 10390 and 4728, guarding against an erroneous positivity argument. A separate exact sweep checked 96,096 feasibility/entropy bounds.

Three independent tests built the actual odd-dimensional quantum map at τ=10⁻⁸⁰, using modular midpoint indices and 130 decimal digits. The once-counted path coefficients were selected by their true charge, then compared with direct dense powers using a signed circle quadrature on 3,853 whole phase diagonals. The finite rule was separately verified on every local frequency, with room for its Fourier-order shift. Tests include excluding ±1, and excluding ±1,±2 together; the negative quadrature weights are intentional. Maximum discrepancy 1.18·10⁻¹²⁹. These examples verify exact identities numerically, not the large-N conclusion.

Five scoped standalone Lean 4.33.1 guards compiled without warnings or sorry: the odd attachment count, the doubled integrated exponent, the maximum-rank bound, the entropy comparison and the first nonbase level. The exact axiom report is in `native_no_unit_charge_lean.txt`. The oscillatory estimate and the full asymptotics are analytic proofs, not a fully formalized theorem.
