import Lean

/-! Exact commutator orientation, central Peirce variance, and dimension/rank kernels.
These do not formalize the classification of Euclidean Jordan algebras or the native asymptotic theorem. -/
namespace Bgs.SurvivorJordanPlateauFinite

theorem orientationPlus (u v : Rat) : ((u+v)+(u-v))/2=u := by grind
theorem orientationMinus (u v : Rat) : ((u+v)-(u-v))/2=v := by grind
theorem weightedRow (m d t u : Rat) :
 (d*t)*(m*m)*(d*u)=(m*m)*(d*d*t*u) := by grind
theorem degreeTwoRankDifference (d e s : Rat) :
 (d*(d+s)-e*(e+s)) = (d-e)*(d+e+s) := by grind
theorem peirceDen (b l : Rat) (hb : 1≤b) (hl : 2≤l) :
  2*l+b*l*(l-1)≤2*b*l*l := by
   have h := Rat.mul_le_mul_of_nonneg_right hb (show 0≤l by grind)
   have hp := Rat.mul_le_mul_of_nonneg_right h (show 0≤l by grind)
   have hq := Rat.mul_le_mul_of_nonneg_left (show 1≤l by grind) (show 0≤b*l by grind)
   grind
theorem threeLevelVariance (a b c : Rat) :
 (a-b)*(a-b)+(a-c)*(a-c)+(b-c)*(b-c)=
 3*(a*a+b*b+c*c)-(a+b+c)*(a+b+c) := by grind
theorem matchedLeak (t : Rat) (h0 : 0≤t) (h1 : t≤1/3) : (2/3)*t≤t*(1-t) := by
 have hp := Rat.mul_le_mul_of_nonneg_left (show 2/3≤1-t by grind) h0
 grind
#print axioms orientationPlus
#print axioms orientationMinus
#print axioms weightedRow
#print axioms degreeTwoRankDifference
#print axioms peirceDen
#print axioms threeLevelVariance
#print axioms matchedLeak
end Bgs.SurvivorJordanPlateauFinite
