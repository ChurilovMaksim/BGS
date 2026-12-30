import Lean
/-! Exact finite kernels for the raw full-length primitive sign; not a formalization of plane Weyl quantization. -/
namespace Bgs.TrueUnmarkedDistinctFullPrimitiveFinite
theorem determinantSplit (a b c d v w : Int) : (a+c)*w-(b+d)*v=(a*w-b*v)+(c*w-d*v) := by grind
theorem characterPerfectScale (k n x y : Int) : n*(k*x-k*y)=k*n*(x-y) := by grind
theorem primitiveSquare (p r : Rat) : (p-r)^2-p^2=r^2-2*p*r := by grind
theorem distinct (a b c : Rat) : (a+b+c)^2-(a^2+b^2+c^2)=2*(a*b+a*c+b*c) := by grind
theorem oddTentNumerator (a : Int) : 4*(4*a+1)^3-(16*(4*a+1)-12)=256*a^3+192*a^2-16*a := by grind
theorem tentweights : 3600+19600+11664+784=35648 := by decide
theorem pellLower : (35648:Rat)/1681*(1-28*(22/7)/10000)^2>208348/10000 := by grind
theorem endpoint : (208348:Rat)/10000-4-1/1000>1683/100 := by grind
theorem vacuumSum : 8*(10:Rat)/11/(1-10/11)^2<1000 := by grind
#print axioms determinantSplit
#print axioms characterPerfectScale
#print axioms primitiveSquare
#print axioms distinct
#print axioms oddTentNumerator
#print axioms tentweights
#print axioms pellLower
#print axioms endpoint
#print axioms vacuumSum
end Bgs.TrueUnmarkedDistinctFullPrimitiveFinite
