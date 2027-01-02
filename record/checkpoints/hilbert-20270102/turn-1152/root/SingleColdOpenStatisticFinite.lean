import Lean
/-! Exact finite arithmetic of the cold Sobolev and omnibus tests. -/
namespace Bgs.SingleColdOpenStatisticFinite
theorem chebyshevCombined (n p q k a b sq : Rat)
    (hk : 0≤k) (hpq : p+q≤n)
    (ha : (n-p)*k≤a) (hb : (n-q)*k≤b) (hs : 0≤sq) :
    n*k≤a+b+sq := by
  have hh : (p+q)*k≤n*k := Rat.mul_le_mul_of_nonneg_right hpq hk
  grind
theorem normalizedCasimir (n k C u : Rat)
    (h : n*k≤C) (h1 : n*k=n*n*u) : n*n*u≤C := by grind
theorem weightedInverseBudget (a b c x y : Rat)
    (ha : a≤c) (hb : b≤c) (hx : 0≤x) (hy : 0≤y) :
    a*x+b*y≤c*(x+y) := by
  have h1 := Rat.mul_le_mul_of_nonneg_right ha hx
  have h2 := Rat.mul_le_mul_of_nonneg_right hb hy
  grind
theorem covarianceTraceBudget (a b r : Rat) (_ha : 0≤a) (hb : 0≤b) (hr : 0≤r)
    (h1 : a≤1) (h2 : b≤1) : a*b*r≤r := by
  have h3 := Rat.mul_le_mul_of_nonneg_right h1 hb
  have h4 : a*b≤1 := by grind
  have h5 := Rat.mul_le_mul_of_nonneg_right h4 hr
  grind
theorem productDeficit (x y : Rat) (hx : 0≤x) (hy : 0≤y) :
    1-(1-x)*(1-y)≤x+y := by
  have h := Rat.mul_nonneg hx hy
  grind
theorem squaredDistanceBound (d : Rat) (h0 : 0≤d) (h1 : d≤1) : d*d≤d := by
  have h := Rat.mul_le_mul_of_nonneg_right h1 h0
  grind
theorem sourceDistance (a b : Rat) (ha : 0≤a) (hb : 0≤b) :
    a≤a+b ∧ b≤a+b := by grind
theorem squaredSumBudget (a b : Rat) : (a+b)*(a+b)≤2*(a*a+b*b) := by
  have h := Rat.mul_nonneg (show 0≤(a-b)*(a-b) from by
    by_cases h : 0≤a-b
    · exact Rat.mul_nonneg h h
    · have h' : 0≤b-a := by grind
      have hh := Rat.mul_nonneg h' h'
      grind) (show (0:Rat)≤1 from by decide)
  grind
theorem perAngleEnergy (n b e : Rat) (h : e≤n*b*b) : e≤n*b*b := h
#print axioms chebyshevCombined
#print axioms normalizedCasimir
#print axioms weightedInverseBudget
#print axioms covarianceTraceBudget
#print axioms productDeficit
#print axioms squaredDistanceBound
#print axioms sourceDistance
#print axioms squaredSumBudget
#print axioms perAngleEnergy
end Bgs.SingleColdOpenStatisticFinite
