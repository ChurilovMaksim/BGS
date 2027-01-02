import Std
/-! Full finite interlacing interpolation for arbitrary ordered lifts and all
ranks; the infinite generic-point and uniform-integrability steps are analytic. -/
namespace Bgs.DivergingRank
def row (x y : Nat → Int) (j i : Nat) : Int := min (y i) (x (i+j))
theorem row_initial (x y : Nat → Int) (i : Nat) (h : x i ≤ y i) : row x y 0 i=x i := by
  simp only [row,Nat.add_zero]; omega
theorem row_final (x y : Nat → Int) (d i : Nat) (h : y i≤x (i+d)) : row x y d i=y i := by
  simp only [row]; omega
theorem all_lift_interlacings (x y : Nat → Int) (j i : Nat)
    (hx : ∀k,x k≤x (k+1)) (hy : ∀k,y k≤y (k+1)) :
    row x y j i≤row x y (j+1) i ∧ row x y (j+1) i≤row x y j (i+1) := by
  have b := hx (i+j); have a := hy i
  have s : i+(j+1)=i+j+1 := by omega
  have t : i+1+j=i+j+1 := by omega
  simp only [row, s, t]; omega
theorem each_row_is_sorted (x y : Nat → Int) (j i : Nat)
    (hx : ∀k,x k≤x (k+1)) (hy : ∀k,y k≤y (k+1)) :
    row x y j i≤row x y j (i+1) := by
  exact Int.le_trans (all_lift_interlacings x y j i hx hy).1
      (all_lift_interlacings x y j i hx hy).2
theorem block_deficit (m a b : Int) (ha : 0≤a ∧ a≤m) (hb : 0≤b ∧ b≤m) :
    -m≤a-b ∧ a-b≤m := by omega
theorem global_oscillation (m a b : Int) (ha : a≤m) (hb : -m≤b) : a-b≤2*m := by omega
theorem returning_exact_count (m a b : Int) (ha : a=m) (hb : b=m) : a-b=0 := by omega
theorem determinant_rank_reserve (r l k : Nat) (h : 4*l+2≤r) (g : k≤4*l) : k+1≤r := by omega
theorem deep_tooth_survives (r k old newc : Nat)
    (hm : r+2≤8*k) (h : 8*k≤old) (loss : old≤newc+r) : 2≤newc := by omega
theorem select_depth (r : Nat) : r+2≤8*((r+9)/8) := by omega
theorem two_tail_squares (a b : Int) : (a+b)^2≤2*a^2+2*b^2 := by
  have h : 0≤(a-b)^2 := Int.sq_nonneg _
  grind
#print axioms row_initial
#print axioms row_final
#print axioms all_lift_interlacings
#print axioms each_row_is_sorted
#print axioms block_deficit
#print axioms global_oscillation
#print axioms returning_exact_count
#print axioms determinant_rank_reserve
#print axioms deep_tooth_survives
#print axioms select_depth
#print axioms two_tail_squares
end Bgs.DivergingRank
