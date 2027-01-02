import Std
example (a b : Int) : (a+b)^2 = a^2+2*a*b+b^2 := by grind
example (a b : Rat) : (a+b)^2 = a^2+2*a*b+b^2 := by grind
example (a : Rat) (ha : a ≠ 0) :
    (a-1)*(a⁻¹-1) = -a*(1-a⁻¹)^2 := by grind
