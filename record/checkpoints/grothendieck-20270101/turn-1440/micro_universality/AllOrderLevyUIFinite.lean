import Std
/-! Bounded rational algebra for pointwise cot jump and real-tail estimates.
    No noninteger powers, level integrals, analytic generator or point-process theorem is formalized. -/
theorem cauchy_two_component_defect (a b s t : Rat) :
    (a*a+b*b)*(s*s+t*t)-(a*s+b*t)*(a*s+b*t)=(a*t-b*s)*(a*t-b*s) := by grind

theorem jump_interval_bounded (x d h : Rat) (hd : d≤h) : x+d≤x+h := by grind

theorem inactive_convex_tail (x d h L : Rat) (hd : d≤h) (hL : x+h≤L) :
    x+d≤L := by grind

theorem moving_characteristic_total_height (h t r : Rat) :
    (h+2*(t-r))+2*r=h+2*t := by grind

#print axioms cauchy_two_component_defect
#print axioms jump_interval_bounded
#print axioms inactive_convex_tail
#print axioms moving_characteristic_total_height
