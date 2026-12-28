import Std

/-! Narrow finite integer guards for quadratic shadowed Schmidt estimates.
Only exact correction recurrence, Hall counting arithmetic, determinant
orientation and displayed exponent splitting. Not spectral polar/DFT,
hyperbolic convergence, operator HS or native holonomy formalization. -/
namespace NativeQuadraticShadowSchmidtFinite

-- L=B^{-T}=((3,-4),(-2,3)); correction d_next-L*d=-e cancels
-- lifted pseudo-orbit error, including any independently chosen seam n.
theorem corrected_first_coordinate
    (x₁ x₂ xnext d₁ d₂ dnext n e : Int)
    (hx : xnext - (3*x₁ - 4*x₂) - n = e)
    (hd : dnext - (3*d₁ - 4*d₂) = -e) :
    xnext + dnext = 3*(x₁+d₁) - 4*(x₂+d₂) + n := by omega

theorem corrected_second_coordinate
    (x₁ x₂ xnext d₁ d₂ dnext n e : Int)
    (hx : xnext - (-2*x₁ + 3*x₂) - n = e)
    (hd : dnext - (-2*d₁ + 3*d₂) = -e) :
    xnext + dnext = -2*(x₁+d₁) + 3*(x₂+d₂) + n := by omega

-- Hall obstruction after multiplying squared masses by four: s columns
-- cannot put mass <= s-1+1/4 into the selected rows plus complement.
theorem hall_mass (s neighbors : Nat) (h : neighbors < s) :
    4*neighbors+1 < 4*s := by omega

theorem fixed_matrix_guard :
    (3 : Int)*3-(-4)*(-2)=1 ∧
    (3:Int)*3+(-4)*2=1 ∧
    (3:Int)*4+(-4)*3=0 ∧
    (-2:Int)*3+3*2=0 ∧
    (-2:Int)*4+3*3=1 := by decide

-- Corrected phase comparison spends two separation exponents and the
-- informative primitive character costs one additional exponent.
theorem exponential_cost (l k : Nat) :
    l^(2*k)*l^k=l^(3*k) := by
  rw [← Nat.pow_add]
  congr 1
  omega

-- Explicit exponent margin for K<=kappa log N/(12 log lambda):
-- after clearing denominator, 3K log lambda <= kappa log N /4.
theorem absorption_margin (x y : Nat) (h : 12*x ≤ y) :
    4*(3*x) ≤ y := by omega

end NativeQuadraticShadowSchmidtFinite

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms NativeQuadraticShadowSchmidtFinite.corrected_first_coordinate
#print axioms NativeQuadraticShadowSchmidtFinite.corrected_second_coordinate
#print axioms NativeQuadraticShadowSchmidtFinite.hall_mass
#print axioms NativeQuadraticShadowSchmidtFinite.fixed_matrix_guard
#print axioms NativeQuadraticShadowSchmidtFinite.exponential_cost
#print axioms NativeQuadraticShadowSchmidtFinite.absorption_margin
