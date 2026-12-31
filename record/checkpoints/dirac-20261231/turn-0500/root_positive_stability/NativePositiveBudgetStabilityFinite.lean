import Lean
set_option warningAsError true
namespace NativePositiveBudgetStabilityFinite
-- Scaled integer algebra and covariance kernels only.
theorem covariance_triangle_bound (a b : Int) (h : 0 ≤ a+a-b-b) : b≤a := by omega
theorem nonnegative_triangle_cover (r mass triangle : Int)
    (h : r*mass ≤ 2*triangle) (h' : triangle ≤ r) : r*mass ≤ 2*r := by omega
theorem half_width_gap (u d scale : Int) (hu : 2*u≤scale) (hd : 0≤d) :
    2*d*u≤d*scale := by
  have h := Int.mul_le_mul_of_nonneg_left hu hd
  simpa [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] using h
theorem density_defect_budget (e s d : Int) (he : 0≤e) (hs : 0≤s) (h : e+s≤d) : e≤d ∧ s≤d := by omega
theorem completed_square (x a : Int) : x*x-4*a*(x-a)=(x-2*a)*(x-2*a) := by grind
theorem triangle_difference (a b c d : Int) : a+b-c-d=(a-c)+(b-d) := by omega
end NativePositiveBudgetStabilityFinite
