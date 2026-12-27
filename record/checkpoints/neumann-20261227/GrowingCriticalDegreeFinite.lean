import Std.Tactic

/-! Exact exponent and finite scalar variance kernels in the growing-degree
critical effective and normalized complex trace results. No analytic
operator convergence is asserted formalized. -/
namespace Bgs.GrowingCriticalDegreeFinite

/-- Twice the count of unordered distinct pairs among the 2r unitary
differential summands. -/
theorem pairCount (r : Nat) :
    2*r*(2*r-1) ≤ 4*r^2 := by
   calc
    2*r*(2*r-1) ≤ 2*r*(2*r) := Nat.mul_le_mul_left _ (Nat.sub_le _ _)
    _=4*r^2 := by grind

/-- Clearing powers in every growing-degree error, with
u*r^16 ≤ N encoding the strict little-o margin. -/
theorem criticalExponentMargins (r u N : Nat) (hr : 1 ≤ r)
    (hn : 1 ≤ N) (h : u*r^16 ≤ N) :
    u*r^16 ≤ N ∧ u*r^16 ≤ N^8 ∧
    u*r^12 ≤ N^2 ∧ u*r^8 ≤ N := by
  have hr8 : 1≤r^8 := Nat.one_le_pow _ _ hr
  have hr4 : 1≤r^4 := Nat.one_le_pow _ _ hr
  have rr8 : r^8 ≤ r^16 := by
    calc r^8 ≤ r^8*r^8 := by simpa using Nat.mul_le_mul_left (r^8) hr8
         _=r^16 := by grind
  have rr12 : r^12 ≤ r^16 := by
    calc r^12 ≤ r^12*r^4 := by simpa using Nat.mul_le_mul_left (r^12) hr4
         _=r^16 := by grind
  have nn1 : N≤N^2 := by
    calc N≤N*N := by simpa using Nat.mul_le_mul_left N hn
         _=N^2 := by grind
  have hn7 : 1≤N^7 := Nat.one_le_pow _ _ hn
  have nn8 : N≤N^8 := by
    calc N≤N*N^7 := by simpa using Nat.mul_le_mul_left N hn7
         _=N^8 := by grind
  exact ⟨h, Nat.le_trans h nn8,
    Nat.le_trans (Nat.mul_le_mul_left _ rr12) (Nat.le_trans h nn1),
    Nat.le_trans (Nat.mul_le_mul_left _ rr8) h⟩

theorem normalizedBulkCut (n : Nat) :
    2*(n/2) ≤ n := by omega

/-- Scalar two-real-coordinate identity underlying complex variance about
a prescribed complex target, written without absolute value syntax. -/
theorem complexVariancePoint (x y a b : Int) :
    (x-a)^2+(y-b)^2 =
       x^2+y^2-2*(a*x+b*y)+a^2+b^2 := by grind

#print axioms pairCount
#print axioms criticalExponentMargins
#print axioms normalizedBulkCut
#print axioms complexVariancePoint
end Bgs.GrowingCriticalDegreeFinite
