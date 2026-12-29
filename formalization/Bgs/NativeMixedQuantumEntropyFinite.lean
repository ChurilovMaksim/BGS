import Lean

/-! Finite rational column-mass and tensor identities, scope of trace vs norm
uncertainty, and the final affine entropy/rank and joining algebra. This
is not a formalization of microlocal dispersion, entropy, or an asymptotic law. -/
namespace Bgs.NativeMixedQuantumEntropyFinite

def s (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => s f n + f n

/-- Hilbert–Schmidt column bookkeeping after the per-column square estimate. -/
theorem columnCap (u : Nat → Rat) (C : Rat) (n : Nat)
    (h : ∀ j < n, u j ≤ C) : s u n ≤ n*C := by
  induction n with
  | zero => simp [s]
  | succ n ih =>
    have hp := ih (fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self _)))
    have hl := h n (Nat.lt_succ_self _)
    simp only [s]
    grind

/-- Rational column sums commute with tensor factors. -/
theorem scaleSum (f : Nat → Rat) (a : Rat) (n : Nat) :
  s (fun j => a*f j) n = a*s f n := by
  induction n with
  | zero => simp [s]
  | succ n ih => simp only [s,ih]; grind

theorem rectangularMass (g h : Nat → Rat) (m n : Nat) :
  s (fun j => s (fun i => g i*h j) m) n = s g m * s h n := by
  have p : (fun j => s (fun i => g i*h j) m) = (fun j => s g m*h j) := by
    funext j
    have H := scaleSum g (h j) m
    have H' : (fun i => g i*h j) = (fun i => h j*g i) := by funext i; grind
    rw [H',H]; grind
  rw [p,scaleSum]

/-- One-outcome effects I,I at dimension d>1 forbid using the op cap 1
whenever entropy of the tracial state is retained (after exponentiation). -/
theorem oneOutcomeNormCapFalse (d : Nat) (hd : 1 < d) : ¬ d ≤ 1 := by omega

/-- Final entropy algebra for a finite-to-one joining component with two
area marginals: lower bound plus upper bound gives the graph budget. -/
theorem joiningBudget (phi h chi w L k sN : Rat)
    (H₁ : 2*(phi-h) ≤ L*(k-sN)) (H₂ : h ≤ phi-w*chi) :
    2*(w*chi) ≤ L*(k-sN) := by grind

/-- Counts of an orthogonal equal-weight subbank selected from f cells;
this controls the combinatorial loss in fixed coarsenings. -/
theorem finiteCoverCap (v : Nat → Rat) (f : Nat) (maxCount : Rat)
    (h : ∀ j < f, v j ≤ maxCount) : s v f ≤ f*maxCount := columnCap v maxCount f h

#print axioms columnCap
#print axioms scaleSum
#print axioms rectangularMass
#print axioms oneOutcomeNormCapFalse
#print axioms joiningBudget
#print axioms finiteCoverCap
end Bgs.NativeMixedQuantumEntropyFinite
