import Std
/-! Private-period isolation and nonnegative radial padding of the mixed-moment integral. -/
namespace Bgs.W6JointPrivate

theorem primitivePrivate (N m n : Nat) (hm : N<m) (hn : N<n) (upper : n<2*N)
    (d : m ∣ n) : n=m := by
  obtain ⟨k,hk⟩:=d
  by_cases h : k<2
  · have hor : k=0 ∨ k=1 := by omega
    rcases hor with hz|ho
    · simp [hz] at hk;omega
    · simpa [ho] using hk
  · have h' : 2≤k := by omega
    have bound:=Nat.mul_le_mul_left m h'
    omega

theorem removeNonnegativeRadialTerms (x : Nat) (xs : List Nat): x≤(x::xs).sum := by simp

structure Bounds where
  privateMass : Nat
  actual : Nat
  ceiling : Nat

theorem privateProductEnvelope (xs : List Bounds)
    (h : ∀ a∈xs, a.privateMass≤a.actual ∧ a.actual≤a.ceiling) :
    (xs.map (·.privateMass)).prod≤(xs.map (·.actual)).prod ∧
    (xs.map (·.actual)).prod≤(xs.map (·.ceiling)).prod := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha:=h a (by simp)
    have ht:=ih (fun u hu => h u (by simp [hu]))
    exact ⟨Nat.mul_le_mul ha.1 ht.1,Nat.mul_le_mul ha.2 ht.2⟩

/-- Integer check in the strictly nonempty intermediate exponential-order range. -/
theorem nonemptyBudget : 7^9 < 5*6^9 := by decide

end Bgs.W6JointPrivate
#print axioms Bgs.W6JointPrivate.primitivePrivate
#print axioms Bgs.W6JointPrivate.removeNonnegativeRadialTerms
#print axioms Bgs.W6JointPrivate.privateProductEnvelope
#print axioms Bgs.W6JointPrivate.nonemptyBudget
