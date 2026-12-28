import Std

/-! Algebraic and combinatorial interface only.  The analytic Gibbs
Bowen-ball, pressure normalization, and full shadow estimate are not
formalized by this file. -/

namespace Bgs.LocalGibbsShadowPackingFinite

/-- Only sources are omitted. Graph independence (and exclusion of a
self-loop) forces every selected target date to remain observed. -/
theorem target_stays_observed {V E : Type}
    (keep : V → Prop) (source target : V → E → Prop)
    (hself : ∀ i, keep i → ∀ e, target i e → ¬ source i e)
    (hind : ∀ i j, keep i → keep j → i ≠ j →
      ∀ e, target i e → ¬ source j e)
    (i j : V) (hi : keep i) (hj : keep j)
    (e : E) (ht : target i e) :
    ¬ source j e := by
  by_cases h : i = j
  · subst j
    exact hself i hi e ht
  · exact hind i j hi hj h e ht

/-- A greedy vertex plus at most six neighbors removal pays at most
seven original chunks per kept chunk. -/
theorem greedy_deletion_budget (steps : List Nat)
    (h : ∀ x ∈ steps, x≤7) :
    steps.sum ≤ 7 * steps.length := by
  induction steps with
  | nil => simp
  | cons x tail ih =>
    have hx : x≤7 := h x (by simp)
    have ht : ∀ y ∈ tail, y≤7 := by
      intro y hy
      exact h y (by simp [hy])
    have hn := ih ht
    simp only [List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_one]
    omega

/-- If at least .9 of the retained source length survives chunking
and at least one seventh of those edges survives greedy packing,
the omitted length is at least one tenth of the retained length. -/
theorem omitted_length_margin (B chunks omitted : Nat)
    (hc : 9*B ≤ 10*chunks) (ho : chunks ≤ 7*omitted) :
    B ≤ 10*omitted := by omega

/-- The selected type carries at least half the total certified length;
the final loss remains at least the claimed fraction. -/
theorem two_type_budget (B b d : Nat)
    (hT : B≤2*b) (hD : b≤10*d) :
    B≤20*d := by omega

/-- Actual exact negative-lag native witness in denominator 48:
x=(0,1)/48, lag -1, centered displacement u=(4,2)/48,
both 0 and 1 input vertices of u are in the centered chart,
and the reconstructed one-period point is z=0. -/
theorem native_short_lag_negative_witness :
    ((3:Int)*0+4*1 = 4) ∧ ((2:Int)*0+3*1-1=2) ∧
    ((3:Int)*4-4*2=4) ∧ ((-2:Int)*4+3*2= -2) ∧
    (-48:Int)≤2*4 ∧ 2*4<48 ∧ (-48:Int)≤2*2 ∧ 2*2<48 ∧
    (-48:Int)≤2*(-2) ∧ 2*(-2)<48 := by decide

end Bgs.LocalGibbsShadowPackingFinite

#print axioms Bgs.LocalGibbsShadowPackingFinite.target_stays_observed
#print axioms Bgs.LocalGibbsShadowPackingFinite.greedy_deletion_budget
#print axioms Bgs.LocalGibbsShadowPackingFinite.omitted_length_margin
#print axioms Bgs.LocalGibbsShadowPackingFinite.two_type_budget
#print axioms Bgs.LocalGibbsShadowPackingFinite.native_short_lag_negative_witness
