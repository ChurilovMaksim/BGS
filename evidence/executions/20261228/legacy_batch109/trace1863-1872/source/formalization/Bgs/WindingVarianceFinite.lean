import Std

/-! Finite algebra for the centered staircase. Fourier analysis is outside the formalized scope. -/
namespace WindingVarianceFinite

/-- The cross term vanishes exactly after centering adjacent label endpoints. -/
theorem uniformShiftSecond (d : Int) : (2*d+1)^3-(2*d-1)^3=24*d^2+2 := by grind

/-- Across one sawtooth gap all contributions are endpoint differences of the same primitive. -/
theorem sawtoothTelescope (a b c d : Int) : (b-a)+(c-b)+(d-c)+(a-d)=0 := by omega

/-- Centered pair differences detect a real cluster; the two-label case is exact without division. -/
theorem squarePair (x y : Int) : 2*(x^2+y^2)-(x+y)^2=(x-y)^2 := by grind

/-- Integer frequencies in a Taylor term of degree h<m cannot alias at N>4m. -/
theorem noLowTaylorAlias (N m h j : Int) (hm:0<m) (hn:4*m<N) (hh:h<m)
  (hj: -h≤j ∧ j≤h) : 0<m+j ∧ m+j<N := by omega

/-- Exact unreduced 41-block variance for the 41 consecutive centered integers. -/
theorem fortyOneVariance : (41:Nat)^2-1=12*140 := by decide

#print axioms uniformShiftSecond
#print axioms sawtoothTelescope
#print axioms squarePair
#print axioms noLowTaylorAlias
#print axioms fortyOneVariance
end WindingVarianceFinite
