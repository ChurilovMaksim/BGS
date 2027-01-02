import Std
namespace GaussianStationaryDegreeFiniteStd

theorem cubic_degree_gain (q k : Rat) (h : 3*q ≤ k) :
    q-k/2 ≤ -k/6 := by
  grind

theorem centered_quadratic_damping (L E u c : Rat)
    (hu : 0 ≤ u) (hc : 0 ≤ c) (h : E ≤ c*L/2) :
    -c*L*u+E*u ≤ -(c*L/2)*u := by
  have hm := Rat.mul_le_mul_of_nonneg_right h hu
  grind

#print axioms cubic_degree_gain
#print axioms centered_quadratic_damping
end GaussianStationaryDegreeFiniteStd
