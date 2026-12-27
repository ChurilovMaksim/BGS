# Finite checks and formalization boundary for the arithmetic Fourier sieve

Companion to **deck-conductor.md**, 27 December 2026. Do not mark the article fully Lean-formalized based on these checks.

## Replay already performed

Adjacent program **deck-conductor-replay.py** is self-contained except for NumPy. Run with Python 3 and NumPy (one BLAS thread suffices). The first half compares two *different* implementations:

1. Direct evaluation of the marked conditional Fourier coefficient on every point of the physical translated grid for an exactly band-limited degree-one adjoint Taylor kick. The one-body real score uses the two opposite ordinary Weyl modes $(\pm1,0)$. Its transported weights are calculated with explicit ordinary midpoint signs, not with phase-free endpoint counts.
2. Sum of traces of the physically compressed independent zero-chart products over precisely those $z$ with $(T^m-I)z=k\bmod N$. The fractional cap $z-(T^m-I)^{-1}k$ is represented explicitly and transported at every step. A separate lift-change test uses $k\mapsto k+(T^m-I)(1,-2)$ and the predicted $h$-dependent phase. Two decks, $h=(0,0)$ and $(3,2)$, and every dual character are tested.

The aperture radius $1.7$ exceeds the closed-history bound $1/(1-\lambda^{-1})$ for these toy unit innovations and is below the no-alias bound in the tested dimensions. These are sensitive tests of (3), not computations of the native 32-mode trace or a literal large-time onset. Run completed with exit code zero:

| $N,m$ | $|K_m|$ | marked coefficient tests | maximum absolute relift discrepancy | lift-change phase discrepancy |
|---|---:|---:|---:|---:|
| 41,2 | 32 | 64 | $2.934\,10^{-15}$ | $3.207\,10^{-15}$ |
| 41,3 | 196 | 392 | $1.895\,10^{-14}$ | $2.178\,10^{-14}$ |
| 49,3 | 196 | 392 | $7.858\,10^{-13}$ | $5.868\,10^{-13}$ |

In the last case there are up to 49 returned congruence sectors for one character, rather than a unique sector. The relift check executes 848 marked tests, not 848 independent samples (some amplitudes vanish). Check for a nonzero marked coefficient away from $k=0$ to catch false all-zero formulas.

The second half uses exact integer and rational arithmetic, enumerating allowed $(k,z)$ by one method and *all* periodic rational physical points with $\operatorname{ord}(Ny)\le Q_*$ independently by denominator. It checks injectivity and surjectivity (only injectivity is needed), the denominator and fixed-point identities, and jump-word uniqueness, including the zero word, at mixed orders (not just one denominator):
- $(N,m,Q_*)=(5,2,8)$: 32 points, word window 11;
- $(7,3,9)$: 196 points, window 13;
- $(9,4,10)$: 576 points, window 13;
- $(11,4,13)$: 192 points, window 13.
All four exact tests passed. No claim is made that these checks certify the analytic estimates or asymptotic constants.

## Candidate Lean kernels

These deliberately small candidates use mathlib conventions as in the repository. The local snapshot had no Lean executable on PATH. The snippets below are candidate statements/proofs, **not** a report of a successful Lean build. Recommended integration is a dedicated source with no sorry/admit and a CI run at that exact SHA plus an axiom report.

~~~lean
import Mathlib

namespace Bgs.DeckConductorFinite

/-- Scalar seam, applied in both coordinates, including the sign of the
marked Fourier insertion. -/
theorem shiftedClosed_iff (l₀ lₘ p₀ pₘ k : ℚ) (hp : pₘ - p₀ = k) :
    lₘ + pₘ = l₀ + p₀ ↔ lₘ = l₀ - k := by
  constructor <;> intro h <;> linarith

/-- Both coordinates of the residual for a general real/integer 2 by 2
monodromy, proving the exact algebra *before* reduction modulo N. -/
theorem translatedReturnEq (a b c d x y p q k t : ℚ)
    (hk : a*p + b*q - p = k) (ht : c*p + d*q - q = t) :
    a*(x-p)+b*(y-q)-(x-p) = a*x+b*y-x-k ∧
    c*(x-p)+d*(y-q)-(y-q) = c*x+d*y-y-t := by
  rw [← hk, ← ht]
  constructor <;> ring

