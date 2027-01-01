import Std

/-! Scoped finite algebra for the soft-return determinant and rank-one positive-real transfer.
The operator contraction, analytic Hardy inequality and physical Gaussian singular-tail estimates
are proved in the mathematical source, not claimed formalized here. -/

theorem soft_defect_factor (e q : Rat) (h : q = 1-e) :
    1-q*q = e*(2-e) := by grind

theorem soft_return_split (e q z a : Rat) (h : q = 1-e) :
    (1-z*q*a)-z*e*a = 1-z*a := by grind

theorem soft_rank_one_determinant_numerator (e z a : Rat) :
    1-z*a+e*z*a = 1-z*(1-e)*a := by grind

theorem real_block_positivity_decomposition (a b s q : Rat) :
    2*((1+q)*(a*a+b*b)+2*(s+q)*a*b) =
      (1+s)*(a+b)^2+(1-s)*(a-b)^2+2*q*(a+b)^2 := by grind

theorem beam_splitter_offdiag (q d : Rat) :
    -q*d+d*q = 0 := by grind

theorem rank_one_cayley_numerator (e z a : Rat) :
    (1-e/2)*(1-z*a)+(e/2)*(1+z*a) = 1-z*(1-e)*a := by grind

#print axioms soft_defect_factor
#print axioms soft_return_split
#print axioms soft_rank_one_determinant_numerator
#print axioms real_block_positivity_decomposition
#print axioms beam_splitter_offdiag
#print axioms rank_one_cayley_numerator
