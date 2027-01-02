import Std.Tactic
theorem two_retention_complement (x y : Int) :
  1-(1-x)*(1-y)=x+y-x*y := by grind
theorem seam_clock_sum (m n a b : Int) :
  (m+b-a)+(n+a-b)=m+n := by grind
theorem seam_reroot_clock (i m a b : Int) :
  (i+a)+(m+b-a)=i+m+b := by grind
theorem seam_lag_between (m n a b l : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hal : a < l) (hbl : b < l) (hm : l ≤ m) (hn : l ≤ n) :
    0 < m+b-a ∧ m+b-a < m+n := by omega
#print axioms two_retention_complement
#print axioms seam_clock_sum
#print axioms seam_reroot_clock
#print axioms seam_lag_between
