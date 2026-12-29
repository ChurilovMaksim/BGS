import Std
/-! Finite strict swap and integer register-defect kernels. No analytic
imaginary-time theorem or transcendence result is represented here. -/
namespace Bgs.NativeSecularRegisterDefectFinite

theorem strict_swap (a b c d : Int) (h1 : b<a) (h2 : d<c) : 0 < (a-b)*(c-d) :=
  Int.mul_pos (by omega) (by omega)

theorem strict_swap_identity (a b c d : Int) : (a-b)*(c-d)=a*c+b*d-(a*d+b*c) := by
  simp [Int.sub_mul, Int.mul_sub]
  omega

theorem forced_coefficient_index (P D : Nat) (h : D<P-1) : 1≤D+1 ∧ D+1<P := by omega

theorem defect_rank_bound (N P r D : Nat) (h : N=P*r+D) (hD : P-1≤D) :
  P*r≤N-(P-1) := by omega

theorem joint_defect (D P Q : Nat) (hP : P-1≤D) (hQ : Q-1≤D) : max (P-1) (Q-1)≤D :=
  by omega

end Bgs.NativeSecularRegisterDefectFinite
#print axioms Bgs.NativeSecularRegisterDefectFinite.strict_swap
#print axioms Bgs.NativeSecularRegisterDefectFinite.strict_swap_identity
#print axioms Bgs.NativeSecularRegisterDefectFinite.forced_coefficient_index
#print axioms Bgs.NativeSecularRegisterDefectFinite.defect_rank_bound
#print axioms Bgs.NativeSecularRegisterDefectFinite.joint_defect
