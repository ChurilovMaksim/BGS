import Lean

/-! Finite length accounting for the ordered gauge proof; no matrix analysis,
native logarithmic stripe bound, or asymptotic result is formalized. -/
namespace Bgs.NativeAllWeylPathFinite

theorem pulsePrefixBound (a b : Nat) : a ≤ a+b := by omega

theorem multiplierLength (a b c : Nat) (h : a ≤ b) :
    c*a ≤ c*b := Nat.mul_le_mul_left c h

theorem weightedPathBound (ps : List (Nat × Nat)) (c : Nat)
    (h : ∀ p ∈ ps, p.2 ≤ c*p.1) :
    (ps.map Prod.snd).sum ≤ c*(ps.map Prod.fst).sum := by
  induction ps with
  | nil => simp
  | cons p rest ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    apply Nat.add_le_add
    · exact h p (by simp)
    · exact ih (by intro x hx; exact h x (by simp [hx]))

theorem pathTriangleBound (a b c d : Nat) (ha : a ≤ c) (hb : b ≤ d) :
    a+b ≤ c+d := Nat.add_le_add ha hb

theorem doubledCountRank (r s cap : Nat) (hr : r ≤ cap) (hs : s ≤ cap) :
    r+s ≤ 2*cap := by omega

end Bgs.NativeAllWeylPathFinite

#print axioms Bgs.NativeAllWeylPathFinite.pulsePrefixBound
#print axioms Bgs.NativeAllWeylPathFinite.multiplierLength
#print axioms Bgs.NativeAllWeylPathFinite.weightedPathBound
#print axioms Bgs.NativeAllWeylPathFinite.pathTriangleBound
#print axioms Bgs.NativeAllWeylPathFinite.doubledCountRank
