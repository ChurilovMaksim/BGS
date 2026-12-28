import Std
/-! Finite constituent gcd/fiber and mass-count arithmetic only; no Gibbs
pressure, entropy of the physical measure or semiclassical formalization. -/
namespace Bgs.NativePrimitiveRerootDisplacementEntropyFinite

/-- The nonzero reroot lag gcd divides both the clock and the lag. -/
theorem commonFiberDivisors (m j : Nat) : Nat.gcd j m ∣ m ∧ Nat.gcd j m ∣ j := by
  exact ⟨Nat.gcd_dvd_right j m,Nat.gcd_dvd_left j m⟩

/-- The integer lag quotient k=m/gcd is exact, with no remainder. -/
theorem lagQuotient (m j : Nat) : m / Nat.gcd j m * Nat.gcd j m=m := by
  exact Nat.div_mul_cancel (Nat.gcd_dvd_right j m)

/-- Finite library cardinal and fiber budget multiply. -/
theorem libraryFiberBudget (a b capA capB : Nat) (hA : a≤capA) (hB : b≤capB) :
    a*b≤capA*capB := Nat.mul_le_mul hA hB

/-- Mixture over m−1 nonzero lags, each counted once: adding the zero lag
restores total rooted pair mass m times the primitive weight. -/
theorem rerootMassBudget (m z : Nat) (h : 0<m) : (m-1)*z+z=m*z := by
  have hm : m-1+1=m := by omega
  rw [← hm, Nat.add_mul]
  simp

end Bgs.NativePrimitiveRerootDisplacementEntropyFinite
#print axioms Bgs.NativePrimitiveRerootDisplacementEntropyFinite.commonFiberDivisors
#print axioms Bgs.NativePrimitiveRerootDisplacementEntropyFinite.lagQuotient
#print axioms Bgs.NativePrimitiveRerootDisplacementEntropyFinite.libraryFiberBudget
#print axioms Bgs.NativePrimitiveRerootDisplacementEntropyFinite.rerootMassBudget
