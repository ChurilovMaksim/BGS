import Mathlib.Tactic

/-! Scalar and finite arithmetic kernels of the rank-one Clark pin theorem.
The transport of eigenvalues, mean ergodic theorem, point-process compactness,
Fredholm inequality, and Hardy-space identities are mathematical proofs in the
companion document. The statements below do not claim to formalize them. -/

namespace Bgs.NativeRankOnePhasePin

/-- K bounds the Lipschitz phase-arc denominator. On an arc of mass d,
squared error is at least M²/4, yielding the hypotheses displayed. -/
theorem pinCube (M K d V : ℝ) (hK : 0 ≤ K) (hArc : M ≤ K * d)
    (hVar : M ^ 2 * d ≤ 4 * V) : M ^ 3 ≤ 4 * K * V := by
  calc
    M ^ 3 = M ^ 2 * M := by ring
    _ ≤ M ^ 2 * (K * d) := mul_le_mul_of_nonneg_left hArc (sq_nonneg M)
    _ = K * (M ^ 2 * d) := by ring
    _ ≤ K * (4 * V) := mul_le_mul_of_nonneg_left hVar hK
    _ = 4 * K * V := by ring

/-- Deterministic accuracy certificate at *every* pin, from the positive
annealed variance bound E and the mass-arc certificate. -/
theorem pinAccuracy (M K d V E ε : ℝ) (hM : 0 ≤ M) (hε : 0 < ε)
    (hK : 0 ≤ K) (hArc : M ≤ K * d) (hVar : M ^ 2 * d ≤ 4 * V)
    (hBound : V ≤ E) (hCheck : 4 * K * E < ε ^ 3) : M < ε := by
  have hCube := pinCube M K d V hK hArc hVar
  have hScale : 4 * K * V ≤ 4 * K * E :=
    mul_le_mul_of_nonneg_left hBound (by positivity)
  by_contra! h
  have hPos : 0 ≤ (M - ε) * (M^2 + M*ε + ε^2) := by
    exact mul_nonneg (sub_nonneg.mpr h) (by positivity)
  nlinarith

/-- Positive part of the test weight has sqrt w(t)=16t−20 on its left side. -/
theorem leftTent (t : ℝ) (hl : (5:ℝ)/4 ≤ t) (hu : t ≤ (3:ℝ)/2) :
    t * (16*t - 20) ≤ 6 := by
  have h := mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ 16*t+4 by linarith)
  nlinarith

/-- On the right side sqrt w(t)=28−16t. -/
theorem rightTent (t : ℝ) (hl : (3:ℝ)/2 ≤ t) :
    t * (28 - 16*t) ≤ 6 := by
  have h := mul_nonneg (sub_nonneg.mpr hl) (show 0 ≤ 16*t-4 by linarith)
  nlinarith

def count (F : ℝ → ℝ) (s u v : ℝ) : ℤ := ⌊F v - s⌋ - ⌊F u - s⌋

/-- Exact common-phase additivity at every shared endpoint, including seams. -/
theorem sharedFloor (F : ℝ → ℝ) (s u v w : ℝ) :
    count F s u v + count F s v w = count F s u w := by
  unfold count
  omega

theorem floorNonneg (F : ℝ → ℝ) (s u v : ℝ) (hF : Monotone F) (huv : u ≤ v) :
    0 ≤ count F s u v := by
  unfold count
  exact sub_nonneg.mpr (Int.floor_le_floor (sub_le_sub_right (hF huv) s))

def clockMean (r : ℝ) : ℝ := 8*r^6 + 72*r^2*(1-r^2)^2

/-- Parseval for the four displayed coefficients in the obstruction family. -/
theorem fourCoeffs (r : ℝ) :
    4*((r^3)^2 + (3*r*(1-r^2))^2 + (-3*r*(1-r^2))^2 + (-r^3)^2) =
    clockMean r := by
  unfold clockMean
  ring

theorem scalarBracket : clockMean (1/5) < 8/3 ∧ 8/3 < clockMean (1/4) := by
  norm_num [clockMean]

#print axioms pinCube
#print axioms pinAccuracy
#print axioms leftTent
#print axioms rightTent
#print axioms sharedFloor
#print axioms floorNonneg
#print axioms fourCoeffs
#print axioms scalarBracket

end Bgs.NativeRankOnePhasePin
