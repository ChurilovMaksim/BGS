import Std
/-! Abstract finite identities for stripping an exact identity pair from
four simultaneous affine observations. The mixed-state angular positivity
and analytic fixed-alphabet gap reside in the corresponding mathematical
proof and are not formalized here. -/
namespace Bgs.NativeAugmentedConstantGapFinite

/-- An intertwining pair insertion/extraction preserves every exact
character equation, with no orthogonality assumption on unrelated pairs. -/
theorem stripExact {V W : Type} (pull : V → W)
    (P : V → V) (Q : W → W)
    (intertwine : ∀ x, pull (P x) = Q (pull x))
    (x : V) (hx : P x=x) : Q (pull x)=pull x := by
  rw [← intertwine x,hx]

/-- The diagonal cutoff trace uses only diagonal entries of an arbitrary
density, irrespective of how much off-diagonal coherence it contains. -/
theorem diagonalProductEntry {R : Type} (zero : R)
    (mul : R → R → R) (mulZero : ∀ a, mul a zero=zero)
    (ρ : Nat → Nat → R) (h : Nat → R) (i j : Nat) :
    mul (ρ i j) (if i=j then h j else zero) =
      (if i=j then mul (ρ i i) (h i) else zero) := by
  by_cases he : i=j
  · subst j; simp
  · simp [he,mulZero]

/-- Pair extraction cannot grow the squared defect by more than the inverse
positive lower retained norm square; denominator-cleared abstract budget. -/
theorem stripBudget (p c d L : Int) (hp : 0≤d) (hc : c≤p) (h : p*d≤L) :
    c*d≤L := by
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right hc hp) h

/-- The conditioned moment factor's denominator cost is degree two N;
the two-part explicit exponent budget is separate from Fourier mixing. -/
theorem budgetExponent (C a n : Int) (h : a*C≥3) (hn : 0≤n) :
    2*n-a*C*n≤ -n := by
  have H := Int.mul_le_mul_of_nonneg_right h hn
  omega

end Bgs.NativeAugmentedConstantGapFinite
#print axioms Bgs.NativeAugmentedConstantGapFinite.stripExact
#print axioms Bgs.NativeAugmentedConstantGapFinite.stripBudget
#print axioms Bgs.NativeAugmentedConstantGapFinite.budgetExponent
