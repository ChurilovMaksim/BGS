import Std

/-! Finite algebra/combinatorics of common-origin coding. This Std-only kernel
does not formalize continuous point processes, DPP negative association, SMB,
HCIZ, asymptotics, or a small entropy value for the physical map. -/
namespace Bgs.InformationRigidityFinite

/-- All label/endpoint occurrences before deduplication (coincident cuts are allowed). -/
def cuts {α β : Type} (xs : List α) (ends : List Nat) (atCut : α → Nat → β) : List β :=
  xs.flatMap (fun x => ends.map (atCut x))

/-- The unreduced breakpoint list has exactly labels times endpoints entries. -/
theorem cuts_length {α β : Type} (xs : List α) (ends : List Nat)
    (atCut : α → Nat → β) : (cuts xs ends atCut).length = xs.length * ends.length := by
  induction xs with
  | nil => simp [cuts]
  | cons x xs ih =>
    change ((ends.map (atCut x)) ++ cuts xs ends atCut).length = (xs.length+1)*ends.length
    simp [ih, Nat.add_mul, Nat.add_comm]

/-- Every distinct dictionary sublist obtained by retaining occurrences obeys
the same budget; the input Sublist is the exact relation used here. -/
theorem cuts_budget {α β : Type} (xs : List α) (ends : List Nat) (atCut : α → Nat → β)
    (reduced : List β) (h : reduced.Sublist (cuts xs ends atCut)) :
    reduced.length ≤ xs.length * ends.length := by
  rw [← cuts_length xs ends atCut]
  exact h.length_le

/-- Integer masses with a common denominator: any dictionary of words whose
individual likelihoods are at most cap contains at most length times cap. -/
theorem capped_dictionary (cap : Nat) (w : List Nat) (hw : ∀ i ∈ w, i ≤ cap) :
    w.sum ≤ w.length*cap := by
  induction w with
  | nil => simp
  | cons x xs ih =>
    have hx : x≤cap := hw x (by simp)
    have ht : ∀ i∈xs, i≤cap := by
      intro i hi
      exact hw i (by simp [hi])
    calc
      (x::xs).sum = x + xs.sum := by simp
      _ ≤ cap + xs.length*cap := Nat.add_le_add hx (ih ht)
      _ = (x::xs).length*cap := by simp [Nat.add_mul, Nat.add_comm]

/-- Nonnegative covariance deficit times a squared tilt, after clearing rational
denominators; valid on both sides of zero tilt. -/
theorem two_void_deficit (delta tilt : Int) (h : 0 ≤ delta) :
    0 ≤ (tilt*tilt)*delta := by
  have hh : 0 ≤ tilt*tilt := by
    cases tilt with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n => simp only [Int.negSucc_mul_negSucc]; exact Int.mul_nonneg (by omega) (by omega)
  exact Int.mul_nonneg hh h

/-- The non-NA all-empty/all-full reference has exp(KL)=2, not exp(8 kl)=256. -/
theorem correlated_reference_control : (2 : Nat) < 2^8 := by decide

end Bgs.InformationRigidityFinite
#print axioms Bgs.InformationRigidityFinite.cuts_length
#print axioms Bgs.InformationRigidityFinite.cuts_budget
#print axioms Bgs.InformationRigidityFinite.capped_dictionary
#print axioms Bgs.InformationRigidityFinite.two_void_deficit
#print axioms Bgs.InformationRigidityFinite.correlated_reference_control

