import Std
/-! Finite algebra of the all-winding continuum result. The arbitrary finite bilinear
orthogonality contraction below covers the real and imaginary component expansions
of a character transform; it does not assert or formalize the analytic Poisson estimates. -/
namespace BGS.NativeAllWindingPoissonFinite
universe u v w
def sig {α : Type u} : List α → (α → Int) → Int
| [], _ => 0
| x :: xs, f => f x + sig xs f

theorem sig_add {α : Type u} (xs : List α) (f g : α → Int) :
    sig xs (fun x => f x + g x) = sig xs f + sig xs g := by
  induction xs with
  | nil => simp [sig]
  | cons _ xs h => simp [sig, h]; omega

theorem sig_mul {α : Type u} (xs : List α) (f : α → Int) (a : Int) :
    sig xs f * a = sig xs (fun x => f x * a) := by
  induction xs with
  | nil => simp [sig]
  | cons _ xs h => simp [sig, Int.add_mul, h]

theorem mul_sig {α : Type u} (a : Int) (xs : List α) (f : α → Int) :
    a * sig xs f = sig xs (fun x => a * f x) := by
  induction xs with
  | nil => simp [sig]
  | cons _ xs h => simp [sig, Int.mul_add, h]

theorem sig_zero {α : Type u} (xs : List α) : sig xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons _ xs h => simp [sig, h]

theorem interchange {α : Type u} {β : Type v} (xs : List α) (ys : List β) (f : α → β → Int) :
    sig xs (fun x => sig ys (f x)) = sig ys (fun y => sig xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [sig, sig_zero]
  | cons x xs h => simp [sig, h, sig_add]

theorem whole_character_bilinear {α : Type u} {β : Type v} {γ : Type w}
    (xs : List α) (ys : List β) (cs : List γ) (v : α → Int) (w : β → Int)
    (a : γ → α → Int) (b : γ → β → Int) :
    sig cs (fun c => sig xs (fun x => v x * a c x) * sig ys (fun y => w y * b c y)) =
    sig xs (fun x => sig ys (fun y => (v x * w y) * sig cs (fun c => a c x * b c y))) := by
  have row (c : γ) :
      sig xs (fun x => v x * a c x) * sig ys (fun y => w y * b c y) =
      sig xs (fun x => sig ys (fun y => (v x * w y) * (a c x * b c y))) := by
    rw [sig_mul]
    apply congrArg (sig xs)
    funext x
    rw [mul_sig]
    apply congrArg (sig ys)
    funext y
    grind
  calc
    _ = sig cs (fun c => sig xs (fun x => sig ys (fun y => (v x * w y) * (a c x * b c y)))) :=
      congrArg (sig cs) (funext row)
    _ = sig xs (fun x => sig cs (fun c => sig ys (fun y => (v x * w y) * (a c x * b c y)))) :=
      interchange cs xs _
    _ = _ := by
      apply congrArg (sig xs)
      funext x
      rw [interchange]
      apply congrArg (sig ys)
      funext y
      exact (mul_sig _ _ _).symm

/-- All characters permitted by the full physical linear return, never a partial dual. -/
theorem coordinate_seam (a d a1 d1 p h j : Int)
    (ha : a1 = 3*a+2*d-p*h) (hd : d1 = 4*a+3*d-p*j) :
    a1-3*a-2*d = -p*h ∧ d1-3*d-4*a = -p*j := by grind
/-- One lifted closing edge gives the full winding character, including momentum. -/
theorem full_winding_character (nq np a d a1 d0 p h : Int) (ha : a1 = 3*a+2*d-p*h) :
    np*d0 + nq*(2*d+3*a) = a1*nq+d0*np+p*(h*nq) := by grind
/-- Twice the action correction on the true final branch, including its half phase. -/
theorem last_edge_half_winding (s q nq np : Int) :
    2*(s-np*q-3*nq*nq) - (2*s-2*np*q-np*nq) = np*nq-6*nq*nq := by grind
/-- Endpoint/measure powers are polynomial per bad variable. -/
theorem local_power_budget (v p l : Nat) (h : 2*p+3 ≤ l) (hv : 1 ≤ v) :
    2*p*v+v+1 ≤ l*v := by
  have h1 := Nat.mul_le_mul_right v h
  have h2 : (2*p+3)*v = 2*p*v+3*v := by grind
  omega
end BGS.NativeAllWindingPoissonFinite
#print axioms BGS.NativeAllWindingPoissonFinite.whole_character_bilinear
#print axioms BGS.NativeAllWindingPoissonFinite.coordinate_seam
#print axioms BGS.NativeAllWindingPoissonFinite.full_winding_character
#print axioms BGS.NativeAllWindingPoissonFinite.last_edge_half_winding
#print axioms BGS.NativeAllWindingPoissonFinite.local_power_budget
