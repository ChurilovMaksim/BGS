import Lean

/-! Finite algebraic checks, not the analytic Fourier or PV argument. -/
namespace Bgs.GaugeFreeCompactLowFinite

theorem poleExpansion (z u v a b : Rat) (ha : z-a ≠ 0) (hb : z-b ≠ 0) :
    (z-u)*(z-v)/((z-a)*(z-b))-1
      = -(u-a)/(z-a)-(v-b)/(z-b)+(u-a)*(v-b)/((z-a)*(z-b)) := by grind

theorem twoPoles (z a b : Rat) (ha : z-a ≠ 0) (hb : z-b ≠ 0) (hc : a-b ≠ 0) :
    1/((z-a)*(z-b)) = (1/(z-a)-1/(z-b))/(a-b) := by grind

theorem exteriorClockSum (N M n i : Nat) (hu : i+M ≥ N) (hl : i<n) :
    M+n≥N+1 := by omega

theorem largestClock (N M n i : Nat) (hu : i+M ≥ N) (hl : i<n) (hm : M>n) :
    2*M>N := by omega

theorem symmetricShift (x y p q : Rat) :
    (x*p-y*q)+(x*q-y*p) = (x-y)*(p+q) := by grind

#print axioms poleExpansion
#print axioms twoPoles
#print axioms exteriorClockSum
#print axioms largestClock
#print axioms symmetricShift
end Bgs.GaugeFreeCompactLowFinite
