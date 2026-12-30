import Mathlib.Tactic

/-! Exact scalar projection and two orthogonal-mode normalizations.
The actual native matched prefix analytic estimates remain outside Lean. -/
namespace Bgs.NativeStrictlyShorterTwoModeCompressionFinite

theorem exact_u_projection (N m p S : ℚ) (hm : m≠0) :
    p-N*S-(N/m)*(p-m*S)=(1-N/m)*p := by
  field_simp
  ring

theorem u_norm_sq (N m : ℚ) (hm : m≠0) :
    N*(1-N/m)^2+(m-N)*(N/m)^2 = N*(1-N/m) := by
  field_simp
  ring

theorem v_center_sum (N s : ℚ) (hs : s=N*(N-1)/2) :
    s-N*(N-1)/2=0 := by linarith

theorem v_norm_sq (N s t : ℚ)
    (hs : s=N*(N-1)/2)
    (ht : t=N*(N-1)*(2*N-1)/6) :
    t-(N-1)*s+N*((N-1)/2)^2=N*(N^2-1)/12 := by
  rw [hs,ht]
  ring

theorem exact_v_projection (N m p G A' : ℚ)
    (h : 2*A'=(m-1)*p-G) :
    A'-(N-1)*p/2=((m-N)*p-G)/2 := by linarith

theorem compressed_mode_pair (N c p U : ℚ)
    (hc : 0<c) (hN : 0<N) (hU : N*c*U=c^2*p^2) :
    U=c*p^2/N := by
  apply (eq_div_iff (by linarith : N≠0)).2
  have hc' : c≠0 := by linarith
  apply mul_left_cancel₀ hc'
  linear_combination hU

#print axioms exact_u_projection
#print axioms u_norm_sq
#print axioms v_center_sum
#print axioms v_norm_sq
#print axioms exact_v_projection
#print axioms compressed_mode_pair
end Bgs.NativeStrictlyShorterTwoModeCompressionFinite
