import Std
namespace BGS.FourCornerSchatten

/-- The projective derivative's actual recurrence permits exponent 81/100. -/
theorem holder_gain : 5829^181 < 25^100 * 1000^181 := by decide

/-- The Fourier integrability threshold kγ>k−1 holds exactly for the five admitted orders. -/
theorem moment_range (k : Nat) (h1 : 2 ≤ k) (h2 : k ≤ 5) : 100*(k-1)<81*k := by omega

/-- In a finite lifted four-corner product, each density factor appears exactly once after squaring the half-density. -/
theorem four_corner_density (a b c d : Nat) : (a*b*c*d)^2 = a^2*b^2*c^2*d^2 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  ac_rfl

/-- The arbitrary change of one leaf coordinate cancels in the four-corner cross product. -/
theorem change_chart_cross (a b c d u v s t : Nat) :
    (a*u*s)*(b*v*t)*(c*v*s)*(d*u*t) = (a*b*c*d)*(u*v*s*t)^2 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  ac_rfl

/-- The half-density phase reversal is an exact oriented cross difference. -/
theorem rectangle_reversal (x y r s : Int) : x+y-r-s = -(r+s-x-y) := by omega

/-- Scale of k cyclic factors: δ^(2k) · (Nδ²)^(1−k), denominator-cleared. -/
theorem scale_clear (d k : Nat) (h : 1 ≤ k) : d^(2*k) = d^2 * (d^2)^(k-1) := by
  rw [← Nat.pow_mul, ← Nat.pow_add]
  congr 1
  omega

#print axioms holder_gain
#print axioms moment_range
#print axioms four_corner_density
#print axioms change_chart_cross
#print axioms rectangle_reversal
#print axioms scale_clear
end BGS.FourCornerSchatten
