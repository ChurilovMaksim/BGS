import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators
namespace Bgs.CollectiveChargeGapConstituents

-- TRACE1929: the exact finite covariance/charge decomposition on coincidence classes.
theorem class_indicator_resolution {J : Type*} [Fintype J] [DecidableEq J]
    (a b : J) :
    (∑ k : J, if a=k ∧ b=k then (1:ℝ) else 0) = if a=b then 1 else 0 := by
  by_cases h : a=b
  · subst b; simp
  · simp [h, show ∀ k : J, ¬ (a=k ∧ b=k) from
      fun k hk => h (hk.1.trans hk.2.symm)]

theorem covariance_class_energy {I J : Type*} [Fintype I] [Fintype J]
    [DecidableEq J] (c : I → J) (a : I → ℝ) :
    (∑ i, ∑ j, if c i=c j then a i*a j else 0)
      = ∑ k : J, (∑ i, if c i=k then a i else 0)^2 := by
  classical
  simp only [pow_two,Finset.sum_mul,Finset.mul_sum]
  conv_rhs => rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  conv_rhs => rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  by_cases h : c i=c j
  · simp [h,mul_comm]
  · rw [if_neg h]
    symm
    apply Finset.sum_eq_zero
    intro k _
    by_cases hi : c i=k
    · have hj : c j≠k := fun hj => h (hi.trans hj.symm)
      simp [hi,hj]
    · simp [hi]

theorem zero_class_energy {I J : Type*} [Fintype I] [Fintype J]
    [DecidableEq J] (c : I → J) (a : I → ℝ)
    (h : (∑ i, ∑ j, if c i=c j then a i*a j else 0)=0) :
    ∀ k : J, (∑ i, if c i=k then a i else 0)=0 := by
  rw [covariance_class_energy] at h
  intro k
  have hk := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg
    (∑ i, if c i=j then a i else 0))).mp h k (Finset.mem_univ k)
  exact sq_eq_zero_iff.mp hk

theorem class_charge_variance {I J : Type*} [Fintype I] [Fintype J]
    [DecidableEq J] (c : I → J) (a : I → ℝ) (v : ℝ) (hv : 0<v)
    (h : v * (∑ i, ∑ j, if c i=c j then a i*a j else 0)=0) :
    ∀ k : J, (∑ i, if c i=k then a i else 0)=0 := by
  exact zero_class_energy c a ((mul_eq_zero.mp h).resolve_left (ne_of_gt hv))

theorem charge_count_equivalence {I J : Type*} [Fintype I] [Fintype J]
    [DecidableEq J] (out inc : I → J)
    (h : ∀ k : J, (∑ i : I, ((if out i=k then (1:ℤ) else 0) -
                       (if inc i=k then 1 else 0)))=0) :
    ∀ k : J, ((Finset.univ : Finset I).filter (fun i => out i=k)).card =
      ((Finset.univ : Finset I).filter (fun i => inc i=k)).card := by
  intro k
  have hk := h k
  rw [Finset.sum_sub_distrib] at hk
  have he := sub_eq_zero.mp hk
  rw [← Finset.sum_filter,← Finset.sum_filter] at he
  exact_mod_cast (by simpa using he :
    ((Finset.univ.filter (fun i => out i=k)).card : ℤ)=
      ((Finset.univ.filter (fun i => inc i=k)).card : ℤ))

-- TRACE1930: exact cyclic shift and seam Schur bounds.
theorem cyclic_commutation_shift {n : ℕ} [NeZero n]
    (f : ZMod n → ZMod n) (hf : ∀ a, f (a+1)=f a+1) :
    ∀ a, f a=f 0+a := by
  have hc : ∀ k : ℕ, f (k : ZMod n)=f 0+(k : ZMod n) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.cast_succ,hf,ih,add_assoc]
  intro a
  simpa only [ZMod.natCast_zmod_val] using hc a.val

