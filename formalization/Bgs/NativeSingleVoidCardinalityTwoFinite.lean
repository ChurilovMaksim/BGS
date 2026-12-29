import Lean

/-! Finite cardinality-two coefficient and exact moment accounting only.
Gaussian approximation, W6 phase estimates and the canonical limit are not
formalized. -/
namespace Bgs.NativeSingleVoidCardinalityTwoFinite

def secondCoeff : List Int → Int
 | [] => 0
 | a::rest => a*rest.sum+secondCoeff rest

theorem secondCoeffExact (xs : List Int) :
    2*secondCoeff xs = xs.sum*xs.sum-(xs.map (fun x=>x*x)).sum := by
  induction xs with
  | nil => rfl
  | cons a rest ih =>
    simp only [secondCoeff, List.sum_cons, List.map_cons]
    rw [Int.mul_add, ih]
    simp only [Int.add_mul, Int.mul_add]
    rw [Int.mul_comm a rest.sum]
    simp only [show (2:Int) = 1+1 by omega, Int.add_mul, Int.one_mul]
    omega

theorem meanZeroAccounting (q d v a b : Int)
    (h : a=q+d-v) (hz : b = -d) : a+b=q-v := by omega

theorem gaussianCoefficientAccounting (q v a : Int) :
    a*(q-v)+a*v=a*q := by
  simp [Int.mul_sub]

end Bgs.NativeSingleVoidCardinalityTwoFinite

#print axioms Bgs.NativeSingleVoidCardinalityTwoFinite.secondCoeffExact
#print axioms Bgs.NativeSingleVoidCardinalityTwoFinite.meanZeroAccounting
#print axioms Bgs.NativeSingleVoidCardinalityTwoFinite.gaussianCoefficientAccounting
