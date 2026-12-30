import Lean

/-! Finite algebra of the honest two-stage Fourier estimate and the binary translation
    entropy comparison. Does not mechanize physical Gibbs/pressure/asymptotic inputs. -/
namespace Bgs.EntropySignedCancellation

/-- All but the one uncut charged coordinate contribute their typical squared norms. -/
theorem conditional_margin (p h r s residual defect : Rat)
    (hl : residual=r*h-s) (hd : defect=h-2*p) :
    2*p+(r-1)*h-s=residual-defect := by grind

theorem finite_budget (a b e r : Rat) (h : r*e<(a-b)/2) :
   (a-b)/2 < a-b-r*e := by grind

/-- In a typical set, x^2 is paid for by a single copy of the root mass. -/
theorem typical_weight (p cap : Rat) (hp : 0≤p) (hc : p≤cap) : p^2≤cap*p := by
  have t := Rat.mul_nonneg hp (show 0≤cap-p by grind)
  grind

/-- Exact square for e^(tG/2): both laws normalized, over an arbitrary finite root system. -/
def sm (f : Rat × Rat → Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | a::xs => f a + sm f xs

theorem affinity_cell (p x : Rat) : p*(x-1)^2=p*x^2+p-2*p*x := by grind

theorem affinity_finite (xs : List (Rat × Rat)) :
    sm (fun y=> y.1*(y.2-1)^2) xs =
      sm (fun y=> y.1*y.2^2) xs + sm (fun y=> y.1) xs -
      2*sm (fun y=>y.1*y.2) xs := by
  induction xs with
  | nil => simp [sm] <;> grind
  | cons a xs ih =>
    simp only [sm]
    grind

theorem normalized_loss (S A : Rat) (h : S=1+1-2*A) : 1-A=S/2 := by grind

/-- Elementary square-root-free testing step: (1-x) >= a²/2 if x² <=1-a². -/
theorem binary_error (x a : Rat) (hx : x^2≤1-a^2) : a^2≤2*(1-x) := by
  have q : 0≤(x-1)^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

/-- Comparison of the two test budgets is unaffected by additional known bits. -/
theorem bits_revealed (h d z bit : Rat) (a : d≤h) (b : z=d) (c : bit≤z) : bit≤h := by grind

/-- The area-pressure normalization makes the half-weight Hessian exactly negative V/4. -/
theorem temperature_hessian (v c x : Rat) (hc : c=v) (hx : x=v/4-c/2) : x= -v/4 := by grind

/-- No spurious r factor multiplies the one-charge pressure defect. -/
theorem old_threshold_failure (r p H : Rat) (a : H<r*(H-2*p)) : r*p-(r-1)*H/2<0 := by grind

end Bgs.EntropySignedCancellation
