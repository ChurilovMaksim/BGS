import Lean

/-! Rational finite kernels for the native two-probe variance note. The
probability, Hilbert-space, native Fejér and Fourier estimates are analytic
arguments in the companion note, not claimed to be formalized here. -/
namespace Bgs.NativeTwoProbeVarianceFinite

/-- The nonnegative entrywise cap yields a square-sum bound. Applies to a
flattened positive Poisson matrix or to its row-sum vector. -/
theorem sumSquaresCap (xs : List Rat) (b : Rat)
    (_hb : 0 ≤ b) (hx : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ b) :
    (xs.map (fun x => x*x)).sum ≤ b*xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := hx a (by simp)
    have ht : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ b := by
      intro x h
      exact hx x (by simp [h])
    have hv := ih ht
    have hsq := Rat.mul_le_mul_of_nonneg_right ha.2 ha.1
    simp [List.map_cons, List.sum_cons]
    grind

/-- Two-state scalar bilinear expansion used before zero mixed covariance. -/
theorem crossCenter (a b c d : Rat) :
    (a+c)*(b+d)-a*b=c*b+a*d+c*d := by grind

/-- Exact expansion of the second moment once each mixed covariance is zero. -/
theorem varianceExpansion (l r q lr lq rq : Rat)
    (hlr : lr = 0) (hlq : lq = 0) (hrq : rq = 0) :
    l+r+q+2*lr+2*lq+2*rq=l+r+q := by grind

/-- The algebraic factor from PSD domination of the canonical kernel's own
energy, rather than an absolute row sum bound on its energy. -/
theorem canonicalVarianceNumerator (e op hs rowCap hsCap : Rat)
    (he : 0 ≤ e) (hop : op ≤ rowCap) (hhs : hs ≤ hsCap) :
    2*op*e+hs ≤ 2*rowCap*e+hsCap := by
  have h := Rat.mul_le_mul_of_nonneg_right hop he
  grind

/-- If the PSD row cap and the squared Hilbert-Schmidt cap are respectively
N²/L and N⁴/L, clearing the positive denominators gives the own-band bound. -/
theorem canonicalCleared (e op hs N q : Rat)
    (he : 0 ≤ e) (hN : 0 ≤ N) (_hq : 0 ≤ q)
    (hop : op ≤ N*N*q) (hhs : hs ≤ N*N*N*N*q) :
    2*op*N*N*e+hs ≤ (N*N*N*N)*q*(2*e+1) := by
  have h1 := Rat.mul_le_mul_of_nonneg_right hop hN
  have h2 := Rat.mul_le_mul_of_nonneg_right h1 hN
  have h3 := Rat.mul_le_mul_of_nonneg_right h2 he
  grind

#print axioms sumSquaresCap
#print axioms crossCenter
#print axioms varianceExpansion
#print axioms canonicalVarianceNumerator
#print axioms canonicalCleared
end Bgs.NativeTwoProbeVarianceFinite
