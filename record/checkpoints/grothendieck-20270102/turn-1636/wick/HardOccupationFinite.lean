import Std
/-! Scalar arithmetic gates for block averaging/coefficient trace multiplier only. -/
theorem coefficient_multiplier (m k c : Rat) (h : k ≠ 0) : (m/k*c)*k=m*c := by grind
theorem complete_block_averaging (n t a b : Rat) : n*t*a+b = (n*t)*a+b := by grind
theorem shifted_relative_freq (x y : Rat) : x*(y-1)+x=x*y := by grind
#print axioms coefficient_multiplier
#print axioms complete_block_averaging
#print axioms shifted_relative_freq
