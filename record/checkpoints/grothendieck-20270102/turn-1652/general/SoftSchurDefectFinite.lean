import Std.Tactic

theorem lower_entry_defect (h c : Int) (e : h = c) : h*h=c*c := by rw [e]

theorem cusp_scalar_rearrangement (a r c : Int) : (2-a)*r*r-2*(1-a)*r*c-a = (r-1)*((2-a)*r+a)+2*(1-a)*r*(1-c) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one, Int.mul_add, Int.mul_assoc]
  rw [Int.mul_comm a r]
  have h1 : r * (2*r) = 2*(r*r) := Int.mul_left_comm r 2 r
  have h2 : r * (r*a) = a*(r*r) := by ac_rfl
  omega

theorem sorted_square_defect_count (r t n : Nat) (h : n*t ≤ r) (ht : 0<t) : n ≤ r := Nat.le_trans (Nat.le_mul_of_pos_right n ht) h

theorem cayley_real_part_bound (x y t : Int) (h : x≤1) (_ht : 4≤t) (hy : t≤x+y) : t-1≤y := by omega

#print axioms lower_entry_defect
#print axioms cusp_scalar_rearrangement
#print axioms sorted_square_defect_count
#print axioms cayley_real_part_bound
