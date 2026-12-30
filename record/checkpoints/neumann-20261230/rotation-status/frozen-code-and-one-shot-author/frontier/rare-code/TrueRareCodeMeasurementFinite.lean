import Lean
/- Exact finite mass, centered-mode, posterior and arbitrary-channel bound controls,
   not a formalization of the asymptotic analytic theorem. -/
namespace Bgs.TrueRareCodeMeasurement
def squareMass : List Nat → Nat
 | [] => 0
 | x::xs => x*x + squareMass xs
theorem finite_partition_fourth_to_second (xs : List Nat) (k : Nat)
 (h : ∀ a ∈ xs, a ≤ k) : squareMass xs ≤ k * xs.sum := by
 induction xs with
 | nil => simp [squareMass]
 | cons x xs ih =>
  have h₁ : x ≤ k := h x (by simp)
  have h₂ : ∀ a ∈ xs, a ≤ k := by intro a ha; exact h a (by simp [ha])
  simp only [squareMass, List.sum_cons, Nat.mul_add]
  exact Nat.add_le_add (Nat.mul_le_mul_right x h₁) (ih h₂)
theorem finite_cell_mass_below_sum (xs : List Nat) (x : Nat) (hx:x∈xs) :
 x*x ≤ squareMass xs := by
 induction xs with
 | nil => simp at hx
 | cons z zs ih =>
  simp only [List.mem_cons] at hx
  simp only [squareMass]
  rcases hx with rfl | h
  · omega
  · have hh:=ih h; omega
theorem three_cell_adaptive_cover (a b c k : Nat) (ha:a≤k) (hb:b≤k) (hc:c≤k) :
 a+b+c≤3*k := by omega
theorem nonzero_cross_chord_leftover (i j k : Nat) (h:2*k<i+j) :
 0<i+j-2*k := by omega
theorem one_dependent_cross_label (e x y z : Int) :
 x+y+z=e ↔ z=e-x-y := by omega
theorem remove_only_scalar_slot (total r d : Nat) (h : r ≤ total) :
 (total-r)+r+d=total+d := by omega
theorem positive_power_scaled_contraction (a b w : Nat) (n : Nat) (hab:a≤b) :
 w * a^(n+1) ≤ w * (a*b^n) := by
 have hp : a^n ≤ b^n := Nat.pow_le_pow_left hab n
 simpa only [Nat.pow_succ,Nat.mul_comm (a^n) a] using
  Nat.mul_le_mul_left w (Nat.mul_le_mul_left a hp)
theorem integrated_husimi_below_worst (xs : List Nat) (r d : Nat)
 (h : ∀ a ∈ xs, a≤d) (mass:xs.sum=r) :
 squareMass xs ≤ r*d := by
 have hh:=finite_partition_fourth_to_second xs d h
 simpa [mass,Nat.mul_comm] using hh
theorem full_code_probability_from_relative_frobenius (bad energy rank limit : Nat)
 (hb:bad≤energy) (he:energy≤rank*limit) : bad≤rank*limit := Nat.le_trans hb he
theorem large_code_vs_singleton_rank_distinction : (3:Nat)*3>3 := by decide
theorem posterior_reference_numerator (r w p s : Int) :
 r*w-s=r*(w-p)+(r*p-s) := by grind
theorem arbitrary_prior_pushforward_triangle (a b c : Int) :
 (a+b+c).natAbs≤a.natAbs+b.natAbs+c.natAbs := by
 exact Nat.le_trans (Int.natAbs_add_le (a+b) c)
  (Nat.add_le_add_right (Int.natAbs_add_le a b) _)
theorem quantile_moving_cut (z F l lo u up eps width : Int)
 (h₁:l≤z) (h₂:z≤u) (h₃:lo≤F) (h₄:F≤up)
 (h₅:up-lo≤width) (h₆:lo-l≤eps) (h₇:u-up≤eps) :
 z-F≤eps+width ∧ F-z≤eps+width := by omega
#print axioms finite_partition_fourth_to_second
#print axioms finite_cell_mass_below_sum
#print axioms three_cell_adaptive_cover
#print axioms nonzero_cross_chord_leftover
#print axioms one_dependent_cross_label
#print axioms remove_only_scalar_slot
#print axioms positive_power_scaled_contraction
#print axioms integrated_husimi_below_worst
#print axioms full_code_probability_from_relative_frobenius
#print axioms large_code_vs_singleton_rank_distinction
#print axioms posterior_reference_numerator
#print axioms arbitrary_prior_pushforward_triangle
#print axioms quantile_moving_cut
end Bgs.TrueRareCodeMeasurement
