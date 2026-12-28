import Std

/-! Finite algebraic kernels for the mixed native/bare affine monitor and
closed gauge Gaussian proof. No formalization of native semiclassical
compactness or distinct-pair invariant rigidity is claimed. -/
namespace Bgs.MixedActualBareGaugeGaussianFinite

/-- The projective scalar of a four-term group commutator cancels. -/
theorem commutatorPhase (a b : Int) : a+b-a-b=0 := by omega

/-- A nonzero charge stripe changes sign after a half-period translation;
the corresponding derivative coefficient doubles, rather than vanishing. -/
theorem stripeSign (a : Rat) (h : a≠0) : -a-a≠0 := by grind

/-- A positive variance times an additive nonnegative charge budget can
vanish only if the budget is zero. -/
theorem varianceBudget (v a b : Rat) (hv : 0<v) (ha : 0≤a) (hb : 0≤b)
    (h : v*(a+b)=0) : a=0 ∧ b=0 := by
  have t := Rat.mul_eq_zero.mp h
  cases t with
  | inl z => grind
  | inr z => grind

/-- Zero charges on all equality classes imply zero total actual charge. -/
theorem allClassCharges (xs : List Int) (h : ∀ x∈xs, x=0) : xs.sum=0 := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha : a=0 := h a (by simp)
    have ht : ∀ x∈as, x=0 := by
      intro x hx
      exact h x (by simp [hx])
    simp [ha,ih ht]

/-- Cleared scalar cancellation: the same gauge scalar in actual and
bare marked words cancels a corrected one-charge trace product. -/
theorem scalarStrip (g y v b m : Rat) (hy : y=g*v) (hb : b=g*m)
    (hg : g*g=1) : y*b=v*m := by grind

/-- Character-count bound after summing constant-rank Fourier terms. -/
theorem conditionalBudget (c n q : Rat) (hc : 0≤c) (h : n≤q) : c*n≤c*q :=
  Rat.mul_le_mul_of_nonneg_left h hc

end Bgs.MixedActualBareGaugeGaussianFinite
#print axioms Bgs.MixedActualBareGaugeGaussianFinite.commutatorPhase
#print axioms Bgs.MixedActualBareGaugeGaussianFinite.stripeSign
#print axioms Bgs.MixedActualBareGaugeGaussianFinite.varianceBudget
#print axioms Bgs.MixedActualBareGaugeGaussianFinite.allClassCharges
#print axioms Bgs.MixedActualBareGaugeGaussianFinite.scalarStrip
#print axioms Bgs.MixedActualBareGaugeGaussianFinite.conditionalBudget
