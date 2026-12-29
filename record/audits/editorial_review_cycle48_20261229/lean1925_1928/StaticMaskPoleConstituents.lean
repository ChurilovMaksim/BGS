import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Matrix.Block

open scoped BigOperators
namespace Bgs.StaticMaskPoleConstituents

-- TRACE1925. Endpoint slice factorization and orthogonal aggregation.
theorem endpoint_column_slice {I : Type*} [Fintype I] (u : I → I → ℂ)
    (x : I → ℂ) (i j : I) :
    (∑ a, u i a * star (u j a) * x a) =
      ∑ a, star (u j a) * (u i a * x a) := by
  apply Finset.sum_congr rfl
  intro a _
  ring

theorem endpoint_slice_energy {I : Type*} [Fintype I] (u x : I → ℂ)
    (p : ℝ) (hp : ∀ i, ‖u i‖^2 ≤ p) :
    ∑ i, ‖u i*x i‖^2 ≤ p * ∑ i, ‖x i‖^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [norm_mul,mul_pow]
  exact mul_le_mul_of_nonneg_right (hp i) (sq_nonneg _)

theorem orthogonal_fibre_loss {I : Type*} [Fintype I] (a b : I → ℝ)
    (p : ℝ) (h : ∀ i, a i^2 ≤ p*b i^2) :
    ∑ i, a i^2 ≤ p*(∑ i, b i^2) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i _ => h i)

theorem slice_resolvent_bound {R : Type*} [NormedRing R]
    (C A B : R) (s M : ℝ) (hs : 0≤s) (_hM : 0≤M)
    (hC : ‖C‖≤s) (hA : ‖A‖≤M) (hB : ‖B‖≤1) :
    ‖C*A*B‖ ≤ s*M := by
  calc
    _ ≤ ‖C*A‖*‖B‖ := norm_mul_le _ _
    _ ≤ (‖C‖*‖A‖)*1 := mul_le_mul (norm_mul_le _ _) hB (norm_nonneg _) (by positivity)
    _ ≤ s*M := by simpa using mul_le_mul hC hA (norm_nonneg _) hs


