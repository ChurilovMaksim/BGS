import Std
/-! Bounded rational identities and positive inequalities for the broad tiled square estimate.
    No probabilistic limit, Fourier convergence or point-process theorem is formalized. -/
theorem broad_square_minus_quarter (x : Rat) (h : x ≥ 2) :
    (x-1)*(x-1) ≥ x*x/4 := by
  have ha : x-2 ≥ 0 := by grind
  have hb : 3*x-2 ≥ 0 := by grind
  have hc := Rat.mul_nonneg ha hb
  grind

theorem positive_two_cell_square (a b : Rat) (ha : a ≥ 0) (hb : b ≥ 0) :
    (a+b)*(a+b) ≥ a*a+b*b := by
  have hp := Rat.mul_nonneg ha hb
  grind

theorem split_abellinear (a b w v : Rat) :
    a*w+b*v=(a+b)*v+a*(w-v) := by grind

#print axioms broad_square_minus_quarter
#print axioms positive_two_cell_square
#print axioms split_abellinear
