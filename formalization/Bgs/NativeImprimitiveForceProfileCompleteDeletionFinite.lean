import Lean

/-! Finite algebraic kernels only: linear force-difference relation,
translation of affine difference fibres, and exact signed indicator
union. No asymptotic Ward, projector gap or character theorem is
formalized in this file. -/
namespace Bgs.NativeImprimitiveForceProfileCompleteDeletionFinite

def force (a b c : Int) : Int := 6*b-a-c

/-- The cyclic bare force map is additive in the displacement word. -/
theorem forceDifference (a b c d e f : Int) :
    force (a-d) (b-e) (c-f) = force a b c - force d e f := by
  simp [force]
  omega

/-- Equality of two time-translated forces is equivalent to zero force
of their difference, component by component. -/
theorem sameForceIffZero (a b c d e f : Int) :
    force a b c = force d e f ↔ force (a-d) (b-e) (c-f)=0 := by
  rw [forceDifference]
  omega

/-- Two points in an affine time-difference fibre differ by a point in
the zero-difference fibre. -/
theorem affineFibreDifference (a b c d h : Int)
    (ha : a-b=h) (hb : c-d=h) : (a-c)=(b-d) := by omega

/-- Translation of a zero-difference point into an affine fibre. -/
theorem affineFibreTranslate (a b c d h : Int)
    (ha : a-b=h) (hc : c=d) : (a+c)-(b+d)=h := by omega

/-- Signed exact inclusion-exclusion for two events with 0/1 indicators;
weights may be arbitrary rational numbers, not assumed positive. -/
theorem signedUnion (x y : Bool) (w : Rat) :
    w*(if x || y then 1 else 0) =
      w*(if x then 1 else 0)+w*(if y then 1 else 0)-w*(if x && y then 1 else 0) := by
  cases x <;> cases y <;> simp <;> grind

end Bgs.NativeImprimitiveForceProfileCompleteDeletionFinite
