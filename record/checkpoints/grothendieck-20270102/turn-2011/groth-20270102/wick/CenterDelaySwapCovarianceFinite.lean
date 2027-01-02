import Std
/-! Scalar compression and parity identities only, not a native graph formalization. -/
theorem positive_overlap_square_split (t : Rat) : t*(1-t)=t-t*t := by grind
theorem parity_weight_total (g : Rat) : (1+g)/2+(1-g)/2=1 := by grind
theorem parity_weight_difference (g : Rat) : (1+g)/2-(1-g)/2=g := by grind
theorem parity_covariance_floor_square (g : Rat) :
    ((1+g)/2)*((1-g)/2)=(1-g*g)/4 := by grind
theorem normalized_swap_overlap (n a b : Rat) (hn:n≠0) (ha:a≠0) :
    (n*b/a)/n=b/a := by grind
#print axioms positive_overlap_square_split
#print axioms parity_weight_total
#print axioms parity_weight_difference
#print axioms parity_covariance_floor_square
#print axioms normalized_swap_overlap
