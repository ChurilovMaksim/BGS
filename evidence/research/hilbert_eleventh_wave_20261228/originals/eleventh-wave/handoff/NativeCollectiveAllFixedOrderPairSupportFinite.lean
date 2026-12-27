import Std

/-! Finite algebraic kernels only: no formalization of native semiclassical
measures, pair ergodicity or the classical nonconstant stripe. -/
namespace Bgs.NativeCollectiveAllFixedOrderPairSupportFinite

/-- The diagonal covariance expression equals the coefficient-square sum
when all pair cross covariances vanish. -/
theorem pairVariance (a b v c : Int) (h : c=0) :
    a*a*v+b*b*v+2*a*b*c=(a*a+b*b)*v := by
  subst c
  simp [Int.add_mul]

/-- Arbitrary finite many nonnegative diagonal contributions: a zero
variance sum forces each one to be zero. -/
theorem zeroSumTerms (xs : List Nat) (h : xs.sum=0) :
    ∀ x ∈ xs, x=0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp [List.sum_cons] at h
    have ha : a=0 := by omega
    have hs : xs.sum=0 := by omega
    intro x hx
    simp at hx
    rcases hx with hx | hx
    · omega
    · exact ih hs x hx

/-- A positive common variance excludes every nonzero charge square. -/
theorem positiveVariance (v b : Nat) (hv : 0<v) (h : b*b*v=0) : b=0 := by
  rw [Nat.mul_eq_zero] at h
  rcases h with h | h
  · rw [Nat.mul_eq_zero] at h
    omega
  · omega

/-- Two-step squared norm loss is exactly the two discarded squares. -/
theorem twoStepLoss (n n₁ n₂ l₁ l₂ : Nat) (h₁ : n=n₁+l₁)
    (h₂ : n₁=n₂+l₂) : n=n₂+l₁+l₂ := by omega

/-- The actual direct stripe k=(7,-5) has nonzero derivative in v0=(0,1)
under J(a,b)=(-b,a). -/
theorem nativeStripeDerivative : (0 : Int)*5+1*7=7 ∧ (7 : Int)≠0 := by decide

end Bgs.NativeCollectiveAllFixedOrderPairSupportFinite
#print axioms Bgs.NativeCollectiveAllFixedOrderPairSupportFinite.pairVariance
#print axioms Bgs.NativeCollectiveAllFixedOrderPairSupportFinite.zeroSumTerms
#print axioms Bgs.NativeCollectiveAllFixedOrderPairSupportFinite.positiveVariance
#print axioms Bgs.NativeCollectiveAllFixedOrderPairSupportFinite.twoStepLoss
#print axioms Bgs.NativeCollectiveAllFixedOrderPairSupportFinite.nativeStripeDerivative
