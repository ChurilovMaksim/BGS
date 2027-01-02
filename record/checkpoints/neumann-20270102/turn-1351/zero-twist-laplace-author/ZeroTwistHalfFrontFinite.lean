import Std
namespace BGS.ZeroTwistHalfFront

def sumI {α} : List α → (α → Int) → Int
  | [], _ => 0
  | x::xs, f => f x + sumI xs f

theorem point_add {α} (xs : List α) (f g : α → Int) :
 sumI xs (fun x => f x+g x)=sumI xs f+sumI xs g := by
 induction xs with
 | nil => rfl
 | cons x xs ih => simp only [sumI,ih]; omega

theorem left_mul {α} (xs : List α) (c : Int) (f : α → Int) :
 sumI xs (fun x => c*f x)=c*sumI xs f := by
 induction xs with
 | nil => simp [sumI]
 | cons x xs ih => simp only [sumI,ih,Int.mul_add]

theorem right_mul {α} (xs : List α) (c : Int) (f : α → Int) :
 sumI xs (fun x => f x*c)=sumI xs f*c := by
 induction xs with
 | nil => simp [sumI]
 | cons x xs ih => simp only [sumI,ih,Int.add_mul]

/-- At each positive real fugacity the Gaussian integer bilinear Gram uses BOTH real components. -/
theorem signed_gram_square {α} (xs : List α) (a b : α → Int) :
 sumI xs (fun x => sumI xs (fun y => a x*a y+b x*b y)) =
 (sumI xs a)^2+(sumI xs b)^2 := by
 have hp (x : α) : sumI xs (fun y => a x*a y+b x*b y) =
   a x*sumI xs a+b x*sumI xs b := by rw [point_add,left_mul,left_mul]
 simp only [hp]
 rw [point_add,right_mul,right_mul]
 grind

theorem signed_gram_nonnegative {α} (xs : List α) (a b : α → Int) :
 0 ≤ sumI xs (fun x => sumI xs (fun y => a x*a y+b x*b y)) := by
 rw [signed_gram_square]
 exact Int.add_nonneg (Int.sq_nonneg _) (Int.sq_nonneg _)

/-- Cross imaginary terms cancel by conjugation for the real positive transform. -/
theorem signed_gram_imag_zero {α} (xs : List α) (a b : α → Int) :
 sumI xs (fun x => sumI xs (fun y => b x*a y+(-a x)*b y))=0 := by
 have hp (x : α) : sumI xs (fun y => b x*a y+(-a x)*b y) =
     b x*sumI xs a+a x*(-sumI xs b) := by
  rw [point_add,left_mul,left_mul]; grind
 simp only [hp]
 rw [point_add,right_mul,right_mul]
 grind

def triangle (x : Int) : Nat → Int
 | 0 => 1
 | n+1 => triangle x n+((n:Int)+2)*x^(n+1)

/-- Exact truncated arithmetic-geometric hinge transform, with both boundary terms. -/
theorem triangle_identity (x : Int) (n : Nat) :
 (1-x)^2*triangle x n=1-((n:Int)+2)*x^(n+1)+((n:Int)+1)*x^(n+2) := by
 induction n with
 | zero => simp [triangle]; grind
 | succ n ih =>
  have h2 : x^(n+2)=x^(n+1)*x := by rw [Int.pow_succ]
  have h3 : x^(n+3)=x^(n+2)*x := by rw [Int.pow_succ]
  change (1-x)^2*(triangle x n+((n:Int)+2)*x^(n+1)) =
   1-(((n+1:Nat):Int)+2)*x^(n+2)+(((n+1:Nat):Int)+1)*x^(n+3)
  simp only [Int.natCast_succ]
  grind

/-- Uniform real-data bounds provide a finite positive certificate, not a sign at a particular original threshold. -/
def hinge (w n : Int) := max (w-n+1) 0

theorem hinge_second_delta (w n : Int) :
 hinge w n - 2*hinge w (n+1)+hinge w (n+2) = if w=n then 1 else 0 := by
 simp only [hinge];split <;> omega

theorem left_affine_tail (w n : Int) (h : n≤w) :
 hinge w (n-1)=hinge w n+1 := by simp only [hinge];omega

theorem no_overlap_no_charge (r s d n : Int) (h : r+s<d+n) :
 hinge (r+s-d) n=0 := by simp only [hinge];omega

theorem actual_diagonal_named_interval (k r d j : Nat) (h : j<r) (g : d+r≤k+r) :
 k ≤ k+j ∧ k+j<k+r ∧ j<k+r-d := by omega

theorem pointwise_indefinite_witness : (9:Int)*hinge (-2) 0-6*hinge 0 0+hinge 2 0<0 := by decide

theorem one_threshold_blind : hinge (-3) 0=0 ∧ hinge (-3) 1=0 ∧ hinge (-3) (-3)=1 := by decide

theorem odd_or_even_high_mode_restored (v : Int) : (-v)*(-v)=v*v := by grind

#print axioms point_add
#print axioms left_mul
#print axioms right_mul
#print axioms signed_gram_square
#print axioms signed_gram_nonnegative
#print axioms signed_gram_imag_zero
#print axioms triangle_identity
#print axioms hinge_second_delta
#print axioms left_affine_tail
#print axioms no_overlap_no_charge
#print axioms actual_diagonal_named_interval
#print axioms pointwise_indefinite_witness
#print axioms one_threshold_blind
#print axioms odd_or_even_high_mode_restored
end BGS.ZeroTwistHalfFront
