import Std
/- Finite algebra of the two-count argument for source 8b385907.
   No asymptotic Gibbs, quantum, or analytic premise is claimed formalized. -/
namespace BGS.NativeCompatibleScalarMomentPowerFinite

def total {α : Type} : List α → (α → Nat) → Nat
 | [], _ => 0
 | x :: xs, f => f x + total xs f

theorem total_add {α : Type} (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total, ih]; omega

theorem total_const {α : Type} (xs : List α) (a : Nat) :
    total xs (fun _ => a) = xs.length * a := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total, ih, Nat.succ_mul, Nat.add_comm]

theorem total_mul_right {α : Type} (xs : List α) (f : α → Nat) (a : Nat) :
    total xs (fun x => f x * a) = total xs f * a := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total, ih, Nat.add_mul]

theorem total_mul_left {α : Type} (xs : List α) (a : Nat) (f : α → Nat) :
    total xs (fun x => a * f x) = a * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total, ih, Nat.mul_add]

theorem total_le {α : Type} (xs : List α) (f g : α → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h₀ : f x ≤ g x := h x (by simp)
    have h₁ : ∀ w ∈ xs, f w ≤ g w := fun w hw => h w (by simp [hw])
    exact Nat.add_le_add h₀ (ih h₁)

theorem swap {α β : Type} (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun x => total ys (f x)) =
    total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [total, total_const]
  | cons x xs ih =>
    simp only [total, ih]
    exact (total_add ys (f x) (fun y => total xs (fun w => f w y))).symm

/-- Energy spreading and multiplicity packing imply the large-set bound.
    inc counts indices, so arbitrary aliases/repeated shifts are permitted. -/
theorem incidenceTail {α β : Type} (high : List α) (sites : List β)
    (inc : α → β → Nat) (energy : β → Nat) (lower cap : Nat)
    (spread : ∀ x ∈ high, lower ≤ total sites (fun y => inc x y * energy y))
    (pack : ∀ y ∈ sites, total high (fun x => inc x y) ≤ cap) :
    high.length * lower ≤ cap * total sites energy := by
  calc
    high.length * lower = total high (fun _ => lower) := (total_const high lower).symm
    _ ≤ total high (fun x => total sites (fun y => inc x y * energy y)) :=
        total_le _ _ _ spread
    _ = total sites (fun y => total high (fun x => inc x y * energy y)) := swap _ _ _
    _ ≤ total sites (fun y => cap * energy y) := by
        apply total_le; intro y hy
        rw [total_mul_right]; exact Nat.mul_le_mul_right _ (pack y hy)
    _ = cap * total sites energy := total_mul_left _ _ _

/-- Rationalized Gram packing: with s²=A/B the weaker second-moment
    inequality than (sJ/2)² ≤ J+(s²/8)J(J-1) already bounds J. -/
theorem gramPacking (A B J : Nat) (hp : 0 < J)
    (h : A*J*J + A*J*J ≤ 8*B*J + A*J*J) : A*J ≤ 8*B := by
  have v : (A*J)*J ≤ (8*B)*J := by omega
  exact Nat.le_of_mul_le_mul_right v hp

/-- Exact one-step dual integer digit cancellation for two lifts with the
    same digit, in the actual L^T chart. -/
theorem differenceOfEqualDigits (x y X Y r s : Int) :
    (3*x-2*y-r)-(3*X-2*Y-r)=3*(x-X)-2*(y-Y) ∧
    (-4*x+3*y-s)-(-4*X+3*Y-s)= -4*(x-X)+3*(y-Y) := by omega

/-- A new index need not mean a new twist: both copies must enter the budget. -/
theorem repeatedAlias (w : Nat) (hw : 0 < w) :
    total [0,0] (fun _ : Nat => w) > total [0] (fun _ => w) := by
  simp only [total]; omega
end BGS.NativeCompatibleScalarMomentPowerFinite
