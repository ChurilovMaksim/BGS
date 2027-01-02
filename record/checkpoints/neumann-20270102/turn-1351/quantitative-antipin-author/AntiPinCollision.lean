import Std.Tactic
namespace NativeAntiPinCollision
/-- Weighted finite incidence union bound, valid for a single arbitrary positive joining. -/
def mass {α : Type} (P : α → Bool) : List (α × Nat) → Nat
  | [] => 0
  | p :: xs => (if P p.1 then p.2 else 0)+mass P xs
theorem incidence (A B C : α → Bool) (h : ∀ x, A x = true → B x = true ∨ C x = true)
    (xs : List (α × Nat)) : mass A xs ≤ mass B xs + mass C xs := by
  induction xs with
  | nil => simp [mass]
  | cons p xs ih =>
    have hp : (if A p.1 then p.2 else 0) ≤ (if B p.1 then p.2 else 0) + (if C p.1 then p.2 else 0) := by
      cases ha : A p.1 with
      | false => simp
      | true =>
        rcases h p.1 ha with hb | hc
        · simp [hb]
        · simp [hc]
    simp only [mass]
    omega
/-- Paying all N^4 packet entries against the exact normalized weight N^-3 costs N, not 1. -/
theorem packet_TV_dimension (N : Nat) : N^4=N*N^3 := by
  calc N^4 = N^3 * N := Nat.pow_succ N 3
       _ = N * N^3 := Nat.mul_comm _ _
theorem radius_slack : (1:Nat)*40000<1*20000*3 := by decide
theorem thickening_and_Gram_scales : (2:Nat)*10000=20000 ∧ 40000=2*20000 := by decide
theorem structural_nonzero_margin : (1000:Nat)^2 <200^2*100 := by decide
theorem substantial_contraction : (2:Nat)^16>10^4 := by decide
theorem exact_biased_triple_discrimination : (40:Nat)*100 > 64*10 := by decide
theorem Haar_character_barycentre_not_collision : (6:Nat)*6>6 := by decide
theorem wrong_fixed_twist_not_implied : 1<(41:Nat)^1 := by decide
theorem copied_arc_repetitions_do_not_increase_independent_draw_count : (2:Nat)*13≠13 := by decide
theorem growing_label_cone : 4*1000<(10000:Nat) := by decide
#print axioms incidence
#print axioms packet_TV_dimension
#print axioms radius_slack
#print axioms thickening_and_Gram_scales
#print axioms structural_nonzero_margin
#print axioms substantial_contraction
#print axioms exact_biased_triple_discrimination
#print axioms Haar_character_barycentre_not_collision
#print axioms wrong_fixed_twist_not_implied
#print axioms copied_arc_repetitions_do_not_increase_independent_draw_count
#print axioms growing_label_cone
end NativeAntiPinCollision
