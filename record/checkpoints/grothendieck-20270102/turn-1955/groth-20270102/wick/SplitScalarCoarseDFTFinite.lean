import Std
/-! Exact scalar clock/normalization identities only. Native spectral estimates analytic. -/
theorem split_clock_conjugate (m M : Int) :
    M-(M-m)=m := by omega
theorem force_diagonal_count (M N : Int) :
    (M-1)-2*(N-1)+(N-1)=M-N := by omega
theorem split_geometric_numerator (x y z : Rat) :
    (x-y)*z+(y-x)*z=0 := by grind
theorem DFT_alias_clock (m j M : Int) :
    m+j*M-(j+1)*M=m-M := by grind
#print axioms split_clock_conjugate
#print axioms force_diagonal_count
#print axioms split_geometric_numerator
#print axioms DFT_alias_clock
