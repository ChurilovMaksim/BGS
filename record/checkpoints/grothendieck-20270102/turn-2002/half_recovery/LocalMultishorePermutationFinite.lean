import Std
-- Additive scalar cocycle for two consecutive chart permutations.
theorem potentialCocycle (a b c : Int) : (b-a)+(c-b)=c-a := by grind
-- Gauge cocycle has the opposite sign convention, also telescoping.
theorem gaugeCocycle (a b c : Int) : (a-b)+(b-c)=a-c := by grind
-- Rank-one three-shore column permutation identity in a commutative scalar test.
theorem threeShoreCycle (a b c d e f : Int) : (a*e)*(b*f)*(c*d) = (a*b*c)*(d*e*f) := by grind
#print axioms potentialCocycle
#print axioms gaugeCocycle
#print axioms threeShoreCycle