theorem complex_seam_column_bound {I : Type*} [Fintype I]
    (a b : I → ℂ) (ha : ∑ i, ‖a i‖^2 ≤1) (hb : ∑ i, ‖b i‖^2 ≤1) :
    ∑ i, ‖a i*b i‖ ≤1 := by
  have h : ∀ i : I, 2*‖a i*b i‖ ≤ ‖a i‖^2+‖b i‖^2 := by
    intro i
    rw [norm_mul]
    nlinarith [sq_nonneg (‖a i‖-‖b i‖)]
  have hs : (∑ i : I, 2*‖a i*b i‖) ≤ ∑ i : I, (‖a i‖^2+‖b i‖^2) :=
    Finset.sum_le_sum (fun i _ => h i)
  rw [← Finset.mul_sum,Finset.sum_add_distrib] at hs
  linarith

theorem bounded_trace {I : Type*} [Fintype I] (A : Matrix I I ℂ)
    (M : ℝ) (h : ∀ i, ‖A i i‖≤M) :
    ‖Matrix.trace A‖ ≤ Fintype.card I * M := by
  unfold Matrix.trace
  calc
    _ ≤ ∑ i, ‖A i i‖ := norm_sum_le _ _
    _ ≤ ∑ _i : I, M := Finset.sum_le_sum (fun i _ => h i)
    _ = _ := by simp

theorem degree_two_cycle_cap {R : Type*} [NormedRing R] [NormOneClass R]
    (a : List R) (L : ℝ) (hL : 0≤L) (h : ∀ x ∈ a, ‖x‖≤L) :
    ‖a.prod‖≤L^a.length := by
  induction a with
  | nil => simp
  | cons x xs ih =>
    simp only [List.prod_cons,List.length_cons,pow_succ]
    exact (norm_mul_le _ _).trans (by
      rw [mul_comm (L^xs.length) L]
      exact mul_le_mul (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))
        (norm_nonneg _) hL)

theorem fewer_cycle_suppression (L : ℝ) (hL : 1≤L) (c q : ℕ) (hc : c<q) :
    L^c/L^q ≤ 1/L := by
  have hpos : 0<L := by linarith
  have hp : L^(c+1)≤L^q := pow_le_pow_right₀ hL hc
  rw [div_le_div_iff₀ (pow_pos hpos _) hpos,one_mul]
  simpa [pow_succ] using hp

