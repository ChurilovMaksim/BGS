import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! TRACE-1471. Algebra after the translated Koopman estimates.
The analytic estimates and the spectral assertions are external to this file. -/
set_option autoImplicit false
namespace Bgs.HistoricalWitnessBounds

def preimage (v : ℤ × ℤ) : ℕ → ℤ × ℤ
  | 0 => v
  | n + 1 => let w := preimage v n
             (3*w.1 + 2*w.2, 4*w.1 + 3*w.2)

/-- A positive label cannot return to vertical degree one in the bare sum. -/
theorem vertical (v : ℤ × ℤ) (hx : 0 ≤ v.1)
    (hne : 1 ≤ v.1 + v.2) (n : ℕ) :
    0 ≤ (preimage v (n+1)).1 ∧ 3 ≤ (preimage v (n+1)).2 := by
  induction n with
  | zero => simp only [preimage]; omega
  | succ n ih => rw [preimage]; dsimp; omega

/-- Two nonzero multipliers among the coordinate characters and their product,
also for the two coordinates of a direction and their sum. -/
theorem two_active {G : Type*} [AddGroup G] (x y : G) (h : x ≠ 0 ∨ y ≠ 0) :
    (x ≠ 0 ∧ y ≠ 0) ∨ (x ≠ 0 ∧ x+y ≠ 0) ∨ (y ≠ 0 ∧ x+y ≠ 0) := by
  by_cases hx : x = 0
  · subst x; simp_all
  by_cases hy : y = 0
  · subst y; simp_all
  exact Or.inl ⟨hx,hy⟩

theorem coordinate_error (d : ℝ)
    (h : d ≤ 2 * (1 / 10^34 + 3 * 10^14 * 20 / 10^35)) :
    d < 2 / 10^19 := by
  exact h.trans_lt (by norm_num)

theorem initial_floor (x y : ℝ) (hx : 1/500 ≤ x) (hy : 1/500 ≤ y) :
    1 / 10^5 < 2 * Real.sqrt 2 * x * y := by
  have hs : (5:ℝ)/4 < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  calc
    _ = 2 * ((5:ℝ)/4) * (1/500) * (1/500) := by norm_num
    _ < 2 * Real.sqrt 2 * (1/500) * (1/500) := by linarith
    _ ≤ _ := by gcongr

private theorem product_error {a b e f : ℂ}
    (ha : ‖a‖ ≤ 300) (hb : ‖b‖ ≤ 300)
    (he : ‖e‖ ≤ 2 / 10^19) (hf : ‖f‖ ≤ 2 / 10^19) :
    ‖(a+e)*(b+f)-a*b‖ ≤ 121 / 10^18 := by
  rw [show (a+e)*(b+f)-a*b = a*f+e*b+e*f by ring]
  calc
    _ ≤ ‖a*f+e*b‖ + ‖e*f‖ := norm_add_le _ _
    _ ≤ ‖a*f‖ + ‖e*b‖ + ‖e*f‖ := add_le_add_left (norm_add_le _ _) _
    _ ≤ 300 * (2/10^19) + (2/10^19) * 300 + (2/10^19) * (2/10^19) := by
      simp only [norm_mul]
      gcongr
    _ ≤ _ := by norm_num

/-- Pairwise independence with an explicit surviving margin. -/
theorem determinant_floor {a b c d e f g h : ℂ}
    (ha : ‖a‖ ≤ 300) (hb : ‖b‖ ≤ 300) (hc : ‖c‖ ≤ 300) (hd : ‖d‖ ≤ 300)
    (he : ‖e‖ ≤ 2/10^19) (hf : ‖f‖ ≤ 2/10^19)
    (hg : ‖g‖ ≤ 2/10^19) (hh : ‖h‖ ≤ 2/10^19)
    (hdet : 1/10^5 < ‖a*d-b*c‖) :
    1/10^5 - 242/10^18 < ‖(a+e)*(d+h)-(b+f)*(c+g)‖ := by
  have err := (norm_sub_le ((a+e)*(d+h)-a*d) ((b+f)*(c+g)-b*c)).trans
    (add_le_add (product_error ha hd he hh) (product_error hb hc hf hg))
  rw [show (a+e)*(d+h)-a*d-((b+f)*(c+g)-b*c) =
      ((a+e)*(d+h)-(b+f)*(c+g))-(a*d-b*c) by ring] at err
  have hdif := norm_sub_norm_le (a*d-b*c) ((a+e)*(d+h)-(b+f)*(c+g))
  rw [norm_sub_rev (a*d-b*c) ((a+e)*(d+h)-(b+f)*(c+g))] at hdif
  linarith

/-- The determinant factor for the eigenprojections of J(x,y) = (-y,x). -/
theorem witness_identity (t x y u v : ℂ) :
    (-y-t*x)*(-v+t*u) - (-v-t*u)*(-y+t*x) = 2*t*(x*v-y*u) := by
  ring

/-- TRACE-363. A binary power computation may reuse either subtree.
The two inputs bound the operator norm and the error for each subtree.
The parent errors are the two terms in the telescoping difference
and one rounding error, all in the same norm. -/
theorem join_error (a b : ℕ) (B η x y e f : ℝ)
    (hB : 1 ≤ B) (hη : 0 ≤ η) (hs : η ≤ B-1) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h1 : x ≤ B^(2*a+1)) (h2 : y ≤ B^(2*b+1))
    (h3 : e ≤ a*η*B^(2*a)) (h4 : f ≤ b*η*B^(2*b)) :
    x*y+η ≤ B^(2*(a+b+1)+1) ∧
    e*y+x*f+η ≤ ((a:ℝ)+b+1)*η*B^(2*(a+b+1)) := by
  have hp : 0 ≤ B := by linarith
  have hr : B^(2*(a+b+1)) = B^(2*a)*B^(2*b)*B^2 := by
    rw [show 2*(a+b+1) = 2*a+2*b+2 by omega, pow_add, pow_add]
  constructor
  · have hm := mul_le_mul h1 h2 hy (by positivity)
    rw [pow_succ, pow_succ] at hm
    have hs' := mul_le_mul_of_nonneg_left (one_le_pow₀ hB (n := 2*(a+b+1)))
      (show 0 ≤ B-1 by linarith)
    rw [hr] at hs'
    rw [pow_succ, hr]
    linarith
  · have hleft := mul_le_mul h3 h2 hy (by positivity)
    have hright := mul_le_mul_of_nonneg_left h4 hx
    have hh := mul_le_mul_of_nonneg_right h1
      (show 0 ≤ (b:ℝ)*η*B^(2*b) by positivity)
    have hstep : B^(2*a+2*b+1) ≤ B^(2*(a+b+1)) :=
      pow_le_pow_right₀ hB (by omega)
    have hu := mul_le_mul_of_nonneg_left hstep
      (show 0 ≤ ((a:ℝ)+b)*η by positivity)
    have hv := mul_le_mul_of_nonneg_left (one_le_pow₀ hB (n := 2*(a+b+1))) hη
    rw [pow_succ, pow_add] at hu
    rw [pow_succ] at hleft hh
    linarith

#print axioms witness_identity
#print axioms join_error
#print axioms vertical
#print axioms two_active
#print axioms coordinate_error
#print axioms initial_floor
#print axioms determinant_floor

end Bgs.HistoricalWitnessBounds
