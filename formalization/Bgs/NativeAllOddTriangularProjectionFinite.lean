import Mathlib.Tactic

namespace Bgs.AllOddTriangularProjection
/-- The four signed interior row weights sum to one. -/
theorem fullRow (x y : ℤ) : x*y-(x+1)*y-x*(y+1)+(x+1)*(y+1)=1 := by ring
/-- Three terminal entries have exactly the deficit of the final product. -/
theorem terminalRow (x y : ℤ) : x*y-(x+1)*y-x*(y+1)=1-(x+1)*(y+1) := by ring
/-- Reindexing reflected labels is independent of primality or dimension parity. -/
theorem reflectedFirst (N r s n a b : ℤ) :
  N-r-n-a=s+(N-r-s-n-a-b)+b := by ring
theorem reflectedSecond (N r s n a b : ℤ) :
  N-s-n-b=r+(N-r-s-n-a-b)+a := by ring
#print axioms fullRow
#print axioms terminalRow
#print axioms reflectedFirst
#print axioms reflectedSecond
end Bgs.AllOddTriangularProjection
