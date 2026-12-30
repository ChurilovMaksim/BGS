import Lean
/-! Exact finite rational consequences only. No analytic or BGS claim is formalized here. -/
namespace Bgs.NativeUnpinchedClassicalCorrectionFinite
def quartic (m : Rat) : Rat := 7*m/240+m*(m-1)/32
theorem fourth_curve_second (m : Rat) : 2*quartic m-quartic (m+1)-quartic (m-1)= -1/16 := by unfold quartic; grind
theorem fourth_curve_zero : quartic 0=0 := by unfold quartic; grind
theorem fourth_curve_one : quartic 1=7/240 := by unfold quartic; grind
theorem boundary_coefficient (l : Rat) : -2*(1/2+l*quartic 1)= -1-7*l/120 := by unfold quartic; grind
theorem signed_density_atom (l : Rat) : (-1+l/240)-l/16= -1-7*l/120 := by grind
theorem triangular_kernel_second (m j : Rat) : 2*(m-j)-((m+1)-j)-((m-1)-j)=0 := by grind
theorem isolated_lag (x y g : Rat) : 2*x-y-(2*x-y+g)= -g := by grind
theorem weighted_two_draw_variance (p x y : Rat) : p*x^2+(1-p)*y^2-(p*x+(1-p)*y)^2=p*(1-p)*(x-y)^2 := by grind
theorem chord_width (s : Rat) : (1-s^2)=(1-s)*(1+s) := by grind
theorem quadratic_zero_clock (m v : Rat) : m*v/2 + m*v/2 = m*v := by grind
theorem true_lag_center (profile : Rat) : profile-1= -(1-profile) := by grind
#print axioms fourth_curve_second
#print axioms fourth_curve_zero
#print axioms fourth_curve_one
#print axioms boundary_coefficient
#print axioms signed_density_atom
#print axioms triangular_kernel_second
#print axioms isolated_lag
#print axioms weighted_two_draw_variance
#print axioms chord_width
#print axioms quadratic_zero_clock
#print axioms true_lag_center
end Bgs.NativeUnpinchedClassicalCorrectionFinite
