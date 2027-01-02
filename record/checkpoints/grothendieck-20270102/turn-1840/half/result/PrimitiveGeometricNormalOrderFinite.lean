import Std
-- Three distinct orbit labels, full ordered cubic minus every equality block.
theorem triplePartition (x y z u v w a b c : Int) :
  (x+y+z)*(u+v+w)*(a+b+c)
    - (x*u+y*v+z*w)*(a+b+c)
    - (x*a+y*b+z*c)*(u+v+w)
    - (u*a+v*b+w*c)*(x+y+z)
    + 2*(x*u*a+y*v*b+z*w*c)
  = x*v*c+x*w*b+y*u*c+y*w*a+z*u*b+z*v*a := by
  grind
#print axioms triplePartition
-- Pair contraction is unchanged by designating one upper singleton short.
theorem shortContraction (d a b : Int) : 2*d*a+2*d*b=2*d*(a+b) := by grind
#print axioms shortContraction
