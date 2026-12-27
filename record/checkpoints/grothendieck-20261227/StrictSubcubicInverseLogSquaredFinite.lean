import Lean

/-!
Finite constituents of the strict subcubic inverse-log-squared annulus.
The central checked inequality sums the scalar modulus contraction over
arbitrary finite pairs of spectral labels and nonnegative overlap weights.
The spectral theorem, physical maps, one-copy gap, Gibbs data, and limiting
Schur count are not encoded here. No certificate of an unmonitored form
factor is implicit.
-/
namespace Bgs.StrictSubcubicInverseLogSquaredFinite

def weighted (xs : List ι) (f : ι → Rat) : Rat := (xs.map f).sum
@[simp] theorem wnil (f : ι → Rat) : weighted [] f=0 := rfl
@[simp] theorem wcons (x : ι) (xs : List ι) (f : ι → Rat) :
    weighted (x::xs) f=f x+weighted xs f := rfl

theorem scalar_modulus (s t : Rat) :
    (s.abs-t.abs)*(s.abs-t.abs) ≤ (s-t)*(s-t) := by
  by_cases hs : 0≤s
  · by_cases ht : 0≤t
    · rw [Rat.abs_of_nonneg hs, Rat.abs_of_nonneg ht]
      exact Rat.le_refl
    · have ht' : t≤0 := by grind
      have pn : 0≤s*(-t) :=
        Rat.mul_nonneg hs (by grind)
      rw [Rat.abs_of_nonneg hs, Rat.abs_of_nonpos ht']
      grind
  · have hs' : s≤0 := by grind
    by_cases ht : 0≤t
    · have pn : 0≤(-s)*t :=
        Rat.mul_nonneg (by grind) ht
      rw [Rat.abs_of_nonpos hs', Rat.abs_of_nonneg ht]
      grind
    · have ht' : t≤0 := by grind
      rw [Rat.abs_of_nonpos hs', Rat.abs_of_nonpos ht']
      grind

/-- Scalar matrix-modulus inequality summed with the overlaps of two
different spectral bases; no simultaneous diagonal basis is assumed. -/
theorem weighted_spectral_modulus (xs : List ι) (s t w : ι → Rat)
    (hw : ∀ i, 0≤w i) :
    weighted xs (fun i => ((s i).abs-(t i).abs)*((s i).abs-(t i).abs)*(w i)) ≤
    weighted xs (fun i => (s i-t i)*(s i-t i)*(w i)) := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons x xs ih =>
    rw [wcons, wcons]
    have h := Rat.mul_le_mul_of_nonneg_right (scalar_modulus (s x) (t x)) (hw x)
    grind

theorem square_radius (x r : Rat) (hx : 0≤x) (hr : x≤r) :
    x*x≤r*r := by
  have hh : 0≤(r-x)*(r+x) := Rat.mul_nonneg (by grind) (by grind)
  grind

/-- Contribution of one geometric shell is bounded by the current squared
radius times its mass. The paper bounds that mass by the event at the
next smaller radius, not by an event at this radius. -/
theorem shell_budget (xs : List ι) (y w : ι → Rat) (r : Rat)
    (h : ∀ i, 0≤y i ∧ y i≤r) (hw : ∀ i, 0≤w i) :
    weighted xs (fun i => (y i)*(y i)*(w i)) ≤ r*r*(weighted xs w) := by
  induction xs with
  | nil => simp [Rat.mul_zero]
  | cons x xs ih =>
    simp only [wcons]
    have hh := Rat.mul_le_mul_of_nonneg_right
      (square_radius (y x) r (h x).1 (h x).2) (hw x)
    have een : r*r*(w x+weighted xs w)=r*r*w x+r*r*weighted xs w := by grind
    rw [een]
    grind

/-- After trace normalization, scalar and traceless projections of a
positive square root give this dimension-free conversion. -/
theorem scalar_trace_cleanup (c : Rat) (hn : 0≤c) (hb : c≤1) :
    2*(1-c) ≤ 2*(1-c*c) := by
  have hh : 0≤c*(1-c) := Rat.mul_nonneg hn (by grind)
  grind

/-- A fixed annulus constant is chosen after all model-dependent constants,
so retaining only positive mass rather than an asymptotically full
probability is enough. Here a,b represent the two accumulated errors. -/
theorem positive_mass (p a b e : Rat) (ha : a+b≤1/4) (he : e≤1/4)
    (hp : 1-a-b-e ≤ p) : 1/2 ≤ p := by grind

set_option maxRecDepth 16384 in
/-- Exact rational gate from the source lower and super-half clock. -/
theorem strict_native_gate :
    (4:Rat)-(1/2+1/(10^160))*(2-1/(10^244)) < 3-1/(10^161) := by decide

#print axioms weighted_spectral_modulus
#print axioms shell_budget
#print axioms scalar_trace_cleanup
#print axioms positive_mass
#print axioms strict_native_gate
end Bgs.StrictSubcubicInverseLogSquaredFinite
