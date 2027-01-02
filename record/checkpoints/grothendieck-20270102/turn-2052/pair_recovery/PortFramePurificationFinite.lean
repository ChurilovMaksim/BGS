import Std
-- Exact complex squared-distance comparison used in full frame centering.
theorem centeredNormIdentity (x y u v : Int) :
  2*(x*x+y*y+u*u+v*v)-((x-u)*(x-u)+(y-v)*(y-v))
    = (x+u)*(x+u)+(y+v)*(y+v) := by grind
-- Exact rank-one Parseval Gram in a finite real coordinate algebra (two coordinates).
theorem twoCoordinatePortGram (a b c d x y : Int) :
  (a*x)*(c*x)+(a*y)*(c*y)+(b*x)*(d*x)+(b*y)*(d*y)
    = (a*c+b*d)*(x*x+y*y) := by grind
#print axioms centeredNormIdentity
#print axioms twoCoordinatePortGram
