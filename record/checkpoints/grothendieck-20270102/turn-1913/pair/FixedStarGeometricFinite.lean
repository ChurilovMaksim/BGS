import Std.Tactic
theorem cyclic_three_corners (h21 h12 h11 h22 h32 h13 h33 : Int) :
  (h21+h12-h11-h22)+(h32+h13-h12-h33)
  = (h21-h11)+(h32-h22)+(h13-h33) := by grind
theorem cyclic_four_corners (a b c d e f g h i j : Int) :
  (a+b-c-d)+(e+f-b-g)+(h+i-f-j)=a-c-d+e-g+h+i-j := by grind
theorem star_three_complement (x y z : Int) :
  1-(1-x)*(1-y)*(1-z)=x+y+z-x*y-x*z-y*z+x*y*z := by grind
#print axioms cyclic_three_corners
#print axioms cyclic_four_corners
#print axioms star_three_complement
