import Mathlib.Analysis.Fourier.ZMod
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.InnerProductSpace.Trace
import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact finite complex Hilbert-space constituents of TRACE-1851/1852.
These exclude no native gap or asymptotic uncertainty. -/
namespace Bgs.CharacterCutoff
open Module InnerProductSpace
open scoped BigOperators


section Spectral
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

theorem symmetric_expansion (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (x : E) :
    (inner ℂ x (H x)).re = ∑ i : Fin (finrank ℂ E),
        hH.eigenvalues rfl i * ‖inner ℂ (hH.eigenvectorBasis rfl i) x‖^2 := by
  let b := hH.eigenvectorBasis rfl
  have hh : inner ℂ x (H x) =
      ∑ i : Fin (finrank ℂ E), (↑(hH.eigenvalues rfl i *
        ‖inner ℂ (b i) x‖^2):ℂ) := by
    rw [← b.sum_inner_mul_inner]
    apply Finset.sum_congr rfl
    intro i _
    rw [← b.repr_apply_apply,hH.eigenvectorBasis_apply_self_apply,b.repr_apply_apply]
    rw [← inner_conj_symm x,Complex.ofReal_mul,← Complex.normSq_eq_norm_sq,← Complex.mul_conj]
    ac_rfl
  rw [hh,Complex.re_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [Complex.ofReal_re]

/-- The positive form is constructed from the actual finite residual maps. -/
noncomputable def residualForm {ι : Type*} [Fintype ι] (A : ι → E →ₗ[ℂ] F) :
    E →ₗ[ℂ] E := ∑ j, (A j).adjoint.comp (A j)

theorem residualForm_symmetric {ι : Type*} [Fintype ι] (A : ι → E →ₗ[ℂ] F) :
    (residualForm A).IsSymmetric := by
  intro x y
  unfold residualForm
  rw [LinearMap.sum_apply,LinearMap.sum_apply,sum_inner,inner_sum]
  apply Finset.sum_congr rfl
  intro j _
  exact (A j).isSymmetric_adjoint_comp_self x y

theorem residualForm_energy {ι : Type*} [Fintype ι] (A : ι → E →ₗ[ℂ] F) (x : E) :
    (inner ℂ x (residualForm A x)).re = ∑ j, ‖A j x‖^2 := by
  unfold residualForm
  rw [LinearMap.sum_apply,inner_sum,Complex.re_sum]
  apply Finset.sum_congr rfl
  intro j _
  change (inner ℂ x ((A j).adjoint (A j x))).re = _
  rw [(A j).adjoint_inner_right,inner_self_eq_norm_sq_to_K]
  norm_cast

theorem residualForm_trace {ι κ : Type*} [Fintype ι] [Fintype κ]
    (A : ι → E →ₗ[ℂ] F) (b : OrthonormalBasis κ ℂ E) :
    (LinearMap.trace ℂ E (residualForm A)).re = ∑ k, ∑ j, ‖A j (b k)‖^2 := by
  rw [LinearMap.trace_eq_sum_inner _ b,Complex.re_sum]
  simp_rw [residualForm_energy]

theorem eigenvalue_nonneg (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric)
    (hp : ∀ x, 0 ≤ (inner ℂ x (H x)).re) (i : Fin (finrank ℂ E)) :
    0 ≤ hH.eigenvalues rfl i := by
  let b := hH.eigenvectorBasis rfl
  have hh := hp (b i)
  rw [hH.apply_eigenvectorBasis,inner_smul_right,inner_self_eq_norm_sq_to_K,b.norm_eq_one] at hh
  simpa using hh

noncomputable def badIndices (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (u : ℝ) :
    Finset (Fin (finrank ℂ E)) := Finset.univ.filter (fun i => u < hH.eigenvalues rfl i)

noncomputable def goodIndices (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (u : ℝ) :
    Finset (Fin (finrank ℂ E)) := Finset.univ.filter (fun i => hH.eigenvalues rfl i ≤ u)

theorem bad_trace_bound (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric)
    (hp : ∀ x, 0 ≤ (inner ℂ x (H x)).re) (u : ℝ) :
    (badIndices H hH u).card * u ≤ (LinearMap.trace ℂ E H).re := by
  classical
  change _ ≤ RCLike.re ((LinearMap.trace ℂ E) H)
  rw [hH.re_trace_eq_sum_eigenvalues rfl]
  calc
    _ = ∑ i ∈ badIndices H hH u, u := by simp
    _ ≤ ∑ i ∈ badIndices H hH u, hH.eigenvalues rfl i := by
      exact Finset.sum_le_sum (fun i hi => (Finset.mem_filter.mp hi).2.le)
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _ => eigenvalue_nonneg H hH hp i)

noncomputable def goodSynthesis (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (u : ℝ) :
    (goodIndices H hH u → ℂ) →ₗ[ℂ] E :=
  Fintype.linearCombination ℂ (fun i : goodIndices H hH u => hH.eigenvectorBasis rfl i.val)
theorem goodSynthesis_coord_zero (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ)
    (f : goodIndices H hH y → ℂ) (i : Fin (finrank ℂ E))
    (hi : i ∉ goodIndices H hH y) :
    inner ℂ (hH.eigenvectorBasis rfl i) (goodSynthesis H hH y f) = 0 := by
  unfold goodSynthesis
  rw [Fintype.linearCombination_apply,inner_sum]
  apply Finset.sum_eq_zero
  intro j _
  rw [inner_smul_right]
  have hne : i ≠ j.val := by
    intro he
    exact hi (he ▸ j.property)
  rw [orthonormal_iff_ite.mp (hH.eigenvectorBasis rfl).orthonormal,if_neg hne,mul_zero]

theorem goodSynthesis_injective (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) :
    Function.Injective (goodSynthesis H hH y) := by
  apply LinearMap.ker_eq_bot.mp
  apply LinearMap.ker_eq_bot'.mpr
  intro f hf
  let w : goodIndices H hH y → E := fun i => hH.eigenvectorBasis rfl i.val
  have hw : Orthonormal ℂ w := (hH.eigenvectorBasis rfl).orthonormal.comp _ Subtype.val_injective
  ext i
  have hh := hw.inner_right_fintype f i
  rw [← Fintype.linearCombination_apply] at hh
  change inner ℂ (w i) (goodSynthesis H hH y f) = f i at hh
  rw [hf,inner_zero_right] at hh
  exact hh.symm

theorem good_span_budget (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric)
    (hp : ∀ x, 0 ≤ (inner ℂ x (H x)).re) (u : ℝ) :
    (↑(finrank ℂ E - finrank ℂ (goodSynthesis H hH u).range):ℝ)*u ≤ (LinearMap.trace ℂ E H).re := by
  classical
  have hr := (goodSynthesis H hH u).finrank_range_add_finrank_ker
  rw [LinearMap.ker_eq_bot.mpr (goodSynthesis_injective H hH u),finrank_bot,add_zero,
    Module.finrank_pi,Fintype.card_coe] at hr
  have hcard : (badIndices H hH u).card + (goodIndices H hH u).card = finrank ℂ E := by
    have hh := Finset.card_filter_add_card_filter_not (s:=Finset.univ)
      (fun i : Fin (finrank ℂ E) => u < hH.eigenvalues rfl i)
    simpa [badIndices,goodIndices,not_lt] using hh
  have hdiff : finrank ℂ E - finrank ℂ (goodSynthesis H hH u).range = (badIndices H hH u).card := by omega
  rw [hdiff]
  exact bad_trace_bound H hH hp u

theorem good_span_energy (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (u : ℝ)
    (x : E) (hx : x ∈ (goodSynthesis H hH u).range) :
    (inner ℂ x (H x)).re ≤ u*‖x‖^2 := by
  let b := hH.eigenvectorBasis rfl
  rw [symmetric_expansion H hH x,← b.sum_sq_norm_inner_right x,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases hi : i ∈ goodIndices H hH u
  · exact mul_le_mul_of_nonneg_right (Finset.mem_filter.mp hi).2 (sq_nonneg _)
  · obtain ⟨f,hf⟩ := hx
    rw [← hf]
    have hz : inner ℂ (b i) (goodSynthesis H hH u f) = 0 := goodSynthesis_coord_zero H hH u f i hi
    rw [hz]
    simp

/-- All vectors in the same actual low subspace satisfy every residual bound.
The size loss is controlled solely by the finite basis-average energy. -/
theorem simultaneous_residual_cutoff {ι κ : Type*} [Fintype ι] [Fintype κ]
    (A : ι → E →ₗ[ℂ] F) (b : OrthonormalBasis κ ℂ E) (u e : ℝ)
    (hbudget : (∑ k, ∑ j, ‖A j (b k)‖^2) ≤ e * Fintype.card κ) :
    ∃ S : Submodule ℂ E,
      (↑(finrank ℂ E - finrank ℂ S):ℝ)*u ≤ e * Fintype.card κ ∧
      ∀ x ∈ S, ∀ j, ‖A j x‖^2 ≤ u * ‖x‖^2 := by
  classical
  let H := residualForm A
  let hH := residualForm_symmetric A
  have hp : ∀ x, 0 ≤ (inner ℂ x (H x)).re := by
    intro x
    rw [residualForm_energy]
    positivity
  refine ⟨(goodSynthesis H hH u).range,?_,?_⟩
  · exact (good_span_budget H hH hp u).trans ((residualForm_trace A b).le.trans hbudget)
  · intro x hx j
    have he := good_span_energy H hH u x hx
    rw [residualForm_energy] at he
    exact (Finset.single_le_sum (f:=fun i => ‖A i x‖^2) (fun i _ => sq_nonneg _) (Finset.mem_univ j)).trans he

end Spectral

section Orthogonal
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- A fixed vector of a norm-preserving complex map is exactly orthogonal
to every eigenvector at a different phase. -/
theorem phase_orthogonal (U : E →ₗᵢ[ℂ] E) (x y : E) (z : ℂ)
    (hz : z ≠ 1) (hx : U x = z • x) (hy : U y = y) :
    inner ℂ y x = 0 := by
  have hh : inner ℂ (U y) (U x) = inner ℂ y x := U.inner_map_map _ _
  rw [hx,hy,inner_smul_right] at hh
  have hzero : (z-1)*inner ℂ y x = 0 := by linear_combination hh
  exact (mul_eq_zero.mp hzero).resolve_left (sub_ne_zero.mpr hz)

end Orthogonal

section Compression
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

omit [FiniteDimensional ℂ E] in
theorem projection_squared_split (P : E →ₗ[ℂ] E) (hp : P.IsSymmetric)
    (hi : P.comp P = P) (x : E) :
    ‖P x‖^2 + ‖x-P x‖^2 = ‖x‖^2 := by
  have hh : P (P x) = P x := LinearMap.congr_fun hi x
  have hort : inner ℂ (P x) (x-P x) = 0 := by
    rw [hp x (x-P x),map_sub,hh,sub_self,inner_zero_right]
  have h := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero (P x) (x-P x) hort
  rw [add_sub_cancel] at h
  simpa only [pow_two] using h.symm

omit [FiniteDimensional ℂ E] in
theorem projection_contractive (P : E →ₗ[ℂ] E) (hp : P.IsSymmetric)
    (hi : P.comp P = P) (x : E) : ‖P x‖ ≤ ‖x‖ := by
  have h := projection_squared_split P hp hi x
  nlinarith [norm_nonneg (P x),norm_nonneg x,sq_nonneg ‖x-P x‖]

omit [FiniteDimensional ℂ E] in
theorem projection_near_lower (P : E →ₗ[ℂ] E) (x : E) (d : ℝ)
    (hl : ‖x-P x‖ ≤ d*‖x‖) : (1-d)*‖x‖ ≤ ‖P x‖ := by
  have hh := norm_add_le (x-P x) (P x)
  rw [sub_add_cancel] at hh
  linarith

theorem projection_image_dimension (P : E →ₗ[ℂ] E) (S : Submodule ℂ E) (d : ℝ)
    (hd : d < 1) (hl : ∀ x ∈ S, ‖x-P x‖ ≤ d*‖x‖) :
    finrank ℂ (S.map P) = finrank ℂ S := by
  let T := P.domRestrict S
  have ht : Function.Injective T := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    have hh := projection_near_lower P (x:E) d (hl x x.property)
    change P (x:E) = 0 at hx
    rw [hx,norm_zero] at hh
    have hzero : (x:E)=0 := norm_eq_zero.mp (by nlinarith [norm_nonneg (x:E)])
    exact Subtype.ext hzero
  have hr := T.finrank_range_add_finrank_ker
  rw [LinearMap.ker_eq_bot.mpr ht,finrank_bot,add_zero] at hr
  have he : T.range = S.map P := by
    ext x
    constructor
    · rintro ⟨y,hy⟩
      exact ⟨y,y.property,hy⟩
    · rintro ⟨y,hy,hyx⟩
      exact ⟨⟨y,hy⟩,hyx⟩
  rw [he] at hr
  exact hr

omit [FiniteDimensional ℂ E] in
theorem projected_residual_bound (P Q : E →ₗ[ℂ] E) (hp : P.IsSymmetric)
    (hi : P.comp P = P) (hq : ∀ x, ‖Q x‖ ≤ ‖x‖)
    (x : E) (z : ℂ) (d : ℝ) (hd0 : 0 ≤ d) (hd : d<1)
    (hl : ‖x-P x‖ ≤ d*‖x‖) (hr : ‖Q x-z • x‖ ≤ d*‖x‖) :
    ‖P (Q (P (P x)))-z • P x‖ ≤ (2*d/(1-d))*‖P x‖ := by
  have hpp : P (P x) = P x := LinearMap.congr_fun hi x
  rw [hpp]
  have he : P (Q (P x))-z • P x =
      P (Q (P x-x)) + P (Q x-z • x) := by
    rw [map_sub,map_sub,map_sub,map_smul]
    abel
  rw [he]
  have h₁ := projection_contractive P hp hi (Q (P x-x))
  have h₂ := projection_contractive P hp hi (Q x-z • x)
  have h₃ := hq (P x-x)
  rw [norm_sub_rev] at h₃
  have hh := projection_near_lower P x d hl
  have hj : 2*d*‖x‖ ≤ (2*d/(1-d))*‖P x‖ := by
    calc
      _ = (2*d/(1-d))*((1-d)*‖x‖) := by field_simp [show 1-d ≠ 0 by linarith]
      _ ≤ _ := mul_le_mul_of_nonneg_left hh (div_nonneg (by positivity) (by linarith))
  exact (norm_add_le _ _).trans (by linarith)

theorem projected_residual_subspace (P Q : E →ₗ[ℂ] E) (hp : P.IsSymmetric)
    (hi : P.comp P = P) (hq : ∀ x, ‖Q x‖ ≤ ‖x‖)
    (S : Submodule ℂ E) (z : ℂ) (d : ℝ) (hd0 : 0 ≤ d) (hd : d<1)
    (hl : ∀ x ∈ S, ‖x-P x‖ ≤ d*‖x‖)
    (hr : ∀ x ∈ S, ‖Q x-z • x‖ ≤ d*‖x‖) :
    finrank ℂ (S.map P) = finrank ℂ S ∧
      ∀ y ∈ S.map P, ‖P (Q (P y))-z • y‖ ≤ (2*d/(1-d))*‖y‖ := by
  refine ⟨projection_image_dimension P S d hd hl,?_⟩
  rintro y ⟨x,hx,rfl⟩
  exact projected_residual_bound P Q hp hi hq x z d hd0 hd (hl x hx) (hr x hx)

end Compression

section Counts
variable {G H : Type*} [AddCommGroup G] [AddCommGroup H] [Fintype G] [Fintype H]
    [DecidableEq G] [DecidableEq H]

/-- Every temporal phase fibre is genuinely equivalent to the free k-tuple
of labels, since the first label is uniquely determined by the others. -/
noncomputable def sumFiberEquiv (k : ℕ) (t : H) :
    {a : Fin (k+1) → H // ∑ i, a i = t} ≃ (Fin k → H) where
  toFun a := Fin.tail a.val
  invFun a := ⟨Fin.cons (t-∑ i, a i) a,by rw [Fin.sum_univ_succ]; simp⟩
  left_inv a := by
    apply Subtype.ext
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · have h := a.property
      rw [Fin.sum_univ_succ] at h
      simp only [Fin.cons_zero,Fin.tail]
      exact sub_eq_of_eq_add (by simpa [add_comm] using h.symm)
    · simp [Fin.tail]
  right_inv a := by
    funext i
    simp

theorem sum_fibre_card (k : ℕ) (t : H) :
    Fintype.card {a : Fin (k+1) → H // ∑ i, a i = t} = Fintype.card H ^ k := by
  rw [Fintype.card_congr (sumFiberEquiv k t)]
  simp

theorem nonzero_sum_card (k : ℕ) :
    Fintype.card {a : Fin (k+1) → G // ∑ i, a i ≠ 0} =
      Fintype.card G ^ (k+1) - Fintype.card G ^ k := by
  rw [Fintype.card_subtype_compl, sum_fibre_card]
  simp

/-- Exact product population for one temporal slice excluding all zero
column charges, on arbitrary finite abelian groups. -/
theorem character_population (k : ℕ) (t : H) :
    Fintype.card ({a : Fin (k+1) → H // ∑ i, a i = t} ×
        {u : Fin (k+1) → G // ∑ i, u i ≠ 0}) =
      Fintype.card H ^ k * (Fintype.card G ^ (k+1) - Fintype.card G ^ k) := by
  rw [Fintype.card_prod,sum_fibre_card,nonzero_sum_card]

end Counts

section Matrix
open Matrix
open scoped Matrix
variable {n : Type*} [Fintype n] [DecidableEq n]

noncomputable def matVec (A : Matrix n n ℂ) : EuclideanSpace ℂ (n×n) :=
    WithLp.toLp 2 (fun p => A p.1 p.2)

noncomputable def frob (A : Matrix n n ℂ) : ℝ := ‖matVec A‖

omit [DecidableEq n] in
theorem frob_nonneg (A : Matrix n n ℂ) : 0 ≤ frob A := norm_nonneg _

omit [DecidableEq n] in
theorem frob_sq_trace (A : Matrix n n ℂ) :
    frob A ^ 2 = (Aᴴ * A).trace.re := by
  rw [frob,EuclideanSpace.norm_sq_eq]
  unfold Matrix.trace
  rw [Complex.re_sum,Fintype.sum_prod_type]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [Matrix.diag_apply,Matrix.mul_apply,Complex.re_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [Matrix.conjTranspose_apply,Complex.star_def, mul_comm,Complex.mul_conj]
  simp [matVec,Complex.normSq_eq_norm_sq]
  norm_cast

omit [DecidableEq n] in
theorem frob_adjoint (A : Matrix n n ℂ) : frob Aᴴ = frob A := by
  have h : frob Aᴴ ^ 2 = frob A ^ 2 := by
    rw [frob_sq_trace,frob_sq_trace,Matrix.conjTranspose_conjTranspose,Matrix.trace_mul_comm]
  nlinarith [frob_nonneg Aᴴ,frob_nonneg A]

theorem frob_left_unitary (U A : Matrix n n ℂ) (hU : Uᴴ*U=1) :
    frob (U*A) = frob A := by
  have h : frob (U*A)^2 = frob A^2 := by
    rw [frob_sq_trace,frob_sq_trace,Matrix.conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Uᴴ U A,hU,Matrix.one_mul]
  nlinarith [frob_nonneg (U*A),frob_nonneg A]

theorem frob_right_unitary (U A : Matrix n n ℂ) (hU : U*Uᴴ=1) :
    frob (A*U)=frob A := by
  rw [← frob_adjoint (A*U),Matrix.conjTranspose_mul,
    frob_left_unitary Uᴴ Aᴴ (by simpa using hU),frob_adjoint]

omit [DecidableEq n] in
theorem frob_add_le (A B : Matrix n n ℂ) :
    frob (A+B) ≤ frob A+frob B := by
  exact norm_add_le (matVec A) (matVec B)

/-- A genuine matrix conjugation telescope, uniformly over every unitary A.
Dividing by sqrt(card n) gives the normalized Hilbert-Schmidt estimate. -/
theorem conjugation_frob_telescope (U M A : Matrix n n ℂ)
    (hU : Uᴴ*U=1) (hM : Mᴴ*M=1) (hA₁ : Aᴴ*A=1) (hA₂ : A*Aᴴ=1) :
    frob (U*A*Uᴴ-M*A*Mᴴ) ≤ 2*frob (U-M) := by
  have he : U*A*Uᴴ-M*A*Mᴴ = (U-M)*A*Uᴴ+M*A*(U-M)ᴴ := by
    rw [Matrix.conjTranspose_sub,sub_mul,sub_mul,mul_sub]
    abel
  rw [he]
  have h₁ : frob ((U-M)*A*Uᴴ) = frob (U-M) := by
    rw [frob_right_unitary Uᴴ _ (by simpa using hU),frob_right_unitary A _ hA₂]
  have h₂ : frob (M*A*(U-M)ᴴ) = frob (U-M) := by
    rw [Matrix.mul_assoc,frob_left_unitary M _ hM,frob_left_unitary A _ hA₁,frob_adjoint]
  exact (frob_add_le _ _).trans (by rw [h₁,h₂]; linarith)

/-- The normalized vectorized unitary has exactly both full same-sign
marginals I/card n. This uses actual entry contractions, not assumed flatness. -/
theorem unitary_vectorized_marginals (U : Matrix n n ℂ) (_hN : 0 < Fintype.card n)
    (hL : U*Uᴴ=1) (hR : Uᴴ*U=1) (i j : n) :
    ((∑ k, U i k * star (U j k))/(Fintype.card n:ℂ) =
      (if i=j then 1/(Fintype.card n:ℂ) else 0)) ∧
    ((∑ k, star (U k i)*U k j)/(Fintype.card n:ℂ) =
      (if i=j then 1/(Fintype.card n:ℂ) else 0)) := by
  have h1 := congr_fun (congr_fun hL i) j
  have h2 := congr_fun (congr_fun hR i) j
  simp only [Matrix.mul_apply,Matrix.conjTranspose_apply,Matrix.one_apply] at h1 h2
  rw [h1,h2]
  split <;> simp_all

end Matrix

section Collision
open Matrix
open scoped Matrix
variable {n m : Type*} [Fintype n] [Fintype m] [DecidableEq n] [DecidableEq m]

/-- Matrix flattening of a collision state along one leg. The remaining
legs are encoded by an arbitrary injective label of their basis tuples. -/
def collision (b : n → m) (c : n → ℂ) : Matrix n m ℂ :=
  fun i j => if b i=j then c i else 0

omit [Fintype n] in
theorem collision_density (b : n → m) (hb : Function.Injective b) (c : n → ℂ) :
    collision b c * (collision b c)ᴴ =
      Matrix.diagonal (fun i => ((‖c i‖^2:ℝ):ℂ)) := by
  ext i j
  rw [Matrix.mul_apply,Matrix.diagonal_apply]
  by_cases hij : i=j
  · subst j
    rw [if_pos rfl]
    rw [Finset.sum_eq_single (b i)]
    · simp [Matrix.conjTranspose_apply,collision,Complex.mul_conj,Complex.normSq_eq_norm_sq]
    · intro k _ hne
      have hh : b i ≠ k := Ne.symm hne
      simp [collision,hh]
    · simp
  · have hbne : b i ≠ b j := fun h => hij (hb h)
    rw [if_neg hij]
    apply Finset.sum_eq_zero
    intro k _
    simp only [Matrix.conjTranspose_apply,collision]
    by_cases h : b i=k
    · have h' : b j ≠ k := fun he => hbne (h.trans he.symm)
      simp [h,h']
    · simp [h]

/-- Acting by D on the selected leg of the actual collision state yields
exactly its row-weighted squared one-leg cost. -/
theorem collision_weighted_error (D : Matrix n n ℂ) (b : n → m)
    (hb : Function.Injective b) (c : n → ℂ) :
    (∑ i, ∑ j, ‖(D * collision b c) i j‖^2) =
      ∑ r, ‖c r‖^2 * (∑ i, ‖D i r‖^2) := by
  classical
  have he (i : n) (j : m) : (D * collision b c) i j =
      ∑ r, if b r=j then D i r*c r else 0 := by
    simp only [Matrix.mul_apply,collision,mul_ite,mul_zero]
  have hsingle (i : n) (j : m) : ‖(D * collision b c) i j‖^2 =
      ∑ r, if b r=j then ‖D i r‖^2*‖c r‖^2 else 0 := by
    rw [he]
    by_cases hh : ∃ r, b r=j
    · obtain ⟨r,hr⟩ := hh
      have hv : ∀ s : n, b s=j ↔ s=r := fun s => ⟨fun h => hb (h.trans hr.symm),by rintro rfl; exact hr⟩
      simp_rw [hv]
      simp [mul_pow]
    · have hn : ∀ r, ¬b r=j := fun r h => hh ⟨r,h⟩
      simp [hn]
  simp_rw [hsingle]
  calc
    _ = ∑ i, ∑ r, ‖D i r‖^2 * ‖c r‖^2 := by
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro r _
      simp [eq_comm]
    _ = ∑ r, ∑ i, ‖D i r‖^2 * ‖c r‖^2 := Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro r _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      ring

end Collision

section Aperture
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

omit [FiniteDimensional ℂ E] in
theorem projection_defect_energy (P : E →ₗ[ℂ] E) (hp : P.IsSymmetric)
    (hi : P.comp P = P) (x : E) :
    (inner ℂ x (x-P x)).re = ‖x-P x‖^2 := by
  have hh : P (P x) = P x := LinearMap.congr_fun hi x
  have hort : inner ℂ (P x) (x-P x) = 0 := by
    rw [hp x (x-P x),map_sub,hh,sub_self,inner_zero_right]
  have hform : inner ℂ x (x-P x) = inner ℂ (x-P x+P x) (x-P x) := by rw [sub_add_cancel]
  rw [hform]
  rw [inner_add_left,hort,add_zero,inner_self_eq_norm_sq_to_K]
  norm_cast

omit [FiniteDimensional ℂ E] in
/-- Projecting into the literal hard aperture keeps universal fixed-vector
orthogonality exactly whenever the aperture fixes those universal vectors. -/
theorem projection_preserves_orthogonality (P : E →ₗ[ℂ] E) (hp : P.IsSymmetric)
    (S K : Submodule ℂ E) (hS : S ≤ Kᗮ) (hP : ∀ x ∈ K, P x=x) :
    S.map P ≤ Kᗮ := by
  rintro y ⟨x,hx,rfl⟩
  intro k hk
  rw [← hp k x,hP k hk]
  exact hS hx k hk

end Aperture

section Fourier
open ZMod AddChar
variable {J h : ℕ} [NeZero J] [NeZero h]

theorem cyclic_char_norm (q : ZMod J) : ‖stdAddChar q‖ = 1 := by
  exact (toCircle q).norm_coe

theorem cyclic_char_conj (q : ZMod J) : star (stdAddChar q) = stdAddChar (-q) := by
  have hn := cyclic_char_norm q
  have h₁ : stdAddChar q * star (stdAddChar q) = 1 := by
    rw [Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq,hn]
    simp
  have h₂ : stdAddChar q * stdAddChar (-q) = 1 := by
    rw [← map_add_eq_mul,add_neg_cancel,map_zero_eq_one]
  have hne : stdAddChar q ≠ 0 := by
    intro he
    rw [he,norm_zero] at hn
    norm_num at hn
  exact mul_left_cancel₀ hne (h₁.trans h₂.symm)

theorem cyclic_char_sum (q : ZMod J) :
    ∑ r : ZMod J, stdAddChar (q*r) = if q=0 then (J:ℂ) else 0 := by
  split_ifs with hq
  · simp [hq,ZMod.card]
  · exact sum_eq_zero_of_ne_one (isPrimitive_stdAddChar J hq)

noncomputable def clockChar (u : ZMod J) (a : ZMod h) (r : ZMod J) (i : ZMod h) : ℂ :=
    stdAddChar (u*r) * stdAddChar (a*i)

theorem clockChar_norm (u : ZMod J) (a : ZMod h) (r : ZMod J) (i : ZMod h) :
    ‖clockChar u a r i‖ = 1 := by
  rw [clockChar,norm_mul,cyclic_char_norm,cyclic_char_norm,mul_one]

/-- The diagonal clock characters are genuinely orthogonal in the complex
Hilbert-Schmidt inner product over the finite rectangular label set. -/
theorem clockChar_orthogonal (u v : ZMod J) (a b : ZMod h) :
    ∑ r : ZMod J, ∑ i : ZMod h, star (clockChar u a r i)*clockChar v b r i =
      if u=v ∧ a=b then (J:ℂ)*(h:ℂ) else 0 := by
  have he (r : ZMod J) (i : ZMod h) :
      star (clockChar u a r i)*clockChar v b r i =
      stdAddChar ((v-u)*r) * stdAddChar ((b-a)*i) := by
    unfold clockChar
    rw [star_mul, cyclic_char_conj,cyclic_char_conj,sub_mul,sub_mul,sub_eq_add_neg,sub_eq_add_neg,
      map_add_eq_mul,map_add_eq_mul]
    ring
  simp_rw [he,← Finset.mul_sum]
  rw [← Finset.sum_mul,cyclic_char_sum,cyclic_char_sum]
  by_cases hu : u=v <;> by_cases ha : a=b <;> simp [hu,ha,sub_eq_zero,eq_comm]

/-- The cyclic date and column shifts act diagonally on the entire character
basis with precise signs; no approximation of physical clocks is used. -/
theorem clockChar_date_shift (u : ZMod J) (a : ZMod h) (r : ZMod J) (i : ZMod h) :
    clockChar u a r (i-1) = stdAddChar (-a)*clockChar u a r i := by
  unfold clockChar
  rw [mul_sub,mul_one,sub_eq_add_neg,map_add_eq_mul]
  ring

theorem clockChar_column_shift (u : ZMod J) (a : ZMod h) (r : ZMod J) (i : ZMod h) :
    clockChar u a (r-1) i = stdAddChar (-u)*clockChar u a r i := by
  unfold clockChar
  rw [mul_sub,mul_one,sub_eq_add_neg,map_add_eq_mul]
  ring

end Fourier

section Normalization
open Matrix
open scoped Matrix
variable {n m : Type*} [Fintype n] [Fintype m] [DecidableEq n] [DecidableEq m]

/-- Actual normalized HS conjugation estimate, with the dimension factor. -/
theorem normalized_conjugation_telescope (U M A : Matrix n n ℂ)
    (hU : Uᴴ*U=1) (hM : Mᴴ*M=1) (hA₁ : Aᴴ*A=1) (hA₂ : A*Aᴴ=1) :
    frob (U*A*Uᴴ-M*A*Mᴴ)/Real.sqrt (Fintype.card n) ≤
      2*(frob (U-M)/Real.sqrt (Fintype.card n)) := by
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right (conjugation_frob_telescope U M A hU hM hA₁ hA₂) (Real.sqrt_nonneg _)

/-- Flat one-leg density of the uniform raw collision vector, with no
assumption about the dimension of the rest-leg space beyond injection. -/
theorem collision_uniform_density (b : n → m) (hb : Function.Injective b)
    (hn : 0 < Fintype.card n) :
    collision b (fun _ => ((1/Real.sqrt (Fintype.card n):ℝ):ℂ)) *
      (collision b (fun _ => ((1/Real.sqrt (Fintype.card n):ℝ):ℂ)))ᴴ =
      (1/(Fintype.card n:ℂ)) • (1 : Matrix n n ℂ) := by
  rw [collision_density b hb]
  ext i j
  rw [Matrix.diagonal_apply,Matrix.smul_apply,Matrix.one_apply]
  by_cases hij : i=j
  · rw [if_pos hij,if_pos hij]
    have hn' : 0 < (Fintype.card n:ℝ) := by exact_mod_cast hn
    simp only [Complex.norm_real,Real.norm_eq_abs,even_two.pow_abs,div_pow,one_pow,
      Real.sq_sqrt hn'.le,smul_eq_mul,mul_one]
    push_cast; rfl
  · simp [hij]

end Normalization
end Bgs.CharacterCutoff

#print axioms Bgs.CharacterCutoff.symmetric_expansion
#print axioms Bgs.CharacterCutoff.residualForm_symmetric
#print axioms Bgs.CharacterCutoff.residualForm_energy
#print axioms Bgs.CharacterCutoff.residualForm_trace
#print axioms Bgs.CharacterCutoff.eigenvalue_nonneg
#print axioms Bgs.CharacterCutoff.bad_trace_bound
#print axioms Bgs.CharacterCutoff.goodSynthesis_coord_zero
#print axioms Bgs.CharacterCutoff.goodSynthesis_injective
#print axioms Bgs.CharacterCutoff.good_span_budget
#print axioms Bgs.CharacterCutoff.good_span_energy
#print axioms Bgs.CharacterCutoff.simultaneous_residual_cutoff
#print axioms Bgs.CharacterCutoff.phase_orthogonal
#print axioms Bgs.CharacterCutoff.projection_squared_split
#print axioms Bgs.CharacterCutoff.projection_contractive
#print axioms Bgs.CharacterCutoff.projection_near_lower
#print axioms Bgs.CharacterCutoff.projection_image_dimension
#print axioms Bgs.CharacterCutoff.projected_residual_bound
#print axioms Bgs.CharacterCutoff.projected_residual_subspace
#print axioms Bgs.CharacterCutoff.sum_fibre_card
#print axioms Bgs.CharacterCutoff.nonzero_sum_card
#print axioms Bgs.CharacterCutoff.character_population
#print axioms Bgs.CharacterCutoff.frob_nonneg
#print axioms Bgs.CharacterCutoff.frob_sq_trace
#print axioms Bgs.CharacterCutoff.frob_adjoint
#print axioms Bgs.CharacterCutoff.frob_left_unitary
#print axioms Bgs.CharacterCutoff.frob_right_unitary
#print axioms Bgs.CharacterCutoff.frob_add_le
#print axioms Bgs.CharacterCutoff.conjugation_frob_telescope
#print axioms Bgs.CharacterCutoff.unitary_vectorized_marginals
#print axioms Bgs.CharacterCutoff.collision_density
#print axioms Bgs.CharacterCutoff.collision_weighted_error
#print axioms Bgs.CharacterCutoff.projection_defect_energy
#print axioms Bgs.CharacterCutoff.projection_preserves_orthogonality
#print axioms Bgs.CharacterCutoff.cyclic_char_norm
#print axioms Bgs.CharacterCutoff.cyclic_char_conj
#print axioms Bgs.CharacterCutoff.cyclic_char_sum
#print axioms Bgs.CharacterCutoff.clockChar_norm
#print axioms Bgs.CharacterCutoff.clockChar_orthogonal
#print axioms Bgs.CharacterCutoff.clockChar_date_shift
#print axioms Bgs.CharacterCutoff.clockChar_column_shift
#print axioms Bgs.CharacterCutoff.normalized_conjugation_telescope
#print axioms Bgs.CharacterCutoff.collision_uniform_density
