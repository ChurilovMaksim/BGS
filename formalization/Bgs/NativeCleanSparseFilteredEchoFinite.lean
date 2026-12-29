import Lean

/-! Finite algebraic margins for the true integer calibration and sparse Fourier filter.
These lemmas do not formalize dynamical Haar rigidity, analytic-strip estimates, or a gap. -/
namespace Bgs.CleanSparseFilteredEcho

/-- Integer rounding to nearest controls every signed calibration, including negative values. -/
theorem nearestSigned (x w scale : Int) (_hp : 0 < scale)
  (h₁ : 2*scale*w≤2*x+scale) (h₂ : 2*x+scale<2*scale*(w+1)) :
  -scale≤2*(scale*w-x) ∧ 2*(scale*w-x)≤scale := by
  have he : 2*scale*(w+1)=2*(scale*w)+2*scale := by grind
  have he₁ : 2*scale*w=2*(scale*w) := by grind
  rw [he] at h₂
  rw [he₁] at h₁
  omega

/-- Minimal positive last multiplier puts the actual strength within one raw tick. -/
theorem leastLastMultiplier (lam m target cap : Nat) (_hl : 0<lam) (h : 0<m)
  (hstart : lam*(m-1)<target) (hstop : target≤lam*m) (hc : target≤cap) (hc' : lam≤cap) :
  target≤lam*m ∧ lam*m≤2*cap := by
  have he : lam*m=lam*(m-1)+lam := by
    cases m with
    | zero => omega
    | succ k => simp [Nat.mul_add]
  omega

/-- The two principal stripes are distinct after sampling above twice the selected frequency. -/
theorem noOppositeAlias (R q : Nat) (hq : 0<q) (hR : 2*q<R) : (R-q)%R≠q%R := by
  have qr : q<R := by omega
  have nr : R-q<R := by omega
  rw [Nat.mod_eq_of_lt nr,Nat.mod_eq_of_lt qr]; omega

/-- A nonzero integer alias differs from the desired stripe by at least one full mesh. -/
theorem positiveAliasSize (n q R m : Int) (hR : 0<R) (hm : 1≤m)
  (he : n = -q + m*R) : R-q≤n := by
  have me : 1*R≤m*R := Int.mul_le_mul_of_nonneg_right hm (by omega)
  simp at me
  omega

/-- Calibrated test length times admissible projective error retains the six-exponent margin;
written with positive integer denominator cleared. -/
theorem residualBudget (A J W : Nat) (hW : W≤A^(18*J)) : W*A^(6*J)≤A^(24*J) := by
  have he : 24*J=18*J+6*J := by omega
  rw [he,Nat.pow_add]; exact Nat.mul_le_mul_right _ hW

/-- Maximal word length loses its full square root, not the squared projective gap. -/
theorem squareScale (A J : Nat) : (A^(24*J))*(A^(24*J))=A^(48*J) := by
  have he : 48*J=24*J+24*J := by omega
  rw [he,Nat.pow_add]

end Bgs.CleanSparseFilteredEcho
#print axioms Bgs.CleanSparseFilteredEcho.nearestSigned
#print axioms Bgs.CleanSparseFilteredEcho.leastLastMultiplier
#print axioms Bgs.CleanSparseFilteredEcho.noOppositeAlias
#print axioms Bgs.CleanSparseFilteredEcho.positiveAliasSize
#print axioms Bgs.CleanSparseFilteredEcho.residualBudget
#print axioms Bgs.CleanSparseFilteredEcho.squareScale
