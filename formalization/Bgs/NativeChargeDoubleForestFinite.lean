import Std
/-! Exact finite Gram/Parseval and geometric-pattern kernels. Analytic packet
estimates, the physical W6 identification and a spectral limit are not asserted
to have been fully formalized. -/
namespace Bgs.NativeChargeDoubleForest

def s {α : Type} : List α → (α → Int) → Int
  | [], _ => 0
  | i::is, f => f i + s is f

theorem s_congr {α : Type} (xs : List α) (f g : α → Int)
    (h : ∀ i, f i = g i) : s xs f=s xs g := by
  induction xs with
  | nil => rfl
  | cons i xs ih => simp only [s, h i, ih]

theorem s_add {α : Type} (xs : List α) (f g : α → Int) :
    s xs (fun x => f x + g x)=s xs f+s xs g := by
  induction xs with
  | nil => rfl
  | cons i xs ih => simp only [s, ih]; omega

theorem s_scale {α : Type} (a : Int) (xs : List α) (f : α → Int) :
    s xs (fun x => a * f x)=a*s xs f := by
  induction xs with
  | nil => simp [s]
  | cons i xs ih => simp only [s, ih, Int.mul_add]

theorem s_zero {α : Type} (xs : List α) : s xs (fun _ => 0)=0 := by
  induction xs with
  | nil => rfl
  | cons i xs ih => simp only [s, ih, Int.add_zero]

theorem s_swap {α β : Type} (xs : List α) (ys : List β) (f : α → β → Int) :
    s xs (fun x => s ys (f x))=s ys (fun y => s xs (fun x => f x y)) := by
  induction xs with
  | nil => exact (s_zero ys).symm
  | cons i xs ih =>
    change s ys (f i)+s xs (fun x => s ys (f x)) =
           s ys (fun y => f i y + s xs (fun x => f x y))
    rw [s_add, ih]

theorem s_cross {α β : Type} (xs : List α) (ys : List β) (f : α → Int)
    (g : β → Int) : s xs f * s ys g = s xs (fun i => s ys (fun j => f i*g j)) := by
  calc s xs f * s ys g = s ys g * s xs f := Int.mul_comm _ _
       _ = s xs (fun i => s ys g*f i) := (s_scale (s ys g) xs f).symm
       _ = s xs (fun i => s ys (fun j => f i*g j)) := by
          apply s_congr; intro i; rw [s_scale, Int.mul_comm]

/-- Every finite real-integer analysis/synthesis pair with the displayed
tight Gram action on this vector satisfies exact Parseval. The frame may
be Fourier-Walsh and the vector may contain signed amplitudes. -/
theorem finite_gram_parseval {α κ : Type} (xs : List α) (cs : List κ)
    (K : κ → α → Int) (f : α → Int) (n : Int)
    (frame : ∀ i, s cs (fun c => K c i * s xs (fun j => K c j*f j)) = n*f i) :
    s cs (fun c => (s xs (fun i => K c i*f i))^2) = n*s xs (fun i => (f i)^2) := by
  calc
    s cs (fun c => (s xs (fun i => K c i*f i))^2)
      = s cs (fun c => s xs (fun i => f i*(K c i * s xs (fun j => K c j*f j)))) := by
        apply s_congr; intro c
        let z := s xs (fun j => K c j*f j)
        change z^2 = s xs (fun i => f i*(K c i*z))
        calc z^2 = z*z := by grind
             _ = s xs (fun i => z*(K c i*f i)) := (s_scale z xs (fun i => K c i*f i)).symm
             _ = s xs (fun i => f i*(K c i*z)) := by
                apply s_congr; intro i; grind
    _ = s xs (fun i => s cs (fun c => f i*(K c i * s xs (fun j => K c j*f j)))) :=
         s_swap cs xs _
    _ = s xs (fun i => n*(f i)^2) := by
        apply s_congr; intro i
        rw [s_scale, frame i]; grind
    _ = n*s xs (fun i => (f i)^2) := s_scale n xs _

/-- Two axes of charge averaging can be interchanged with the word sum. -/
theorem double_charge_fubini {α β γ : Type} (xs : List α) (ys : List β)
    (ws : List γ) (v : α → β → γ → Int) :
    s xs (fun x => s ys (fun y => s ws (v x y))) =
    s ws (fun w => s xs (fun x => s ys (fun y => v x y w))) := by
  calc _ = s xs (fun x => s ws (fun w => s ys (fun y => v x y w))) := by
         apply s_congr; intro x; exact s_swap ys ws (v x)
       _ = _ := s_swap xs ws _

/-- Möbius on the three-label partition lattice: the full common fibre is
restored twice, as distinct from the ordinary pair inclusion-exclusion. -/
theorem exact_triple_distinct (x y z : Nat) :
  (if x ≠ y ∧ x ≠ z ∧ y ≠ z then (1:Int) else 0) =
    1 - (if x=y then 1 else 0) - (if x=z then 1 else 0) -
        (if y=z then 1 else 0) + 2*(if x=y ∧ y=z then 1 else 0) := by
  by_cases a : x=y <;> by_cases b : x=z <;> by_cases c : y=z <;> simp_all

/-- Two actual equality systems need not be statistically independent: multiply
their two finite pointwise Möbius identities before summing. -/
theorem pointwise_two_partitions (i j a b : Int) (hi : i=a) (hj : j=b) : i*j=a*b := by
  rw [hi,hj]

/-- Weighted threshold v=1/6 and mean loss 1/3 force duration mass 1/5,
with no lower bound on the loss from the other clocks. -/
theorem negative_clock_one_fifth (total good rest : Int) (h : total=good+rest)
    (hm : 2*total ≤ 6*good+rest) : total ≤ 5*good := by omega

theorem positive_radical_descriptor (N x y : Int) :
    N*(x-y)=N*x-N*y := Int.mul_sub _ _ _

#print axioms s_congr
#print axioms s_add
#print axioms s_scale
#print axioms s_zero
#print axioms s_swap
#print axioms s_cross
#print axioms finite_gram_parseval
#print axioms double_charge_fubini
#print axioms exact_triple_distinct
#print axioms pointwise_two_partitions
#print axioms negative_clock_one_fifth
#print axioms positive_radical_descriptor
end Bgs.NativeChargeDoubleForest
