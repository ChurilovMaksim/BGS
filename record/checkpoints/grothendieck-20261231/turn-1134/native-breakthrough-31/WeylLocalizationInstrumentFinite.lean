import Lean

-- Bounded arithmetic/square guards only; no native Weyl operator theorem formalized.
theorem ims_growth_margin : (561:Nat)+420<1000 := by decide
theorem smooth_loss_growth_margin : (565:Nat)+420<1000 := by decide
theorem coarse_above_planck : (420:Nat)<500 := by decide
theorem difference_square_guard (a b : Int) : (a-b)^2 ≤ 2*a*a+2*b*b := by
  have h : 0 ≤ (a+b)^2 := Int.sq_nonneg (a+b)
  grind
theorem tensor_four_cost (a b c d : Int) : (a+b+c+d)^2 ≤ 4*(a*a+b*b+c*c+d*d) := by
  have h1 : 0 ≤ (a-b)^2 := Int.sq_nonneg (a-b)
  have h2 : 0 ≤ (c-d)^2 := Int.sq_nonneg (c-d)
  have h3 : 0 ≤ (a+b-c-d)^2 := Int.sq_nonneg (a+b-c-d)
  grind
theorem power_sum_window_guard : (550:Nat)*990>500*1000 := by decide

#print axioms ims_growth_margin
#print axioms smooth_loss_growth_margin
#print axioms coarse_above_planck
#print axioms difference_square_guard
#print axioms tensor_four_cost
#print axioms power_sum_window_guard
