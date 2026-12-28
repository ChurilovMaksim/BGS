import Lean

/-! Exact finite consequences below only. Analytic pulse preparation,
matrix logarithms, probability tails and universality are not formalized. -/
namespace Bgs.PreparedOpenResonanceAnticrowdingFinite

/-- Positive pole mass, dark cancellations and a rank-flux discrepancy
give the finite tile inequality before any probabilistic hypothesis. -/
theorem fluxTile (lower m flux closed dark rank : Rat)
    (h₁ : lower*m≤flux) (h₂ : flux-(closed-dark)≤rank) (h₃ : 0≤dark) :
    lower*m≤closed+rank := by grind

/-- If a large closed block gives at most C in a resonance direction,
its unnormalized deficit is at least half the block size. -/
theorem badBlockDeficit (z n c : Rat) (h₁ : z≤c) (h₂ : 2*c≤n) :
    n≤2*(n-z) := by grind

/-- The absolutely normalized one-bin flux requires subtracting all dark
labels. This example rules out dropping that subtraction. -/
theorem darkMutant : (0 : Rat)-(5-5)≤1 ∧ ¬((5 : Rat)-0≤1) := by grind

/-- Rising factorials factor across a split of a Dirichlet moment degree. -/
def rise (x : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => (x+k)*rise x k

theorem riseSplit (x h k : Nat) : rise x (h+k)=rise x h*rise (x+h) k := by
  induction k with
  | zero => simp [rise]
  | succ k ih =>
    rw [Nat.add_succ, rise, ih, rise]
    have hn : x+(h+k)=(x+h)+k := by omega
    rw [hn]
    simp [Nat.mul_left_comm]

end Bgs.PreparedOpenResonanceAnticrowdingFinite
