import Lean

/-!
Finite algebraic kernel for the ordinary two-boundary mass / secular-peak curvature inverse.
The real analytic maximizer, the trig identities and the spectral application are in the
companion proof, not asserted as Lean theorems below. These declarations prove the exact
weighted cotangent-Gram cancellation, its centering, and the graph-variance identities
for arbitrary finite rational fixtures.
-/
namespace Bgs.PeakCurvatureClarkInverseFinite

def weighted {ι : Type} (p f : ι → Rat) : List ι → Rat
  | [] => 0
  | i :: is => p i * f i + weighted p f is

theorem affineWeighted {ι : Type} (is : List ι) (p f g : ι → Rat) (a b c : Rat) :
    weighted p (fun i => a * f i + b * g i + c) is =
    a * weighted p f is + b * weighted p g is + c * weighted p (fun _ => 1) is := by
  induction is with
  | nil => simp [weighted]; grind
  | cons i is ih =>
    simp only [weighted, ih]
    grind

theorem weightedLocal {ι : Type} (is : List ι) (p f g : ι → Rat)
    (h : ∀ i ∈ is, f i = g i) : weighted p f is = weighted p g is := by
  induction is with
  | nil => rfl
  | cons i is ih =>
    have hi : f i = g i := h i (by simp)
    have hrest := ih (fun j hj => h j (by simp [hj]))
    simp only [weighted, hi, hrest]

/-- Cotangent subtraction plus common reverse mean forces every off-diagonal Gram entry to -1. -/
theorem offDiagonalGram {ι : Type} (is : List ι) (p a b : ι → Rat) (d c : Rat)
    (hunit : weighted p (fun _ => 1) is = 1)
    (ha : weighted p a is = c) (hb : weighted p b is = c)
    (hsub : ∀ i ∈ is, a i * b i + 1 = d * (b i - a i)) :
    weighted p (fun i => a i * b i) is = -1 := by
  have he := weightedLocal is p (fun i => a i * b i)
    (fun i => (-d) * a i + d * b i + (-1)) (by
      intro i hi
      have hh := hsub i hi
      grind)
  have hl := affineWeighted is p a b (-d) d (-1)
  rw [hunit, ha, hb] at hl
  grind

/-- Completing the diagonal from a normalized positive mass and the common mean. -/
theorem diagonalGram (p d c : Rat) (h : p*d + (1-p)*(-1) = c*c) :
    p*(d+1) = 1+c*c := by grind

/-- Exact centered Gram component using the two uncentered means. -/
theorem centeredGram {ι : Type} (is : List ι) (p a b : ι → Rat) (c : Rat)
    (hunit : weighted p (fun _ => 1) is = 1) (ha : weighted p a is = c)
    (hb : weighted p b is = c) :
    weighted p (fun i => (a i-c)*(b i-c)) is =
    weighted p (fun i => a i*b i) is - c*c := by
  have expand : ∀ (ll : List ι),
      weighted p (fun i => (a i-c)*(b i-c)) ll =
      weighted p (fun i => a i*b i) ll - c*weighted p a ll -
      c*weighted p b ll + c*c*weighted p (fun _ => 1) ll := by
    intro ll
    induction ll with
    | nil => simp [weighted]; grind
    | cons i ll ih => simp only [weighted, ih]; grind
  have h := expand is
  rw [ha, hb, hunit] at h
  grind

/-- The product energy beats the centered two-shore quotient by exactly half the squared mean gap. -/
theorem quotientGraphIdentity (sa sb ma mb : Rat) :
    2*(sa+sb-2*ma*mb) -
    (2*(sa+sb)-(ma+mb)*(ma+mb)) = (ma-mb)*(ma-mb) := by grind

/-- The two-shore common scalar (ma+mb)/2 is indeed the minimizer, without a division guard. -/
theorem quotientCompleteSquare (sa sb ma mb b : Rat) :
    2*(sa+sb-2*b*(ma+mb)+2*b*b) -
    (2*(sa+sb)-(ma+mb)*(ma+mb)) = (2*b-ma-mb)*(2*b-ma-mb) := by grind

/-- Strict monotonicity of the gradient and its residual imply the certified angular error. -/
theorem residualCertificate (e r : Rat) (_he : 0 ≤ e)
    (h : e*e ≤ 2*r*e) (hr : 0 ≤ r) : e ≤ 2*r := by
  by_cases hn : e ≤ 2*r
  · exact hn
  · have hpos : 0 < e := by grind
    have hgap : 0 < e-2*r := by grind
    have hp := Rat.mul_pos hpos hgap
    grind

end Bgs.PeakCurvatureClarkInverseFinite
