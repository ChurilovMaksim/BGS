import Std
namespace Bgs.SingleDefectPhysicalRate
/-- Only the inner sixth position mode can produce a measured two-step output,
    for all initial positive positions and all permitted increments. -/
theorem oneInnerMode (l a b : Int) (hl : 1≤l) (ha : -9≤a) (ha' : a≤9)
       (hb : -1≤b) (hb' : b≤1) (lock : 24*l=4*a+3*b) :
       l=1 ∧ a=6 ∧ b=0 ∧ -17*l+3*a+2*b=1 := by omega
theorem noExteriorMode (l b : Int) (h : 1≤l) (h' : b≤1) : -24*l+b≠0 := by omega
/-- The imaginary contribution to the product has the positive, not negative,
    sign in the real trace; the numerator is strictly nonzero. -/
theorem strictQuadratureNumerator : (99603:Int)*5+3969*8>0 := by decide
theorem threeCleanOutputs (d s : Int) (h : -s≤7*d) (h' : 7*d≤s) (a : 0≤s) :
  -s≤6*d ∧ 6*d≤s ∧ -s≤-d ∧ -d≤s := by omega
end Bgs.SingleDefectPhysicalRate
