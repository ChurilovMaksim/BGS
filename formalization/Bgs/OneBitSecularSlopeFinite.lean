import Lean

/-! Finite algebra of the one-bit tomography. The Hilbert-transform, ergodic and
microscopic convergence theorems are in the analytic proof, not in this file. -/
namespace Bgs.OneBitSecularSlopeFinite

/-- Boundary coloring comes from the sign of (c+1)/(c-1); the precise sign test
below is valid on all rational sample points. -/
theorem thresholdSign (c : Rat) : (c+1)*(c-1)<0 ↔ -1<c ∧ c<1 := by
  constructor
  · intro hn
    constructor
    · by_cases h : -1 < c
      · exact h
      have hh : 0 ≤ -(c+1) := by grind
      have hk : 0 ≤ -(c-1) := by grind
      have hp := Rat.mul_nonneg hh hk
      grind
    · by_cases h : c < 1
      · exact h
      have hh : 0 ≤ c+1 := by grind
      have hk : 0 ≤ c-1 := by grind
      have hp := Rat.mul_nonneg hh hk
      grind
  · intro ⟨hl,hr⟩
    have hp := Rat.mul_pos (a:=c+1) (b:=1-c) (by grind) (by grind)
    grind

/-- Imaginary part, with positive denominator cleared, of
(a+i(b-c₂))/(a+i(b-c₁)) for two arbitrary thresholds. -/
theorem upperCross (a b c₁ c₂ : Rat) (ha : 0<a) (hc : c₂<c₁) :
    0 < (b-c₂)*a-(b-c₁)*a := by
  have hp := Rat.mul_pos ha (show 0<c₁-c₂ by grind)
  grind

/-- Cleared real and imaginary parts of the Cayley strip inverse
S=i(E−1)/(E+1) on an arbitrary rational-complex fixture. -/
theorem stripInverse (u v a b : Rat)
    (hr : (u+1)*a-v*b= -v) (hi : (u+1)*b+v*a=u-1) :
    u*(1-b)-v*a=1+b ∧ u*a+v*(1-b)= -a := by grind

/-- Exact algebra behind normalized Fourier reconstruction: E(w)=D_b(w)/D_a(w)
and S=i(D_b-D_a)/(D_b+D_a). The polynomial variables may be evaluated over
an arbitrary rational test (imaginary-coordinate multiplications separated here). -/
theorem polynomField (p q : Rat) :
    (p+q)^2+(p-q)^2=2*(p*p+q*q) ∧ (p+q)^2-(p-q)^2=4*p*q := by grind

/-- Rational version of the threshold-disagreement energy decomposition:
a finite list of squared distances dominates ε² on the selected set. -/
def total : List Rat → Rat
 | [] => 0
 | q :: qs => q+total qs

theorem sumLower (xs : List Rat) (e : Rat) (h : ∀ x ∈ xs, e≤x) :
    (xs.length : Rat)*e ≤ total xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have hx := h x (by simp)
    have hh := ih (fun y hy => h y (by simp [hy]))
    simp [total]
    grind

end Bgs.OneBitSecularSlopeFinite
