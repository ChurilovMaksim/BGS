import Std

/-! Finite constituent arithmetic only. Not a formalization of native W6,
bounded rational-order affinity, finite character extension or full theorem. -/
namespace Bgs.CriticalTwoBasisClockComponentEnergyFinite

/-- The nonisolated clock components never exceed the number of two-basis coordinates. -/
theorem criticalComponentCount (r s q : Nat) (hs : s/2 ≤ 2*r) (hq : 2*q≤s) : q≤2*r := by omega

/-- A raw cap loses one N when the exceptional clock count loses one component's free period. -/
theorem criticalExceptionalExponent (r s q : Int) (hq : q≤2*r) :
    (q-1)+(s-2*r)-s≤-1 := by omega

/-- Removing zero fused doublets leaves at least two-basis count minus their coordinates. -/
theorem partialBasisExceptionalExponent (r s p u q b : Int)
    (hs : s≤4*r+1) (hu : u=s-2*p) (hq : 2*q≤u)
    (hb : 2*r-2*p≤b) : q-p-b≤0 := by omega

/-- Generic remaining components each gain two transform powers. -/
theorem genericExponent (s p q u : Int) (hu : u=s-2*p) :
    p+q+(u-2*q)-s = -p-q := by omega

/-- An iterated positive conditional product bound propagates through a remaining factor. -/
theorem conditionalRemove (a b c d : Nat) (ha : a ≤ c*b) (hb : b ≤ d) : a ≤ c*d :=
  Nat.le_trans ha (Nat.mul_le_mul_left c hb)

/-- Clearing an integer determinant denominator in a cyclic coordinate. -/
theorem annihilatorMultiple (q d x : Nat) (h : q ∣ d*x) (t : Nat) : q ∣ (d*t)*x := by
  rcases h with ⟨k,hk⟩
  refine ⟨k*t,?_⟩
  calc
   d*t*x = d*x*t := by ac_rfl
   _ = q*k*t := by rw [hk]
   _ = q*(k*t) := by ac_rfl

end Bgs.CriticalTwoBasisClockComponentEnergyFinite
#print axioms Bgs.CriticalTwoBasisClockComponentEnergyFinite.criticalComponentCount
#print axioms Bgs.CriticalTwoBasisClockComponentEnergyFinite.criticalExceptionalExponent
#print axioms Bgs.CriticalTwoBasisClockComponentEnergyFinite.partialBasisExceptionalExponent
#print axioms Bgs.CriticalTwoBasisClockComponentEnergyFinite.genericExponent
#print axioms Bgs.CriticalTwoBasisClockComponentEnergyFinite.conditionalRemove
#print axioms Bgs.CriticalTwoBasisClockComponentEnergyFinite.annihilatorMultiple
