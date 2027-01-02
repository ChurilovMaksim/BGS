import Std
/-! Independent of Mathlib: polynomial, modular unit and complete-orbit constituent identities. -/
namespace Bgs.ScalarClockOrbit
def H (x : Int×Int) := (3*x.1+2*x.2,4*x.1+3*x.2)
def C (a b : Int) (x : Int×Int) := (a*x.1+2*b*x.2,4*b*x.1+a*x.2)
def change (n : Int) (x t : Int×Int) := (x.1+n*t.1,x.2+n*t.2)
theorem commute (a b : Int) (x : Int×Int) : H (C a b x)=C a b (H x) := by
  rcases x with ⟨x,y⟩; simp [H,C];constructor <;> grind
theorem lift_exact (q a b : Int) (x t : Int×Int) :
    C (q*a) (q*b) (change 1 x t)=change q (C (q*a) (q*b) x) (C a b t) := by
  rcases x with ⟨x,y⟩;rcases t with ⟨u,v⟩
  simp [C,change];constructor <;> grind
theorem two_divisibility (n u v : Int) (he : u=2*n*v) :
    (2∣u) ∧ n∣u := by
  constructor
  · exact ⟨n*v, by rw [he]; grind⟩
  · exact ⟨2*v, by rw [he]; grind⟩
def ff (a b x xi : Int) := a*x+b*xi
theorem inverse_difference (a b x xi y yi : Int) (hx : x*xi=1) (hy : y*yi=1) :
   (ff a b x xi - ff a b y yi) * (x*y) = (x-y)*(a*x*y-b) := by
  simp [ff];grind
theorem modular_inverse_difference (q a b x xi y yi u v : Int)
    (hx : x*xi=1+q*u) (hy : y*yi=1+q*v) :
    ∃ t, (ff a b x xi - ff a b y yi)*(x*y)-(x-y)*(a*x*y-b)=q*t := by
  refine ⟨b*(y*u-x*v),?_⟩
  simp [ff];grind
theorem same_class_critical_numerator (q a b x y k : Int) (h : x-y=q*k) :
   (a*x*x-b)-(a*x*y-b) = q*(a*x*k) := by grind
theorem one_slope_zero_witness (a b x xi : Int) (ha : a=0) :
   ff a b x xi = b*xi := by simp [ff,ha]
def along (T : α→α) (x : α) : Nat → α
  | 0 => x
  | n+1 => T (along T x n)
theorem actual_projected_orbit (T : α→α) (S : β→β) (W : α→β)
    (eqv : ∀ x, W (T x)=S (W x)) (x : α) (j : Nat) :
    W (along T x j)=along S (W x) j := by
  induction j with
  | zero => rfl
  | succ j ih => simp only [along,eqv,ih]
#print axioms commute
#print axioms lift_exact
#print axioms two_divisibility
#print axioms inverse_difference
#print axioms modular_inverse_difference
#print axioms same_class_critical_numerator
#print axioms one_slope_zero_witness
#print axioms actual_projected_orbit
end Bgs.ScalarClockOrbit
