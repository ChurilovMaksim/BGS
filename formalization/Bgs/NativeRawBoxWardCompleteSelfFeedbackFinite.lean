import Mathlib.Tactic

/-! Exact scalar algebra in the raw prefix maximal-period elimination.
Complex inner products follow by applying the real vector version in two
coordinates. No analytic W6 remainder or asymptotic law is formalized. -/
namespace Bgs.NativeRawBoxWardCompleteSelfFeedbackFinite

theorem maximal_period_own_pair (N S p r : ℚ) (hr : r=p-N*S) :
    N^2*S^2+2*N*S*r=2*N*S*p-N^2*S^2 := by rw [hr]; ring

theorem own_clock_projection (N m S p I r : ℚ)
    (hp : p=m*S+I) (hr : r=p-N*S) :
    r=(m-N)*S+I := by rw [hr,hp]; ring

theorem complete_earlier_gain (N m p r I S : ℚ)
    (hm : m≠0) (hp : p=m*S+I) (hr : r=p-N*S) :
    r=(1-N/m)*p+(N/m)*I := by
  field_simp
  subst r
  subst p
  ring

theorem centered_current_own_flux (c μ p r a : ℚ)
    (hr : r=c*p+μ) :
    -2*r*a = c*(-2*p*a)-2*μ*a := by rw [hr]; ring

theorem raw_matched_shift_weight (N m M q : ℚ) :
    (N-M)*(N+m-M-q-(N-M)) = (N-M)*(m-q) := by ring

theorem raw_Ward_offset_elimination (N m C B : ℚ) :
    (N*m+(N-m)*C+B)-(m-N)*(N-C)=N^2+B := by ring

theorem raw_triangle_pair_difference (N d q : ℚ) :
    (q-2*(N-d)+max (N-2*d) 0)-(q-(N-d)) = -min d (N-d) := by
  by_cases hh : 2*d≤N
  · rw [max_eq_left (by linarith : 0≤N-2*d),min_eq_left (by linarith : d≤N-d)]
    ring
  · rw [max_eq_right (by linarith : N-2*d≤0),min_eq_right (by linarith : N-d≤d)]
    ring

theorem raw_triangle_Ward_difference (N m d q : ℚ) :
    (q*(N+m-q)-2*(N-d)*m+max (N-2*d) 0*m) -
      (q*(N+m-q)-(N-d)*(m+d)) =
      -min d (N-d)*(m-max d (N-d)) := by
  by_cases hh : 2*d≤N
  · rw [max_eq_left (by linarith : 0≤N-2*d),min_eq_left (by linarith : d≤N-d),
        max_eq_right (by linarith : d≤N-d)]
    ring
  · rw [max_eq_right (by linarith : N-2*d≤0),min_eq_right (by linarith : N-d≤d),
        max_eq_left (by linarith : N-d≤d)]
    ring

theorem full_gain_on_canonical (x : ℚ) (hx : 0≤x) (hx' : x≤4/5) :
    1/25≤(1-x)^2 ∧ 9/25≤1-x^2 := by
  constructor
  · nlinarith
  · nlinarith [mul_nonneg hx (by linarith : 0≤4/5-x)]

#print axioms maximal_period_own_pair
#print axioms own_clock_projection
#print axioms complete_earlier_gain
#print axioms centered_current_own_flux
#print axioms raw_matched_shift_weight
#print axioms raw_Ward_offset_elimination
#print axioms raw_triangle_pair_difference
#print axioms raw_triangle_Ward_difference
#print axioms full_gain_on_canonical
end Bgs.NativeRawBoxWardCompleteSelfFeedbackFinite
