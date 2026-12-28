import Std

/-! Finite algebraic kernels for varying observation weights and sparse
monitored triples. Normalized Weyl, analytical gap and W6 trace identities
are proved in the mathematical companion, not in these arithmetic lemmas. -/
namespace Bgs.VaryingWeightSparseCalendarFinite

/-- The later anchor uses its own weight n; the initial weight l multiplies
both the anchor and the added later-stripe label s. -/
theorem anchor_stripe (l n w s rest : Int) :
  rest+l*(n*w+s)=(rest+w*(l*n))+l*s := by grind

/-- Disjoint good triples occupy 3 positions each. -/
theorem triple_count (m d : Nat) (h : 3*m≤d) : m≤d/3 := by omega

def factorProduct : List (Bool×Rat) → Rat
 | [] => 1
 | a::xs => a.2*factorProduct xs

def goodCount : List (Bool×Rat) → Nat
 | [] => 0
 | a::xs => (if a.1 then 1 else 0)+goodCount xs

def capProduct (q : Rat) : List (Bool×Rat) → Rat
 | [] => 1
 | a::xs => (if a.1 then q else 1)*capProduct q xs

theorem cap_nonneg (q : Rat) (hq : 0≤q) (xs : List (Bool×Rat)) :
  0≤capProduct q xs := by
  induction xs with
  | nil =>
    change (0:Rat)≤1
    decide
  | cons a xs ih =>
    simp only [capProduct]
    have h : 0≤(if a.1 then q else 1) := by
      split
      · exact hq
      · decide
    exact Rat.mul_nonneg h ih

/-- Multiply disjoint good triple contractions (cap q) interspersed with
arbitrary projection/free factors (cap 1). -/
theorem sparse_product_bound (q : Rat) (hq : 0≤q) (xs : List (Bool×Rat))
    (h : ∀ a∈xs, 0≤a.2 ∧ a.2≤(if a.1 then q else 1)) :
  factorProduct xs≤capProduct q xs := by
  induction xs with
  | nil => simp [factorProduct,capProduct]
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b∈xs, 0≤b.2 ∧ b.2≤(if b.1 then q else 1) := by
      intro b hb
      exact h b (by simp [hb])
    have htail := ih ht
    have h1 := Rat.mul_le_mul_of_nonneg_left htail ha.1
    have h2 := Rat.mul_le_mul_of_nonneg_right ha.2 (cap_nonneg q hq xs)
    simp only [factorProduct,capProduct]
    exact Rat.le_trans h1 h2

/-- The cap product is exactly the q-th power for the number of good
triples, since every unspecified/coarse factor's cap equals one. -/
theorem cap_power (q : Rat) (xs : List (Bool×Rat)) :
  capProduct q xs=q^(goodCount xs) := by
  induction xs with
  | nil => simp [capProduct,goodCount]
  | cons a xs ih =>
    simp only [capProduct,goodCount,ih]
    cases h : a.1
    · simp
    · simp only [if_true]
      rw [Nat.add_comm 1 (goodCount xs),Rat.pow_succ,Rat.mul_comm]

end Bgs.VaryingWeightSparseCalendarFinite
#print axioms Bgs.VaryingWeightSparseCalendarFinite.anchor_stripe
#print axioms Bgs.VaryingWeightSparseCalendarFinite.triple_count
#print axioms Bgs.VaryingWeightSparseCalendarFinite.sparse_product_bound
#print axioms Bgs.VaryingWeightSparseCalendarFinite.cap_power
