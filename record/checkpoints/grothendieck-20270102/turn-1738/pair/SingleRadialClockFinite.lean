import Std.Tactic

-- The two vertical half-plane factor denominators coincide.
theorem common_vertical_denominator (a z : Int) :
  1-a*(a*a*z)=1-(a*a)*(a*z) := by grind

-- The squared numerator of the conductance symmetrization is invariant
-- under exchange of sender and receiver.
theorem symmetric_gap_energy (w a b : Int) :
  w*(a-b)*(a-b)=w*(b-a)*(b-a) := by grind

-- Triple-angle hyperbolic polynomial identity, clearing the first sinh.
theorem sinh_triple_factor (s c : Int) (h : c*c-s*s=1) :
  3*s*c*c+s*s*s=s*(3+4*s*s) := by grind

#print axioms common_vertical_denominator
#print axioms symmetric_gap_energy
#print axioms sinh_triple_factor
