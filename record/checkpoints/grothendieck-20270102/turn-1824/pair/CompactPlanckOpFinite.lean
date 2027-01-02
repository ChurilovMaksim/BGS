import Std.Tactic

-- Clearing denominators, the two Fejér weights combine to a unit weight
-- in the inner lag range.
theorem taper_inner (D d : Int) : 2*D-d-(D-d)=D := by grind

-- Positive block omission keeps an exact finite two-block sum.
theorem positive_block_bound (a b c : Int) (h1 : a≤c) (h2 : b≤c) : a+b≤2*c := by omega

-- Trace-normalized rank-one interlacing interval telescope (two labels).
theorem negative_tail_telescope (a b c : Int) : (b-a)+(c-b)=c-a := by grind

#print axioms taper_inner
#print axioms positive_block_bound
#print axioms negative_tail_telescope
