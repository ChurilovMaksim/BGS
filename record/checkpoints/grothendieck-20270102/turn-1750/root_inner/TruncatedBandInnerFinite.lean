import Std.Tactic

-- Scalar squared chord identity with unit points, cleared real coordinates.
theorem chord_square (x y u v : Int) (h1 : x*x+y*y=1) (h2 : u*u+v*v=1) :
    (x-u)*(x-u)+(y-v)*(y-v)=2-2*(x*u+y*v) := by
  grind

-- Norm square of a normalized inner product minus one, given unit norm and real mean.
theorem normalized_inner_difference (norm mean : Int) (h : norm=1) :
    norm+1-2*mean=2*(1-mean) := by omega

-- Finite good/bad matching bookkeeping.
theorem matching_split (n good bad : Int) (h : good+bad=n) :
    n-bad=good := by omega

#print axioms chord_square
#print axioms normalized_inner_difference
#print axioms matching_split
