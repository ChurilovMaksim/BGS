import Std

/-! Exact integer identities used by the abstract centered-beam countermodel.
The arithmetic rotation discrepancy and channel/fiber arguments are separate. -/
namespace Bgs.CenteredBeamBoundary

theorem dual_additive_carrier (s t f g q : Int) (h : t = f+g) :
    (s*t)%q = (s*f+s*g)%q := by
  rw [h,Int.mul_add]

theorem reversed_label (f g : Int) : (-f)+(-g) = -(f+g) := by omega

def numbers (n : Nat) : Bool :=
  let ids := List.range n
  ids.all (fun k => ids.all (fun z =>
    let k' := (4*k+3*z)%n
    k' < n && ((4*k+3*z+n)%n == k')))

theorem nines_central_integer_carriers : numbers 9 = true := by decide
theorem fives_central_integer_carriers : numbers 5 = true := by decide

end Bgs.CenteredBeamBoundary
#print axioms Bgs.CenteredBeamBoundary.dual_additive_carrier
#print axioms Bgs.CenteredBeamBoundary.reversed_label
#print axioms Bgs.CenteredBeamBoundary.nines_central_integer_carriers
#print axioms Bgs.CenteredBeamBoundary.fives_central_integer_carriers
