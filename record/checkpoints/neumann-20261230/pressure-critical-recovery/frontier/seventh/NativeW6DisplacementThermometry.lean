import Lean

/-! Exact finite algebra of the single-harmonic monotonicity and classification.
    Does not mechanize complex transfer operators, Gibbs theory or the physical asymptotic. -/
namespace Bgs.W6Temperature

/-- Pair-displacement coefficient with the complete real and imaginary parts. -/
theorem conjugate_product (x y : Rat) : x*x+y*y=x^2+y^2 := by grind

/-- The two-factor Cauchy slope residual; both errors may have nonzero imaginary parts. -/
theorem complex_response_residual (L a b c d : Rat) :
    (L+a)*(L+c)+b*d-L^2=L*(a+c)+a*c+b*d := by grind

/-- Real-side product derivative of the positive Fourier square. -/
theorem pair_square_first_jet (x y h k : Rat) :
    (x+h)^2+(y+k)^2-(x^2+y^2)=2*(x*h+y*k)+h^2+k^2 := by grind

/-- At fixed normalized excess, derivative bounds multiply the nonnegative temperature. -/
theorem slope_scaling (a x l u : Rat) (ha : 0<a) (hl : l<x) (hu : x<u) :
   l*a<x*a ∧ x*a<u*a := by
  have p := Rat.mul_pos (show 0<x-l by grind) ha
  have q := Rat.mul_pos (show 0<u-x by grind) ha
  grind

/-- Exact secant denominator of the reparametrization by temperature squared. -/
theorem squared_temperature_secant (a b : Rat) : b^2-a^2=(b-a)*(b+a) := by grind

theorem squared_temperature_strict (a b : Rat) (ha : 0≤a) (hab : a<b) : a^2<b^2 := by
  have p := Rat.mul_pos (show 0<b-a by grind) (show 0<b+a by grind)
  grind

/-- Finite classifier threshold arithmetic, scale factors 10 cleared. -/
theorem literal_thresholds :
  (3151:Nat)^2 < 100000*100 ∧ 100000 < (600:Nat)^2 ∧ 50000 < (299:Nat)^2 := by decide

/-- Middle cut: mass mismatch yields lower total-variation bound with no smoothness assumption. -/
theorem midpoint_test (e f v : Rat) (h : (1-f)-e≤v) : 1-e-f≤v := by grind

/-- Finite Hellinger blocks, after independent applications of Cauchy. -/
theorem affinity_two_blocks (x y e f : Rat) (h : x^2≤e) (k : y^2≤f) :
    (x+y)^2 ≤ 2*(e+f) := by
  have z : 0≤(x-y)^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

/-- Positive two-copy power likelihood is formed before its normalization. -/
theorem power_ratio_on_two_shores (x y X Y r s : Rat) (h : X=r*x) (k : Y=s*y) :
   X*Y=(r*s)*(x*y) := by grind

end Bgs.W6Temperature
