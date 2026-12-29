import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel

open scoped BigOperators Kronecker
namespace Bgs.MarkedCalendarSeamConstituents

-- TRACE1933: finite character average, independent chronological factors.
theorem nontrivial_character_sum (z : ℂ) (N : ℕ)
    (h : z^N=1) (hn : z≠1) : (∑ k ∈ Finset.range N, z^k)=0 := by
  have hsum := geom_sum_mul z N
  rw [h,sub_self] at hsum
  exact (mul_eq_zero.mp hsum).resolve_right (sub_ne_zero.mpr hn)

theorem trivial_character_sum (N : ℕ) :
    (∑ _k ∈ Finset.range N, (1:ℂ))=(N:ℂ) := by simp

theorem independent_factor_product {R I J : Type*} [Semiring R]
    [Fintype I] [Fintype J] (A : I → R) (B : J → R) :
    (∑ i, ∑ j, A i*B j)=(∑ i, A i)*(∑ j, B j) := by
  simp only [Finset.sum_mul,Finset.mul_sum]
  exact Finset.sum_comm

def chronologicalChoices {R : Type*} [Monoid R] : List (List R) → List R
  | [] => [1]
  | l::ls => l.flatMap (fun x => (chronologicalChoices ls).map (fun y => x*y))

theorem exact_chronological_sum {R : Type*} [Semiring R]
    (ls : List (List R)) :
    (chronologicalChoices ls).sum=(ls.map List.sum).prod := by
  have sm (x : R) (l : List R) : (l.map (x*·)).sum=x*l.sum := by
    induction l with
    | nil => simp
    | cons y ys ih => simp [ih,mul_add]
  induction ls with
  | nil => simp [chronologicalChoices]
  | cons l ls ih =>
    have hf (l₀ : List R) (l₁ : List R) :
        (l₀.flatMap (fun x => l₁.map (x*·))).sum=l₀.sum*l₁.sum := by
      induction l₀ with
      | nil => simp
      | cons x xs ihx =>
        simp only [List.flatMap_cons,List.sum_append,List.sum_cons,sm,ihx,add_mul]
    simp only [chronologicalChoices,List.map_cons,List.prod_cons,hf,ih]

theorem trace_entry_conjugation {I : Type*} [Fintype I] (A : Matrix I I ℂ) :
    Matrix.trace (A.map star)=star (Matrix.trace A) := by
  simp only [Matrix.trace,Matrix.diag,Matrix.map_apply,star_sum]

theorem mixed_tensor_trace {I J : Type*} [Fintype I] [Fintype J]
    (A : Matrix I I ℂ) (B : Matrix J J ℂ) :
    Matrix.trace (A ⊗ₖ B.map star)=Matrix.trace A * star (Matrix.trace B) := by
  rw [Matrix.trace_kronecker,trace_entry_conjugation]

-- TRACE1934: raw coherent square-mass algebra, not absolute path sums.
theorem raw_signed_square_trace {I : Type*} [Fintype I] (A : Matrix I I ℂ) :
    Matrix.trace (A ⊗ₖ A)=(Matrix.trace A)^2 := by
  rw [Matrix.trace_kronecker,pow_two]

theorem raw_positive_square_trace {I : Type*} [Fintype I] (A : Matrix I I ℂ) :
    Matrix.trace (A ⊗ₖ A.map star)=(‖Matrix.trace A‖^2 : ℝ) := by
  rw [mixed_tensor_trace]
  change Matrix.trace A * (starRingEnd ℂ) (Matrix.trace A)=_
  rw [Complex.mul_conj,Complex.sq_norm]

theorem cross_energy_reversal {I : Type*} [Fintype I]
    (σ : Equiv.Perm I) (z : I → ℂ)
    (h : ∀ i, z (σ i)=star (z i)) :
    (∑ i, (z i).re*(z i).im)=0 := by
  have he := Equiv.sum_comp σ (fun i => (z i).re*(z i).im)
  simp only [h,Complex.star_def,Complex.conj_re,Complex.conj_im,mul_neg,Finset.sum_neg_distrib] at he
  linarith

theorem real_imag_mass {I : Type*} [Fintype I] (z : I → ℂ) :
    (∑ i, ‖z i‖^2)= (∑ i, (z i).re^2)+(∑ i, (z i).im^2) := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Complex.normSq_eq_norm_sq,Complex.normSq_apply]
  ring

theorem signed_real_mass {I : Type*} [Fintype I] (z : I → ℂ) :
    (∑ i, (z i^2).re)= (∑ i, (z i).re^2)-(∑ i, (z i).im^2) := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [pow_two,Complex.mul_re]
  ring

theorem separate_real_imag_mass {I : Type*} [Fintype I] (z : I → ℂ) (M S : ℝ)
    (hm : (∑ i, ‖z i‖^2)=M) (hs : (∑ i, (z i^2).re)=S) :
    ((∑ i, (z i).re^2)=(M+S)/2) ∧ ((∑ i, (z i).im^2)=(M-S)/2) := by
  rw [real_imag_mass] at hm
  rw [signed_real_mass] at hs
  constructor <;> linarith

