import Lean

/-! Discrete summation by parts for any finite cut and integer-valued test, and
cleared arithmetic controls for the relative saddle. This is not a Lean proof
of the contour asymptotic or the Sine process limit. -/
namespace Bgs.ArcDiscrepancyHeat
abbrev Data := List (Int × Int)

def jumps (u x : Int) : Data → Int
  | [] => 0
  | (v,y)::t => (v-u)*x+jumps v y t

def slopes (x : Int) : Data → Int
  | [] => 0
  | (v,y)::t => v*(y-x)+slopes y t

def lastProd (u x : Int) : Data → Int
  | [] => u*x
  | (v,y)::t => lastProd v y t

theorem finite_stieltjes_by_parts (u x : Int) (t : Data) :
    jumps u x t + slopes x t = lastProd u x t-u*x := by
  induction t generalizing u x with
  | nil => simp [jumps,slopes,lastProd]
  | cons p t ih =>
    obtain ⟨v,y⟩ := p
    have hh := ih v y
    simp only [jumps,slopes,lastProd]
    grind

theorem closed_discrepancy_dual (x : Int) (t : Data) (h : lastProd 0 x t = 0) :
    jumps 0 x t = -slopes x t := by
  have hh := finite_stieltjes_by_parts 0 x t
  omega

def variation (x : Int) : Data → Nat
  | [] => 0
  | (_,y)::t => (y-x).natAbs+variation y t

theorem discrete_arc_variation_bound (D : Nat) (x : Int) (t : Data)
    (h : ∀ p ∈ t, p.1.natAbs ≤ D) :
    (slopes x t).natAbs ≤ D*variation x t := by
  induction t generalizing x with
  | nil => simp [slopes,variation]
  | cons p t ih =>
    obtain ⟨v,y⟩ := p
    have h₁ : v.natAbs ≤ D := h (v,y) (by simp)
    have h₂ : (slopes y t).natAbs ≤ D*variation y t :=
      ih y (fun p hp => h p (List.mem_cons_of_mem _ hp))
    simp only [slopes,variation,Nat.mul_add]
    calc
      _ ≤ (v*(y-x)).natAbs+(slopes y t).natAbs := Int.natAbs_add_le _ _
      _ = v.natAbs*(y-x).natAbs+(slopes y t).natAbs := by rw [Int.natAbs_mul]
      _ ≤ _ := Nat.add_le_add (Nat.mul_le_mul_right _ h₁) h₂

theorem discrete_signed_measure_bound (D : Nat) (x : Int) (t : Data)
    (h : lastProd 0 x t = 0) (hh : ∀ p ∈ t, p.1.natAbs ≤ D) :
    (jumps 0 x t).natAbs ≤ D*variation x t := by
  rw [closed_discrepancy_dual _ _ h,Int.natAbs_neg]
  exact discrete_arc_variation_bound _ _ _ hh

theorem square_lower_quarter (d t : Int) (ht : 0 ≤ t) (hd : t ≤ 4*d) :
    t^2 ≤ 16*d^2 := by
  have z := Int.mul_nonneg (show 0 ≤ 4*d-t by omega) (show 0 ≤ 4*d+t by omega)
  grind

theorem saddle_strip_cleared (d t : Int) (ht : 0 ≤ t) (h₁ : t ≤ 4*d) (h₂ : d ≤ t) :
    t*d+2*t^2 ≤ 64*d^2 := by
  have a := square_lower_quarter d t ht h₁
  have b := Int.mul_nonneg ht (show 0 ≤ t-d by omega)
  have c := Int.sq_nonneg t
  grind

theorem central_strip_cleared (num den : Int) (ha : 0 ≤ num) (hd : 64*num ≤ den) :
    -4*den+12*num ≤ -den := by omega

theorem confluence_widening (before after target D gamma : Int)
    (h₀ : before ≤ target+D) (h₁ : after ≤ before+2*gamma) :
    after ≤ target+D+2*gamma := by omega

theorem factorial_two (x : Int) : x^2=x*(x-1)+x := by grind
theorem factorial_three (x : Int) : x^3=x*(x-1)*(x-2)+3*x*(x-1)+x := by grind
theorem odd_comb_support_guard : (15:Nat) ∣ 135 ∧ ¬(15:Nat) ∣ 134 := by decide
theorem sharp_strict_threshold : (0:Nat)<1 ∧ 0<49 ∧ (7:Nat)*7=49 := by decide

#print axioms finite_stieltjes_by_parts
#print axioms closed_discrepancy_dual
#print axioms discrete_arc_variation_bound
#print axioms discrete_signed_measure_bound
#print axioms square_lower_quarter
#print axioms saddle_strip_cleared
#print axioms central_strip_cleared
#print axioms confluence_widening
#print axioms factorial_two
#print axioms factorial_three
#print axioms odd_comb_support_guard
#print axioms sharp_strict_threshold
end Bgs.ArcDiscrepancyHeat
