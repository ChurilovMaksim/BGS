import Lean

/-! Exact finite shift algebra and cutoff square identity only.
No angular Egorov asymptotic or probability statement is formalized. -/
namespace Bgs.NativeOrderZeroSublinearChordFinite

/-- Two ordered compositions factor into two controlled differences;
subtracting the raw generators separately would lose the cancellation. -/
theorem commutatorDifference (c cs a ashift : Rat) :
    c*ashift-a*cs=c*(ashift-a)+a*(c-cs) := by grind

/-- The order-zero symbol's square can be compared after finite shift
without introducing a large generator factor. -/
theorem squareDifference (x y : Rat) :
    x*x-y*y=(x-y)*(x+y) := by grind

/-- For coefficient product in adjoint composition, both short differences
are retained. -/
theorem shiftedProduct (a b c d : Rat) :
    a*b-c*d=(a-c)*b+c*(b-d) := by grind

end Bgs.NativeOrderZeroSublinearChordFinite