theorem complete_record_remove {I : Type*} [Fintype I] [DecidableEq I]
    (z : I → ℂ) (w : I) :
    (∑ i ∈ Finset.univ.erase w, z i^2)= (∑ i, z i^2)-z w^2 := by
  apply eq_sub_of_add_eq
  exact Finset.sum_erase_add _ _ (Finset.mem_univ w)


theorem complete_positive_record_remove {I : Type*} [Fintype I] [DecidableEq I]
    (z : I → ℂ) (w : I) :
    (∑ i ∈ Finset.univ.erase w, ‖z i‖^2)= (∑ i, ‖z i‖^2)-‖z w‖^2 := by
  apply eq_sub_of_add_eq
  exact Finset.sum_erase_add _ _ (Finset.mem_univ w)

theorem max_mass_times_budget {I : Type*} [Fintype I]
    (z : I → ℂ) (M : ℝ) (h : ∀ i, ‖z i‖≤M) :
    ∑ i, ‖z i‖^2≤ M*∑ i, ‖z i‖ := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [pow_two]
  exact mul_le_mul_of_nonneg_right (h i) (norm_nonneg _)

-- TRACE1935: exact signed coefficient l1 and chronological telescoping.
theorem signed_pushforward_l1 {I J R : Type*} [Fintype I] [Fintype J]
    [NormedAddCommGroup R] [DecidableEq J] (p : I → J) (a : I → R) :
    ∑ j, ‖∑ i, if p i=j then a i else 0‖ ≤ ∑ i, ‖a i‖ := by
  calc
    _ ≤ ∑ j, ∑ i, ‖if p i=j then a i else 0‖ :=
      Finset.sum_le_sum (fun _ _ => norm_sum_le _ _)
    _ = _ := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      simp [apply_ite norm,eq_comm]

theorem signed_convolution_l1 {I J K R : Type*} [Fintype I] [Fintype J]
    [NormedRing R] [Fintype K] [DecidableEq K] (p : I × J → K) (a : I → R)
    (b : J → R) :
    (∑ k, ‖∑ x : I × J, if p x=k then a x.1*b x.2 else 0‖) ≤
      (∑ i, ‖a i‖)*(∑ j, ‖b j‖) := by
  calc
    _ ≤ ∑ x : I × J, ‖a x.1*b x.2‖ :=
      signed_pushforward_l1 p (fun x => a x.1*b x.2)
    _ ≤ ∑ x : I × J, ‖a x.1‖*‖b x.2‖ :=
      Finset.sum_le_sum (fun x _ => norm_mul_le _ _)
    _ = _ := by
      rw [Fintype.sum_prod_type]
      simp only [Finset.mul_sum,Finset.sum_mul]
      exact Finset.sum_comm

theorem product_difference_budget {R : Type*} [NormedRing R]
    (A B C D : R) :
    ‖A*B-C*D‖ ≤ ‖A-C‖*‖B‖+‖C‖*‖B-D‖ := by
  have h : A*B-C*D=(A-C)*B+C*(B-D) := by
    rw [sub_mul,mul_sub]
    abel
  rw [h]
  exact (norm_add_le _ _).trans (add_le_add (norm_mul_le _ _) (norm_mul_le _ _))

