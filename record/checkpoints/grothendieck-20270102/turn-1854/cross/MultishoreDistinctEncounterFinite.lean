import Std.Tactic

theorem three_equal_blocks_all_distinct (x y z : Bool) :
 ((!(x || y || z)) = true) ↔ (x = false ∧ y = false ∧ z = false) := by
 cases x <;> cases y <;> cases z <;> decide

theorem three_orbit_Mobius (a b c t : Int) :
 1-a-b-c+2*t = 1-(a+b+c)+2*t := by grind

theorem rooted_multiplicity_three (m b : Int) :
 m*m*(m*b) = (m*m*m)*b := by grind

theorem signed_witness_telescope_three (x y z : Int) :
 1-(1-x)*(1-y)*(1-z)=x+(1-x)*y+(1-x)*(1-y)*z := by grind

#print axioms three_equal_blocks_all_distinct
#print axioms three_orbit_Mobius
#print axioms rooted_multiplicity_three
#print axioms signed_witness_telescope_three