-- TRACE1931: actual Hilbert expectation perturbation and two-step loss amplification.
theorem expectation_difference {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (A : E →L[ℂ] E) (x y : E)
    (hx : ‖x‖=1) (hy : ‖y‖=1) :
    ‖inner ℂ x (A x)-inner ℂ y (A y)‖ ≤ 2*‖A‖*‖x-y‖ := by
  have he : inner ℂ x (A x)-inner ℂ y (A y) =
      inner ℂ (x-y) (A x)+inner ℂ y (A (x-y)) := by
    rw [map_sub,inner_sub_left,inner_sub_right]; ring
  rw [he]
  have h1 : ‖inner ℂ (x-y) (A x)‖ ≤ ‖x-y‖*‖A‖ := by
    calc
      _ ≤ ‖x-y‖*‖A x‖ := norm_inner_le_norm _ _
      _ ≤ ‖x-y‖*(‖A‖*‖x‖) := mul_le_mul_of_nonneg_left (A.le_opNorm x) (norm_nonneg _)
      _ = _ := by rw [hx,mul_one]
  have h2 : ‖inner ℂ y (A (x-y))‖≤‖A‖*‖x-y‖ := by
    calc
      _ ≤ ‖y‖*‖A (x-y)‖ := norm_inner_le_norm _ _
      _ ≤ ‖y‖*(‖A‖*‖x-y‖) := mul_le_mul_of_nonneg_left (A.le_opNorm (x-y)) (norm_nonneg _)
      _ = _ := by rw [hy,one_mul]
  exact (norm_add_le _ _).trans (by nlinarith only [h1,h2])

theorem two_step_even_decay {R : Type*} [NormedRing R] [NormOneClass R]
    (T : R) (ρ : ℝ) (_hρ : 0≤ρ) (h : ‖T*T‖≤ρ) (k : ℕ) :
    ‖T^(2*k)‖≤ρ^k := by
  rw [pow_mul]
  exact (norm_pow_le _ _).trans (pow_le_pow_left₀ (norm_nonneg _) (by simpa [pow_two] using h) _)

theorem two_step_odd_decay {R : Type*} [NormedRing R] [NormOneClass R]
    (T : R) (ρ : ℝ) (hρ : 0≤ρ) (ht : ‖T‖≤1) (h : ‖T*T‖≤ρ) (k : ℕ) :
    ‖T^(2*k+1)‖≤ρ^k := by
  rw [pow_succ]
  calc
    _ ≤ ‖T^(2*k)‖*‖T‖ := norm_mul_le _ _
    _ ≤ ρ^k*1 := mul_le_mul (two_step_even_decay T ρ hρ h k) ht (norm_nonneg _) (pow_nonneg hρ _)
    _ = _ := by rw [mul_one]

theorem contraction_power_exp (δ : ℝ) (_hδ : 0≤δ) (h1 : δ≤1) (k : ℕ) :
    (1-δ)^k≤Real.exp (-(k:ℝ)*δ) := by
  have h := Real.add_one_le_exp (-δ)
  have h' : 1-δ≤Real.exp (-δ) := by linarith
  rw [show -(k:ℝ)*δ=(k:ℝ)*(-δ) by ring,Real.exp_nat_mul]
  exact pow_le_pow_left₀ (by linarith) h' k

theorem paired_gap_exp {R : Type*} [NormedRing R] [NormOneClass R]
    (T : R) (δ : ℝ) (hδ : 0≤δ) (h1 : δ≤1) (ht : ‖T‖≤1)
    (h : ‖T*T‖≤1-δ) (k : ℕ) :
    ‖T^(2*k+1)‖≤Real.exp (-(k:ℝ)*δ) :=
  (two_step_odd_decay T (1-δ) (by linarith) ht h k).trans
    (contraction_power_exp δ hδ h1 k)

-- TRACE1932: exact finite overlap weights of absolute spectral values,
-- and rank/count witnesses. No infinite-dimensional spectator claim here.
theorem abs_overlap_energy {I J : Type*} [Fintype I] [Fintype J]
    (a : I → ℝ) (b : J → ℝ) (p : I → J → ℝ) (hp : ∀ i j, 0≤p i j) :
    (∑ i, ∑ j, p i j*(|a i|-|b j|)^2) ≤
      ∑ i, ∑ j, p i j*(a i-b j)^2 := by
  apply Finset.sum_le_sum
  intro i _
  apply Finset.sum_le_sum
  intro j _
  have h := abs_abs_sub_abs_le_abs_sub (a i) (b j)
  apply mul_le_mul_of_nonneg_left _ (hp i j)
  have hh := pow_le_pow_left₀ (abs_nonneg (|a i|-|b j|)) h 2
  simpa only [sq_abs] using hh

theorem weighted_energy_row {I J : Type*} [Fintype I] [Fintype J]
    (a : I → ℝ) (p : I → J → ℝ) (hp : ∀ i, ∑ j, p i j=1) :
    (∑ i, ∑ j, p i j*(a i)^2) = ∑ i, (a i)^2 := by
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_mul,hp,one_mul]

theorem weighted_energy_column {I J : Type*} [Fintype I] [Fintype J]
    (b : J → ℝ) (p : I → J → ℝ) (hp : ∀ j, ∑ i, p i j=1) :
    (∑ i, ∑ j, p i j*(b j)^2) = ∑ j, (b j)^2 := by
  rw [Finset.sum_comm]
  exact weighted_energy_row b (fun j i => p i j) hp

theorem real_overlap_energy_identity {I J : Type*} [Fintype I] [Fintype J]
    (a : I → ℝ) (b : J → ℝ) (p : I → J → ℝ)
    (hr : ∀ i, ∑ j, p i j=1) (hc : ∀ j, ∑ i, p i j=1) :
    (∑ i, ∑ j, p i j*(a i-b j)^2) =
      (∑ i, (a i)^2)+(∑ j, (b j)^2)-2*(∑ i, ∑ j, p i j*a i*b j) := by
  have h : (∑ i, ∑ j, p i j*(a i-b j)^2) =
      ∑ i, ∑ j, (p i j*a i^2+p i j*b j^2-2*(p i j*a i*b j)) := by
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [h]
  simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum]
  rw [weighted_energy_row a p hr,weighted_energy_column b p hc]

