import Std
/-! Finite algebraic and finite-invariant-weight kernels for the orbit-uniform fidelity theorem.
No claim that the analytic quantization, limiting trace or strip theorem is formally verified. -/
namespace Bgs.ArbitraryOrbitBareEcho

def normQ (x y : Int) := x*x-2*y*y
def disc (A B : Int) := B*B-2*A*A
def tcoord (A B x y : Int) := A*x+B*y
def zcoord (A B x y : Int) := B*x+2*A*y

theorem pell_preserve (x y : Int) : normQ (3*x-4*y) (-2*x+3*y) = normQ x y := by
  simp [normQ]; grind

theorem conic_strip_discriminant (A B x y : Int) :
  zcoord A B x y * zcoord A B x y - 2 * tcoord A B x y * tcoord A B x y =
  disc A B * normQ x y := by simp [zcoord,tcoord,disc,normQ]; grind

theorem strip_inverse_x (A B x y : Int) : B * zcoord A B x y - 2*A*tcoord A B x y = disc A B * x := by
  simp [zcoord,tcoord,disc]; grind

theorem strip_inverse_y (A B x y : Int) : B * tcoord A B x y - A*zcoord A B x y = disc A B * y := by
  simp [zcoord,tcoord,disc]; grind

theorem conic_congruence (A B x y n c : Int) (h : ∃ q, normQ x y = c+n*q) :
  ∃ q, zcoord A B x y*zcoord A B x y-2*tcoord A B x y*tcoord A B x y-disc A B*c=n*q := by
  obtain ⟨q,hq⟩ := h
  refine ⟨disc A B*q,?_⟩
  rw [conic_strip_discriminant,hq]; grind

theorem strip_integer_inverse_differences (A B x y x' y' : Int)
  (h1 : tcoord A B x y=tcoord A B x' y') (h2 : zcoord A B x y=zcoord A B x' y') :
  disc A B*x=disc A B*x' ∧ disc A B*y=disc A B*y' := by
  constructor
  · rw [←strip_inverse_x,←strip_inverse_x A B x' y',h1,h2]
  · rw [←strip_inverse_y,←strip_inverse_y A B x' y',h1,h2]

/-- Integer-weight probability numerators; scaling by total positive weight yields the finite rational law. -/
def mass {α : Type} : List (α × Nat) → (α → Nat) → Nat
  | [],_ => 0
  | (x,w)::xs,f => w*f x + mass xs f

def along {α : Type} (T : α → α) (f : α → Nat) : Nat → α → Nat
  | 0,_ => 0
  | n+1,x => f x + along T f n (T x)

theorem mass_zero {α : Type} (xs : List (α×Nat)) : mass xs (fun _ => 0)=0 := by
  induction xs with
  | nil => rfl
  | cons a xs ih => rcases a with ⟨x,w⟩; simp [mass,ih]

theorem mass_add {α : Type} (xs : List (α×Nat)) (f g : α → Nat) :
  mass xs (fun x => f x+g x)=mass xs f+mass xs g := by
  induction xs with
  | nil => rfl
  | cons a xs ih => rcases a with ⟨x,w⟩; simp [mass,Nat.mul_add,ih]; omega

theorem mass_mono {α : Type} (xs : List (α×Nat)) (f g : α → Nat) (h : ∀ x, f x≤g x) :
  mass xs f≤mass xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons a xs ih => rcases a with ⟨x,w⟩; exact Nat.add_le_add (Nat.mul_le_mul_left w (h x)) ih

theorem exact_invariant_orbit_average {α : Type} (xs : List (α×Nat)) (T : α → α) (f : α → Nat)
  (stationary : ∀ g : α → Nat, mass xs (fun x => g (T x))=mass xs g) (n : Nat) :
  mass xs (along T f n)=n*mass xs f := by
  induction n with
  | zero => change mass xs (fun _ => 0)=0*mass xs f; simp [mass_zero]
  | succ n ih => change mass xs (fun x => f x + along T f n (T x))=(n+1)*mass xs f
                 rw [mass_add,stationary,ih,Nat.add_mul]; simp; omega

theorem invariant_orbit_defect_bound {α : Type} (xs : List (α×Nat)) (T : α → α) (f : α → Nat)
  (stationary : ∀ g : α → Nat, mass xs (fun x => g (T x))=mass xs g) (n C : Nat)
  (control : ∀ x, along T f n x≤C) : n*mass xs f≤mass xs (fun _ => C) := by
  rw [←exact_invariant_orbit_average xs T f stationary n]
  exact mass_mono xs _ _ control

#print axioms pell_preserve
#print axioms conic_strip_discriminant
#print axioms strip_inverse_x
#print axioms strip_inverse_y
#print axioms conic_congruence
#print axioms strip_integer_inverse_differences
#print axioms mass_zero
#print axioms mass_add
#print axioms mass_mono
#print axioms exact_invariant_orbit_average
#print axioms invariant_orbit_defect_bound
end Bgs.ArbitraryOrbitBareEcho
