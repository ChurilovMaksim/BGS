import Lean

/-! Exact recurrence, critical positivity, cell filling and atom-calibration
algebra of the two-site unmarked inverse theorem. No asymptotic or probability
limit is formalized in this finite kernel. -/
namespace Bgs.NativeNyquistCrystalRigidityFinite

def tri (l z : Int) : Int :=
 if z ≤ -l then 0 else if z ≤ 0 then l+z else if z ≤ l then l-z else 0

theorem triangleSecondDifference (l z : Int) (hl : 0 < l) :
 tri l (z+1) - 2*tri l z + tri l (z-1) =
  (if z = -l then 1 else 0) - (if z = 0 then 2 else 0) +
  (if z = l then 1 else 0) := by
 unfold tri
 split <;> split <;> simp_all <;> grind

theorem repeatedRoot (u0 u1 u2 : Rat)
 (h : u2 - 2*u1 + u0 = 0) : u2-u1=u1-u0 := by grind

theorem harmonicFactor (z c : Rat) :
 (z-1)*(z*z-c*z+1)=z^3-(c+1)*z^2+(c+1)*z-1 := by grind

theorem discardTwoNeighborCells (c x0 x1 x2 xm : Rat)
 (h0 : x0 = 0) (hm : xm = 0) (h1 : 0 ≤ x1) (h2 : 0 ≤ x2)
 (hc : c+1 < 0) (hrec : x2-(c+1)*x1+(c+1)*x0-xm=0) :
 x1=0 ∧ x2=0 := by
 by_cases hx : x1=0
 · grind
 · have hp : 0 < x1 := by grind
   have hneg : 0 < -(c+1) := by grind
   have hprod := Rat.mul_pos hp hneg
   have heq : x1 * -(c+1) = -x2 := by grind
   rw [heq] at hprod
   grind

theorem forceNext (c x0 x1 x2 x3 : Rat)
 (h : x3-(c+1)*x2+(c+1)*x1-x0=0)
 (h0 : x0=0) (h1 : x1=0) (h2 : x2=0) : x3=0 := by grind

theorem forcePrevious (c x0 x1 x2 x3 : Rat)
 (h : x3-(c+1)*x2+(c+1)*x1-x0=0)
 (h1 : x1=0) (h2 : x2=0) (h3 : x3=0) : x0=0 := by grind

theorem normalizedAtomicWeights (a b d : Rat) (hd : d < 1)
 (w0 : a+b=1) (w1 : a+(2*d-1)*b=d) : a=1/2 ∧ b=1/2 := by
 have hp : (d-1)*(2*b-1)=0 := by grind
 have hn : d-1 ≠ 0 := by grind
 have hz : (2*b-1)=0 := by
  rcases Rat.mul_eq_zero.mp hp with hi|hi
  · exact False.elim (hn hi)
  · exact hi
 grind

theorem cellFull (a b : Nat) (ha : a ≤ 1) (hb : b ≤ 1) (hn : a+b=2) :
 a=1 ∧ b=1 := by omega

end Bgs.NativeNyquistCrystalRigidityFinite
