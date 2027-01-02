import Std.Tactic

theorem floor_pair_rounding_nonnegative (n a b : Int) (h : b ≤ n+a) : 0 ≤ n+a-b := by omega

theorem half_square_pair (u v : Int) (h : u+v=2) (hu : 0≤u) (hv : 0≤v) :
  (u-1)*(u-1)+(v-1)*(v-1) = 2*(max 0 (u-1)+max 0 (v-1)) := by
  have hh : u=0 ∨ u=1 ∨ u=2 := by omega
  rcases hh with h0 | h1 | h2
  · have hv2 : v=2 := by omega
    subst u; subst v; decide
  · have hv1 : v=1 := by omega
    subst u; subst v; decide
  · have hv0 : v=0 := by omega
    subst u; subst v; decide

theorem zero_exc_balance (x : Int) (h : 0≤x) :
  x-1 = max 0 (x-1) - (if x=0 then 1 else 0) := by
  by_cases h0 : x=0 <;> simp [h0] <;> omega

#print axioms floor_pair_rounding_nonnegative
#print axioms half_square_pair
#print axioms zero_exc_balance
