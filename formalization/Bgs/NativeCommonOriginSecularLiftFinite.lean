import Lean

/-! Exact finite polynomial/cotangent and missing-width bookkeeping for
the common-origin secular lift. These results do not formalize probability
convergence, ergodic decomposition, or the Aizenman-Warzel theorem. -/
namespace NativeCommonOriginSecularLift

-- In rational tangent coordinates cot(pi(a-s)) = (1 + t*u)/(t-u).
theorem cot_displacement (t u v : Rat) :
    (1+t*u)*(t-v) - (1+t*v)*(t-u) = (u-v)*(1+t*t) := by grind

-- With i²=-1, 1 + t*i = i*(t-i) and so the score at i is i.
theorem boundary_center_real (t : Rat) :
    (1:Rat) = 0*t - 1*(-1) := by grind

theorem boundary_center_imag (t : Rat) :
    t = 0*(-1) + 1*t := by grind

-- Multiplying by the complex conjugate at u+iv gives this numerator
-- of the imaginary part, strictly positive for v>0.
theorem positive_halfplane_numerator (t u v : Rat) :
    t*v*(t-u) + (1+t*u)*v = v*(1+t*t) := by grind

-- Rational algebra of the absolutely convergent *difference* of resolvents:
-- (1/(x-t)-1/x) has numerator t at common denominator x*(x-t).
theorem compensated_pole_numerator (x t : Rat) : x - (x-t) = t := by grind

-- Subtracting from two locations composes without a hidden constant.
theorem score_cocycle (h₀ h₁ h₂ : Rat) :
    (h₂-h₁)+(h₁-h₀)=h₂-h₀ := by grind

-- Centering by spatial quantiles respects shifts of a whole sample.
def empiricalShift (x a : Int) := x+a
theorem lower_median_translate_comparison (x m a : Int) :
    empiricalShift x a ≤ empiricalShift m a ↔ x ≤ m := by
  unfold empiricalShift
  omega

def mass : List Nat → Nat
 | [] => 0
 | x :: xs => x + mass xs

-- Repeated labels contribute with their full multiplicities.
theorem add_mass (xs ys : List Nat) : mass (xs ++ ys) = mass xs + mass ys := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih => simp only [List.cons_append, mass, ih]; omega

-- At common integer denominator n, the canonical and missing Cauchy
-- widths add back to the full input scale; saturation kills the remainder.
theorem remaining_width (n k : Nat) (h : k ≤ n) : k + (n-k) = n := by omega
theorem zero_remaining_iff (n k : Nat) (h : k ≤ n) : n-k = 0 ↔ k=n := by omega

end NativeCommonOriginSecularLift
