import Lean

/-! Elementary exact algebraic constituents; not a formalization of native
Weyl orbit arithmetic, spectral matching, or complete asymptotics. -/
namespace Bgs.NativeBareSuperPlanckCanonicalFinite

theorem interiorWeight (H j : Int) :
    (H-1-j)-(H-j) = -1 := by omega

theorem firstWeight (H : Int) : 1+(H-1)=H := by omega

theorem coboundaryCleared (A avg B QB : Rat) (h : A=avg+B-QB) :
    QB-B=avg-A := by grind

theorem badCountBudget (k total x R : Rat) (h : k*R*R≤total)
    (hx : R*R≤x*x) : (k+1)*R*R≤total+x*x := by grind

theorem optimizeCleared (a e L R : Rat) (h : R*R*R=(1+a)*e*L) :
    (1+a)*e*e*L=e*R*R*R := by grind

theorem badTailCleared (a e L : Rat) (he : e≥0)
    (h : (1+a)*e*L≤1) :
    (1+a)*e*e*L≤e := by
  have hm := Rat.mul_le_mul_of_nonneg_right h he
  grind

theorem bareWitness : (16*35*35*3 : Int)>8*41*41 := by decide

end Bgs.NativeBareSuperPlanckCanonicalFinite
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.interiorWeight
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.firstWeight
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.coboundaryCleared
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.badCountBudget
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.optimizeCleared
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.badTailCleared
#print axioms Bgs.NativeBareSuperPlanckCanonicalFinite.bareWitness
