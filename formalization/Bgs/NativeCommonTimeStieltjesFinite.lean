import Lean

/-! The finite atomic Stieltjes Cauchy identity is formal for arbitrary finite
lists, not just fixed numerical examples. The uniform analytic heat theorem
and its asymptotic/physical consequences are not part of this Lean file. -/
namespace Bgs.CommonTimeStieltjes

abbrev Atom := Nat × Nat

def s1 : List Atom → Int
  | [] => 0
  | (w,x)::t => (w:Int)*x+s1 t

def s2 : List Atom → Int
  | [] => 0
  | (w,x)::t => (w:Int)*(x:Int)^2+s2 t

def s3 : List Atom → Int
  | [] => 0
  | (w,x)::t => (w:Int)*(x:Int)^3+s3 t

def row (x : Int) : List Atom → Int
  | [] => 0
  | (w,y)::t => (w:Int)*(y:Int)*(x-y)^2+row x t

theorem row_expand (x : Int) (t : List Atom) :
    row x t = x^2*s1 t - 2*x*s2 t + s3 t := by
  induction t with
  | nil => simp [row, s1, s2, s3]
  | cons p t ih =>
    obtain ⟨w,y⟩ := p
    simp only [row,s1,s2,s3,ih]
    grind

theorem square_nonnegative (x : Int) : 0 ≤ x^2 := Int.sq_nonneg x

theorem row_nonnegative (x : Int) (t : List Atom) : 0 ≤ row x t := by
  induction t with
  | nil => simp [row]
  | cons p t ih =>
    obtain ⟨w,y⟩ := p
    simp only [row]
    exact Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg w)
      (Int.natCast_nonneg y)) (square_nonnegative _)) ih

theorem determinant_increment (w x : Nat) (t : List Atom) :
    s1 ((w,x)::t)*s3 ((w,x)::t)-(s2 ((w,x)::t))^2 =
    (s1 t*s3 t - (s2 t)^2) + (w:Int)*(x:Int)*row x t := by
  rw [row_expand]
  simp only [s1,s2,s3]
  grind

theorem finite_stieltjes_cauchy (t : List Atom) :
    0 ≤ s1 t*s3 t-(s2 t)^2 := by
  induction t with
  | nil => simp [s1,s2,s3]
  | cons p t ih =>
    obtain ⟨w,x⟩ := p
    rw [determinant_increment]
    exact Int.add_nonneg ih (Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg w)
      (Int.natCast_nonneg x)) (row_nonnegative _ _))

theorem square_difference_order (x y : Int) (hx : 0≤x) (hxy : x≤y) :
    (y-x)^2 ≤ y^2 - x^2 := by
  have h := Int.mul_nonneg hx (Int.sub_nonneg.mpr hxy)
  grind

theorem jacobian_cleared (d t i : Int) (h : d=1+t) :
    d^2+i^2 = 2*d-1+t^2+i^2 := by grind

theorem derivative_mass_budget (b k x i : Int) (h : i=2*(b+k-x)) (h' : 0≤i) :
    x≤b+k := by omega

theorem local_to_global_split (t b h : Int) :
    (t-b)+(b+h)=t+h ∧ (t-b)+b=t := by omega

theorem time_averaging_positive (a r w : Int) (h₁ : a≤r+w) (h₂ : 0≤r) (h₃ : 0≤w) :
    max a 0 ≤ r+w := by omega

theorem rate_exponent_balance : (1:Nat)*5=5 ∧ 2*2+1=5 := by decide
theorem inverse_power_budget : (10:Nat)=2*5 := by decide
theorem tent_signed_fraction (x y : Int) (h₁ : 3*x≤8+y) :
    3*(x-4)≤ -4+y := by omega

#print axioms row_expand
#print axioms square_nonnegative
#print axioms row_nonnegative
#print axioms determinant_increment
#print axioms finite_stieltjes_cauchy
#print axioms square_difference_order
#print axioms jacobian_cleared
#print axioms derivative_mass_budget
#print axioms local_to_global_split
#print axioms time_averaging_positive
#print axioms rate_exponent_balance
#print axioms inverse_power_budget
#print axioms tent_signed_fraction
end Bgs.CommonTimeStieltjes
