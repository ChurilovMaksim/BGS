import Lean

/-! Finite algebraic kernels for the projected matched single positive ratio.
The triangular all-coefficient identity, native pressure, Haar and weak-law
limits are not formalized. -/
namespace Bgs.NativeProjectedPositiveRatioFinite

/-- Geometric finite reference sum. -/
def geom (z : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => geom z n + z^n

theorem finiteGeom (z : Rat) (n : Nat) :
    (1-z)*geom z n=1-z^n := by
  induction n with
  | zero => simp [geom] <;> grind
  | succ n ih =>
    simp [geom, Rat.pow_succ]
    grind

/-- A missing upper seam in a signed reference row is restored by
the reflected constant or by the next row. -/
theorem fourSignSeam (u v w : Rat) :
    u - v - w + (v+w-u) = 0 := by grind

/-- Reflected numerator powers differ from originals by the same increment. -/
theorem reflectedPower (N r s : Nat) (h : r+s≤N) :
    N-s = r+(N-r-s) ∧ N-r=s+(N-r-s) := by omega

/-- Reference prefactor under A,C variables. -/
theorem ratioPrefactor (A T C : Rat) (h : C=A*T) :
    A*A*(1-T)*(1-T)=(A-C)*(A-C) := by grind

/-- Exact ordinary hook recurrence simplification. -/
theorem hookTwoTerm (A C x : Rat) :
    (A-C)*(A-C)*x - (A-C)*A*x = -(A-C)*C*x := by grind

#print axioms finiteGeom
#print axioms fourSignSeam
#print axioms reflectedPower
#print axioms ratioPrefactor
#print axioms hookTwoTerm
end Bgs.NativeProjectedPositiveRatioFinite
