import Std.Tactic

theorem occupancyIdentity (a b : Int) : 1 - (1 - a) * (1 - b) = a + b - a*b := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

theorem occupancyBudget (a b c : Nat) (hab : a+b+c > 0) : a+b > 0 ∨ b+c > 0 := by omega

theorem farCellImpossible (δ dx dy : Int) (hsep : δ ≤ dx+dy)
    (hx : dx < 8) (hy : dy < 8) (hδ : 20 ≤ δ) : False := by omega

theorem nearCellMargin (r x y : Int) (_hr : 0 < r) (hx : 4*x ≤ r)
    (hxy : y ≤ x+r) : 4*y ≤ 5*r := by omega

#print axioms occupancyIdentity
#print axioms occupancyBudget
#print axioms farCellImpossible
#print axioms nearCellMargin
