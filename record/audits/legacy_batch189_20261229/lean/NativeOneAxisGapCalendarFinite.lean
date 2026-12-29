import Lean

/-! Exact anchor arithmetic, straightening and composite-modulus
calendar kernels. No analytic constant quantum gap is formalized here. -/
namespace Bgs.NativeOneAxisGapCalendarFinite

/-- The selected inverse-cat frequency pairs are unimodular. -/
theorem horizontal_anchor_det : (3:Int)*(-1)-(-4)*1=1 := by decide
theorem vertical_anchor_det : ((-2:Int)*(-1)-3*1) = -1 := by decide

/-- The mean transverse component is removed by a periodic shear,
leaving the desired constant longitudinal field. -/
theorem straighten (a b uprime v : Rat) (h : b*uprime=v-a) :
    a+b*uprime=v := by grind

/-- An odd composite modulus is no obstruction to the final two scalar
marks whose determinant has absolute value two. -/
theorem twice_injective (N h x z : Int) (hN : N=2*h+1)
    (hx : 2*x=N*z) : ∃ q, x=N*q := by
  refine ⟨x-h*z,?_⟩
  grind

/-- The same for determinant four, by two exact odd-modulus lifts. -/
theorem four_injective (N h x z : Int) (hN : N=2*h+1)
    (hx : 4*x=N*z) : ∃ q, x=N*q := by
  have h2 : 2*(2*x)=N*z := by grind
  obtain ⟨q,hq⟩ := twice_injective N h (2*x) z hN h2
  exact twice_injective N h x q hN hq

/-- Once a previous interval endpoint fixes its displacement, the
zero transformed second coordinate and odd-unit final scalar pair
force the first difference to vanish modulo the same odd modulus. -/
theorem final_scalar_pair (N h x y z u : Int) (ho : N=2*h+1)
    (hx : 2*x=N*z) (hy : 3*x+y=N*u) :
    ∃ a b, x=N*a ∧ y=N*b := by
  obtain ⟨q,hq⟩ := twice_injective N h x z ho hx
  refine ⟨q,u-3*q,hq,?_⟩
  grind

end Bgs.NativeOneAxisGapCalendarFinite
#print axioms Bgs.NativeOneAxisGapCalendarFinite.horizontal_anchor_det
#print axioms Bgs.NativeOneAxisGapCalendarFinite.vertical_anchor_det
#print axioms Bgs.NativeOneAxisGapCalendarFinite.straighten
#print axioms Bgs.NativeOneAxisGapCalendarFinite.four_injective
#print axioms Bgs.NativeOneAxisGapCalendarFinite.final_scalar_pair
