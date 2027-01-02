import Lean
/-! Exact finite arithmetic kernels, not a proof of the analytic compactification. -/
namespace Bgs.SamePortAttenuationFinite
theorem affineAttenuation (q p a : Rat) :
    (1-a)*q+a*(q+p)=q+a*p := by grind
theorem reversedSum (q p a : Rat) :
    (q+a*p)+(p+a*q)=(1+a)*(q+p) := by grind
theorem fiducialDenominator (r s : Rat) (hr : 0≤r) (hrs : r<s) (hs : s<1) :
    0<1-r*s := by
  have hr1 : r<1 := by grind
  have hs0 : 0≤s := by grind
  have hh : r*s≤r*1 := Rat.mul_le_mul_of_nonneg_left (by grind) hr
  have : r*s≤r := by grind
  grind
theorem fiducialNonzero (r s : Rat) (h : r<s) : s-r≠0 := by grind
theorem triangleBudget (d e h : Rat) (he : 0≤e) (hsmall : e<1/2)
    (hd : d≤e*(d+2*h)) (hh : 0<h) : d≤4*h*e := by
  have hp : (1-e)*d≤2*e*h := by grind
  have hpos : 0<1-e := by grind
  have hmul : 0≤4*h*e := Rat.mul_nonneg (by grind) he
  have hb0 : (1/2:Rat)*(4*h*e)≤(1-e)*(4*h*e) := Rat.mul_le_mul_of_nonneg_right (by grind) hmul
  have hb : (1-e)*(4*h*e)≥2*h*e := by grind
  by_cases hn : d≤4*h*e
  · exact hn
  · have ha : (1-e)*(4*h*e)<(1-e)*d := Rat.mul_lt_mul_of_pos_left (by grind) hpos
    grind
theorem realSlopeBudget (q y : Rat) (_hy : 0<y) (hq : q*q≤y*y) :
    q*q+y*y≤2*y*y := by grind
theorem laplaceFactor (z a : Rat) (hz : z≠0) :
    z*(1+a+(1+a)*(z⁻¹-1))=1+a := by
  have hz' : z*z⁻¹=1 := Rat.mul_inv_cancel z hz
  grind
theorem tagCancellation (c b g m : Rat) : c-2*b*(g-m)+2*b*g=c+2*b*m := by grind
theorem nonzeroProduct (x y : Rat) (hx : x≠0) (hy : y≠0) : x*y≠0 := by grind
#print axioms affineAttenuation
#print axioms reversedSum
#print axioms fiducialDenominator
#print axioms fiducialNonzero
#print axioms triangleBudget
#print axioms realSlopeBudget
#print axioms laplaceFactor
#print axioms tagCancellation
#print axioms nonzeroProduct
end Bgs.SamePortAttenuationFinite
