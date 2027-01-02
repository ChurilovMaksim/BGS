import Std.Tactic

-- Exact finite weighted multiplication/normalization kernel expansion.
theorem product_weight_expand (a b c d : Int) : (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

-- Two-time drift telescoping, integer coefficients after scaling.
theorem memory_drift_two (a b c : Int) : (2*b+c)-(2*a+b)= -2*a+b+c := by grind

-- Positive normalized envelope dominates weighted sum (two terms).
theorem weighted_envelope_two (x y b p q : Int) (hp : 0≤p) (hq : 0≤q)
  (hx : x≤b) (hy : y≤b) : p*x+q*y ≤ (p+q)*b := by
  have hpx : 0≤p*(b-x) := Int.mul_nonneg hp (by omega)
  have hqy : 0≤q*(b-y) := Int.mul_nonneg hq (by omega)
  grind

#print axioms product_weight_expand
#print axioms memory_drift_two
#print axioms weighted_envelope_two
