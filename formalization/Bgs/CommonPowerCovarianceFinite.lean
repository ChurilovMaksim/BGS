import Std
/-! Divisibility, quadratic tests, explicit split intensity, and numerical Mellin/cutoff guards;
not a formal proof of analytic continuation or of the stationary point-process limit. -/
namespace Bgs.CommonPowerCovariance

def mark (d n : Nat) : Int := if d ∣ n then 1 else 0
theorem lcm_indicator (d e n : Nat) : mark (Nat.lcm d e) n = mark d n * mark e n := by
  by_cases a : d∣n <;> by_cases b : e∣n <;> simp [mark,Nat.lcm_dvd_iff,a,b]
theorem primitive_convolution_triangle (a b k : Int) (ha : 0≤a) (hb : 0≤b) (h : a+b=k) :
  a≤k ∧ b≤k := by omega
theorem gram_full_two_rows (a b x y : Int) :
  (a*x+b*y)*(a*x+b*y)=a*a*x*x + 2*a*b*x*y + b*b*y*y := by grind
theorem square_nonnegative (a : Int) : 0≤a*a := by
  by_cases h : 0≤a
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
theorem weighted_square_nonnegative (g a : Int) (h : 0≤g) :
  0≤g*(a*a) := Int.mul_nonneg h (square_nonnegative a)
theorem split_intensity_no_dc (a b N : Int) (h:a+b=N) :
  (a+b)*(a+b)-N*N=0 := by rw [h]; omega
theorem two_uniform_polygons_gcd (r k v : Nat) (h : k ∣ r) :
  Nat.gcd k (1+r*v)=1 := by
  rw [Nat.gcd_rec]
  by_cases hk:k=0
  · subst k
    simp_all
  · have hc : k ∣ r*v := Nat.dvd_trans h (Nat.dvd_mul_right ..)
    have hm : (1+r*v)%k = 1%k := by
      rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hc, Nat.add_zero, Nat.mod_mod]
    rw [hm, ← Nat.gcd_rec k 1]
    exact Nat.gcd_one_right k
theorem tail_analytic_left_extension (d : Int) (h : 0<d) :
  3*d < 4*d := by omega
theorem beta_Mellin_numerator (z : Int) :
   (4-z)-(3-z)=1 := by omega
theorem soft_hard_cancellation_guard (a z : Int) :
    (a-z)+z=a := by omega
theorem positive_example_rational_normalization :
    ((12:Rat)*(1/3-1/4)=1) ∧ ((12:Rat)*(1/3-1/4)>0) := by native_decide
theorem cubic_profile_kernel (k : Int) :
  12*k^3*(1-k)=12*k^3-12*k^4 := by grind
#check lcm_indicator
#check two_uniform_polygons_gcd
#check weighted_square_nonnegative
#check split_intensity_no_dc
end Bgs.CommonPowerCovariance
