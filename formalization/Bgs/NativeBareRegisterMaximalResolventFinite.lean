import Lean

/-! Exact finite ingredients of the unmeasured bare-register output theorem.
Not a formalization of Hardy's maximal inequality, probabilistic tails,
or the import of fixed-word quantum dephasing. -/
namespace Bgs.NativeBareRegisterMaximalResolvent

-- Face with accessible angular displacement a*y < 1:
-- complete the square after clearing the denominator in the cone minimum.
theorem cone_square (a y q : Rat) :
 (1+q*q*a*a)*(y*y+q*q*(1-a*y)*(1-a*y))-q*q =
 ((1+q*q*a*a)*y-q*q*a)*((1+q*q*a*a)*y-q*q*a) := by grind

theorem optimal_angular_remainder (a y q : Rat)
 (hy : (1+q*q*a*a)*y=q*q*a) :
 (1+q*q*a*a)*(1-a*y)=1 := by grind

theorem attained_minimum (a y q : Rat)
 (hy : (1+q*q*a*a)*y=q*q*a) :
 (1+q*q*a*a)*(y*y+q*q*(1-a*y)*(1-a*y))=q*q := by
   have h:=cone_square a y q
   grind

-- Constant term and common physical poles must be grouped before taking norms.
theorem real_pole_duplicate (a b k : Rat) : a*k+b*k=(a+b)*k := by grind
theorem canceled_pole (a b k : Rat) (h : a+b=0) : a*k+b*k=0 := by grind

-- At S=B, polynomial division
-- lambda*(lambda+w) = w*(lambda+w) + (lambda-w)*(lambda+w).
theorem bare_division (l w : Rat) :
 l*(l+w)=w*(l+w)+(l-w)*(l+w) := by grind

-- Sharp lower bound |h+i*pi| >= pi when h real (squares).
theorem square_nonnegative (x : Rat) : 0 ≤ x*x := by
 by_cases hx : 0 ≤ x
 · exact Rat.mul_nonneg hx hx
 · have hnx : 0 ≤ -x := by grind
   have h := Rat.mul_nonneg hnx hnx
   grind

theorem bare_boundary_gap (x q : Rat) : q*q ≤ x*x+q*q := by
 have h:=square_nonnegative x
 grind

def total : List Rat → Rat
 | [] => 0
 | x :: xs => x+total xs

def sqTotal : List Rat → Rat
 | [] => 0
 | x :: xs => x*x+sqTotal xs

-- A collapsed group has weight equal to the sum of its individual weights.
theorem mass_append (xs ys : List Rat) :
 total (xs ++ ys)=total xs+total ys := by
 induction xs with
 | nil => simp [total]; grind
 | cons x xs ih => simp only [List.cons_append,total,ih]; grind

theorem sqTotal_append (xs ys : List Rat) :
 sqTotal (xs ++ ys)=sqTotal xs+sqTotal ys := by
 induction xs with
 | nil => simp [sqTotal]; grind
 | cons x xs ih => simp only [List.cons_append,sqTotal,ih]; grind
end Bgs.NativeBareRegisterMaximalResolvent