/-- Midpoint lift propagation for two orbits with the same two integer
jump labels at one date. -/
theorem commonJump (a b c d x y u v s t : ℚ) :
    (a*x + b*y - s) - (a*u + b*v - s) = a*(x-u)+b*(y-v) ∧
    (c*x + d*y - t) - (c*u + d*v - t) = c*(x-u)+d*(y-v) := by
  constructor <;> ring

/-- Indefinite integral quadratic form distinguishing the geometric
Fourier-size scale from the arithmetic-order scale. -/
theorem cat_preserves_quadratic (x y : ℤ) :
    2*(3*x+2*y)^2-(4*x+3*y)^2 = 2*x^2-y^2 := by ring

/-- The factor in the quadratic form for an arbitrary Pell-unit
monodromy [[a,b],[2b,a]]−I. -/
theorem pell_difference_form (a b x y : ℤ) (hab : a^2-2*b^2=1) :
    2*((a-1)*x+b*y)^2 - (2*b*x+(a-1)*y)^2 =
       (2-2*a)*(2*x^2-y^2) := by
  have h : ((a-1)^2 - 2*b^2) = 2-2*a := by linarith [hab]
  calc
    _ = ((a-1)^2 - 2*b^2)*(2*x^2-y^2) := by ring
    _ = _ := by rw [h]

end Bgs.DeckConductorFinite
~~~

For the last proposed proof use **nlinarith [hab]** or a ring identity and substitution rather than linarith if normalization of $(a-1)^2$ is not performed by a given tactic configuration; in particular this is a reason for a real toolchain build.

More substantive finite verification goals if time permits:
- For a finite additive commutative group and endomorphism $f$, prove $|G|=|\ker f|\,|\operatorname{im} f|$ by the first isomorphism theorem. The proof of index $[K_m:(R^d-I)K_m]=\Delta_d$ additionally uses $K_d\le K_m$ when $d\mid m$ and the toral determinant formula; do not identify a finite-group lemma with this full application.
- On the finite $N\Delta_m$ torsion cover, formalize injectivity $(k,z)\mapsto J(z-p)/N$ by recovering $p\bmod1$ from $-NJ^{-1}y$ and $z\bmod N$ from a fixed lift. Ensure representatives $p+w$ send $z\mapsto z+w$ and preserve the physical center. Derive coset indicator normalization with character orthogonality.
- Check geometric cap uniqueness using the exact innovation bound, not a tacit equality of reduced residues. Prove the jump-code counting lemma via an injection into a finite alphabet with at most $j$ nonzero coordinates.
- The asymptotic localization, Schatten norm gap, physical holonomy trace test, square-summable losses, and analytic cutoff comparison remain analytic proof obligations. A few finite Lean lemmas do not constitute a formal proof of them.

## Independent falsification tasks before integration

Use a reviewer not involved in deriving the proof. Recompute the Fourier seam with reversed sign to verify the gauge test fails, replace $e(h\cdot z/N)$ by one at nonzero $h$, and deliberately break an ordinary midpoint alias to verify the replay has power. Audit these potential pitfalls by hand:
1. Center in the cap is $z-p$, not $z+p$, while the periodic small Fourier coordinate is $l_j+T^jp$.
2. It is the true unweighted norm difference of $|F_j|$ that is nearly constant across a low-loss short window, not constancy of $F_j$ itself. Squaring the bounds incurs $M\delta$.
3. The cap only approximately annihilates the translated nonlinear cutoff, but the **ordinary** smooth mask equals one exactly for all real centers.
4. Fractional centers in different character sectors do not collide. Across mixed orders the separation is $1/(NQ_*^2)$ rather than $1/(NQ_*)$.
5. The inequality for the multiple-window exponential is an **upper** bound from AM–GM and sums over an $L$-invariant set; the final leftover dates may be discarded only because the integrand is decreasing in visits.
6. $\varepsilon=e^{-c\tau N}$ eventually beats $(Q_*+1)^3$ for the Heisenberg band, not for arbitrary superlinear times with the same $Q_*$ formula.
7. Do not infer the pinned statistic or same-return fourth cumulant from the second-moment arithmetic sieve. The positive counterarrays in §5 of the proof explicitly disprove that implication.

