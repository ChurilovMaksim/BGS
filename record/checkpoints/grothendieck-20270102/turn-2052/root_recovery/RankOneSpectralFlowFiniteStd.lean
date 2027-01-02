import Std
namespace RankOneSpectralFlowFiniteStd

theorem overlap_square (a b x alpha v w : Rat)
    (h : (b-a)*x = alpha*v*w) :
    (b-a)^2*x^2 = alpha^2*v^2*w^2 := by
  have h2 := congrArg (fun t : Rat => t*t) h
  grind

theorem leakage_scale (R L N x y : Rat)
    (hN : N ≠ 0) (hL : L ≠ 0)
    (hx : x=R/N) (hy : y=N/L) : x*y=R/L := by
  grind

theorem error_balance (u v : Rat) : (u+v)^2 ≤ 2*u^2+2*v^2 := by
  by_cases h : 0 ≤ u-v
  · have hh := Rat.mul_nonneg h h
    grind
  · have h' : 0 ≤ v-u := by grind
    have hh := Rat.mul_nonneg h' h'
    grind

#print axioms overlap_square
#print axioms leakage_scale
#print axioms error_balance
end RankOneSpectralFlowFiniteStd
