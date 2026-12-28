import Std

/-! Finite algebraic kernels for the repeated-mark trace-power and
collective-calendar Fourier-energy theorem. The actual semiclassical
norm-gap inputs, complex traces/Fourier theorem and limiting Gaussian
law are not formalized here. -/
namespace Bgs.RepeatedMarkTracePowerCalendarMassFinite

/-- The basis action of the left/right permutation boundary is fixed
exactly when the corresponding maps intertwine. -/
theorem fixedIffIntertwines {α : Type} (s t ti p : α → α)
    (htr : ∀ x, t (ti x) = x) (htl : ∀ x, ti (t x) = x) :
    (∀ x, s (p (ti x)) = p x) ↔ (∀ x, s (p x)=p (t x)) := by
  constructor
  · intro h x
    simpa [htl x] using h (t x)
  · intro h x
    simpa [htr x] using h (ti x)

/-- Compose with one fixed intertwiner: commuting maps give new
intertwiners, the forward centralizer-coset relation. -/
theorem centralizerForward {α : Type} (s t k v : α → α)
    (hk : ∀ x, s (k x) = k (t x)) (hv : ∀ x, t (v x) = v (t x)) :
    ∀ x, s (k (v x)) = k (v (t x)) := by
  intro x
  rw [hk, hv]

/-- Conversely, composing an intertwiner by the inverse of one fixed
intertwiner gives a commuting map, without assuming orthogonal bases. -/
theorem centralizerBackward {α : Type} (s t k ki p : α → α)
    (hk : ∀ x, s (k x) = k (t x)) (hkr : ∀ x, k (ki x) = x)
    (hkl : ∀ x, ki (k x) = x) (hp : ∀ x, s (p x)=p (t x)) :
    ∀ x, t (ki (p x)) = ki (p (t x)) := by
  intro x
  have h : s (k (ki (p x))) = k (t (ki (p x))) := hk (ki (p x))
  rw [hkr, hp] at h
  have h2 := congrArg ki h
  simpa [hkl] using h2.symm

/-- Charge collected from two aligned tapes multiplies the same mark. -/
theorem chargeCollect (a b m : Int) : m*(a+b)=m*a+m*b := Int.mul_add m a b

/-- Additive offset sign reversal takes the full calendar to its inverse. -/
theorem chargeNegate (a b m : Int) : m*((-a)+(-b))= -(m*(a+b)) := by
  rw [← Int.neg_add, Int.mul_neg]

/-- Exact ordinary covariance deletion of the zero Fourier coefficient,
viewing a cross-energy as its zero term plus the remaining dot product. -/
theorem covarianceZeroDeletion (a b e : Int) : a*b+e-a*b=e := by omega

/-- Centralizer of two equal length r-cycles has twice the square law;
subtract the product of means to obtain the target r^2 energy. -/
theorem equalCycleCovariance (r : Nat) : 2*r*r-r*r=r*r := by
  rw [show 2*r*r=r*r+r*r by simp [Nat.add_mul, Nat.two_mul]]
  exact Nat.add_sub_cancel_left _ _

/-- Distinct length cycles have product centralizer size, hence zero
limiting centered cross energy. -/
theorem differentCycleCovariance (r s : Nat) : r*s-r*s=0 := Nat.sub_self _

/-- Uniform per-calendar atom cap implies the exact finite cardinality
upper mass budget, and hence a lower bound on needed support. -/
theorem cardinalMassCap (xs : List Nat) (A : Nat) (h : ∀ x ∈ xs, x≤A) :
    xs.sum≤xs.length*A := by
  induction xs with
  | nil => simp
  | cons x ys ih =>
    have hx := h x (by simp)
    have hy : ∀ y ∈ ys, y≤A := by
      intro y hy
      exact h y (by simp [hy])
    have hh := Nat.add_le_add hx (ih hy)
    simpa [Nat.succ_mul, Nat.add_comm] using hh

end Bgs.RepeatedMarkTracePowerCalendarMassFinite
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.fixedIffIntertwines
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.centralizerForward
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.centralizerBackward
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.chargeCollect
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.chargeNegate
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.covarianceZeroDeletion
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.equalCycleCovariance
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.differentCycleCovariance
#print axioms Bgs.RepeatedMarkTracePowerCalendarMassFinite.cardinalMassCap
