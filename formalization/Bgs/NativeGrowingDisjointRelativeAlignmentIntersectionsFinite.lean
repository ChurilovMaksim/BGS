import Lean

namespace NativeGrowingDisjointRelativeAlignmentIntersectionsFinite

theorem growingBudget (A B k : Int) (h : A+2+10*B ≤ k) :
    1+10*B-3*k ≤ -A-1-2*k := by omega

theorem twoFoldSquarePartition (a b : Int) (h : a+b=1) :
    (a+b)*(a+b)=1 := by rw [h]; decide

theorem fullBlocksPlusResidual (s b : Nat) (hb : 0 < b) :
    b ≤ b+s%b ∧ b+s%b < 2*b := by
  have hm := Nat.mod_lt s hb
  omega

end NativeGrowingDisjointRelativeAlignmentIntersectionsFinite
