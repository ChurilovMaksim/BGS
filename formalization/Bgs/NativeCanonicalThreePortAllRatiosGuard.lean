import Std

/-! Finite algebraic guards; no chart, density extension, or orbit is formalized. -/

theorem combinedJacobianNumerator (p y : Int) :
    (p - y) * y + y * (p - y) = 2 * (y * (p - y)) := by
  rw [Int.mul_comm (p-y) y]
  omega

theorem uniformSquaredFrequency (p y : Int) :
    2 * ((p-y)*(p-y) + y*y) = p*p + (p-2*y)*(p-2*y) := by
  have hy : y*p = p*y := Int.mul_comm y p
  have ha : p*(2*y) = 2*(p*y) := by
    rw [← Int.mul_assoc, Int.mul_comm p 2, Int.mul_assoc]
  have hb : (2*y)*p = 2*(p*y) := by
    rw [Int.mul_comm (2*y) p, ha]
  have hc : (2*y)*(2*y) = 4*(y*y) := by
    rw [Int.mul_assoc, ← Int.mul_assoc y 2 y, Int.mul_comm y 2, Int.mul_assoc (2:Int) y y, ← Int.mul_assoc]
    rfl
  simp only [Int.sub_mul, Int.mul_sub, hy, ha, hb, hc]
  omega

theorem separateCollarPowersCleared :
    (26 : Int) - 25*3 = -49 ∧ 26 - 25*(2*3) = -124 := by decide

theorem threeAnchorFourthTimingCleared :
    (3 : Nat)*2*46117*1400000 = 46117*2500*3360 := by decide

theorem ratioThresholdMarginsCleared :
    (4 : Nat)*99*99 > 2*100*100 := by decide
