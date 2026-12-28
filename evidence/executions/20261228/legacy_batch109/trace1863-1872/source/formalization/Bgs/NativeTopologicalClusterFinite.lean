import Std
/-! Finite algebraic and budget kernels, not a formalization of physical propagation or thermodynamic pressure. -/
namespace NativeTopologicalCluster
/-- The area preservation behind dependence on *differences* of seam dates. -/
theorem commonSeamDate (a b c d : Int):
 (3*a-2*b)*(-4*c+3*d)-(-4*a+3*b)*(3*c-2*d) = a*d-b*c := by grind
/-- Actual rational Schur slack after normalization by 983040. -/
theorem schurSlack : (983040:Nat)/120 - (983040/256+983040/4096+983040/65536+983040/240) = 1 := by decide
/-- Four-edge end costs replace the prior three-edge cut. -/
theorem trimEight (m K q l b : Nat) (h0:m-K≤l) (h1:l-8*q≤b): m-K-8*q≤b := by omega
/-- Strict global cutoff at the literal radius, clearing e<11/4. -/
theorem dyson : (11:Nat)^171 < 4^171 * 10^76 := by decide
/-- The 1.289 entropy bound fits the five-clock cutoff (3.225N). -/
theorem fiveClockGuard : (5:Nat)*1289 < 2*3225 := by decide
/-- (4/3)*240^(1/4) is strictly below even 5.8, after raising to the fourth power. -/
theorem highCarryWordMass : (4:Nat)^4*240*5^4 < 3^4*29^4 := by decide
/-- Dividing both integer labels by a common denominator respects a strict rectangular no-alias margin. -/
theorem noAlias (a k N : Int) (hN:0<N) (h:a=N*k) (ha:-N<a ∧ a<N) : k=0 := by
  by_cases hn : k=0
  · exact hn
  · have hk : k≤ -1 ∨ 1≤k := by omega
    rcases hk with h1|h1
    · have hh := Int.mul_le_mul_of_nonneg_left h1 (by omega : 0≤N)
      simp at hh
      omega
    · have hh := Int.mul_le_mul_of_nonneg_left h1 (by omega : 0≤N)
      simp at hh
      omega
#print axioms commonSeamDate
#print axioms schurSlack
#print axioms trimEight
#print axioms dyson
#print axioms fiveClockGuard
#print axioms highCarryWordMass
#print axioms noAlias
end NativeTopologicalCluster
