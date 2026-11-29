import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Exact phase polynomial for the frozen BGS metaplectic covariance

The source is `mathematics/fixed-map/fixed_map_path_model.md`.
This file proves the entrywise covariance (M T(a,b)=T(3a+4b,2a+3b)M)
using an additive phase character over a finite commutative ring with
(8) invertible. The statement includes composite odd modulus rings;
it does not assume a field or divide by a label. It does not formalize
semiclassical Egorov, the dynamics of the midpoint Hamiltonian, or BGS.
-/

namespace Bgs.FrozenWeylCovariance

variable {R : Type*} [CommRing R]

/-- The integral quadratic kernel of the frozen cat matrix. -/
def quad (x y : R) := 3 * x^2 - 2*x*y + 3*y^2

theorem phase_polynomial (x y a b : R) :
    -quad x (y-a) + 8*b*y - 4*a*b =
      -quad (x+(3*a+4*b)) y + 8*(2*a+3*b)*x + 4*(3*a+4*b)*(2*a+3*b) := by
  unfold quad
  ring

/-- Equality of exponents after reduction to a ring of odd modulus. Here
(r=8^{-1}) and (4r=2^{-1}). -/
theorem modular_phase (r : R) (hr : 8*r=1) (x y a b : R) :
    -r * quad x (y-a) + b*(y-4*r*a) =
      (2*a+3*b)*(x+4*r*(3*a+4*b)) - r*quad (x+(3*a+4*b)) y := by
  calc
    _ = r * (-quad x (y-a) + 8*b*y - 4*a*b) := by
      linear_combination (-b*y) * hr
    _ = r * (-quad (x+(3*a+4*b)) y + 8*(2*a+3*b)*x +
        4*(3*a+4*b)*(2*a+3*b)) := by rw [phase_polynomial]
    _ = _ := by linear_combination ((2*a+3*b)*x) * hr

variable {K : Type*} [CommRing K] [DecidableEq R]

/-- Matrix of the raw Weyl translation with (r=8^{-1}). -/
def rawWeyl (r : R) (χ : R → K) (a b : R) : Matrix R R K :=
  fun x y => if y=x+a then χ (b*(x+4*r*a)) else 0

/-- Matrix of the cat kernel with its scalar prefactor left arbitrary. -/
def cat (r : R) (χ : R → K) (c : K) : Matrix R R K :=
  fun x y => c * χ (-r * quad x y)

theorem raw_covariance [Fintype R] (r : R) (hr : 8*r=1) (χ : R → K)
    (hχ : ∀ a b, χ (a+b) = χ a * χ b) (c : K) (a b : R) :
    cat r χ c * rawWeyl r χ a b =
      rawWeyl r χ (3*a+4*b) (2*a+3*b) * cat r χ c := by
  ext x y
  rw [Matrix.mul_apply, Matrix.mul_apply]
  have he (j : R) : (y = j+a) ↔ j=y-a := by
    rw [← sub_eq_iff_eq_add]
    exact eq_comm
  simp only [rawWeyl, cat, he, mul_ite, ite_mul, mul_zero, zero_mul,
    Finset.sum_ite_eq', Finset.mem_univ, if_true]
  have hleft : (y-a+4*r*a)=y-4*r*a := by
    linear_combination a * hr
  rw [hleft]
  calc
    _ = c * χ (-r * quad x (y-a) + b*(y-4*r*a)) := by rw [hχ, mul_assoc]
    _ = _ := by
      rw [modular_phase r hr, sub_eq_add_neg, hχ, mul_left_comm, neg_mul]

/-- Covariance of the midpoint parity sign before any modular reduction:
the two integer exponents differ by an even integer. -/
theorem midpoint_exponent_even (a b : ℤ) :
    Even ((3*a+4*b)*(2*a+3*b)-a*b) := by
  refine ⟨3*a*a+8*a*b+6*b*b, ?_⟩
  ring

end Bgs.FrozenWeylCovariance