theorem chronological_product_difference {R : Type*} [NormedRing R]
    [NormOneClass R] (xs : List (R×R))
    (ha : ∀ x∈xs, ‖x.1‖≤1) (hb : ∀ x∈xs, ‖x.2‖≤1) :
    ‖(xs.map Prod.fst).prod-(xs.map Prod.snd).prod‖ ≤
      (xs.map (fun x => ‖x.1-x.2‖)).sum := by
  have pn (ls : List R) (h : ∀ a ∈ ls, ‖a‖≤1) : ‖ls.prod‖≤1 := by
    induction ls with
    | nil => simp
    | cons x xs ih =>
      rw [List.prod_cons]
      calc
        _ ≤ ‖x‖*‖xs.prod‖ := norm_mul_le _ _
        _ ≤ 1*1 := mul_le_mul (h x (by simp)) (ih (fun y hy => h y (by simp [hy]))) (norm_nonneg _) zero_le_one
        _ = _ := by simp
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.prod_cons,List.sum_cons]
    have hb' : ‖(xs.map Prod.fst).prod‖≤1 := by
      apply pn
      intro y hy
      obtain ⟨z,hz,rfl⟩:=List.mem_map.mp hy
      exact ha z (by simp [hz])
    have hi := ih (fun y hy => ha y (by simp [hy])) (fun y hy => hb y (by simp [hy]))
    have hx := product_difference_budget x.1 (xs.map Prod.fst).prod x.2 (xs.map Prod.snd).prod
    calc
      _ ≤ ‖x.1-x.2‖ * ‖(xs.map Prod.fst).prod‖ +
          ‖x.2‖ * ‖(xs.map Prod.fst).prod-(xs.map Prod.snd).prod‖ := hx
      _ ≤ ‖x.1-x.2‖*1+1*((xs.map (fun x => ‖x.1-x.2‖)).sum) :=
        add_le_add (mul_le_mul_of_nonneg_left hb' (norm_nonneg _))
          (mul_le_mul (hb x (by simp)) hi (norm_nonneg _) zero_le_one)
      _ = _ := by simp

theorem signed_normalization_error (a b : ℂ) (t : ℝ) (ht : 0<t)
    (E : ℝ) (h : ‖a-(t:ℂ)*b‖≤E) :
    ‖a/(t:ℂ)-b‖≤E/t := by
  have hn : (t:ℂ)≠0 := by exact_mod_cast ne_of_gt ht
  have he : a/(t:ℂ)-b=(a-(t:ℂ)*b)/(t:ℂ) := by
    field_simp
  rw [he,norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos ht]
  exact div_le_div_of_nonneg_right h ht.le

-- TRACE1936: actual rectangular cyclic trace and matrix rank telescoping.
theorem rectangular_fold_trace {I J : Type*} [Fintype I] [Fintype J]
    (Jmap : Matrix I J ℂ) (M : Matrix J J ℂ) (V : Matrix I I ℂ)
    (Jstar : Matrix J I ℂ) :
    Matrix.trace (V*Jmap*M*Jstar)=Matrix.trace (M*Jstar*V*Jmap) := by
  calc
    _ = Matrix.trace ((Jstar*V*Jmap)*M) := by
      rw [Matrix.trace_mul_comm]
      simp only [Matrix.mul_assoc]
    _ = _ := by simpa only [Matrix.mul_assoc] using Matrix.trace_mul_comm (Jstar*V*Jmap) M

theorem boundary_mark_cyclic {I : Type*} [Fintype I]
    (K F Q : Matrix I I ℂ) :
    Matrix.trace (K*Q*F)=Matrix.trace (F*K*Q) := by
  rw [Matrix.trace_mul_comm,Matrix.mul_assoc]

theorem unitary_seam_hs_identity {I : Type*} [Fintype I]
    (U : ℤ → Matrix I I ℂ) (hm : ∀ a b,U (a+b)=U a*U b)
    (hc : ∀ a,U (-a)=(U a).conjTranspose) (a b : ℤ) :
    Matrix.trace (U a*(U b).conjTranspose)=Matrix.trace (U (a-b)) := by
  rw [← hc,← hm,sub_eq_add_neg]

theorem rank_add_bound {I : Type*} [Fintype I] (A B : Matrix I I ℂ) :
    (A+B).rank≤A.rank+B.rank := by
  unfold Matrix.rank
  rw [Matrix.mulVecLin_add]
  exact (Submodule.finrank_mono (LinearMap.range_add_le A.mulVecLin B.mulVecLin)).trans
    (Submodule.finrank_add_le_finrank_add_finrank _ _)

theorem noncommutative_power_difference_step {R : Type*} [Ring R]
    (A B : R) (n : ℕ) :
    A^(n+1)-B^(n+1)=(A^n-B^n)*A+B^n*(A-B) := by
  rw [pow_succ,pow_succ,sub_mul,mul_sub]
  abel

theorem actual_rank_power_difference {I : Type*} [Fintype I] [DecidableEq I]
    (A B : Matrix I I ℂ) (n : ℕ) :
    (A^n-B^n).rank≤n*(A-B).rank := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [noncommutative_power_difference_step]
    have h1 := Matrix.rank_mul_le_left (A^n-B^n) A
    have h2 := Matrix.rank_mul_le_right (B^n) (A-B)
    calc
      _ ≤ ((A^n-B^n)*A).rank + (B^n*(A-B)).rank := rank_add_bound _ _
      _ ≤ n*(A-B).rank+(A-B).rank := add_le_add (h1.trans ih) h2
      _ = _ := by rw [Nat.succ_mul]

#print axioms nontrivial_character_sum
#print axioms trivial_character_sum
#print axioms independent_factor_product
#print axioms exact_chronological_sum
#print axioms trace_entry_conjugation
#print axioms mixed_tensor_trace
#print axioms raw_signed_square_trace
#print axioms raw_positive_square_trace
#print axioms cross_energy_reversal
#print axioms real_imag_mass
#print axioms signed_real_mass
#print axioms separate_real_imag_mass
#print axioms complete_record_remove
#print axioms complete_positive_record_remove
#print axioms max_mass_times_budget
#print axioms signed_pushforward_l1
#print axioms signed_convolution_l1
#print axioms product_difference_budget
#print axioms chronological_product_difference
#print axioms signed_normalization_error
#print axioms rectangular_fold_trace
#print axioms boundary_mark_cyclic
#print axioms unitary_seam_hs_identity
#print axioms rank_add_bound
#print axioms noncommutative_power_difference_step
#print axioms actual_rank_power_difference

end Bgs.MarkedCalendarSeamConstituents
