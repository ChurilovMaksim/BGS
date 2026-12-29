import Lean

/-! Finite rational constituents only. No dynamical estimates, pressure,
thermodynamic limit, complex-valued Fourier analysis or BGS theorem is formalized.
Apply the finite Cauchy inequality to absolute coefficients and sensor weights. -/
namespace Bgs.NativeSignedThermalDisplacementFinite

theorem squareNonneg (x : Rat) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have hy : 0 ≤ -x := by grind
    have hh := Rat.mul_nonneg hy hy
    grind

def leftSq : List (Rat × Rat) → Rat
  | [] => 0
  | (x,_)::xs => x*x + leftSq xs
def rightSq : List (Rat × Rat) → Rat
  | [] => 0
  | (_,y)::xs => y*y + rightSq xs
def dot : List (Rat × Rat) → Rat
  | [] => 0
  | (x,y)::xs => x*y + dot xs

theorem directionalGram (u v : Rat) (s : List (Rat × Rat)) :
    0 ≤ u*u*rightSq s + v*v*leftSq s - 2*u*v*dot s := by
  induction s with
  | nil => simp [rightSq, leftSq, dot] <;> decide
  | cons p s ih =>
    rcases p with ⟨x,y⟩
    have h := Rat.add_nonneg ih (squareNonneg (u*y - v*x))
    simp only [rightSq, leftSq, dot]
    grind

theorem finiteCauchy (s : List (Rat × Rat)) :
    dot s * dot s ≤ leftSq s * rightSq s := by
  induction s with
  | nil => simp [rightSq, leftSq, dot] <;> decide
  | cons p s ih =>
    rcases p with ⟨u,v⟩
    have hh := directionalGram u v s
    simp only [rightSq, leftSq, dot]
    grind

/-! Exact variation of the complement of the all-zero atom for a signed
product with unit normalized origin mass and nonnegative one-factor
off-origin variation t. Recurrence partitions by last coordinate. -/
def outside (t : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => outside t n + t*(1+outside t n)

theorem tensorOffAtom (t : Rat) (n : Nat) :
    1+outside t n=(1+t)^n := by
  induction n with
  | zero => simp [outside] <;> decide
  | succ n ih =>
    simp only [outside, Rat.pow_succ]
    grind

end Bgs.NativeSignedThermalDisplacementFinite
