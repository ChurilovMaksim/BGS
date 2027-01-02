import Std.Tactic

-- Exact integer Green kernel coefficients in the one-sided calendar transfer.
-- The analytic physical field and asymptotic bounds are not claimed here.
def hinge (r s k : Int) : Int := max 0 (r+s-k+1)

theorem interior_double_difference (r s k : Int) :
  hinge r s k - hinge (r-1) s k - hinge r (s-1) k +
    hinge (r-1) (s-1) k = if r+s=k then 1 else 0 := by
  unfold hinge
  split <;> omega

theorem boundary_first_difference (s k : Int) :
  hinge 0 s k - hinge 0 (s-1) k = if s≥k then 1 else 0 := by
  unfold hinge
  split <;> omega

theorem corner_zero (k : Int) (hk : k≥1) : hinge 0 0 k=0 := by
  unfold hinge
  omega

theorem active_hinge_support (r s k : Int) (h : hinge r s k>0) : r+s≥k := by
  unfold hinge at h
  omega

#print axioms interior_double_difference
#print axioms boundary_first_difference
#print axioms corner_zero
#print axioms active_hinge_support
