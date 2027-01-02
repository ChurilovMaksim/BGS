import Std
/-! Exact scalar normalizations: no native graph, FIO, or asymptotic formalization. -/
theorem tensor_error_split (e : Rat) :
    (1+e)*(1+e)-1=2*e+e*e := by grind
theorem joint_ordinary_weyl_scale (n a : Rat) (hn:n≠0) :
    (n*n)*(n*n)*(a/n^2)^2=a*a := by grind
theorem cross_frame_normalization (n a : Rat) (hn:n≠0) :
    n^4*(a/n^5)=a/n := by grind
theorem ordinary_swap_exponent (m n : Int) : m+n=n+m := by omega
#print axioms tensor_error_split
#print axioms joint_ordinary_weyl_scale
#print axioms cross_frame_normalization
#print axioms ordinary_swap_exponent
