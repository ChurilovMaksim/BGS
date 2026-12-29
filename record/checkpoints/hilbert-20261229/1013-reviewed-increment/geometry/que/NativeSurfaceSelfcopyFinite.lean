import Std
/-! Exact finite normalization and nonnegative diagonal algebra only, not the
microlocal calculus, surface classification or the QUE conclusion. -/
namespace Bgs.NativeSurfaceSelfcopyFinite

theorem pointPurity (p : Rat) (h0 : 0 ≤ p) (h1 : p ≤ 1) : p*p ≤ p := by
  have h := Rat.mul_le_mul_of_nonneg_right h1 h0
  simpa using h

theorem totalPurity (ps : List Rat) (hp : ∀ p ∈ ps, 0 ≤ p ∧ p ≤ 1) :
    (ps.map (fun p => p*p)).sum ≤ ps.sum := by
  induction ps with
  | nil => simp
  | cons a xs hi =>
    have ha := hp a (by simp)
    have h := hi (fun p h => hp p (by simp [h]))
    simp only [List.map_cons,List.sum_cons]
    have hh := pointPurity a ha.1 ha.2
    grind

/-- Cleared denominator: p0*N = purity ≤ one, including pure states. -/
theorem selfCopyCap (p0 purity N : Rat) (h : p0*N=purity) (hp : purity≤1) :
    p0*N ≤ 1 := by rw [h]; exact hp

theorem mixturePair (p q : Rat) : (p+q)^2=p*p+2*p*q+q*q := by grind

theorem extraction (p other : Rat) (hp : 0 ≤ p) (ho : 0 ≤ other)
    (h : p*p+other=0) : p=0 := by
  by_cases hn : p=0
  · exact hn
  · have hp' : 0 < p := by grind
    have hs := Rat.mul_pos hp' hp'
    grind

/-- Each deterministic atom contributes the square of its mass under independent copies. -/
theorem diagonalStep (p : Rat) (ps : List Rat) :
    ((p::ps).map (fun q => q*q)).sum = p*p+(ps.map (fun q => q*q)).sum := by simp

theorem entangledCounterguard (N : Nat) (hn : 2≤N) : 1<N := by omega
end Bgs.NativeSurfaceSelfcopyFinite
#print axioms Bgs.NativeSurfaceSelfcopyFinite.pointPurity
#print axioms Bgs.NativeSurfaceSelfcopyFinite.totalPurity
#print axioms Bgs.NativeSurfaceSelfcopyFinite.selfCopyCap
#print axioms Bgs.NativeSurfaceSelfcopyFinite.mixturePair
#print axioms Bgs.NativeSurfaceSelfcopyFinite.extraction
#print axioms Bgs.NativeSurfaceSelfcopyFinite.diagonalStep
#print axioms Bgs.NativeSurfaceSelfcopyFinite.entangledCounterguard
