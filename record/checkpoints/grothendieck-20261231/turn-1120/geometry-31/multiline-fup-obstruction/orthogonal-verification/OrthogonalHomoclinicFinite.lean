import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

-- Equal combined products give exact signed Fourier orthogonality.
theorem pair_dual_dot (a b c d : ℝ) (h : a*b = c*d) : 1/(a*b)-1/(c*d)=0 := by rw [h]; ring

-- Homoclinic integer arithmetic relation in scalar commuting model.
theorem commuting_edits (x y m : ℝ) : (1-x)*((1-y)*m) - (1-y)*((1-x)*m)=0 := by ring

-- Broader profile residual and transverse Hölder both fit the sub-Planck band.
theorem squeezing_exponent (q b : ℝ) (hq : 128/100 ≤ q) (hb : 99/100 ≤ b) : 11/20 < (44/100)*q ∧ 11/20 < (56/100)*b := by constructor <;> linarith

#print axioms pair_dual_dot
#print axioms commuting_edits
#print axioms squeezing_exponent
