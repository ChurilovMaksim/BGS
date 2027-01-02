import Std.Tactic
theorem split_seam_delta (x y h0 hd : Int) :
  (y+hd)-(x+h0)=(y-x)+hd-h0 := by grind
theorem split_exact_inverse (x y h0 hd : Int) :
  (x+h0)-h0=x ∧ (y+hd)-hd=y := by grind
theorem shifted_clock_inverse (m n a b : Int) :
  (m+b-a)-b+a=m ∧ (n+a-b)+b-a=n := by grind
#print axioms split_seam_delta
#print axioms split_exact_inverse
#print axioms shifted_clock_inverse
