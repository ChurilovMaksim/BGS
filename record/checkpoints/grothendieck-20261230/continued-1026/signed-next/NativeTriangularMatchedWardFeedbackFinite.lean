import Mathlib.Tactic

/-! Exact algebraic combined Ward derivative kernel and seam cancellation.
The finite projection of the native W6 factors, coefficient estimates, and
any asymptotic physical law are not formally verified in this source. -/
namespace Bgs.NativeTriangularMatchedWardFeedbackFinite

def phi (N m r s : ℚ) : ℚ :=
  r*s*(N+m-(r+s)/2)

theorem derivative_weight (N m r s : ℚ) :
    (N+m-1)*r*s - (r*(r-1)*s+r*s*(s-1))/2 = phi N m r s := by
  unfold phi
  ring

theorem full_row_difference (N m r s n : ℚ) :
    phi N m (r+n) (s+n) - phi N m (r+n+1) (s+n) -
    phi N m (r+n) (s+n+1) + phi N m (r+n+1) (s+n+1) =
      N+m-r-s-2*n-1 := by
  unfold phi
  ring

theorem numerator_equality (N m r s : ℚ) (h : r+s=N) :
    phi N m r s = (m+N/2)*r*s := by
  unfold phi
  rw [h]
  ring

theorem reflected_row_coordinates (N r s n a b n' : ℚ)
    (h : n'=N-r-s-n-a-b) :
    N-(s+n+b)=r+n'+a ∧ N-(r+n+a)=s+n'+b := by
  constructor <;> linarith

theorem reference_No_shift (N m : ℚ) :
    min m N * (N+m-min m N) = N*m := by
  rcases le_total m N with h|h
  · rw [min_eq_left h]; ring
  · rw [min_eq_right h]; ring

theorem feedback_identity (N m d q0 q1 q2 : ℚ)
    (h1 : q1*(N-d-q1)=0) (h2 : q2*(N-2*d-q2)=0) :
    q0*(N+m-q0)-2*q1*(N+m-d-q1)+q2*(N+m-2*d-q2) =
       m*(q0-2*q1+q2)+q0*(N-q0) := by
  linear_combination -2*h1+h2

theorem early_Hinge (N m d q0 : ℚ)
    (hq0 : q0=min (m-d) N) :
    q0*(N+m-q0)-N*m = d*(-max (d+N-m) 0) := by
  by_cases hu : m-d≤N
  · have hm' : 0≤d+N-m := by linarith
    rw [hq0,min_eq_left hu,max_eq_left hm']
    ring
  · have hm' : d+N-m≤0 := by linarith
    rw [hq0,min_eq_right (by linarith : N≤m-d),max_eq_right hm']
    ring

theorem midband_sign_reversal :
    (5/4-3/5-2*(1-3/5) : ℚ) = -3/20 ∧
    ((5/4)*(5/4-3/5-2*(1-3/5))+
        (5/4-3/5)*(1-5/4+3/5) : ℚ) = 1/25 := by norm_num

#print axioms derivative_weight
#print axioms full_row_difference
#print axioms numerator_equality
#print axioms reflected_row_coordinates
#print axioms reference_No_shift
#print axioms feedback_identity
#print axioms early_Hinge
#print axioms midband_sign_reversal
end Bgs.NativeTriangularMatchedWardFeedbackFinite
