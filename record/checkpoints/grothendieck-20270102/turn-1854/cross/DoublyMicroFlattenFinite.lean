import Std.Tactic

theorem netzero_reorder (q d e p : Int) (h : q+d+p+e=0) :
 p= -q-d-e := by omega

theorem scalar_centering_exact (x y r s : Int) :
 x*y = (x-r)*(y-s)+r*(y-s)+s*(x-r)+r*s := by grind

theorem scalar_opposite_square (a b : Int) :
 a*a*(-b) * (a*a*(-b))=a*a*a*a*b*b := by grind

#print axioms netzero_reorder
#print axioms scalar_centering_exact
#print axioms scalar_opposite_square
