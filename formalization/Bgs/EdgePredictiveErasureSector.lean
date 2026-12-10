import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Exact finite dilation and scalar sector-gap certificates. These are independent
of a clock: no Anosov distortion, CLT, localization, or continuum asymptotic is
formalized by this file. -/
namespace Bgs.EdgePredictiveErasureSector

/-- In a star ring, compression of a self-adjoint observable by a projection
has defect exactly the residual star-square, without assuming commutation. -/
theorem dilation_defect {A : Type*} [Ring A] [StarRing A] (P M : A)
    (hP : P * P = P) (hPs : star P = P) (hMs : star M = M) :
    star ((1-P)*M*P) * ((1-P)*M*P) =
       P*(M*M)*P - (P*M*P)*(P*M*P) := by
  have hQ : (1-P)*(1-P) = 1-P := by
    calc
      _ = 1-P-P+P*P := by noncomm_ring
      _ = _ := by rw [hP]; noncomm_ring
  calc
    _ = P*M*((1-P)*(1-P))*M*P := by
      simp only [star_mul, star_sub, star_one, hPs, hMs]
      noncomm_ring
    _ = P*(M*M)*P-P*M*(P*P)*M*P := by
      rw [hQ, hP]
      noncomm_ring
    _ = _ := by noncomm_ring

/-- A low-variance pilot and a high-variance score on a single unit vector
exclude a common half-variance flag; no spectral assumption on its expectation. -/
theorem common_flag_gap (g pilot high flag : ℝ) (hg : 0 < g)
    (hp : pilot ≤ g / 32) (hh : g ≤ high) :
    g / 16 ≤ |pilot - flag / 2| ∨ g / 2 ≤ |high - flag / 2| := by
  by_cases h : g / 16 ≤ |pilot - flag / 2|
  · exact Or.inl h
  · right
    have h' := (abs_lt.mp (lt_of_not_ge h)).1
    have h'' : g / 2 ≤ high - flag / 2 := by linarith
    exact h''.trans (le_abs_self _)

/-- Increasing one of two separated test values cannot make a single scalar
within d/2 of both. This is the deterministic disk-separation step. -/
theorem separated_values (a b z d : ℝ) (h : d ≤ |a-b|) :
    d / 2 ≤ |a-z| ∨ d / 2 ≤ |b-z| := by
  by_cases ha : d / 2 ≤ |a-z|
  · exact Or.inl ha
  · right
    have ht : |a-b| ≤ |a-z|+|b-z| := by
      calc
        |a-b| = |(a-z)+(z-b)| := by congr 1; ring
        _ ≤ |a-z|+|z-b| := abs_add_le _ _
        _ = |a-z|+|b-z| := by rw [abs_sub_comm z b]
    linarith [lt_of_not_ge ha]

#print axioms dilation_defect
#print axioms common_flag_gap
#print axioms separated_values
end Bgs.EdgePredictiveErasureSector
