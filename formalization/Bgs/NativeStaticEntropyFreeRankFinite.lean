import Lean

/-! Scoped exact scalar/Nat kernels for native static all-distinct rank
obstructions, complete relink-bit grouping and persistent grid windows.
The Hilbert tensor projections, analytic native bounds and probability
estimates remain proved in the companion mathematical notes. -/
namespace Bgs.NativeStaticEntropyFreeRankFinite

theorem squareTriangle (a b : Rat) :
    (a+b)*(a+b) ≤ 2*a*a+2*b*b := by
  have h := Rat.mul_nonneg (show 0 ≤ (a-b)*(a-b) by
    by_cases h : 0 ≤ a-b
    · exact Rat.mul_nonneg h h
    · have hneg : 0 ≤ b-a := by grind
      have hh := Rat.mul_nonneg hneg hneg
      grind) (show (0:Rat) ≤ 1 by decide)
  grind

/-- The trace of two positive defects' product is nonnegative, so the
birth/death two-step squared Frobenius mass has both losses only once. -/
theorem defectTrace (M d1 d2 c k : Rat)
    (h1 : d1 ≤ k*M) (h2 : d2 ≤ k*M) (hc : 0 ≤ c) :
    (1-2*k)*M ≤ M-d1-d2+c := by grind

/-- If every bad singular direction pays epsilon in the nonnegative defect
sum, its count is bounded by the stated trace defect budget. -/
theorem singularDefectBudget (bad eps loss k M : Rat)
    (h1 : bad*eps ≤ loss) (h2 : loss ≤ 2*k*M) :
    bad*eps ≤ 2*k*M := by grind

/-- Exact intersection dimension lower bound is nonzero if the codimension
budget is strictly smaller than D. -/
theorem exactSurvivorDim (D c d : Nat) (h : (d+1)*c < D) :
    0 < D-(d+1)*c := by omega

/-- Product expansion distinguishes one bit from its exact complement. -/
theorem bitComplement (v b : Rat) : b+(v-b)=v := by grind

/-- Inclusion-exclusion for a two-event existence mask; applies pointwise
before any signed path summation. -/
theorem boolExistence (a b : Bool) :
    (if a || b then (1:Rat) else 0) =
      (if a then 1 else 0)+(if b then 1 else 0)-(if a && b then 1 else 0) := by
  cases a <;> cases b <;> simp <;> grind

/-- One step in the telescoping bound for powers of two nearby positive
norm caps, used in the disjoint-window sum. -/
theorem positiveDifferenceStep (a b A B : Rat)
    (h : A ≤ B) (hab : a ≤ b) :
    b*B-a*A ≤ b*(B-A)+(b-a)*B := by
  have hba : 0 ≤ b-a := by grind
  have hm := Rat.mul_le_mul_of_nonneg_left h hba
  grind

/-- Size of the union's one-window increment with complement norm 1+eta
and bad norm eta; the total upper norm cap is 1+2*eta. -/
theorem windowCaps (eta bad good : Rat) (hb : bad ≤ eta)
    (hg : good ≤ 1+eta) : bad+good ≤ 1+2*eta := by grind

#print axioms squareTriangle
#print axioms defectTrace
#print axioms singularDefectBudget
#print axioms exactSurvivorDim
#print axioms bitComplement
#print axioms boolExistence
#print axioms positiveDifferenceStep
#print axioms windowCaps
end Bgs.NativeStaticEntropyFreeRankFinite
