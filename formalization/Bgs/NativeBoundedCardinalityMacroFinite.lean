import Std
/-! Finite cardinality bound for translation difference frequencies.
No assertion about real-analyticity, invariant supports or BGS is axiomatized. -/
namespace Bgs.NativeBoundedCardinalityMacroFinite

def diffList (A : List Int) : List Int :=
    A.flatMap (fun x => A.map (fun y => x-y))

theorem sumConst (A : List Int) (n : Nat) :
    (A.map (fun _ => n)).sum=A.length*n := by
  induction A with
  | nil => simp
  | cons a A ih => simp [ih,Nat.succ_mul,Nat.add_comm]

theorem diffListLength (A : List Int) : (diffList A).length=A.length*A.length := by
  simp [diffList,List.length_flatMap,sumConst]

theorem cancelBase (a b center : Int) :
    (a+center)-(b+center)=a-b := by omega

theorem differenceBound (A : List Int) (J : Nat) (h : A.length≤J) :
    (diffList A).length≤J*J := by
  rw [diffListLength]
  exact Nat.mul_le_mul h h
/-- Exact additive label support for multiplication by the native kick,
before reduction modulo the odd dimension. -/
theorem powerBox (m a b x y : Int)
    (ha : -m≤a ∧ a≤m) (hb : -9*m≤b ∧ b≤9*m)
    (hx : -1≤x ∧ x≤1) (hy : -9≤y ∧ y≤9) :
    -(m+1)≤a+x ∧ a+x≤m+1 ∧
      -9*(m+1)≤b+y ∧ b+y≤9*(m+1) := by omega

end Bgs.NativeBoundedCardinalityMacroFinite
#print axioms Bgs.NativeBoundedCardinalityMacroFinite.diffListLength
