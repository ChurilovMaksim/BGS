import Std
/-! Scoped finite kernels for the complete-displacement phase result.
These check the algebraic rebasing, weighted norm and coupling bounds;
analytic W6 Fourier caps, Haar smoothing and entropy estimates remain
outside the narrow certificate. -/
namespace Bgs.NativeEqualClockCompleteDisplacementPhaseFinite

/-- Rerooting offsets on an additive integer model is invertible when
the new offset of the old root is retained. -/
theorem rebaseInversion (oldRoot newRoot third : Int) :
    oldRoot-newRoot = -(newRoot-oldRoot) ∧
    (third-newRoot)-(oldRoot-newRoot)=third-oldRoot := by omega

/-- Removing every same-orbit collision via a positive pair budget. -/
theorem distinctMassLower (total removed pairBudget count retained : Nat)
    (h : total=removed+retained) (hr : removed≤count*pairBudget) :
    total≤retained+count*pairBudget := by omega

/-- Fourier product energy upper bound after one factor is bounded. -/
theorem weightedTerm (fourierSq capSq otherEnergy : Nat)
    (h : fourierSq≤capSq) :
    fourierSq*otherEnergy≤capSq*otherEnergy :=
    Nat.mul_le_mul_right otherEnergy h

/-- A nonnegative array bounded by B has squared energy at most B
times its mass; pointwise arithmetic kernel. -/
theorem squareMass (a B : Nat) (h : a≤B) : a*a≤B*a :=
    Nat.mul_le_mul_right a h

/-- Positive union bound and norm-triangle budget, arithmetic scale. -/
theorem unionBudget (xs : List Nat) (bound : Nat)
    (h : ∀ a∈xs,a≤bound) : xs.sum≤xs.length*bound := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as,x≤bound := by intro x hx; exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.sum_cons,List.length_cons,Nat.add_mul]
    omega

/-- The box comparison pays the smoothed TV twice and only one
jitter/collar budget, with no factor for the number of bins. -/
theorem gridCoupling (hardVsUniform hardVsSoft softVsUniform
    mismatch jitter collar smooth : Nat)
    (h1 : hardVsUniform≤hardVsSoft+softVsUniform)
    (h2 : hardVsSoft≤mismatch) (h3 : softVsUniform≤smooth)
    (h4 : mismatch≤jitter+collar+smooth) :
    hardVsUniform≤2*smooth+jitter+collar := by omega

/-- Conditional zero-mass fibers may safely be ignored. -/
theorem nullFiber (W amp : Nat) (h : amp≤W) (hz : W=0) :
    amp=0 := by omega

end Bgs.NativeEqualClockCompleteDisplacementPhaseFinite
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.rebaseInversion
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.distinctMassLower
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.weightedTerm
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.squareMass
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.unionBudget
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.gridCoupling
#print axioms Bgs.NativeEqualClockCompleteDisplacementPhaseFinite.nullFiber
