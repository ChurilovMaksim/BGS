import Std
/-! Finite support counting and positive normalization kernels only. -/
namespace Bgs.NativeAdjointPositiveDictionaryFinite

theorem distinct_adjoint_count (N O D : Nat) (hO : O=N*(N-1)) (hD : D=O+1) : D=N*(N-1)+1 := by omega

theorem sparse_filter_lower (q D : Nat) (h : ¬ q<D) : D≤q := by omega

theorem joint_bound (A B D q : Nat) (hD : D=1+A+B) (hq : D≤q) : 1+A+B≤q := by omega

theorem affine_support_sum (x y a b : Int) (h : a+b=0) : (x+a)+(y+b)=x+y := by omega

theorem affine_zero_weight (x a : Int) (h : x+a=0) : x+a=0 := h
end Bgs.NativeAdjointPositiveDictionaryFinite
#print axioms Bgs.NativeAdjointPositiveDictionaryFinite.distinct_adjoint_count
#print axioms Bgs.NativeAdjointPositiveDictionaryFinite.sparse_filter_lower
#print axioms Bgs.NativeAdjointPositiveDictionaryFinite.joint_bound
#print axioms Bgs.NativeAdjointPositiveDictionaryFinite.affine_support_sum
#print axioms Bgs.NativeAdjointPositiveDictionaryFinite.affine_zero_weight
