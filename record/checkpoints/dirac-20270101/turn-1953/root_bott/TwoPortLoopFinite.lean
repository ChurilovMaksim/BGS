import Std
namespace Bgs.TwoPortLoopFinite

-- Elementary scalar algebra: the two independent phase rows determine the
-- two determinant coefficients.  The analytic determinant proof is written.
theorem two_row_zero (a b c d X Y : Int)
    (h : a*d-b*c ≠ 0)
    (h1 : a*X+b*Y=0) (h2 : c*X+d*Y=0) : X=0 ∧ Y=0 := by
  have p : (d*a)*X+(d*b)*Y=0 := by
    calc
      _ = d*(a*X+b*Y) := by simp [Int.mul_add, Int.mul_assoc]
      _ = 0 := by simp [h1]
  have q : (b*c)*X+(b*d)*Y=0 := by
    calc
      _ = b*(c*X+d*Y) := by simp [Int.mul_add, Int.mul_assoc]
      _ = 0 := by simp [h2]
  have pq : d*a=a*d := Int.mul_comm d a
  have pr : d*b=b*d := Int.mul_comm d b
  rw [pq,pr] at p
  have hX : (a*d-b*c)*X=0 := by rw [Int.sub_mul]; omega
  have hXX := (Int.mul_eq_zero.mp hX).resolve_left h
  have pp : (a*c)*X+(a*d)*Y=0 := by
    calc
      _ = a*(c*X+d*Y) := by simp [Int.mul_add, Int.mul_assoc]
      _ = 0 := by simp [h2]
  have qq : (c*a)*X+(c*b)*Y=0 := by
    calc
      _ = c*(a*X+b*Y) := by simp [Int.mul_add, Int.mul_assoc]
      _ = 0 := by simp [h1]
  rw [Int.mul_comm c a,Int.mul_comm c b] at qq
  have hY : (a*d-b*c)*Y=0 := by rw [Int.sub_mul]; omega
  exact ⟨hXX,(Int.mul_eq_zero.mp hY).resolve_left h⟩

end Bgs.TwoPortLoopFinite
