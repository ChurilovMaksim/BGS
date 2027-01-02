import Std.Tactic

-- Unit-modulus multiplication is norm-preserving in finite real coordinates.
theorem unit_phase_norm (a b x y : Int) (h : a*a+b*b=1) :
    (a*x-b*y)*(a*x-b*y)+(a*y+b*x)*(a*y+b*x)=x*x+y*y := by
  calc
    _ = (a*a+b*b)*(x*x+y*y) := by grind
    _ = x*x+y*y := by rw [h]; omega

-- Rank-one exceptional direction vanishes on its orthogonal complement.
theorem negative_ordinary_form (overlap diag : Int) (h : overlap=0) :
    overlap*overlap-diag = -diag := by grind

theorem dimension_codim_one (m d : Nat) (h : d+1≥m) : d≥m-1 := by omega

#print axioms unit_phase_norm
#print axioms negative_ordinary_form
#print axioms dimension_codim_one
