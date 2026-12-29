import Lean

/-! Finite periodic homological summation and separation. No claim to
formalize all Pell periods, asymptotic quadruple counts, or small-coupling
operator estimates. -/
namespace Bgs.BarePellCriticalTransportFinite

def tot (v : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => tot v n + v n

def weighted (v : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => weighted v n + n*v n

/-- The noncommutative periodic cohomological trick is additive in the orbit entries. -/
theorem weightedShift (v : Nat → Rat) (n : Nat) :
  weighted (fun j => v (j+1)) n - weighted v n = n*v n-tot (fun j => v (j+1)) n := by
  induction n with
  | zero => simp only [weighted,tot]; grind
  | succ n ih => simp only [weighted,tot]; grind

theorem cyclicSum (v : Nat → Rat) (n : Nat) :
  tot (fun j => v (j+1)) n = tot v n+v n-v 0 := by
  induction n with
  | zero => simp only [tot]; grind
  | succ n ih => simp only [tot,ih]; grind

theorem homologicalNumerator (v : Nat → Rat) (n : Nat) (h:v n=v 0) :
  weighted (fun j => v (j+1)) n-weighted v n=n*v 0-tot v n := by
  rw [weightedShift,cyclicSum,h]; grind

/-- Conjugate block and actual angle separation by a common small error. -/
theorem transferSeparation (bare model actual c : Rat)
 (H1:model-bare≥2*c) (H2:model-actual≤c) : actual-bare≥c := by grind

#print axioms weightedShift
#print axioms cyclicSum
#print axioms homologicalNumerator
#print axioms transferSeparation
end Bgs.BarePellCriticalTransportFinite
