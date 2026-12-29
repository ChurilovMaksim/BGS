import Std
/-! Genuine finite weighted-graph min-cut bounds, arbitrary edge energies and
translated covering-mass kernels. The infinite homoclinic/physical limit is not
claimed to have been formalized. -/
namespace Bgs.NativeGraphMincutActivation
abbrev Edge (α : Type) := α × α × Nat
def sum {α : Type} : List α → (α → Nat) → Nat
 | [], _ => 0
 | x::xs,f => f x +sum xs f

theorem sum_mono {α : Type} (xs : List α) (f g : α → Nat) (h : ∀ x, f x≤g x) :
    sum xs f≤sum xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih => exact Nat.add_le_add (h x) ih

theorem sum_scale {α : Type} (xs : List α) (f : α → Nat) (d : Nat) :
    sum xs (fun x => d*f x)=d*sum xs f := by
  induction xs with
  | nil => simp [sum]
  | cons x xs ih => simp only [sum,ih,Nat.mul_add]

def crossing {α β : Type} [DecidableEq β] (a : α → β) (e : Edge α) : Nat :=
 if a e.1=a e.2.1 then 0 else e.2.2
def member {α β : Type} [DecidableEq β] (a : α → β) (z : β) (x : α) : Bool :=
 decide (a x=z)

theorem one_color_cut {α β : Type} [DecidableEq β] (a : α → β) (z : β) (e : Edge α) :
    crossing (member a z) e ≤ crossing a e := by
  by_cases H : a e.1=a e.2.1
  · simp [crossing,member,H]
  · simp only [crossing,H,if_false]
    split <;> omega

/-- All crossings include the whole rooted cut of every one color class. -/
theorem sum_one_color_cut {α β : Type} [DecidableEq β] (a : α → β) (z : β)
    (es : List (Edge α)) : sum es (crossing (member a z)) ≤sum es (crossing a) :=
  sum_mono _ _ _ (one_color_cut a z)

/-- Charge any nontrivial homoclinic difference at least d on every crossing edge. -/
theorem graph_energy_lower {α β : Type} [DecidableEq β] (es : List (Edge α))
    (a : α → β) (energy : α → α → Nat) (d : Nat)
    (h : ∀ i j, a i≠a j → d≤energy i j) :
    d*sum es (crossing a) ≤ sum es (fun e => e.2.2*energy e.1 e.2.1) := by
  rw [← sum_scale]
  apply sum_mono
  intro e
  by_cases H : a e.1=a e.2.1
  · simp [crossing,H]
  · simp only [crossing,H,if_false]
    rw [Nat.mul_comm d]
    exact Nat.mul_le_mul_left _ (h _ _ H)

theorem graph_mincut_lower {α β : Type} [DecidableEq β] (a : α → β) (z : β)
    (es : List (Edge α)) (energy : α → α → Nat) (d c : Nat)
    (H : c≤sum es (crossing (member a z))) (h : ∀ i j, a i≠a j → d≤energy i j) :
    d*c ≤ sum es (fun e => e.2.2*energy e.1 e.2.1) := by
  exact Nat.le_trans (Nat.mul_le_mul_left _ (Nat.le_trans H (sum_one_color_cut a z es)))
        (graph_energy_lower es a energy d h)

/-- Every edge of the explicit two-colour cut contributes exactly zero or
d times its weight, irrespective of how that edge is oriented. -/
theorem two_color_energy {α : Type} (es : List (Edge α)) (b : α → Bool) (d : Nat) :
    sum es (fun e => if b e.1=b e.2.1 then 0 else e.2.2*d)=d*sum es (crossing b) := by
  rw [← sum_scale]
  induction es with
  | nil => rfl
  | cons e es ih =>
    simp only [sum,ih]
    by_cases H : b e.1=b e.2.1 <;> simp [crossing,H,Nat.mul_comm]

/-- Every point of a positive finite measure has a map into a marked set;
account for the multiplicity to infer a true fraction, not independence. -/
theorem cover_mass (assigned source target c J : Nat)
    (hs : c*source≤assigned) (ht : assigned≤J*target) : c*source≤J*target :=
  Nat.le_trans hs ht

/-- Unpacking multiplicities also applies when the diagonal normalization is tiny. -/
theorem positive_scale (a b k : Nat) (h : a≤b) : a^k≤b^k := Nat.pow_le_pow_left h k

#print axioms sum_mono
#print axioms sum_scale
#print axioms one_color_cut
#print axioms sum_one_color_cut
#print axioms graph_energy_lower
#print axioms graph_mincut_lower
#print axioms two_color_energy
#print axioms cover_mass
#print axioms positive_scale
end Bgs.NativeGraphMincutActivation
