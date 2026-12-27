import Std

/-! Exact finite rational/affine guards for narrowed Weyl tube shadowing.
No analytical holonomy, norm or limiting theorem is formalized here. -/
namespace Bgs.ArbitraryWeylTubeFiniteRoot

/-- Clear positive denominators in each directed radius inequality. -/
theorem stepMargin : (800 : Nat) * 10^80 + 585 * 100000 < 801 * 10^80 := by decide

theorem shadowRadius : (100 : Nat) + 2 * 801 < 2000 := by decide

theorem sourceMargin : (3 : Nat) * 10^80 + 24000 < 4 * 10^80 := by decide

theorem wrapMargin : (8 : Nat) < 20 := by decide

theorem correctedLinear (a a' s s' e t : Int)
    (ha : a' = a + t + e) (hs : s' = s + e) : a' - s' = a - s + t := by omega

#print axioms stepMargin
#print axioms shadowRadius
#print axioms sourceMargin
#print axioms wrapMargin
#print axioms correctedLinear
end Bgs.ArbitraryWeylTubeFiniteRoot
