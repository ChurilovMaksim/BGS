import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite Schur-coordinate interfaces for the near-unit count of TRACE-1832.
The spectral subspace and dynamical counting inputs are not constructed here. -/
namespace Bgs.SchurAnnulus
open scoped BigOperators
open Matrix Complex
variable {α β : Type*} [Fintype α] [Fintype β] [DecidableEq α] [DecidableEq β]

/-- Algebraic squared Hilbert–Schmidt mass of an indexed block. -/
def hsSq {ι κ : Type*} [Fintype ι] [Fintype κ] (A : Matrix ι κ ℂ) : ℝ :=
  ∑ i, ∑ j, Complex.normSq (A i j)

theorem hsSq_nonneg {ι κ : Type*} [Fintype ι] [Fintype κ] (A : Matrix ι κ ℂ) :
    0 ≤ hsSq A := by
  exact Finset.sum_nonneg (fun _ _ => Finset.sum_nonneg (fun _ _ => Complex.normSq_nonneg _))

theorem hsSq_conjTranspose {ι κ : Type*} [Fintype ι] [Fintype κ] (A : Matrix ι κ ℂ) :
    hsSq A.conjTranspose = hsSq A := by
  unfold hsSq
  simp only [Matrix.conjTranspose_apply, Complex.star_def, Complex.normSq_conj]
  exact Finset.sum_comm

def inside (U : Matrix (α ⊕ β) (α ⊕ β) ℂ) : Matrix α α ℂ :=
  fun i j => U (Sum.inl i) (Sum.inl j)

def outward (U : Matrix (α ⊕ β) (α ⊕ β) ℂ) : Matrix β α ℂ :=
  fun i j => U (Sum.inr i) (Sum.inl j)

def inward (U : Matrix (α ⊕ β) (α ⊕ β) ℂ) : Matrix α β ℂ :=
  fun i j => U (Sum.inl i) (Sum.inr j)

theorem column_unit {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι ℂ) (hU : U.conjTranspose * U = 1) (j : ι) :
    (∑ i, Complex.normSq (U i j)) = 1 := by
  have hh := congrArg (fun A : Matrix ι ι ℂ => A j j) hU
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq] at hh
  simp only [Complex.star_def, ← Complex.normSq_eq_conj_mul_self] at hh
  exact_mod_cast hh

theorem row_unit {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : Matrix ι ι ℂ) (hU : U * U.conjTranspose = 1) (i : ι) :
    (∑ j, Complex.normSq (U i j)) = 1 := by
  have hh := congrArg (fun A : Matrix ι ι ℂ => A i i) hU
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq] at hh
  simp only [Complex.star_def, Complex.mul_conj] at hh
  exact_mod_cast hh

/-- Exact column defect for a unitary split into retained and rejected coordinates. -/
theorem outward_defect (U : Matrix (α ⊕ β) (α ⊕ β) ℂ) (hU : U.conjTranspose * U = 1) :
    hsSq (inside U) + hsSq (outward U) = (Fintype.card α : ℝ) := by
  have h := Finset.sum_congr (rfl : (Finset.univ : Finset α)=Finset.univ)
    (fun j _ => column_unit U hU (Sum.inl j))
  simp only [Fintype.sum_sum_type, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, mul_one] at h
  unfold hsSq inside outward
  rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ)
      (f := fun i j : α => Complex.normSq (U (Sum.inl i) (Sum.inl j))),
      Finset.sum_comm (s := (Finset.univ : Finset β)) (t := (Finset.univ : Finset α))]
  exact h

theorem inward_defect (U : Matrix (α ⊕ β) (α ⊕ β) ℂ) (hU : U * U.conjTranspose = 1) :
    hsSq (inside U) + hsSq (inward U) = (Fintype.card α : ℝ) := by
  have h := Finset.sum_congr (rfl : (Finset.univ : Finset α)=Finset.univ)
    (fun i _ => row_unit U hU (Sum.inl i))
  simp only [Fintype.sum_sum_type, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul,mul_one] at h
  exact h

omit [DecidableEq α] in
theorem diagonal_mass_lower (A : Matrix α α ℂ) :
    (∑ i, Complex.normSq (A i i)) ≤ hsSq A := by
  unfold hsSq
  exact Finset.sum_le_sum fun i _ => Finset.single_le_sum
    (fun j _ => Complex.normSq_nonneg (A i j)) (Finset.mem_univ i)

