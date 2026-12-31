import Std
/-! Exact finite arithmetic for the block partition, the defect winding window,
and the cyclic run length bound. No claim to formalize the analytic trace or pin
asymptotics in the accompanying proof. -/
namespace Bgs.NativeSpectralBlockWinding

def defectCount : List Nat → Nat
  | [] => 0
  | x :: r => if x = 1 then defectCount r else defectCount r + 1

/-- All but the forward residue may cost at most k in a lifted winding sum. -/
theorem liftedUpper (k : Nat) (s : List Nat) (hs : ∀ x ∈ s, x ≤ k) :
    s.sum ≤ s.length + k * defectCount s := by
  induction s with
  | nil => simp [defectCount]
  | cons x r ih =>
    have hx : x ≤ k := hs x (by simp)
    have hr : ∀ y ∈ r, y ≤ k := fun y hy => hs y (by simp [hy])
    have hi := ih hr
    by_cases h : x = 1
    · simp [defectCount, h] at *; omega
    · simp [defectCount, h, Nat.mul_succ] at *; omega

/-- In the reverse direction each nonforward residue can lose at most one. -/
theorem liftedLower (s : List Nat) : s.length ≤ s.sum + defectCount s := by
  induction s with
  | nil => simp [defectCount]
  | cons x r ih =>
    by_cases h : x = 1
    · simp [defectCount, h] at *; omega
    · simp [defectCount, h] at *; omega

theorem windingUpper (k w : Nat) (s : List Nat) (hs : ∀ x ∈ s, x ≤ k)
    (hc : k * w = s.sum) : k * w ≤ s.length + k * defectCount s := by
  rw [hc]; exact liftedUpper k s hs

theorem windingLower (k w : Nat) (s : List Nat) (hc : k * w = s.sum) :
    s.length ≤ k * w + defectCount s := by
  rw [hc]; exact liftedLower s

/-- For a closed cyclic path cut immediately after a defect, the intervening
forward-run lengths have one entry per defect. Each run has order at most k-1
when the support is proper. -/
theorem cyclicRunBound (k : Nat) (r : List Nat) (hr : ∀ j ∈ r, j + 1 ≤ k) :
    r.sum + r.length ≤ k * r.length := by
  induction r with
  | nil => simp
  | cons j xs ih =>
    have hj : j + 1 ≤ k := hr j (by simp)
    have ht : ∀ x ∈ xs, x + 1 ≤ k := fun x hx => hr x (by simp [hx])
    have hi := ih ht
    simp [Nat.mul_succ] at *; omega

theorem tooLongForProper (k m : Nat) (r : List Nat) (hr : ∀ j ∈ r, j + 1 ≤ k)
    (hm : k * r.length < m) : m ≠ r.sum + r.length := by
  have h := cyclicRunBound k r hr
  omega

/-- N=BK+r splits into B-r blocks of size K and r blocks of size K+1. -/
theorem partitionSizes (B K r : Nat) (hr : r ≤ B) :
    (B-r)*K + r*(K+1) = B*K+r := by
  have h := Nat.sub_add_cancel hr
  rw [← h] at ⊢
  simp [Nat.add_mul, Nat.mul_succ, Nat.add_assoc]

/-- Consecutive solutions of one congruence in a short interval cannot
number more than h+1: k>0 and the largest step fits in kh. -/
theorem congruenceCount (k h t first : Nat) (hk : k > 0) (ht : first + k*t ≤ k*h) :
    t+1 ≤ h+1 := by
  by_cases hh0 : t ≤ h
  · omega
  · have htt : h < t := by omega
    have hh : k*h < k*t := Nat.mul_lt_mul_of_pos_left htt hk
    omega

end Bgs.NativeSpectralBlockWinding

#print axioms Bgs.NativeSpectralBlockWinding.liftedUpper
#print axioms Bgs.NativeSpectralBlockWinding.liftedLower
#print axioms Bgs.NativeSpectralBlockWinding.windingUpper
#print axioms Bgs.NativeSpectralBlockWinding.windingLower
#print axioms Bgs.NativeSpectralBlockWinding.cyclicRunBound
#print axioms Bgs.NativeSpectralBlockWinding.tooLongForProper
#print axioms Bgs.NativeSpectralBlockWinding.partitionSizes
#print axioms Bgs.NativeSpectralBlockWinding.congruenceCount
