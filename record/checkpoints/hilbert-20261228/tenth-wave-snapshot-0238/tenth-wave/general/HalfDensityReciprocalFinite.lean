import Std
/-! Narrow arithmetic kernels for the half-density decoder and reciprocal
barrier. The Gibbs/pressure, toral stabilizer and Fourier analytic facts
remain the mathematical proof. -/
namespace Bgs.HalfDensityReciprocalFinite

/-- Two ordered cross terms pay twice the nonmaximal probability,
when probabilities have a common denominator and square numerators. -/
theorem max_weight_charge (x y : Nat) (h : x≤y) :
    2*(x*x)≤x*y+y*x := by
  have hp := Nat.mul_le_mul_left x h
  rw [Nat.mul_comm y x]
  omega

/-- If the mass lost outside representatives is small and the complex
decoder error is no more than that mass, then its actual ell1 norm
has at least the claimed fraction of the original total. -/
theorem half_density_mass (total loss err observed e : Int)
    (hl : 2*loss≤e) (he : err≤loss)
    (ht : total-loss-err≤observed) :
    total-e≤observed := by omega

/-- Reverse triangle form used for the reciprocal approximation lower
bound, in a common nonnegative integer unit. -/
theorem reciprocal_barrier (total bound err : Int)
    (h : total≤err+bound) : total-bound≤err := by omega

/-- Partial observed amplitude mass gives the same obstruction after
restriction to a positive raw-mass fraction. -/
theorem restricted_barrier (selected bound err required : Int)
    (hsel : required≤selected) (h : selected≤err+bound) :
    required-bound≤err := by omega

end Bgs.HalfDensityReciprocalFinite
#print axioms Bgs.HalfDensityReciprocalFinite.max_weight_charge
#print axioms Bgs.HalfDensityReciprocalFinite.half_density_mass
#print axioms Bgs.HalfDensityReciprocalFinite.reciprocal_barrier
#print axioms Bgs.HalfDensityReciprocalFinite.restricted_barrier