/-- Eq. (1) in Schur coordinates, simultaneously for both unitary signs.
The lower bound is on the diagonal of the *same* retained block, as in a Schur basis. -/
theorem two_sided_unitary_defect
    (U : Matrix (α ⊕ β) (α ⊕ β) ℂ)
    (hU : U.conjTranspose * U = 1) (hU' : U * U.conjTranspose = 1)
    (δ : ℝ) (_hd0 : 0 ≤ δ) (hd1 : δ ≤ 1)
    (hdiag : ∀ i, 1-δ ≤ ‖inside U i i‖) :
    hsSq (outward U) ≤ 2 * (Fintype.card α : ℝ) * δ ∧
    hsSq (inward U) ≤ 2 * (Fintype.card α : ℝ) * δ := by
  have hdiag2 : ∀ i, (1-δ)^2 ≤ Complex.normSq (inside U i i) := by
    intro i
    rw [Complex.normSq_eq_norm_sq]
    nlinarith [hdiag i, norm_nonneg (inside U i i),
      mul_nonneg (sub_nonneg.mpr (hdiag i)) (add_nonneg (norm_nonneg _) (sub_nonneg.mpr hd1) : 0 ≤ ‖inside U i i‖ + (1-δ))]
  have hsum := Finset.sum_le_sum (fun i (_ : i ∈ (Finset.univ : Finset α)) => hdiag2 i)
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at hsum
  have hlow := hsum.trans (diagonal_mass_lower (inside U))
  have hpos : 0 ≤ (Fintype.card α : ℝ)*δ^2 := by positivity
  constructor
  · nlinarith [outward_defect U hU]
  · nlinarith [inward_defect U hU']

section TraceProjection
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
theorem hsSq_eq_trace (A : Matrix ι ι ℂ) :
    hsSq A = (Matrix.trace (A.conjTranspose * A)).re := by
  unfold hsSq Matrix.trace Matrix.diag
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.star_def,
    ← Complex.normSq_eq_conj_mul_self, Complex.re_sum, Complex.ofReal_re]
  exact Finset.sum_comm

/-- Exact projective temporal defect, with no normality hypothesis for the
compressed operator and no assumption that Q is close to the identity. -/
theorem projection_conjugation_defect (Q J : Matrix ι ι ℂ)
    (hq : Q.conjTranspose * Q = 1) (hj : J.conjTranspose = J) (hjj : J*J=J) :
    hsSq (Q*J*Q.conjTranspose - J) =
      2*((Matrix.trace J).re - hsSq (J*Q*J)) := by
  let B := Q*J*Q.conjTranspose
  have hb : B.conjTranspose = B := by
    simp [B,Matrix.conjTranspose_mul,hj,mul_assoc]
  have hbb : B*B=B := by
    calc
      B*B = Q*J*(Q.conjTranspose*Q)*J*Q.conjTranspose := by simp [B,mul_assoc]
      _ = B := by
        rw [hq,mul_one,mul_assoc Q J J,hjj]
  have htr : Matrix.trace B = Matrix.trace J := by
    change Matrix.trace (Q*J*Q.conjTranspose) = Matrix.trace J
    rw [Matrix.trace_mul_comm (Q*J), ← mul_assoc,hq,one_mul]
  have hover : Matrix.trace ((J*Q*J).conjTranspose*(J*Q*J)) =
      Matrix.trace (B*J) := by
    rw [Matrix.conjTranspose_mul,Matrix.conjTranspose_mul,hj]
    calc
      _ = Matrix.trace (J*Q.conjTranspose*(J*J)*Q*J) := by simp only [mul_assoc]
      _ = Matrix.trace (J*Q.conjTranspose*J*Q*J) := by rw [hjj]
      _ = Matrix.trace ((J*J)*Q.conjTranspose*J*Q) := by
        rw [Matrix.trace_mul_comm (J*Q.conjTranspose*J*Q) J]; simp only [mul_assoc]
      _ = Matrix.trace (B*J) := by
        rw [hjj]
        rw [Matrix.trace_mul_comm (J*Q.conjTranspose*J) Q]
        simp only [B,mul_assoc]
  change hsSq (B-J) = _
  rw [hsSq_eq_trace,hsSq_eq_trace,Matrix.conjTranspose_sub,hb,hj,sub_mul,mul_sub,mul_sub,
    hbb,hjj,Matrix.trace_sub,Matrix.trace_sub,Matrix.trace_sub,htr,hover,Matrix.trace_mul_comm J B]
  simp only [Complex.sub_re]
  ring

end TraceProjection

/-- Orthogonal coordinate projection onto the retained summand. -/
def coordinateProjection : Matrix (α ⊕ β) (α ⊕ β) ℂ :=
  Matrix.diagonal (Sum.elim (fun _ : α => (1:ℂ)) (fun _ : β => 0))

omit [Fintype α] [Fintype β] in
theorem coordinateProjection_selfAdjoint :
    (coordinateProjection (α:=α) (β:=β)).conjTranspose =
      coordinateProjection (α:=α) (β:=β) := by
  rw [coordinateProjection,Matrix.diagonal_conjTranspose]
  ext i j
  by_cases h : i=j
  · subst j
    cases i <;> simp
  · simp [Matrix.diagonal_apply_ne _ h]

theorem coordinateProjection_idempotent :
    (coordinateProjection (α:=α) (β:=β)) * coordinateProjection =
      coordinateProjection := by
  unfold coordinateProjection
  rw [Matrix.diagonal_mul_diagonal']
  ext i j
  by_cases h : i=j
  · subst j
    cases i <;> simp
  · simp [Matrix.diagonal_apply_ne _ h]

theorem coordinateProjection_trace :
    (Matrix.trace (coordinateProjection (α:=α) (β:=β))).re = Fintype.card α := by
  simp [coordinateProjection,Matrix.trace_diagonal,Fintype.sum_sum_type]

theorem compressed_mass (U : Matrix (α ⊕ β) (α ⊕ β) ℂ) :
    hsSq (coordinateProjection*U*coordinateProjection) = hsSq (inside U) := by
  unfold hsSq inside coordinateProjection
  simp only [Matrix.mul_diagonal,Matrix.diagonal_mul,Fintype.sum_sum_type]
  simp

/-- Eq. (6) normalized temporal defect in the very same Schur coordinates
as Eq. (1); no claim that QJ is itself close to J. -/
theorem coordinate_temporal_defect
    (U : Matrix (α ⊕ β) (α ⊕ β) ℂ)
    (hU : U.conjTranspose * U = 1) (hU' : U * U.conjTranspose = 1)
    (δ : ℝ) (hd0 : 0 ≤ δ) (hd1 : δ ≤ 1)
    (hdiag : ∀ i, 1-δ ≤ ‖inside U i i‖)
    (hM : 0 < Fintype.card α) :
    hsSq (U*coordinateProjection*U.conjTranspose-coordinateProjection) /
      (Fintype.card α : ℝ) ≤ 4*δ := by
  rw [projection_conjugation_defect U coordinateProjection hU
    coordinateProjection_selfAdjoint coordinateProjection_idempotent,
    coordinateProjection_trace,compressed_mass]
  have h := (two_sided_unitary_defect U hU hU' δ hd0 hd1 hdiag).1
  have he := outward_defect U hU
  apply (div_le_iff₀ (by exact_mod_cast hM)).2
  nlinarith

#print axioms coordinateProjection_selfAdjoint
#print axioms coordinateProjection_idempotent
#print axioms coordinateProjection_trace
#print axioms compressed_mass
#print axioms coordinate_temporal_defect


#print axioms hsSq_eq_trace
#print axioms projection_conjugation_defect
#print axioms hsSq_nonneg
#print axioms hsSq_conjTranspose
#print axioms column_unit
#print axioms row_unit
#print axioms outward_defect
#print axioms inward_defect
#print axioms diagonal_mass_lower
#print axioms two_sided_unitary_defect
section TraceTail
variable {ι : Type*} [Fintype ι] [LinearOrder ι]

theorem triangular_diagonal_mul (A B : Matrix ι ι ℂ)
    (ha : A.BlockTriangular id) (hb : B.BlockTriangular id) (i : ι) :
    (A*B) i i = A i i * B i i := by
  rw [Matrix.mul_apply]
  apply Finset.sum_eq_single i
  · intro j _ hne
    rcases lt_or_gt_of_ne hne with hj | hj
    · rw [ha (show id j < id i from hj),zero_mul]
    · rw [hb (show id i < id j from hj),mul_zero]
  · intro h
    exact (h (Finset.mem_univ i)).elim

theorem triangular_diagonal_pow (A : Matrix ι ι ℂ)
    (ha : A.BlockTriangular id) (n : ℕ) (i : ι) :
    (A^n) i i = (A i i)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,triangular_diagonal_mul _ _ (ha.pow n) ha,ih,pow_succ]

theorem triangular_trace_pow (A : Matrix ι ι ℂ)
    (ha : A.BlockTriangular id) (n : ℕ) :
    Matrix.trace (A^n) = ∑ i, (A i i)^n := by
  simp only [Matrix.trace,Matrix.diag,triangular_diagonal_pow A ha]

/-- Norm trace-tail inequality for a finite list of spectral values with the
near-unit annulus counted by an explicit Finset; no eigenvector orthogonality. -/
theorem diagonal_trace_tail (z : ι → ℂ) (s : Finset ι) (δ : ℝ)
    (hd : δ ≤ 1) (t : ℕ) (hunit : ∀ i, ‖z i‖ ≤ 1)
    (hfar : ∀ i ∉ s, ‖z i‖ ≤ 1-δ) :
    ‖∑ i, (z i)^t‖ ≤ (s.card : ℝ) +
      (Fintype.card ι - s.card : ℕ) * Real.exp (-δ*(t:ℝ)) := by
  classical
  have hs : s ⊆ Finset.univ := Finset.subset_univ s
  have hsplit : (∑ i, (z i)^t) =
      (∑ i ∈ s, (z i)^t) + ∑ i ∈ Finset.univ \ s, (z i)^t := by
    exact (Finset.sum_add_sum_compl s (fun i => (z i)^t)).symm
  have hnear : ‖∑ i ∈ s, (z i)^t‖ ≤ (s.card : ℝ) := by
    calc
      _ ≤ ∑ i ∈ s, ‖(z i)^t‖ := norm_sum_le _ _
      _ ≤ ∑ _i ∈ s, (1:ℝ) := Finset.sum_le_sum fun i _ => by
        rw [norm_pow]
        exact (pow_le_pow_left₀ (norm_nonneg _) (hunit i) _).trans_eq (one_pow _)
      _ = _ := by simp
  have hexp : (1-δ)^t ≤ Real.exp (-δ*(t:ℝ)) := by
    calc
      _ ≤ (Real.exp (-δ))^t :=
        pow_le_pow_left₀ (sub_nonneg.mpr hd) (Real.one_sub_le_exp_neg δ) _
      _ = _ := by rw [← Real.exp_nat_mul]; congr 1; ring
  have hrest : ‖∑ i ∈ Finset.univ \ s, (z i)^t‖ ≤
      (Fintype.card ι - s.card : ℕ)*Real.exp (-δ*(t:ℝ)) := by
    calc
      _ ≤ ∑ i ∈ Finset.univ \ s, ‖(z i)^t‖ := norm_sum_le _ _
      _ ≤ ∑ _i ∈ Finset.univ \ s, Real.exp (-δ*(t:ℝ)) := by
        apply Finset.sum_le_sum
        intro i hi
        rw [norm_pow]
        exact (pow_le_pow_left₀ (norm_nonneg _) (hfar i (Finset.mem_sdiff.mp hi).2) _).trans hexp
      _ = _ := by simp [Finset.card_sdiff_of_subset hs,nsmul_eq_mul]
  rw [hsplit]
  exact (norm_add_le _ _).trans (add_le_add hnear hrest)

theorem triangular_trace_tail (A : Matrix ι ι ℂ)
    (ha : A.BlockTriangular id) (s : Finset ι) (δ : ℝ)
    (hd : δ ≤ 1) (t : ℕ) (hunit : ∀ i, ‖A i i‖ ≤ 1)
    (hfar : ∀ i ∉ s, ‖A i i‖ ≤ 1-δ) :
    ‖Matrix.trace (A^t)‖ ≤ (s.card : ℝ) +
      (Fintype.card ι - s.card : ℕ)*Real.exp (-δ*(t:ℝ)) := by
  rw [triangular_trace_pow A ha]
  exact diagonal_trace_tail _ s δ hd t hunit hfar

/-- Sound transport through an actual change of basis. -/
theorem similarity_pow (V W A : Matrix ι ι ℂ) (hVW : V*W=1) (hWV : W*V=1) (t : ℕ) :
    (V*A*W)^t = V*A^t*W := by
  induction t with
  | zero => simp [hVW]
  | succ t ih =>
    rw [pow_succ,ih,pow_succ]
    calc
      _ = V*A^t*(W*V)*A*W := by simp only [mul_assoc]
      _ = _ := by rw [hWV,mul_one,mul_assoc V]

theorem similarity_trace_pow (V W A : Matrix ι ι ℂ)
    (hVW : V*W=1) (hWV : W*V=1) (t : ℕ) :
    Matrix.trace ((V*A*W)^t) = Matrix.trace (A^t) := by
  rw [similarity_pow V W A hVW hWV,Matrix.trace_mul_comm (V*A^t),←mul_assoc,hWV,one_mul]

/-- Diagonal labels are the algebraic roots as a multiset, not eigenvectors.
Repeated labels remain repeated. -/
theorem triangular_roots (A : Matrix ι ι ℂ) (ha : A.BlockTriangular id) :
    A.charpoly.roots = Multiset.map (fun i => A i i) (Finset.univ : Finset ι).val := by
  rw [Matrix.charpoly_of_isUpperTriangular A ha]
  change (Multiset.map ((fun z : ℂ => Polynomial.X-Polynomial.C z) ∘
    (fun i : ι => A i i)) (Finset.univ : Finset ι).val).prod.roots = _
  rw [← Multiset.map_map]
  exact Polynomial.roots_multiset_prod_X_sub_C _

noncomputable def algebraicAnnulusCount (A : Matrix ι ι ℂ) (δ : ℝ) : ℕ := by
  classical
  exact (A.charpoly.roots.filter (fun z => 1-δ ≤ ‖z‖)).card

theorem triangular_annulus_count (A : Matrix ι ι ℂ) (ha : A.BlockTriangular id) (δ : ℝ) :
    algebraicAnnulusCount A δ = ((Finset.univ : Finset ι).filter
      (fun i => 1-δ ≤ ‖A i i‖)).card := by
  classical
  unfold algebraicAnnulusCount
  rw [triangular_roots A ha, Multiset.filter_map,Multiset.card_map]
  rfl

theorem similarity_annulus_count (V W A : Matrix ι ι ℂ) (hWV : W*V=1) (δ : ℝ) :
    algebraicAnnulusCount (V*A*W) δ = algebraicAnnulusCount A δ := by
  unfold algebraicAnnulusCount
  rw [Matrix.charpoly_mul_comm (V*A),←mul_assoc,hWV,one_mul]

end TraceTail

#print axioms similarity_pow
#print axioms similarity_trace_pow
#print axioms triangular_roots
#print axioms triangular_annulus_count
#print axioms similarity_annulus_count

/-- Inverse-log-squared annulus tail becomes at most N^(3-ε) once
c₀ t ≥ (1+ε)(log N)^3: the quantitative log-cubed crossing. -/
theorem log_cubed_tail (N c₀ ε t : ℝ) (hN : 1 < N)
    (ht : (1+ε)*(Real.log N)^3 ≤ c₀*t) :
    N^4*Real.exp (-c₀*t/(Real.log N)^2) ≤ N^(3-ε) := by
  have hpos : 0 < Real.log N := Real.log_pos hN
  have hN0 : 0 < N := by linarith
  have hdiv : (1+ε)*Real.log N ≤ c₀*t/(Real.log N)^2 := by
    apply (le_div_iff₀ (by positivity)).2
    nlinarith [ht]
  rw [Real.rpow_def_of_pos hN0]
  rw [← Real.rpow_natCast,Real.rpow_def_of_pos hN0,←Real.exp_add]
  apply Real.exp_le_exp.mpr
  rw [neg_mul,neg_div]
  norm_num
  calc
    Real.log N * 4 = Real.log N * (3-ε) + (1+ε)*Real.log N := by ring
    _ ≤ _ := add_le_add (le_refl _) hdiv

section AlgebraicTrace
variable {ι : Type*} [Fintype ι] [LinearOrder ι]

/-- Algebraic multiplicity governs trace powers on the original matrix,
provided a triangular Schur coordinate description is supplied. -/
theorem algebraic_trace_tail
    (A V W : Matrix ι ι ℂ) (hVW : V*W=1) (hWV : W*V=1)
    (htri : (V*A*W).BlockTriangular id)
    (hunit : ∀ i, ‖(V*A*W) i i‖ ≤ 1)
    (δ : ℝ) (hd : δ ≤ 1) (t : ℕ) :
    ‖Matrix.trace (A^t)‖ ≤ (algebraicAnnulusCount A δ : ℝ) +
      (Fintype.card ι : ℝ)*Real.exp (-δ*(t:ℝ)) := by
  classical
  let T := V*A*W
  let s := (Finset.univ : Finset ι).filter (fun i => 1-δ ≤ ‖T i i‖)
  have hfar : ∀ i ∉ s, ‖T i i‖ ≤ 1-δ := by
    intro i hi
    have hnot : ¬ 1-δ ≤ ‖T i i‖ := by simpa [s] using hi
    exact (lt_of_not_ge hnot).le
  have h := triangular_trace_tail T htri s δ hd t hunit hfar
  have hcount : s.card = algebraicAnnulusCount A δ := by
    rw [← similarity_annulus_count V W A hWV δ,triangular_annulus_count T htri]
  have htrace : Matrix.trace (T^t) = Matrix.trace (A^t) :=
    similarity_trace_pow V W A hVW hWV t
  rw [htrace,hcount] at h
  exact h.trans (add_le_add (le_refl _) (mul_le_mul_of_nonneg_right
    (by exact_mod_cast Nat.sub_le (Fintype.card ι) (algebraicAnnulusCount A δ))
    (Real.exp_nonneg _)))

/-- The final quantitative time bound of TRACE-1832, conditional on a
finite algebraic counting estimate and supplied Schur coordinates.
No physical monitor, spectral localization or pressure estimate assumed proved. -/
theorem count_to_log_cubed_trace
    (A V W : Matrix ι ι ℂ) (hVW : V*W=1) (hWV : W*V=1)
    (htri : (V*A*W).BlockTriangular id)
    (hunit : ∀ i, ‖(V*A*W) i i‖ ≤ 1)
    (N C c₀ ε : ℝ) (hN : 1 < N) (t : ℕ)
    (hd : c₀/(Real.log N)^2 ≤ 1)
    (hsize : (Fintype.card ι : ℝ) ≤ N^4)
    (hcount : (algebraicAnnulusCount A (c₀/(Real.log N)^2) : ℝ) ≤ C*N^(3-ε))
    (ht : (1+ε)*(Real.log N)^3 ≤ c₀*(t:ℝ)) :
    ‖Matrix.trace (A^t)‖ ≤ (C+1)*N^(3-ε) := by
  have h := algebraic_trace_tail A V W hVW hWV htri hunit _ hd t
  have heq : -(c₀/(Real.log N)^2)*(t:ℝ) = -c₀*(t:ℝ)/(Real.log N)^2 := by ring
  rw [heq] at h
  calc
    _ ≤ C*N^(3-ε) + N^4*Real.exp (-c₀*(t:ℝ)/(Real.log N)^2) :=
      h.trans (add_le_add hcount (mul_le_mul_of_nonneg_right hsize (Real.exp_nonneg _)))
    _ ≤ C*N^(3-ε) + N^(3-ε) := add_le_add (le_refl _) (log_cubed_tail N c₀ ε t hN ht)
    _ = _ := by ring

end AlgebraicTrace

#print axioms algebraic_trace_tail
#print axioms count_to_log_cubed_trace
#print axioms triangular_diagonal_mul
#print axioms triangular_diagonal_pow
#print axioms triangular_trace_pow
#print axioms diagonal_trace_tail
#print axioms triangular_trace_tail
#print axioms log_cubed_tail

end Bgs.SchurAnnulus
