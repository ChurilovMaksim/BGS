import Mathlib.Analysis.MeanInequalities
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

namespace Bgs.NativeSimultaneousTemporalBondFinite

/-- The noncommuting unitary/inverse labels in a chronological chain. -/
def virtualChain {S : Type*} [Monoid S] (v : S) (xs : List (S × S)) (target : S) : S :=
  match xs with
  | [] => target * v
  | (a,b) :: ys => virtualChain b ys target * (a*v)

theorem virtualChainCancels {S : Type*} [Monoid S] (v : S) (xs : List (S × S)) (target : S)
    (h : ∀ a ∈ xs, a.2*a.1=1) : virtualChain v xs target = target*v := by
  induction xs generalizing v with
  | nil => rfl
  | cons ab ys ih =>
    rcases ab with ⟨a,b⟩
    have hb : b*a=1 := h (a,b) (by simp)
    have hy : ∀ p ∈ ys, p.2*p.1=1 := fun p hp => h p (by simp [hp])
    simp only [virtualChain]
    rw [ih b hy, mul_assoc target b (a*v), ← mul_assoc b a v, hb, one_mul]

/-- Equal-weight AM-GM in the power-root form for squares of the top singular values. -/
theorem equalWeightExterior (m : ℕ) (hm : 0 < m) (z : Fin m → ℝ)
    (hz : ∀ i, 0 ≤ z i) :
    (∏ i, z i) ^ ((m : ℝ)⁻¹) ≤ (∑ i, z i)/(m : ℝ) := by
  have hm' : 0 < (m : ℝ) := by exact_mod_cast hm
  have h := Real.geom_mean_le_arith_mean Finset.univ (fun _ : Fin m => (1:ℝ)) z
    (fun _ _ => by norm_num) (by simpa using hm') (fun i _ => hz i)
  simpa only [Real.rpow_one, one_mul, Finset.sum_const, nsmul_eq_mul, Finset.card_univ,
    Fintype.card_fin, mul_one] using h

/-- The pointwise frame budget multiplies over every temporal interface. -/
theorem simultaneousProduct (n : ℕ) (x y : Fin n → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hxy : ∀ i, x i ≤ y i) : (∏ i, x i) ≤ ∏ i, y i := by
  exact Finset.prod_le_prod (fun i _ => hx i) (fun i _ => hxy i)

/-- A tail sum of singular values controls the minimum of the preceding singulars. -/
theorem approximateTailFloor (M m b s tail : ℝ) (hM : 0 < M) (hm : 0 ≤ m)
    (hs : 0 ≤ s) (h1 : M*b/2 ≤ tail) (h2 : tail ≤ (M-m)*s) : b/2 ≤ s := by
  have hms : 0 ≤ m*s := mul_nonneg hm hs
  by_contra hn
  have hlt : s < b/2 := lt_of_not_ge hn
  nlinarith [mul_pos (sub_pos.mpr hlt) hM]

/-- Number of virtual paths at arbitrary changing bond caps. -/
theorem virtualPathCount {n : ℕ} (d : Fin n → ℕ) :
    Fintype.card (∀ i : Fin n, Fin (d i)) = ∏ i, d i := by simp

end Bgs.NativeSimultaneousTemporalBondFinite
#print axioms Bgs.NativeSimultaneousTemporalBondFinite.virtualChainCancels
#print axioms Bgs.NativeSimultaneousTemporalBondFinite.equalWeightExterior
#print axioms Bgs.NativeSimultaneousTemporalBondFinite.simultaneousProduct
#print axioms Bgs.NativeSimultaneousTemporalBondFinite.approximateTailFloor
#print axioms Bgs.NativeSimultaneousTemporalBondFinite.virtualPathCount
