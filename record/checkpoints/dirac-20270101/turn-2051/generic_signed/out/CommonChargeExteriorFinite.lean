import Std
import Std.Tactic

/-! Finite algebra for the common-charge exterior theorem. The tensor
spectral geometry, native LW transversality, operator rank and limit
arguments are in the written proof; these lemmas certify signed digit
uniqueness, exact neighboring clock and partition weights, and scalar
rational identities/primitive rank budget. -/
namespace Bgs.CommonChargeExterior

def encodeFour : List Int → Int
  | [] => 0
  | a :: as => a + 4 * encodeFour as

theorem bounded_digits_zero (xs : List Int)
    (hb : ∀ a ∈ xs, -2 ≤ a ∧ a ≤ 2) (hz : encodeFour xs = 0) :
    ∀ a ∈ xs, a = 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have hp := hb a (by simp)
    have htail : ∀ b ∈ xs, -2 ≤ b ∧ b ≤ 2 := by
      intro b h; exact hb b (by simp [h])
    simp [encodeFour] at hz
    have ha : a = 0 := by omega
    have ht : encodeFour xs = 0 := by omega
    have hrest := ih htail ht
    intro b h
    simp at h
    rcases h with he | hm
    · simpa [he] using ha
    · exact hrest b hm

theorem neighbor_nonzero (d e : Int) (hd : d ≠ 0)
    (he : -2 ≤ e ∧ e ≤ 2) : 3*d+e ≠ 0 := by omega

theorem positive_neighbor (x e : Int) (hx : x ≥ 1)
    (he : -1 ≤ e ∧ e ≤ 1) : 3*x+e > 0 := by omega

theorem negative_neighbor (x e : Int) (hx : x ≤ -1)
    (he : -1 ≤ e ∧ e ≤ 1) : 3*x+e < 0 := by omega

theorem anchor_balance (s : Int) : s + (-s) = 0 := by omega

theorem partition_weight (q : Rat) (m : Nat) (hm : 1 ≤ m) :
    q * q^(m-1) = q^m := by
  have he : m-1+1=m := by omega
  rw [← he]
  simp [Rat.pow_succ, Rat.mul_comm]

theorem mobius_cross_multiply (n b z : Rat) (hb : (n+1)*b=n-1) :
    ((n+1)*z-(n-1))*(1-b*z) = (z-b)*((n+1)-(n-1)*z) := by grind

theorem gate_rewrite (e z : Rat) :
    (1-(1-e)*z)-e*z=1-z := by grind

theorem primitive_form_budget (r0 rj h0 t0 tj z l : Nat)
    (hh : h0≤4*r0) (ht0 : t0≤2*r0) (htj : tj≤2*rj)
    (hz : z≤t0+tj) (hl : l≤h0+z) : l≤6*r0+2*rj := by omega

theorem primitive_pair_budget (r0 ri rj h0 zi zj l : Nat)
    (hh : h0≤4*r0) (hi : zi≤2*r0+2*ri) (hj : zj≤2*r0+2*rj)
    (hl : l≤h0+zi+zj) : l≤8*r0+2*ri+2*rj := by omega

#print axioms bounded_digits_zero
#print axioms partition_weight
#print axioms mobius_cross_multiply
#print axioms primitive_pair_budget
end Bgs.CommonChargeExterior
