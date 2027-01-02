import Std.Tactic

theorem rank_two_discriminant (a b t : Int) :
 (a+b-t)*(a+b-t)+4*t*b = (a-b-t)*(a-b-t)+4*a*b := by grind

theorem rank_two_mass_trace (a b t p q : Int) (h : p+q=a+b-t) :
 1+t-a-b+p=1-q := by omega

theorem rank_two_characteristic (a b t x : Int) :
 (x-a+t)*(x-b)-a*b = x*x-(a+b-t)*x-t*b := by grind
#print axioms rank_two_discriminant
#print axioms rank_two_mass_trace
#print axioms rank_two_characteristic
