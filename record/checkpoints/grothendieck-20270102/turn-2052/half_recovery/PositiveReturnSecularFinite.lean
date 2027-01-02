import Std
-- Two exact boundary differences telescope.
theorem entryTelescopeThree (a b c d : Int) : (a-b)+(b-c)+(c-d)=a-d := by grind
-- Relative broad aperture overlap expansion, scalar finite component.
theorem overlapExpansion (a x y : Int) : (a+x)*(a+y)=a*a+a*x+a*y+x*y := by grind
-- Numerator of geometric kernel product after conjugate powers z,z^-1.
theorem geometricBoundary (z zi : Int) (h : z*zi=1) : (1-z)*(zi-1)=z+zi-2 := by grind
-- BCH quadratic commutator scalar normalization check after clearing 2.
theorem boundaryDifference (H D : Int) : H*(H+D)-(H+D)*H=H*D-D*H := by grind
#print axioms entryTelescopeThree
#print axioms overlapExpansion
#print axioms geometricBoundary
#print axioms boundaryDifference
