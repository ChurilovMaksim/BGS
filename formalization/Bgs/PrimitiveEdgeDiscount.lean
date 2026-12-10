import Std
/-! An integer Bernoulli bound at the 40,000-iterate sign test in the primitive
edge Hölder argument. This is arithmetic only: it does not verify that a
manifold segment has the claimed expansion or monotone forcing. -/
set_option autoImplicit false
namespace Bgs.PrimitiveEdgeDiscount

/-- Bernoulli after clearing the denominator:
(q/(q+1))^n ≥ 1−n/(q+1) when the right-hand side is positive. -/
theorem geometric_lower (q n : Nat) (hn : n ≤ q+1) :
    (q+1)^n * (q+1-n) ≤ q^n * (q+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (by omega)
    have step : (q+1)*(q+1-(n+1)) ≤ q*(q+1-n) := by
      obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le (show n ≤ q by omega)
      subst q
      have h₁ : n+d+1-(n+1) = d := by omega
      have h₂ : n+d+1-n = d+1 := by omega
      rw [h₁,h₂]
      grind
    have h₁ := Nat.mul_le_mul_left ((q+1)^n) step
    have h₂ := Nat.mul_le_mul_left q prev
    simp only [Nat.pow_succ]
    grind

theorem discount_exceeds_half (q n : Nat) (hq : 0 < q) (hn : 2*n < q+1) :
    (q+1)^n < 2*q^n := by
  have hc := geometric_lower q n (by omega)
  have hgap : q+1 < 2*(q+1-n) := by omega
  have hp := Nat.mul_lt_mul_of_pos_left hgap (Nat.pow_pos hq (n := n))
  by_cases bad : 2*q^n ≤ (q+1)^n
  · have hb := Nat.mul_le_mul_right (q+1-n) bad
    grind
  · omega

/-- Equivalently (1+1/10000000)^(-40000)>1/2. No enormous
40000th power is evaluated by the computation kernel. -/
theorem literal_discount :
    (10000000+1 : Nat)^40000 < 2*(10000000 : Nat)^40000 :=
  discount_exceeds_half 10000000 40000 (by decide) (by decide)

theorem signed_sum_margin_hundredths :
    40000*(3:Nat) = 100*(300+900) := by decide

#print axioms geometric_lower
#print axioms literal_discount
end Bgs.PrimitiveEdgeDiscount
