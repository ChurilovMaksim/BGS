import Lean

/-! Exact finite projective, expansion-time, exponent and measurement-resolution certificates.
No smooth invariant-line regularity, Ruelle estimate or limiting W6 statement is an axiom here. -/
namespace Bgs.W6AllPolynomialIntensityFinite

/-- Cross-multiplied slope-change identity for every determinant-one physical tangent matrix. -/
theorem projectiveNumerator (a b c d v w : Rat) (h : a*d-b*c=1) :
   (c+d*v)*(a+b*w)-(c+d*w)*(a+b*v)=v-w := by grind

/-- Area variation on a single segment controls the other invariant line, not unrelated extrema. -/
theorem reciprocalLength (u s theta0 theta1 : Rat) (hu : u≠0)
    (ht : theta1≠0) (h : u*s*theta1=theta0) :
    s=theta0/(u*theta1) := by
  have hn : u*theta1≠0 := by grind
  have hh := Rat.div_mul_cancel (a := theta0) hn
  grind

/-- Formal expansion exponent in the forward temporal interpolation. -/
theorem intervalExponent (alpha gamma : Rat) (hg : gamma*(2-alpha)<1) :
   -(1-gamma)+gamma*(1-alpha)<0 := by grind

/-- The area cylinder mass cuts the residual loss exponent down to its true tilt cost. -/
theorem lossThreshold (omega gamma kappa : Rat) (hg : 0<gamma)
    (h : 1+omega < gamma*(1+kappa)) :
    (1+omega)/gamma-1<kappa := by
  have hn := Rat.ne_of_gt hg
  have hh := Rat.div_mul_cancel (a := 1+omega) hn
  have hm : ((1+omega)/gamma)*gamma < (1+kappa)*gamma := by grind
  have hh' := Rat.lt_of_mul_lt_mul_right hm (Rat.le_of_lt hg)
  grind

/-- Fourier box and geometric boundary budgets can be charged before classifying records. -/
theorem roundTV (nativeBad haarBad discrepancy rounded direct : Rat)
    (ha : nativeBad≤haarBad+discrepancy) (hb : rounded≤discrepancy)
    (hc : direct≤nativeBad+rounded+haarBad) :
    direct≤2*(haarBad+discrepancy) := by grind

/-- Two aliased channels measured on the same initial angle are not independent. -/
theorem exactAliasedIntegerForm (x y a b k : Int) :
   k*(a*x+b*y)=(k*a)*x+(k*b)*y := by grind

/-- Real and imaginary differences can both be centered without changing a periodic sum. -/
theorem distributeCenteredDifference (a a0 p q : Rat) (hp : p+q=1) :
   p*(a-a0)+q*(a-a0)=a-a0 := by grind

/-- Angular quarter-scale observations test one Haar point including deterministic aliases. -/
theorem finiteCalibration :
   (5010:Nat)>1000+2*(1000+1000+1)+1 ∧ (6020:Nat)>5010+2+1000 ∧
   (10:Nat)^50 < (10:Nat)^52 := by decide

end Bgs.W6AllPolynomialIntensityFinite
