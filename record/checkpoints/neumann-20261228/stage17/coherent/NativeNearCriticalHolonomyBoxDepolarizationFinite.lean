import Std
/- Finite arithmetic used in the ordinary winding-box theorem 409f0374.
   This is a finite guard, not a Lean formalization of the asymptotic. -/
namespace BGS.NativeNearCriticalHolonomyBoxDepolarizationFinite

def sm : List α → (α → Nat) → Nat
  | [],_ => 0
  | x::xs,f => f x + sm xs f

theorem sumAdd (xs : List α) (f g : α → Nat) : sm xs (fun x => f x+g x)=sm xs f+sm xs g := by
  induction xs with
  | nil => simp [sm]
  | cons x xs ih => simp only [sm,ih]; omega

theorem sumConst (xs : List α) (k : Nat) : sm xs (fun _ => k)=xs.length*k := by
  induction xs with
  | nil => simp [sm]
  | cons x xs ih => simp [sm,ih,Nat.add_mul,Nat.add_comm]

theorem sumScale (xs : List α) (k : Nat) (f : α → Nat) : sm xs (fun x => k*f x)=k*sm xs f := by
  induction xs with
  | nil => simp [sm]
  | cons x xs ih => simp only [sm,ih,Nat.mul_add]

theorem sumLe (xs : List α) (f g : α → Nat) (h : ∀ x∈xs,f x≤g x) : sm xs f≤sm xs g := by
  induction xs with
  | nil => simp [sm]
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    simp only [sm]; omega

theorem swapSum (xs : List α) (ys : List β) (f : α → β → Nat) :
    sm xs (fun x => sm ys (f x)) = sm ys (fun y => sm xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [sm,sumConst]
  | cons x xs ih => simp only [sm,sumAdd,ih]

/-- Low elementary-defect fraction from the true two-coordinate frequency cap.
    Bad is a list of returning winding labels, with their index multiplicity retained. -/
theorem centralCount (bad : List α) (low : List β) (mass : α → β → Nat) (M cap : Nat)
    (hrow : ∀ x∈bad,3*M ≤ 4*sm low (mass x))
    (hcol : ∀ y∈low,sm bad (fun x => mass x y) ≤ cap) :
    bad.length*(3*M) ≤ 4*(low.length*cap) := by
  have h := sumLe bad (fun _ => 3*M) (fun x => 4*sm low (mass x)) hrow
  rw [sumConst,sumScale,swapSum] at h
  have h' := sumLe low (fun y => sm bad (fun x => mass x y)) (fun _ => cap) hcol
  rw [sumConst] at h'
  exact Nat.le_trans h (Nat.mul_le_mul_left 4 h')

/-- Elementary row Markov step: if all exterior frequencies cost at least 4q
    and the total defect budget is at most q per total unit, three quarters remain. -/
theorem threeQuarters (q inside outside cost : Nat) (hq : 0<q)
    (h₁ : q*(4*outside) ≤ cost) (h₂ : cost ≤ q*(inside+outside)) :
    3*(inside+outside) ≤ 4*inside := by
  have h : 4*outside ≤ inside+outside := Nat.le_of_mul_le_mul_left (Nat.le_trans h₁ h₂) hq
  omega

/-- For even physical period, B^j=[[a,b],[2b,a]]; the inverse of
    B^j−B^(-j) sends (l1,l2) to (l2/(4b),l1/(2b)).
    These equations check the actual signed midpoint inverse after clearing denominators. -/
theorem midpoint (b l1 l2 : Int) : (2*b)*(-2*l1)=-(4*b*l1) ∧ (4*b)*(-l2)=-(4*b*l2) := by
  constructor <;> grind

/-- Two-sided twisted marking in Cartesian coordinates: the common factor
    n^2 is paid once, not once for each side of the normalized conjugate pair. -/
theorem uniformAverageError (n e left right : Int) (hn : 0<n)
    (h₁ : (n*n)*(left-right)≤(n*n)*e) (h₂ : (n*n)*(right-left)≤(n*n)*e) :
    -e ≤ left-right ∧ left-right ≤ e := by
  have hp : 0 < n*n := Int.mul_pos hn hn
  have a := (Int.mul_le_mul_left hp).mp h₁
  have b := (Int.mul_le_mul_left hp).mp h₂
  omega

end BGS.NativeNearCriticalHolonomyBoxDepolarizationFinite
