import Lean

/-! Scoped finite graph-pruning and equality-algebra kernels. No native trace,
character Parseval, asymptotic W6 or all-eigenvalue theorem is formalized. -/
namespace Bgs.NativeSparseForestAllOrderFinite

theorem cauchyTwo (a b c d : Rat) : (a*c+b*d)^2 ≤ (a*a+b*b)*(c*c+d*d) := by
  have hs : 0 ≤ (a*d-b*c)*(a*d-b*c) := by
    by_cases h1 : 0 ≤ a*d-b*c
    · exact Rat.mul_nonneg h1 h1
    · have h3 := Rat.mul_nonneg (show 0 ≤ -(a*d-b*c) by grind) (show 0 ≤ -(a*d-b*c) by grind)
      grind
  grind

theorem leafDegree (d x y : Rat) (hy : y≤d*x) : y+y≤(d+d)*x := by grind

theorem marginalTwo (a b c d : Rat) : (a+b)+(c+d)=(a+c)+(b+d) := by grind

theorem groupProduct (a b c d : Rat) : (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

theorem signedThreePartition (all eq12 eq13 eq23 eq123 distinct : Rat)
    (h : all=distinct+eq12+eq13+eq23+eq123)
    : distinct=all-eq12-eq13-eq23-eq123 := by grind

theorem inverseThree (all pair12 pair13 pair23 triple dist : Rat)
    (ha : all=dist+pair12+pair13+pair23+triple) :
    all-(pair12+triple)-(pair13+triple)-(pair23+triple)+2*triple=dist := by grind

theorem blockClock (d m n : Rat) (h1 : d≤m) (h2 : 2*d≤n) : 3*d≤m+n := by grind

theorem threeClock (d m n p : Rat) (h1 : d≤m) (h2 : d≤n) (h3 : d≤p) : 3*d≤m+n+p := by grind

end Bgs.NativeSparseForestAllOrderFinite
