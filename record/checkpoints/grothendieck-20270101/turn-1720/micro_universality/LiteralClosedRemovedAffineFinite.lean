import Std
/-! Exact finite affine closure identities only, not weighted Wiener argument. -/
theorem removed_closure_numerator (x z Ld LD Lm C : Rat)
    (hLm : Lm=Ld*LD)
    (hx : (1-Lm)*x=LD*(1-Ld)*z+C) :
    (1-Lm)*(x-z)=(LD-1)*z+C := by grind

theorem retained_end_closure (x z y Ld LD : Rat)
    (hy : y=Ld*x+(1-Ld)*z)
    (hx : (1-Ld*LD)*x=LD*(1-Ld)*z) :
    (1-Ld*LD)*y=(1-Ld)*z := by grind

theorem integer_late_carrier (a b n k : Int)
    (h : a=b+n) : k*a-k*b=k*n := by grind

#print axioms removed_closure_numerator
#print axioms retained_end_closure
#print axioms integer_late_carrier
