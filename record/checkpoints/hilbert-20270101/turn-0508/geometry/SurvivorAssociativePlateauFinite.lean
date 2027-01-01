import Lean

/-! Finite overlap identities, capped purity gap, and averaging/exponent kernels.
No assertion of Lean formalization of physical BGS dynamics or the analytic inverse. -/
namespace Bgs.SurvivorAssociativePlateauFinite

theorem centerCost (a b w v : Rat) :
 (a*a+b*b)/2-a*b*w*v=(a-b)*(a-b)/2+a*b*(1-w*v) := by grind

theorem cappedPurityGap (z : Rat) :
 z*z-(1+(z-1)*(z-1))= (z-1)*(2-z)+z*z-z := by grind

theorem stableIntegerCap (z e : Rat) (h0 : 1≤z) (h1 : z≤7/5)
  (hgap : (z-1)*(2-z)≤e) : 3/5*(z-1)≤e := by
 have hp := Rat.mul_le_mul_of_nonneg_left (show 3/5≤2-z by grind) (show 0≤z-1 by grind)
 grind

theorem uniformKernel {ι : Type} (L : List ι) (f : ι → Rat) (e : Rat)
 (hf : ∀ i, f i≤e) :
 (L.map f).sum ≤ (L.length:Rat)*e := by
 induction L with
 | nil => simp
 | cons i l ih =>
   have h := hf i
   simp only [List.map_cons, List.sum_cons,List.length_cons]
   grind

theorem phaseAnchor (a z e : Rat) (ha : 1/5≤a) (hz : 0≤z) (hh : a*z≤e) :
 z≤5*e := by
 have h := Rat.mul_le_mul_of_nonneg_right ha hz
 grind

theorem sparseBands (b : Rat) (h : 0<b) : 2*b/15<b := by grind

#print axioms centerCost
#print axioms cappedPurityGap
#print axioms stableIntegerCap
#print axioms uniformKernel
#print axioms phaseAnchor
#print axioms sparseBands
end Bgs.SurvivorAssociativePlateauFinite
