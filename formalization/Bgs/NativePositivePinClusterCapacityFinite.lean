import Std
/-! Exact counting and integer capacity envelopes used in the geometric
positive-pin comparison. These do not assert formal proofs of Jensen's
inequality, circle integration, the Hardy pin or the limiting constant. -/
namespace Bgs.NativePositivePinClusterCapacity

def countIf (f : α → Bool) : List α → Nat
 | [] => 0
 | x :: r => (if f x then 1 else 0) + countIf f r

/-- A ball at a testing origin, as seen by a participating label, is
included in that label's doubled-radius neighbourhood. The incidence
inequality here accepts the underlying metric inclusion explicitly. -/
theorem includedCount (f g : α → Bool) (L : List α)
  (sub : ∀ x ∈ L, f x = true → g x = true) : countIf f L ≤ countIf g L := by
  induction L with
  | nil => simp [countIf]
  | cons x r ih =>
    have sr : ∀ y ∈ r, f y = true → g y = true := fun y hy => sub y (by simp [hy])
    have sx : f x = true → g x = true := sub x (by simp)
    have h := ih sr
    cases hf : f x <;> cases hg : g x <;> simp [countIf,hf,hg] at * <;> omega

/-- Occupancy is bounded both by endpoint potential and interval discrepancy.
Separate short and long components at the square-root scale k. -/
theorem twoEnvelopes (k len mass : Nat)
  (short : mass ≤ len*len) (long : mass ≤ len+k*k) :
    mass ≤ (k+1)*len := by
  by_cases h : len ≤ k
  · have hb := Nat.mul_le_mul_right len h
    simp [Nat.succ_mul]
    omega
  · have hk : k ≤ len := by omega
    have hb := Nat.mul_le_mul_left k hk
    simp [Nat.succ_mul]
    omega

structure Component where
  len : Nat
  mass : Nat

def totalLength : List Component → Nat
 | [] => 0
 | c :: r => c.len + totalLength r
def totalMass : List Component → Nat
 | [] => 0
 | c :: r => c.mass + totalMass r

theorem capacityPackingSum (k : Nat) (L : List Component)
  (h : ∀ c ∈ L, c.mass ≤ c.len*c.len ∧ c.mass ≤ c.len+k*k) :
  totalMass L ≤ (k+1)*totalLength L := by
  induction L with
  | nil => simp [totalMass,totalLength]
  | cons c r ih =>
    have hc := h c (by simp)
    have hr : ∀ j ∈ r, j.mass ≤ j.len*j.len ∧ j.mass ≤ j.len+k*k :=
      fun j hj => h j (by simp [hj])
    have t := twoEnvelopes k c.len c.mass hc.1 hc.2
    have u := ih hr
    simp [totalMass,totalLength,Nat.mul_add]
    omega

/-- Exact exponent arithmetic of a complete repeated clock. -/
theorem clusterCount (g s : Nat) (hpos : 0 < g) :
    (g*s)/g = s := by
  simpa [Nat.mul_comm] using Nat.mul_div_cancel s hpos

/-- Discrepancy on an interval of length 2M gives at least M labels. -/
theorem populationAtOwnScale (m n : Nat) (hc : 2*m ≤ n+m) : m ≤ n := by omega

end Bgs.NativePositivePinClusterCapacity
#print axioms Bgs.NativePositivePinClusterCapacity.includedCount
#print axioms Bgs.NativePositivePinClusterCapacity.twoEnvelopes
#print axioms Bgs.NativePositivePinClusterCapacity.capacityPackingSum
#print axioms Bgs.NativePositivePinClusterCapacity.clusterCount
#print axioms Bgs.NativePositivePinClusterCapacity.populationAtOwnScale
