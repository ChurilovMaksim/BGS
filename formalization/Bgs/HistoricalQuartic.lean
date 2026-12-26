import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! TRACE-103 after the exact five-index identity. The channel enumeration
and the inversion of the series are separate obligations. -/
set_option autoImplicit false
namespace Bgs.HistoricalQuartic

def quartic (a b w : ℝ) : ℝ := w + w^2 + a*w^3 + b*w^4

/-- Applies to a=q₃(x)/2 and b=q₄(x)/6, including the endpoints. -/
theorem quartic_strict (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    {x y : ℝ} (hx : 0 ≤ x) (hxy : x < y) : quartic a b x < quartic a b y := by
  unfold quartic
  have h2 := pow_le_pow_left₀ hx hxy.le 2
  have h3 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxy.le 3) ha
  have h4 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxy.le 4) hb
  linarith

noncomputable def nonlinear (w : ℝ) := w^2 + 53/18*w^3 + 1349/96*w^4
noncomputable def deriv (w : ℝ) := 2*w + 53/6*w^2 + 1349/24*w^3

theorem contraction_budget :
    let r : ℝ := 7/40
    1/9 < (3:ℝ)/26 ∧ 3/26 + nonlinear r < r ∧
    1 - deriv r = 120173/1536000 ∧
    r + 121/12*r^2 < 1 ∧
    1 / ((1-r-121/12*r^2)*(1-deriv r)) - 1 < 24 := by
  norm_num [nonlinear, deriv]

/-- For truncated shifted binomial factors. No lower bound on m relative
to the degree is needed when some factors vanish. -/
theorem product_loss (l : List ℝ) (c : ℝ)
    (hl : ∀ t ∈ l, 0 ≤ t ∧ t ≤ 1 ∧ 1-t ≤ c) :
    0 ≤ l.prod ∧ l.prod ≤ 1 ∧ 1-l.prod ≤ l.length*c := by
  induction l with
  | nil => simp
  | cons a l ih =>
    obtain ⟨ha, ha', hd⟩ := hl a (by simp)
    obtain ⟨hp,hp',he⟩ := ih (fun t ht => hl t (by simp [ht]))
    rw [List.prod_cons, List.length_cons, Nat.cast_add, Nat.cast_one]
    refine ⟨mul_nonneg ha hp, ?_, ?_⟩
    · nlinarith
    · nlinarith [mul_nonneg (sub_nonneg.mpr ha') (sub_nonneg.mpr hp')]

#print axioms quartic_strict
#print axioms contraction_budget
#print axioms product_loss
end Bgs.HistoricalQuartic
