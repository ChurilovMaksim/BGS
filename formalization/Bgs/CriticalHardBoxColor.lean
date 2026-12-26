import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.NormNum
set_option maxRecDepth 100000
set_option maxHeartbeats 15000000

/-!
Finite hard-box arithmetic guard. Kernel enumeration is deliberately
narrow (5^6 tuples); the analytic and physical arguments are external.
-/

namespace Bgs

abbrev HardBoxColorTriple := Fin 5 × Fin 5 × Fin 5

def hardBoxProper (a : HardBoxColorTriple) : Bool :=
  (a.1 != a.2.1) && (a.1 != a.2.2) && (a.2.1 != a.2.2)

def hardBoxPhase (a b : HardBoxColorTriple) : ℤ :=
  ((a.2.2.val : ℤ) - (a.2.1.val : ℤ)) * (b.1.val : ℤ) +
  ((a.1.val : ℤ) - (a.2.2.val : ℤ)) * (b.2.1.val : ℤ) +
  ((a.2.1.val : ℤ) - (a.1.val : ℤ)) * (b.2.2.val : ℤ)

def hardBoxColors : Finset (HardBoxColorTriple × HardBoxColorTriple) :=
  Finset.univ.filter fun p =>
    (hardBoxProper p.1 && hardBoxProper p.2) = true

def hardBoxResidueCount (r : ℤ) : ℕ :=
  (hardBoxColors.filter fun p => hardBoxPhase p.1 p.2 % 3 = r).card

theorem hardBox_proper_color_count : hardBoxColors.card = 3600 := by
  decide +kernel

theorem hardBox_mod_three_histogram :
    hardBoxResidueCount 0 = 1008 ∧
    hardBoxResidueCount 1 = 1296 ∧
    hardBoxResidueCount 2 = 1296 := by
  decide +kernel

theorem hardBox_mod_three_center_real_sum :
    (1008 : ℚ) - (3600 - 1008) / 2 = -288 := by
  norm_num

theorem hardBox_tail_ratio :
    ((7/16 : ℚ)*(6/260)*(2500^3/100^4)*(167/500)) /
      (1-(7/400)*(167/500)) < 11/20 := by
  norm_num

/-- Rational arithmetic for the Taylor remainder using pi < 22/7. -/
theorem hardBox_taylor_margin :
    (2*(22/7 : ℚ)*(167/500))^2 *
      (52/30000 + 6/(30000^2)) / 2 < 3824/1000000 := by
  norm_num

theorem hardBox_phase_perturbation_margin :
    3600 * 2 * (22/7 : ℚ) * 16 / 30000 < 13 := by
  norm_num

theorem hardBox_strict_negative_margin :
    (-288 : ℤ) + 14 + 13 ≤ -260 := by
  norm_num

#print axioms hardBox_proper_color_count
#print axioms hardBox_mod_three_histogram
#print axioms hardBox_mod_three_center_real_sum
#print axioms hardBox_tail_ratio
#print axioms hardBox_taylor_margin
#print axioms hardBox_phase_perturbation_margin
#print axioms hardBox_strict_negative_margin

end Bgs
