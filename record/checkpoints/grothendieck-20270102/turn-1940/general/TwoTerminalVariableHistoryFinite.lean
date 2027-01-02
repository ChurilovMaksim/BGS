import Std.Tactic

/-- A return containing a marked date can charge bounded unmarked weights
    to that marked date, not to the worst mark across the whole clock. -/
theorem charge_three_to_mark (x y z : Int) (hx : x ≤ 1) (hz : z ≤ 1)
    (hy : 1 ≤ y) : x+y+z ≤ 3*y := by omega

/-- Exact first-order multiplicative history correction for two factors. -/
theorem two_history_taylor (a b u v e : Int) :
  (a+e*u)*(b+e*v)=a*b+e*(a*v+u*b)+e*e*u*v := by
  simp only [Int.add_mul, Int.mul_add]
  have h1 : a*(e*v)=e*(a*v) := by rw [← Int.mul_assoc, Int.mul_comm a e, Int.mul_assoc]
  have h2 : (e*u)*(e*v)=e*e*u*v := by
    rw [Int.mul_assoc e u (e*v), ← Int.mul_assoc u e v, Int.mul_comm u e, ← Int.mul_assoc e (e*u) v, ← Int.mul_assoc e e u]
  rw [h1,h2]
  simp only [Int.mul_assoc]
  omega

/-- A zero plus first (odd) coefficient leaves degree at least two
    in the vacuum component in the finite scalar polynomial check. -/
theorem odd_vacuum_coefficient (x : Int) (h : x = -x) : x = 0 := by omega

#print axioms charge_three_to_mark
#print axioms two_history_taylor
#print axioms odd_vacuum_coefficient