-- Orthogonality is used before adjacent independent contraction factors.
theorem orthogonal_energy {I E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (s : Finset I) (v : I → E)
    (hv : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → inner ℂ (v i) (v j) = 0) :
    ‖∑ i ∈ s, v i‖^2 = ∑ i ∈ s, ‖v i‖^2 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have ho : inner ℂ (v i) (∑ j ∈ s, v j) = 0 := by
      rw [inner_sum]
      exact Finset.sum_eq_zero (fun j hj =>
        hv i (Finset.mem_insert_self _ _) j (Finset.mem_insert_of_mem hj)
          (fun h => hi (h ▸ hj)))
    rw [Finset.sum_insert hi, Finset.sum_insert hi,
      norm_add_sq (𝕜 := ℂ),ho]
    simp only [map_zero,mul_zero,add_zero]
    rw [ih (fun a ha b hb hab =>
      hv a (Finset.mem_insert_of_mem ha) b (Finset.mem_insert_of_mem hb) hab)]

theorem orthogonal_slice_transfer {I E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (s : Finset I) (v w : I → E) (p : ℝ)
    (hv : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → inner ℂ (v i) (v j) = 0)
    (hw : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → inner ℂ (w i) (w j) = 0)
    (h : ∀ i ∈ s, ‖w i‖^2 ≤ p * ‖v i‖^2) :
    ‖∑ i ∈ s, w i‖^2 ≤ p * ‖∑ i ∈ s, v i‖^2 := by
  rw [orthogonal_energy s w hw,orthogonal_energy s v hv,Finset.mul_sum]
  exact Finset.sum_le_sum h

-- TRACE1926. Exact partition-mask complement on actual matrices.
theorem entry_mask_resolution {I J : Type*} (A : Matrix I J ℂ) (p : I → J → Bool) :
    (Matrix.of fun i j => if p i j then A i j else 0) +
    (Matrix.of fun i j => if p i j then 0 else A i j) = A := by
  ext i j
  change (if p i j then A i j else 0)+(if p i j then 0 else A i j)=A i j
  split <;> simp_all

theorem partition_mask_multiplication {I : Type*} [Fintype I]
    (A B : Matrix I I ℂ) (p q : I → I → Bool) (i k : I) :
    ((Matrix.of fun i j => if p i j then A i j else 0) *
       (Matrix.of fun j k => if q j k then B j k else 0)) i k =
    ∑ j, if p i j && q j k then A i j*B j k else 0 := by
  rw [Matrix.mul_apply]
  simp only [Matrix.of_apply]
  apply Finset.sum_congr rfl
  intro j _
  cases p i j <;> cases q j k <;> simp

def bitProduct {R : Type*} [Monoid R] (B C : R) : List Bool → R
  | [] => 1
  | b::bs => (if b then B else C)*bitProduct B C bs

def bitWeight (δ : ℝ) : List Bool → ℝ
  | [] => 1
  | b::bs => (if b then δ else 1+δ)*bitWeight δ bs

theorem bitWeight_nonneg (δ : ℝ) (hδ : 0≤δ) (bs : List Bool) : 0≤bitWeight δ bs := by
  induction bs with
  | nil => simp [bitWeight]
  | cons b bs ih => cases b <;> simp [bitWeight] <;> positivity

theorem bitProduct_bound {R : Type*} [NormedRing R] [NormOneClass R]
    (B C : R) (δ : ℝ) (hδ : 0≤δ) (hB : ‖B‖≤δ) (hC : ‖C‖≤1+δ)
    (bs : List Bool) : ‖bitProduct B C bs‖ ≤ bitWeight δ bs := by
  induction bs with
  | nil => simp [bitProduct,bitWeight]
  | cons b bs ih =>
    cases b
    · simp only [bitProduct,bitWeight,Bool.false_eq_true,if_false]
      exact (norm_mul_le _ _).trans (mul_le_mul hC ih (norm_nonneg _) (by positivity))
    · simp only [bitProduct,bitWeight,if_true]
      exact (norm_mul_le _ _).trans (mul_le_mul hB ih (norm_nonneg _) hδ)

theorem bitWeight_count (δ : ℝ) (bs : List Bool) :
    bitWeight δ bs = δ^(bs.count true)*(1+δ)^(bs.count false) := by
  induction bs with
  | nil => simp [bitWeight]
  | cons b bs ih =>
    cases b <;> simp [bitWeight,ih,pow_succ] <;> ring

theorem complementary_window_excess (η : ℝ) (hη : 0≤η) (n : ℕ) :
    (1+2*η)^(n+1)-(1+η)^(n+1) ≤ (n+1:ℕ)*η*(1+2*η)^n := by
  induction n with
  | zero => simp; linarith
  | succ n ih =>
    push_cast at *
    have hpow : (1+η)^(n+1) ≤ (1+2*η)^(n+1) :=
      pow_le_pow_left₀ (by positivity) (by linarith) _
    rw [pow_succ (1+2*η) (n+1),pow_succ (1+η) (n+1)]
    have h := mul_le_mul_of_nonneg_right ih (show 0≤1+2*η by positivity)
    have h2 := mul_le_mul_of_nonneg_right hpow hη
    rw [pow_succ (1+2*η) n] at h2
    rw [pow_succ (1+2*η) n] at h ⊢
    nlinarith only [h,h2]

-- TRACE1927. Destination mark and adjacent cyclic collision scores.
theorem destination_mark_trace {I : Type*} [Fintype I] (Q : Matrix I I ℂ)
    (f : I → ℂ) :
    Matrix.trace ((Matrix.of fun i j => f i*Q i j)) =
      ∑ i, f i*Q i i := rfl

theorem adjacent_mark_trace {I : Type*} [Fintype I]
    (A B : Matrix I I ℂ) (f g : I → ℂ) :
    Matrix.trace ((Matrix.of fun i j => f i*A i j) *
        (Matrix.of fun j k => g j*B j k)) =
    ∑ i, ∑ j, f i*g j*A i j*B j i := by
  unfold Matrix.trace
  apply Finset.sum_congr rfl
  intro i _
  simp only [Matrix.diag, Matrix.mul_apply, Matrix.of_apply]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem exact_transpose_weight (a : ℂ) : a*star a = (‖a‖^2 : ℝ) := by
  change a * (starRingEnd ℂ) a = _
  rw [Complex.mul_conj,Complex.sq_norm]

theorem rare_indicator_weight {I : Type*} (s : Finset I) (p f : I → ℝ)
    (δ : ℝ) (hp : ∀ i ∈ s, 0≤p i) (hf : ∀ i ∈ s, f i^2 ≤ δ) :
    ∑ i ∈ s, p i*f i^2 ≤ δ*(∑ i ∈ s, p i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [mul_comm δ]
  exact mul_le_mul_of_nonneg_left (hf i hi) (hp i hi)

theorem adjacent_rare_union {I : Type*} (s : Finset I) (p : I → ℝ) (δ : ℝ)
    (h : ∀ i ∈ s, p i ≤ δ) :
    ∑ i ∈ s, p i ≤ (s.card : ℝ)*δ := by
  calc
    _ ≤ ∑ _i ∈ s, δ := Finset.sum_le_sum h
    _ = _ := by simp

-- TRACE1928. Exact real near-one scalar and resolvent correction.
theorem unit_vector_real_loss (a : ℂ) (loss : ℝ)
    (ha : a.im=0) (h : loss=2-2*a.re) :
    (1:ℂ)-a=(loss/2 : ℝ) := by
  apply Complex.ext
  · simp; linarith
  · simp [ha]

theorem inverse_difference_identity {R : Type*} [Ring R]
    (A B X Y : R) (hAX : X*A=1) (hBY : B*Y=1) :
    X-Y=X*(B-A)*Y := by
  rw [mul_sub,sub_mul,mul_assoc X B Y,hBY,mul_one,hAX,one_mul]

theorem coupled_inverse_difference {R : Type*} [NormedRing R]
    (A B X Y b c : R) (M e u v : ℝ)
    (hAX : X*A=1) (hBY : B*Y=1)
    (hX : ‖X‖≤M) (hY : ‖Y‖≤M) (hD : ‖B-A‖≤e)
    (hb : ‖b‖≤u) (hc : ‖c‖≤v) :
    ‖c*(X-Y)*b‖ ≤ v*M*e*M*u := by
  have hM : 0≤M := (norm_nonneg X).trans hX
  have he : 0≤e := (norm_nonneg _).trans hD
  have hv : 0≤v := (norm_nonneg _).trans hc
  rw [inverse_difference_identity A B X Y hAX hBY]
  have h1 : ‖X*(B-A)‖≤M*e := (norm_mul_le _ _).trans (mul_le_mul hX hD (norm_nonneg _) hM)
  have h2 : ‖X*(B-A)*Y‖≤M*e*M := (norm_mul_le _ _).trans (mul_le_mul h1 hY (norm_nonneg _) (by positivity))
  have h3 : ‖c*(X*(B-A)*Y)‖≤v*(M*e*M) := (norm_mul_le _ _).trans (mul_le_mul hc h2 (norm_nonneg _) hv)
  calc
    _ ≤ ‖c*(X*(B-A)*Y)‖*‖b‖ := norm_mul_le _ _
    _ ≤ v*(M*e*M)*u := mul_le_mul h3 hb (norm_nonneg _) (by positivity)
    _ = _ := by ring

theorem pole_shift_exact (a a' q q' lam lam' : ℂ)
    (h : lam=a+q) (h' : lam'=a'+q') :
    lam'-lam=(a'-a)+(q'-q) := by rw [h,h']; ring

theorem pole_shift_bound (a a' q q' lam lam' s : ℂ) (e1 e2 : ℝ)
    (h : lam=a+q) (h' : lam'=a'+q')
    (h1 : ‖(a'-a)-s‖≤e1) (h2 : ‖q'-q‖≤e2) :
    ‖(lam'-lam)-s‖≤e1+e2 := by
  rw [pole_shift_exact a a' q q' lam lam' h h']
  have he : a'-a+(q'-q)-s=(a'-a-s)+(q'-q) := by ring
  rw [he]
  exact (norm_add_le _ _).trans (add_le_add h1 h2)


def allBits : ℕ → List (List Bool)
  | 0 => [[]]
  | n+1 => (allBits n).map (false::·) ++ (allBits n).map (true::·)

theorem complete_bit_expansion {R : Type*} [Ring R] (B C : R) (n : ℕ) :
    ((allBits n).map (bitProduct B C)).sum = (C+B)^n := by
  induction n with
  | zero => simp [allBits,bitProduct]
  | succ n ih =>
    rw [allBits,List.map_append,List.sum_append,List.map_map,List.map_map]
    simp only [Function.comp_def,bitProduct,if_true,Bool.false_eq_true,if_false]
    have h (A : R) (xs : List (List Bool)) :
        (xs.map (fun x => A*bitProduct B C x)).sum =
          A*(xs.map (bitProduct B C)).sum := by
      induction xs with
      | nil => simp
      | cons x xs hip => simp [hip,mul_add]
    rw [h,h,ih,← add_mul,pow_succ']

theorem two_rare_marks (z w : ℂ) (a b : Bool) :
    ((if a then z else 1)*(if b then w else 1) : ℂ)-1 =
      (if a then z-1 else 0)+(if b then w-1 else 0)+
        (if a && b then (z-1)*(w-1) else 0) := by
  cases a <;> cases b <;> simp; ring

theorem marked_scalar_two_type {I : Type*} (s : Finset I) (p : I → ℂ)
    (a b : I → Bool) (z w : ℂ) :
    (∑ i ∈ s, p i*(((if a i then z else 1)*(if b i then w else 1))-1)) =
      (z-1)*(∑ i ∈ s, if a i then p i else 0) +
      (w-1)*(∑ i ∈ s, if b i then p i else 0) +
      (z-1)*(w-1)*(∑ i ∈ s, if a i && b i then p i else 0) := by
  simp only [Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  cases ha : a i <;> cases hb : b i <;> simp <;> ring

open ComplexConjugate in
theorem actual_unit_vector_loss {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (x y : E) (hx : ‖x‖=1) (hy : ‖y‖=1) :
    1-(inner ℂ x y).re = ‖x-y‖^2/2 := by
  rw [norm_sub_sq (𝕜 := ℂ),hx,hy]
  change 1-(inner ℂ x y).re = (1^2-2*(inner ℂ x y).re+1^2)/2
  ring

theorem near_one_power (x ε : ℝ) (hx : 0≤x) (h1 : x≤1)
    (he : 1-ε≤x) (n : ℕ) : 1-(n:ℝ)*ε ≤ x^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    push_cast
    have h := mul_le_mul_of_nonneg_right ih hx
    have hε : 0≤ε := by linarith
    have h' := mul_nonneg (show 0≤(n:ℝ)*ε by positivity) (sub_nonneg.mpr h1)
    nlinarith only [h,h',he]

#print axioms endpoint_column_slice
#print axioms endpoint_slice_energy
#print axioms orthogonal_fibre_loss
#print axioms slice_resolvent_bound
#print axioms orthogonal_energy
#print axioms orthogonal_slice_transfer
#print axioms entry_mask_resolution
#print axioms partition_mask_multiplication
#print axioms bitWeight_nonneg
#print axioms bitProduct_bound
#print axioms bitWeight_count
#print axioms complementary_window_excess
#print axioms destination_mark_trace
#print axioms adjacent_mark_trace
#print axioms exact_transpose_weight
#print axioms rare_indicator_weight
#print axioms adjacent_rare_union
#print axioms unit_vector_real_loss
#print axioms inverse_difference_identity
#print axioms coupled_inverse_difference
#print axioms pole_shift_exact
#print axioms pole_shift_bound
#print axioms complete_bit_expansion
#print axioms two_rare_marks
#print axioms marked_scalar_two_type
#print axioms actual_unit_vector_loss
#print axioms near_one_power

end Bgs.StaticMaskPoleConstituents
