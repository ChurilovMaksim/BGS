import Lean

/-! Finite scalar kernels for TRACE-2033. These lemmas do not assert the
native trace estimates, probabilistic frame theorem, or BGS universality. -/
namespace Bgs.NativePolylogCrossBlockSpectrumFinite

/-- The overlap of the two four-phase pairings is counted only once. -/
theorem pairing_overlap (square diagonal offdiag : Rat)
    (split : square = diagonal + offdiag) :
    diagonal + 2*offdiag = 2*square-diagonal := by grind

/-- Cut a tail at 1/4: its second-moment contribution is at least 3/16,
and its squared contribution is bounded by the fourth moment times mass. -/
theorem small_ball_floor (tail p : Rat)
    (h : (3:Rat)/16 ≤ tail) (cs : tail*tail ≤ 3*p) :
    (1:Rat)/100 < p := by
  have h0 : 0 ≤ tail := by grind
  have hs := Rat.mul_le_mul_of_nonneg_right h h0
  have hb := Rat.mul_le_mul_of_nonneg_left h (show (0:Rat) ≤ 3/16 by grind)
  grind

/-- Averaging each sign on two optimizing indices: there are only two
possible orderings of the original linear evaluations. -/
theorem sign_contraction (a b f g x y L C : Rat)
    (h : f-g ≤ L*(x-y) ∨ f-g ≤ L*(y-x))
    (huv : a+b+L*x-L*y ≤ C) (hvu : a+b+L*y-L*x ≤ C) :
    a+b+f-g ≤ C := by grind

/-- The indicator-free ramp transfers a uniform empirical lower bound to
positive covariance without an upper bound or a net on the full sphere. -/
theorem ramp_to_lower (p mass square : Rat)
    (hp : p ≤ mass) (h : mass ≤ 64*square) : p ≤ 64*square := by grind

end Bgs.NativePolylogCrossBlockSpectrumFinite

#print axioms Bgs.NativePolylogCrossBlockSpectrumFinite.pairing_overlap
#print axioms Bgs.NativePolylogCrossBlockSpectrumFinite.small_ball_floor
#print axioms Bgs.NativePolylogCrossBlockSpectrumFinite.sign_contraction
#print axioms Bgs.NativePolylogCrossBlockSpectrumFinite.ramp_to_lower
