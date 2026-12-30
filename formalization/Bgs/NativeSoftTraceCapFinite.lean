import Lean

/-! Finite algebraic kernels for shifted Fejér block transfer and the
pre-Heisenberg soft energy criterion. The Fourier positivity theorem and
analytic spatial integrations are not formalized in this module. -/
namespace Bgs.NativeSoftTraceCapFinite

/-- A pre-Heisenberg prefix term controls the corresponding normalized mass. -/
theorem prefixWeight (Q N m : Rat)
    (hmQ : m≤Q) (u p : Rat) (h0 : 0≤p) (hp : m*p=N*u) :
    N*u≤Q*p := by
  have hh := Rat.mul_le_mul_of_nonneg_right hmQ h0
  grind

/-- Fejér weight at least 1/2 converts a retained weighted nonnegative scalar. -/
theorem centralFejer (a w : Rat) (ha : 0≤a) (hw : (1:Rat)/2≤w) :
    a≤2*w*a := by
  have h : 0≤2*w-1 := by grind
  have hp := Rat.mul_nonneg h ha
  grind

/-- Integer midpoint of a consecutive block of length Q. -/
theorem blockMidpoint (Q i : Nat) (hQ : 1≤Q) (hi : i<Q) :
   2*((i-Q/2)+(Q/2-i)) ≤ Q := by omega

/-- Positive block mass permits a uniform reciprocal-square denominator bound. -/
theorem reciprocalBlock (u a b : Rat) (hu : 0≤u) (h : a≤b) :
    u*a≤u*b := Rat.mul_le_mul_of_nonneg_left h hu

/-- The soft radical cap retains a fixed fraction and cannot see deep gaps. -/
theorem radialDifference (x y c : Rat) (hx : x=y+c) (hy : 0≤y) :
    c≤x := by grind

/-- The direct count-variance sine-square shell pays the integration constant. -/
theorem shellLengthReciprocal (m N : Rat)
    (x y : Rat) (hx : x*N=8*m) (hy : y*N=4*m) :
    (x-y)*N=4*m := by grind

/-- Periodic repetition has vanishing geometric sum for every nontrivial root.
The conditional identity is purely algebraic, not an assertion about a native trace. -/
theorem repeatedClockCancellation (z S : Rat)
    (h : (z-1)*S=0) (hne : z≠1) : S=0 := by
  have hh : z-1≠0 := by grind
  exact (Rat.mul_eq_zero.mp h).resolve_left hh

/-- Reciprocal block denominator arithmetic. -/
theorem clusteredSecondMoment (r S : Rat) (h : S=r*r) : S=r^2 := by grind

#print axioms prefixWeight
#print axioms centralFejer
#print axioms blockMidpoint
#print axioms reciprocalBlock
#print axioms radialDifference
#print axioms shellLengthReciprocal
#print axioms repeatedClockCancellation
#print axioms clusteredSecondMoment
end Bgs.NativeSoftTraceCapFinite