theorem independent_coordinate_witness {I J : Type*} [Fintype I]
    (v : I → J → ℂ) (w : I → J)
    [DecidableEq I] (h : ∀ i j, v i (w j)=if i=j then 1 else 0) :
    LinearIndependent ℂ v := by
  rw [Fintype.linearIndependent_iff]
  intro g hg j
  have he := congrFun hg (w j)
  simp only [Finset.sum_apply,Pi.smul_apply,smul_eq_mul,Pi.zero_apply,h] at he
  simpa using he


theorem permutation_label_injective {I K : Type*} (label : I → K)
    (h : Function.Injective label) :
    Function.Injective (fun p : Equiv.Perm I => label ∘ p) := by
  intro p q heq
  apply Equiv.ext
  intro i
  exact h (congrFun heq i)

theorem distinct_label_permutation_independence {I K : Type*}
    [Fintype I] [DecidableEq I] [DecidableEq K]
    (label : I → K) (h : Function.Injective label) :
    LinearIndependent ℂ (fun p : Equiv.Perm I =>
      fun x : I → K => if x = label ∘ p then (1:ℂ) else 0) := by
  apply independent_coordinate_witness _ (fun q : Equiv.Perm I => label ∘ q)
  intro p q
  have hi := permutation_label_injective label h
  by_cases he : p=q
  · subst q; simp
  · have hn : label ∘ q ≠ label ∘ p := fun H => he (hi H).symm
    simp [he,hn]


theorem permutation_matrix_independence {I K : Type*} [Fintype I]
    [DecidableEq I] [DecidableEq K] (label : I → K)
    (h : Function.Injective label) :
    LinearIndependent ℂ (fun p : Equiv.Perm I =>
      fun xy : (I → K) × (I → K) =>
        if xy.1 = xy.2 ∘ p then (1:ℂ) else 0) := by
  apply independent_coordinate_witness _ (fun q : Equiv.Perm I => (label ∘ q,label))
  intro p q
  have hi := permutation_label_injective label h
  by_cases he : p=q
  · subst q; simp
  · have hn : label ∘ q ≠ label ∘ p := fun H => he (hi H).symm
    simp [he,hn]

def chargeFiberEquiv (k n : ℕ) [NeZero n] (a : Fin k → ZMod n) :
    {x : Fin (k+1) → ZMod n // (∑ i : Fin k, a i*x i.castSucc)+x (Fin.last k)=0}
      ≃ (Fin k → ZMod n) where
  toFun x i := x.1 i.castSucc
  invFun x := ⟨Fin.snoc x (-∑ i : Fin k, a i*x i), by simp⟩
  left_inv x := by
    apply Subtype.ext
    funext i
    cases i using Fin.lastCases with
    | last =>
      simp only [Fin.snoc_last]
      exact (eq_neg_of_add_eq_zero_right x.2).symm
    | cast i => simp
  right_inv x := by funext i; simp

theorem charge_fibre_card (k n : ℕ) [NeZero n] (a : Fin k → ZMod n) :
    Fintype.card {x : Fin (k+1) → ZMod n //
      (∑ i : Fin k, a i*x i.castSucc)+x (Fin.last k)=0} = n^k := by
  rw [Fintype.card_congr (chargeFiberEquiv k n a)]
  simp

#print axioms class_indicator_resolution
#print axioms covariance_class_energy
#print axioms zero_class_energy
#print axioms class_charge_variance
#print axioms charge_count_equivalence
#print axioms cyclic_commutation_shift
#print axioms complex_seam_column_bound
#print axioms bounded_trace
#print axioms degree_two_cycle_cap
#print axioms fewer_cycle_suppression
#print axioms expectation_difference
#print axioms two_step_even_decay
#print axioms two_step_odd_decay
#print axioms contraction_power_exp
#print axioms paired_gap_exp
#print axioms abs_overlap_energy
#print axioms weighted_energy_row
#print axioms weighted_energy_column
#print axioms real_overlap_energy_identity
#print axioms independent_coordinate_witness
#print axioms permutation_label_injective
#print axioms distinct_label_permutation_independence
#print axioms permutation_matrix_independence
#print axioms charge_fibre_card

end Bgs.CollectiveChargeGapConstituents
