import Std
/-! Finite incidence/coset bookkeeping, not a formalization of native W6 phases or spectral pressure. -/
namespace WholeGeometricPairs
/-- With one common first root, its subtraction cancels, leaving the true second-root increment. -/
theorem commonFirstRoot (x y y' : Int): (y'-x)-(y-x)=y'-y := by omega
/-- The extra labels discarded by any single selection are paid by ordered distinct relative pairs. -/
theorem duplicateLoss (r : Nat) : r-1≤r*(r-1) := by
  cases r with
  | zero => decide
  | succ n =>
    simp only [Nat.succ_sub_one]
    have h : 1≤n+1 := by omega
    simpa using Nat.mul_le_mul_right n h
/-- The worst divisor cannot exceed the half clock. -/
theorem halfClockFiber (m k g : Nat) (hg:2*g≤m) (hk:2*k≤m) : 2*(k+max k g)≤2*k+m := by
  by_cases h:g≤k
  · rw [Nat.max_eq_left h]; omega
  · have hh:k≤g := by omega
    rw [Nat.max_eq_right hh]; omega
/-- The apparent competing powers in the single-cluster fiber are max(g,K), not their sum. -/
theorem twoFiberPowers (g k : Nat) : g+(k-g)=max g k := by omega
/-- Fractional rooted m^-2 does not equal the integer m^-1 alignment tally, already for one hit. -/
theorem fractionNegative : (5:Nat)*1=5 ∧ (5:Nat)*5≠5 := by decide
/-- For individual labels all the remaining multiplicity has one sign as an integer, independent of phase. -/
theorem selectedRemainder (a b : Nat) (ha:1≤a) : (a-1)+b=(a+b)-1 := by omega
#print axioms commonFirstRoot
#print axioms duplicateLoss
#print axioms halfClockFiber
#print axioms twoFiberPowers
#print axioms fractionNegative
#print axioms selectedRemainder
end WholeGeometricPairs
