import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Exact finite complex Cauchy-kernel and harmonic-prefix constituents
of TRACE-1846/1847. Native determinant asymptotics are not asserted. -/
namespace Bgs.PrefixCauchy
open scoped BigOperators Matrix
open Matrix
section Cauchy
variable {q : ℕ}

noncomputable def cauchyGram (w : Fin q → ℂ) (s : ℝ) : Matrix (Fin q) (Fin q) ℂ :=
  fun i j => (1-(s:ℂ)*w i*star (w j))⁻¹

noncomputable def onesVec : Fin q → ℂ := fun _ => 1
noncomputable def onesMat : Matrix (Fin q) (Fin q) ℂ := fun _ _ => 1

theorem unit_star_mul (w : ℂ) (hw : ‖w‖ = 1) : w*star w = 1 := by
  have hh := Complex.mul_conj w
  rw [Complex.normSq_eq_norm_sq,hw,one_pow] at hh
  exact hh

theorem cauchy_den_ne (w : Fin q → ℂ) (s : ℝ) (hs : 0 ≤ s) (hs1 : s < 1)
    (hw : ∀ i, ‖w i‖ = 1) (i j : Fin q) : 1-(s:ℂ)*w i*star (w j) ≠ 0 := by
  intro h
  have he := sub_eq_zero.mp h
  have hh := congrArg (fun x : ℂ => ‖x‖) he
  rw [norm_one,norm_mul,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hs,hw i,
    norm_star,hw j,mul_one,mul_one] at hh
  linarith

/-- Exact finite displacement identity underlying the rank-one determinant
argument, for every set of unit-circle points (no distinctness required). -/
theorem cauchy_displacement (w : Fin q → ℂ) (s : ℝ) (hs : 0 ≤ s) (hs1 : s < 1)
    (hw : ∀ i, ‖w i‖ = 1) :
    cauchyGram w s-onesMat = (s:ℂ) •
      (diagonal w * cauchyGram w s * (diagonal w)ᴴ) := by
  ext i j
  simp only [cauchyGram,onesMat,Matrix.sub_apply,Matrix.smul_apply,
    Matrix.diagonal_conjTranspose,Matrix.mul_diagonal,Matrix.diagonal_mul]
  change (1-(s:ℂ)*w i*star (w j))⁻¹-1 =
    (s:ℂ)*(w i*(1-(s:ℂ)*w i*star (w j))⁻¹*star (w j))
  have hd := cauchy_den_ne w s hs hs1 hw i j
  field_simp [hd]
  ring

/-- The diagonal unitary factors have product determinant one. -/
theorem unit_diagonal_mul (w : Fin q → ℂ) (hw : ∀ i, ‖w i‖ = 1) :
    diagonal w * (diagonal w)ᴴ = 1 := by
  rw [Matrix.diagonal_conjTranspose,Matrix.diagonal_mul_diagonal]
  ext i j
  by_cases h : i=j
  · subst j
    simp only [Matrix.diagonal_apply_eq,Matrix.one_apply_eq]
    exact unit_star_mul (w i) (hw i)
  · simp [Matrix.diagonal_apply_ne _ h,Matrix.one_apply_ne h]

/-- Cauchy matrix Hermiticity, from its actual entries. -/
theorem cauchy_hermitian (w : Fin q → ℂ) (s : ℝ) :
    (cauchyGram w s)ᴴ = cauchyGram w s := by
  ext i j
  simp only [Matrix.conjTranspose_apply,cauchyGram,star_inv₀,star_sub,star_one,star_mul,star_star]
  have he : star (s:ℂ) = s := by simp
  rw [he]
  congr 1; ring

/-- Rank-one determinant lemma in the exact source specialization.
Once invertibility is established the inverse-one scalar is forced by
the actual finite displacement equation. -/
theorem cauchy_inverse_ones (w : Fin q → ℂ) (s : ℝ) (hs : 0 ≤ s) (hs1 : s < 1)
    (hw : ∀ i, ‖w i‖ = 1) (hG : (cauchyGram w s).det ≠ 0) :
    ∑ i : Fin q, ∑ j : Fin q, (cauchyGram w s)⁻¹ i j = 1-(s:ℂ)^q := by
  let G := cauchyGram w s
  let u : Fin q → ℂ := fun _ => -1
  let v : Fin q → ℂ := fun _ => 1
  have he : G-onesMat = G+replicateCol Unit u * replicateRow Unit v := by
    ext i j
    simp [G,onesMat,u,v,Matrix.mul_apply,sub_eq_add_neg]
  have hdet := Matrix.det_add_replicateCol_mul_replicateRow
    (ι:=Unit) (A:=G) (isUnit_iff_ne_zero.mpr hG) u v
  rw [← he] at hdet
  have hd : (diagonal w).det*((diagonal w)ᴴ).det=1 := by
    rw [← Matrix.det_mul,unit_diagonal_mul w hw,Matrix.det_one]
  have hleft : (G-onesMat).det = (s:ℂ)^q*G.det := by
    rw [cauchy_displacement w s hs hs1 hw,Matrix.det_smul,Matrix.det_mul,Matrix.det_mul,
      Fintype.card_fin]
    change (s:ℂ)^q * ((diagonal w).det*G.det*((diagonal w)ᴴ).det) = _
    calc
      _ = (s:ℂ)^q*((diagonal w).det*((diagonal w)ᴴ).det)*G.det := by ring
      _ = _ := by rw [hd,mul_one]
  rw [hleft] at hdet
  have hscalar : (1+replicateRow Unit v * G⁻¹ * replicateCol Unit u).det =
        1-∑ i : Fin q, ∑ j : Fin q, G⁻¹ i j := by
    rw [Matrix.det_unique]
    simp [Matrix.mul_apply,u,v,Matrix.add_apply,Finset.sum_neg_distrib,sub_eq_add_neg,
      ]
    exact Finset.sum_comm
  rw [hscalar,mul_comm ((s:ℂ)^q) G.det] at hdet
  have hh := mul_left_cancel₀ hG hdet
  change (∑ i : Fin q,∑ j : Fin q,G⁻¹ i j) = 1-(s:ℂ)^q
  linear_combination hh

/-- The literal Cauchy quadratic form and its actual complex moments. -/
noncomputable def quad (G : Matrix (Fin q) (Fin q) ℂ) (a : Fin q → ℂ) : ℂ :=
  ∑ i,∑ j, star (a i)*G i j*a j

noncomputable def moment (w a : Fin q → ℂ) (m : ℕ) : ℂ :=
  ∑ i, a i*(star (w i))^m

theorem moment_sq_expand (w a : Fin q → ℂ) (s : ℝ) (m : ℕ) :
    (∑ i : Fin q,∑ j : Fin q,
      (star (a i)*a j)*(((s:ℂ)*w i*star (w j))^m)) =
    (s:ℂ)^m*(↑(‖moment w a m‖^2):ℂ) := by
  rw [← Complex.normSq_eq_norm_sq,← Complex.mul_conj]
  unfold moment
  rw [map_sum,Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  simp_rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  simp only [map_mul,map_pow,mul_pow]
  rw [show (starRingEnd ℂ) (a j) = star (a j) from rfl,show (starRingEnd ℂ) (star (w j)) = w j from star_star _]
  ring


/-- Absolutely convergent geometric moment expansion of the genuine finite
Cauchy Gram. The real form is nonnegative without any determinant premise. -/
theorem cauchy_moment_hasSum (w a : Fin q → ℂ) (s : ℝ)
    (hs : 0 ≤ s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1) :
    HasSum (fun m : ℕ => s^m*‖moment w a m‖^2) (quad (cauchyGram w s) a).re := by
  have hh : HasSum (fun m : ℕ => ∑ i : Fin q,∑ j : Fin q,
      (star (a i)*a j)*(((s:ℂ)*w i*star (w j))^m))
      (∑ i : Fin q,∑ j : Fin q, (star (a i)*a j)*
        (1-(s:ℂ)*w i*star (w j))⁻¹) := by
    apply hasSum_sum
    intro i _
    apply hasSum_sum
    intro j _
    apply HasSum.mul_left
    apply hasSum_geometric_of_norm_lt_one
    rw [norm_mul,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hs,hw i,
      norm_star,hw j,mul_one,mul_one]
    exact hs1
  have he : (∑ i : Fin q,∑ j : Fin q, (star (a i)*a j)*
        (1-(s:ℂ)*w i*star (w j))⁻¹) = quad (cauchyGram w s) a := by
    unfold quad cauchyGram
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [he] at hh
  simp_rw [moment_sq_expand] at hh
  have h := Complex.reCLM.hasSum hh
  convert h using 1
  · ext m
    change _ = (((s:ℂ)^m)*(↑(‖moment w a m‖^2):ℂ)).re
    rw [← Complex.ofReal_pow,← Complex.ofReal_mul,Complex.ofReal_re]
  · rfl

/-- At least one of the first q moments of a nonzero coefficient vector
is nonzero, by the actual Vandermonde determinant theorem. -/
theorem nonzero_moment (w a : Fin q → ℂ) (hw : Function.Injective w) (ha : a ≠ 0) :
    ∃ m : Fin q, moment w a m.val ≠ 0 := by
  by_contra! h
  let V := (Matrix.vandermonde (fun i => star (w i)))ᵀ
  have hV : V.det ≠ 0 := by
    unfold V
    rw [Matrix.det_transpose,Matrix.det_vandermonde_ne_zero_iff]
    intro i j hh
    exact hw (star_injective hh)
  have he : V *ᵥ a = 0 := by
    ext i
    change (∑ j, (star (w j))^i.val*a j)=0
    simpa [moment,mul_comm] using h i
  exact ha (Matrix.eq_zero_of_mulVec_eq_zero hV he)

/-- Strict positivity for distinct unit atoms and positive radial s. -/
theorem cauchy_quad_pos (w a : Fin q → ℂ) (s : ℝ)
    (hs : 0 < s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1)
    (hinj : Function.Injective w) (ha : a ≠ 0) :
    0 < (quad (cauchyGram w s) a).re := by
  have h := cauchy_moment_hasSum w a s hs.le hs1 hw
  obtain ⟨m,hm⟩ := nonzero_moment w a hinj ha
  rw [← h.tsum_eq]
  exact h.summable.tsum_pos (fun _ => mul_nonneg (pow_nonneg hs.le _) (sq_nonneg _))
    m.val (mul_pos (pow_pos hs _) (pow_pos (norm_pos_iff.mpr hm) _))

theorem cauchy_quad_nonneg (w a : Fin q → ℂ) (s : ℝ)
    (hs : 0 ≤ s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1) :
    0 ≤ (quad (cauchyGram w s) a).re := by
  have h := cauchy_moment_hasSum w a s hs hs1 hw
  rw [← h.tsum_eq]
  exact tsum_nonneg (fun _ => mul_nonneg (pow_nonneg hs _) (sq_nonneg _))

/-- The true finite Cauchy matrix is nonsingular; no assumed invertibility
from the desired determinant relation. -/
theorem cauchy_det_ne_zero (w : Fin q → ℂ) (s : ℝ)
    (hs : 0 < s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1)
    (hinj : Function.Injective w) : (cauchyGram w s).det ≠ 0 := by
  intro hdet
  obtain ⟨a,ha,hza⟩ := (Matrix.exists_mulVec_eq_zero_iff (M:=cauchyGram w s)).mpr hdet
  have hh := cauchy_quad_pos w a s hs hs1 hw hinj ha
  have he : quad (cauchyGram w s) a=0 := by
    unfold quad
    simp_rw [mul_assoc,← Finset.mul_sum]
    change (∑ i,star (a i)*((cauchyGram w s)*ᵥa) i)=0
    rw [hza]
    simp
  rw [he,Complex.zero_re] at hh
  exact lt_irrefl _ hh

/-- The inverse-one identity with nonsingularity discharged by the
actual geometric Gram and Vandermonde argument. -/
theorem cauchy_inverse_ones_actual (w : Fin q → ℂ) (s : ℝ)
    (hs : 0 < s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1)
    (hinj : Function.Injective w) :
    ∑ i : Fin q,∑ j : Fin q,(cauchyGram w s)⁻¹ i j = 1-(s:ℂ)^q :=
  cauchy_inverse_ones w s hs.le hs1 hw (cauchy_det_ne_zero w s hs hs1 hw hinj)

noncomputable def form (G : Matrix (Fin q) (Fin q) ℂ) (a b : Fin q → ℂ) : ℂ :=
  ∑ i,∑ j, star (a i)*G i j*b j

theorem form_sub_left (G : Matrix (Fin q) (Fin q) ℂ) (a b c : Fin q → ℂ) :
    form G (a-b) c = form G a c-form G b c := by
  simp [form,sub_mul,Finset.sum_sub_distrib]

theorem form_sub_right (G : Matrix (Fin q) (Fin q) ℂ) (a b c : Fin q → ℂ) :
    form G a (b-c) = form G a b-form G a c := by
  simp [form,mul_sub,Finset.sum_sub_distrib]

theorem form_smul_left (G : Matrix (Fin q) (Fin q) ℂ) (a b : Fin q → ℂ) (c : ℂ) :
    form G (c • a) b = star c*form G a b := by
  unfold form
  simp_rw [Pi.smul_apply,smul_eq_mul,star_mul,mul_assoc,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem form_smul_right (G : Matrix (Fin q) (Fin q) ℂ) (a b : Fin q → ℂ) (c : ℂ) :
    form G a (c • b) = c*form G a b := by
  unfold form
  simp_rw [Pi.smul_apply,smul_eq_mul,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem form_swap (G : Matrix (Fin q) (Fin q) ℂ) (hG : Gᴴ = G) (a b : Fin q → ℂ) :
    form G b a = star (form G a b) := by
  unfold form
  change _ = (starRingEnd ℂ) (∑ i,∑ j, star (a i)*G i j*b j)
  rw [map_sum,Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro j _
  have hh : star (G i j) = G j i := congrArg (fun M : Matrix (Fin q) (Fin q) ℂ => M j i) hG
  simp only [map_mul]
  rw [show (starRingEnd ℂ) (star (a i))=a i from star_star _,show (starRingEnd ℂ) (G i j)=star (G i j) from rfl,hh]
  change _ = _ * _ * star (b j)
  ring

theorem form_mulVec (G : Matrix (Fin q) (Fin q) ℂ) (a b : Fin q → ℂ) :
    form G a b = ∑ i, star (a i)*(G *ᵥ b) i := by
  unfold form
  simp_rw [mul_assoc,← Finset.mul_sum]
  rfl

/-- Complete actual weighted Cauchy-Gram lower bound at every radius.
This is the finite quantitative core of the all-radius weighted support
extremizer. It follows by completing the positive square and the proven
inverse-one identity. -/
theorem weighted_cauchy_lower (w : Fin q → ℂ) (a : Fin q → ℝ) (s N : ℝ)
    (hq : 0 < q) (hs : 0 < s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1)
    (hinj : Function.Injective w) (hN : ∑ i,a i = N) :
    N^2/(1-s^q) ≤ (quad (cauchyGram w s) (fun i => (a i:ℂ))).re := by
  let G := cauchyGram w s
  let A : Fin q → ℂ := fun i => a i
  let U : Fin q → ℂ := fun _ => 1
  let b := G⁻¹ *ᵥ U
  let d : ℝ := 1-s^q
  have hd : 0 < d := sub_pos.mpr (pow_lt_one₀ hs.le hs1 (by omega))
  let c : ℂ := (↑(N/d):ℂ)
  have hG := cauchy_det_ne_zero w s hs hs1 hw hinj
  have hGb : G *ᵥ b = U := by
    change G *ᵥ (G⁻¹ *ᵥ U) = U
    rw [Matrix.mulVec_mulVec,Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hG),Matrix.one_mulVec]
  have hsum : ∑ i,b i = (d:ℂ) := by
    have hh := cauchy_inverse_ones_actual w s hs hs1 hw hinj
    change (∑ i, (G⁻¹ *ᵥ U) i) = _
    simp only [Matrix.mulVec, dotProduct,U,mul_one]
    rw [hh]
    simp [d]
  have hAb : form G A b = (N:ℂ) := by
    rw [form_mulVec,hGb]
    change (∑ i,star (A i)*1) = _
    simp [A,hN,← Complex.ofReal_sum]
  have hbA : form G b A = (N:ℂ) := by
    rw [form_swap G (cauchy_hermitian w s) A b,hAb]
    simp
  have hbb : form G b b = (d:ℂ) := by
    rw [form_mulVec,hGb]
    change (∑ i,star (b i)*1) = _
    simp only [mul_one]
    change (∑ i,(starRingEnd ℂ) (b i)) = _
    rw [← map_sum (starRingEnd ℂ),hsum]
    simp
  have hpos := cauchy_quad_nonneg w (A-c • b) s hs.le hs1 hw
  change 0 ≤ (form G (A-c • b) (A-c • b)).re at hpos
  simp_rw [form_sub_left,form_sub_right,form_smul_left,form_smul_right,hAb,hbA,hbb] at hpos
  have he : star c=c := by simp [c]
  rw [he] at hpos
  change 0 ≤ (form G A A-(↑(N/d):ℂ)*(N:ℂ) -
      ((↑(N/d):ℂ)*(N:ℂ)-(↑(N/d):ℂ)*((↑(N/d):ℂ)*(d:ℂ)))).re at hpos
  simp only [← Complex.ofReal_mul,Complex.sub_re,Complex.ofReal_re] at hpos
  change N^2/d ≤ (form G A A).re
  have hh : N/d*(N/d*d) = N^2/d := by field_simp
  rw [hh] at hpos
  have hh2 : N/d*N = N^2/d := by ring
  simp_rw [hh2] at hpos
  linarith

/-- The nonzero support cannot have an exact zero prefix as long as
the support, by Vandermonde applied to the shifted coefficients. -/
theorem prefix_support_obstruction (w a : Fin q → ℂ)
    (hw : Function.Injective w) (hunit : ∀ i, ‖w i‖ = 1) (ha : a ≠ 0) :
    ∃ k : Fin q, moment w a (k.val+1) ≠ 0 := by
  let b : Fin q → ℂ := fun i => a i*star (w i)
  have hb : b ≠ 0 := by
    intro hz
    apply ha
    ext i
    have hh := congrFun hz i
    change a i*star (w i)=0 at hh
    have hn : star (w i) ≠ 0 := by
      intro he
      have hh := congrArg (fun x : ℂ => ‖x‖) he
      rw [norm_star,hunit,norm_zero] at hh
      norm_num at hh
    exact (mul_eq_zero.mp hh).resolve_right hn
  obtain ⟨k,hk⟩ := nonzero_moment w b hw hb
  refine ⟨k,?_⟩
  have he : moment w a (k.val+1) = moment w b k.val := by
    unfold moment
    apply Finset.sum_congr rfl
    intro i _
    dsimp [b]
    rw [pow_succ]
    ring
  simpa only [he] using hk

/-- The actual weighted infinite Abel derivative lower bound, including
the zero-frequency subtraction and no assumed Gram positivity. -/
theorem weighted_moment_tail_lower (w : Fin q → ℂ) (a : Fin q → ℝ) (s N : ℝ)
    (hq : 0 < q) (hs : 0 < s) (hs1 : s < 1) (hw : ∀ i, ‖w i‖ = 1)
    (hinj : Function.Injective w) (hN : ∑ i,a i = N) :
    N^2*s^q/(1-s^q) ≤
      ∑' m : ℕ, s^(m+1)*‖moment w (fun i => (a i:ℂ)) (m+1)‖^2 := by
  let A : Fin q → ℂ := fun i => a i
  have hh := weighted_cauchy_lower w a s N hq hs hs1 hw hinj hN
  have hsum := cauchy_moment_hasSum w A s hs.le hs1 hw
  have h0 : ‖moment w A 0‖^2=N^2 := by
    unfold moment
    simp [A,hN,← Complex.ofReal_sum,Complex.norm_real,Real.norm_eq_abs]
  have hshift := hsum.summable.sum_add_tsum_nat_add 1
  simp only [Finset.sum_range_one,pow_zero,one_mul,h0] at hshift
  rw [hsum.tsum_eq] at hshift
  rw [← hshift] at hh
  have hd : 0 < 1-s^q := sub_pos.mpr (pow_lt_one₀ hs.le hs1 (by omega))
  have he : N^2*s^q/(1-s^q)=N^2/(1-s^q)-N^2 := by
    field_simp
    ring
  rw [he]
  linarith

end Cauchy
section Prefix
/-- Exact finite row-sum large-sieve reduction: a symmetric nonnegative
cell kernel with row cap C gives C times the collision mass. No
independent occupancy or angle assumption. -/
theorem cell_kernel_collision {ι : Type*} [Fintype ι] (k : ι → ι → ℝ) (n : ι → ℝ)
    (C : ℝ) (hk : ∀ i j, 0 ≤ k i j) (hs : ∀ i j,k i j=k j i)
    (hr : ∀ i, ∑ j,k i j ≤ C) :
    (∑ i,∑ j,k i j*n i*n j) ≤ C*∑ i,(n i)^2 := by
  have hp : ∀ i j, 2*(k i j*n i*n j) ≤ k i j*(n i^2+n j^2) := by
    intro i j
    have hh := mul_le_mul_of_nonneg_left (show 2*n i*n j ≤ n i^2+n j^2 by nlinarith [sq_nonneg (n i-n j)]) (hk i j)
    nlinarith only [hh]
  have hsum : 2*(∑ i,∑ j,k i j*n i*n j) ≤ ∑ i,∑ j,k i j*(n i^2+n j^2) := by
    simp_rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => hp i j))
  have h1 : (∑ i,∑ j,k i j*n i^2) ≤ C*∑ i,n i^2 := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rw [← Finset.sum_mul]
    exact mul_le_mul_of_nonneg_right (hr i) (sq_nonneg _)
  have h2 : (∑ i,∑ j,k i j*n j^2) ≤ C*∑ i,n i^2 := by
    rw [Finset.sum_comm]
    simp_rw [hs]
    exact h1
  simp_rw [mul_add,Finset.sum_add_distrib] at hsum
  linarith

/-- Finite Abel block estimate after a genuine uniform block mass bound.
This factors the exact decreasing Abel weights from the unobserved
frequency blocks; geometric estimates on the actual kernel are inputs. -/
theorem finite_abel_block (p : ℕ → ℝ) (K j : ℕ) (r Q : ℝ)
    (hK : 0 < K) (hj : 0 < j) (hr : 0 ≤ r) (hr1 : r ≤ 1)
    (hp : ∀ m, 0 ≤ p m)
    (hQ : (∑ l ∈ Finset.range K,p (j*K+l)) ≤ (K:ℝ)*Q) :
    (∑ l ∈ Finset.range K, r^(j*K+l)*p (j*K+l)/(j*K+l:ℕ)) ≤
      r^(j*K)*Q/(j:ℝ) := by
  have hjK : (0:ℝ) < (j*K:ℕ) := by exact_mod_cast Nat.mul_pos hj hK
  have hterm : ∀ l ∈ Finset.range K,
      r^(j*K+l)*p (j*K+l)/(j*K+l:ℕ) ≤
        (r^(j*K)/(j*K:ℕ))*p (j*K+l) := by
    intro l _
    have hden : (0:ℝ) < (j*K+l:ℕ) := by exact_mod_cast (show 0<j*K+l by positivity)
    have hpow : r^(j*K+l) ≤ r^(j*K) := by
      rw [pow_add]
      exact (mul_le_mul_of_nonneg_left (pow_le_one₀ hr hr1) (pow_nonneg hr _)).trans_eq (mul_one _)
    have hx : r^(j*K+l)/(j*K+l:ℕ) ≤ r^(j*K)/(j*K:ℕ) := by
      apply div_le_div₀ (pow_nonneg hr _) hpow hjK
      exact_mod_cast (show j*K ≤ j*K+l by omega)
    rw [mul_comm (r^(j*K+l)),mul_div_assoc,mul_comm (p _)]
    exact mul_le_mul_of_nonneg_right hx (hp _)
  calc
    _ ≤ ∑ l ∈ Finset.range K,(r^(j*K)/(j*K:ℕ))*p (j*K+l) := Finset.sum_le_sum hterm
    _ ≤ _ := by
      rw [← Finset.mul_sum]
      have h := mul_le_mul_of_nonneg_left hQ (div_nonneg (pow_nonneg hr (j*K)) hjK.le)
      have hd : (r^(j*K)/(j*K:ℕ))*((K:ℝ)*Q) = r^(j*K)*Q/(j:ℝ) := by
        push_cast
        field_simp [show (K:ℝ) ≠ 0 by exact_mod_cast hK.ne',show (j:ℝ) ≠ 0 by exact_mod_cast hj.ne']
      exact h.trans_eq hd

/-- Entire finite collection of unobserved Abel blocks is bounded by the
exact logarithmic price if every block has the uniform mass cap. -/
theorem finite_abel_tail_log (p : ℕ → ℝ) (K B : ℕ) (r Q : ℝ)
    (hK : 0 < K) (hr : 0 ≤ r) (hr1 : r < 1) (hQ : 0 ≤ Q)
    (hp : ∀ m, 0 ≤ p m)
    (hblock : ∀ j : ℕ, 0 < j →
      (∑ l ∈ Finset.range K,p (j*K+l)) ≤ (K:ℝ)*Q) :
    (∑ j ∈ Finset.range B,∑ l ∈ Finset.range K,
      r^((j+1)*K+l)*p ((j+1)*K+l)/((j+1)*K+l:ℕ)) ≤
      -Q*Real.log (1-r^K) := by
  have hh : (∑ j ∈ Finset.range B, ∑ l ∈ Finset.range K,
      r^((j+1)*K+l)*p ((j+1)*K+l)/((j+1)*K+l:ℕ)) ≤
      ∑ j ∈ Finset.range B,r^((j+1)*K)*Q/((j+1:ℕ):ℝ) := by
    apply Finset.sum_le_sum
    intro j _
    exact finite_abel_block p K (j+1) r Q hK (by omega) hr hr1.le hp (hblock _ (by omega))
  have hrK : |r^K| < 1 := by rw [abs_of_nonneg (pow_nonneg hr _)];exact pow_lt_one₀ hr hr1 hK.ne'
  have hlog := Real.hasSum_pow_div_log_of_abs_lt_one hrK
  have hsum := hlog.summable.sum_le_tsum (Finset.range B)
    (fun j _ => div_nonneg (pow_nonneg (pow_nonneg hr _) _) (by positivity))
  rw [hlog.tsum_eq] at hsum
  have he : (∑ j ∈ Finset.range B,r^((j+1)*K)*Q/((j+1:ℕ):ℝ)) =
      Q*(∑ j ∈ Finset.range B,(r^K)^(j+1)/(j+1:ℕ)) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [mul_comm (j+1) K,pow_mul]
    ring
  rw [he] at hh
  have hsum' : (∑ j ∈ Finset.range B,(r^K)^(j+1)/(j+1:ℕ)) ≤ -Real.log (1-r^K) := by
    simpa only [Nat.cast_add,Nat.cast_one] using hsum
  exact hh.trans ((mul_le_mul_of_nonneg_left hsum' hQ).trans_eq (by ring))

/-- Actual finite Fejer/Gram double-sum identity before division by the
window length. No infinite limiting interchange. -/
theorem fejer_pair_energy {n : ℕ} (w : Fin n → ℂ) (J : ℕ) :
    (∑ i : Fin n,∑ j : Fin n,
      ‖∑ l ∈ Finset.range J, w i^l*star (w j)^l‖^2) =
    ∑ l ∈ Finset.range J,∑ k ∈ Finset.range J,
      ‖∑ i : Fin n,w i^l*star (w i)^k‖^2 := by
  have he : (↑(∑ i : Fin n,∑ j : Fin n,
      ‖∑ l ∈ Finset.range J,w i^l*star (w j)^l‖^2):ℂ) =
      (↑(∑ l ∈ Finset.range J,∑ k ∈ Finset.range J,
      ‖∑ i : Fin n,w i^l*star (w i)^k‖^2):ℂ) := by
    simp only [Complex.ofReal_sum]
    simp_rw [← Complex.normSq_eq_norm_sq,← Complex.mul_conj]
    simp_rw [map_sum,Finset.sum_mul,Finset.mul_sum]
    let f : Fin n → Fin n → ℕ → ℕ → ℂ := fun i j l k =>
      w i^l*star (w j)^l*star (w i^k*star (w j)^k)
    have hperm :
        (∑ i : Fin n,∑ j : Fin n,∑ l ∈ Finset.range J,∑ k ∈ Finset.range J,f i j l k) =
        ∑ l ∈ Finset.range J,∑ k ∈ Finset.range J,∑ i : Fin n,∑ j : Fin n,f i j l k := by
      calc
        _ = ∑ i : Fin n,∑ l ∈ Finset.range J,∑ j : Fin n,∑ k ∈ Finset.range J,f i j l k := by
          apply Finset.sum_congr rfl
          intro i _
          rw [Finset.sum_comm]
        _ = ∑ l ∈ Finset.range J,∑ i : Fin n,∑ j : Fin n,∑ k ∈ Finset.range J,f i j l k := by
          rw [Finset.sum_comm]
        _ = ∑ l ∈ Finset.range J,∑ i : Fin n,∑ k ∈ Finset.range J,∑ j : Fin n,f i j l k := by
          apply Finset.sum_congr rfl
          intro l _
          apply Finset.sum_congr rfl
          intro i _
          rw [Finset.sum_comm]
        _ = _ := by
          apply Finset.sum_congr rfl
          intro l _
          rw [Finset.sum_comm]
    change (∑ i : Fin n,∑ j : Fin n,∑ l ∈ Finset.range J,∑ k ∈ Finset.range J,f i j l k) = _
    rw [hperm]
    apply Finset.sum_congr rfl
    intro l _
    apply Finset.sum_congr rfl
    intro k _
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    dsimp [f]
    simp only [map_mul,map_pow]
    change w i^l*star (w j)^l*(star (w i)^k*(star (star (w j)))^k) =
      w i^l*star (w i)^k*(star (w j)^l*(star (star (w j)))^k)
    ring
  exact_mod_cast he

/-- Positivity of the actual Fejer Gram gives the diagonal floor N J². -/
theorem fejer_diagonal_floor {n : ℕ} (w : Fin n → ℂ) (J : ℕ)
    (hw : ∀ i, ‖w i‖ = 1) :
    (n:ℝ)*(J:ℝ)^2 ≤
      ∑ l ∈ Finset.range J,∑ k ∈ Finset.range J,
        ‖∑ i : Fin n,w i^l*star (w i)^k‖^2 := by
  rw [← fejer_pair_energy]
  have hterm : ∀ i : Fin n, (J:ℝ)^2 ≤
      ∑ j : Fin n,‖∑ l ∈ Finset.range J,w i^l*star (w j)^l‖^2 := by
    intro i
    have hh := Finset.single_le_sum (s:=Finset.univ)
      (f:=fun j : Fin n => ‖∑ l ∈ Finset.range J,w i^l*star (w j)^l‖^2)
      (fun j _ => sq_nonneg _) (Finset.mem_univ i)
    have hdiag : (∑ l ∈ Finset.range J,w i^l*star (w i)^l) = (J:ℂ) := by
      simp_rw [← mul_pow,unit_star_mul (w i) (hw i),one_pow]
      simp
    rw [hdiag,Complex.norm_natCast] at hh
    exact hh
  have hh := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => hterm i)
  simpa [nsmul_eq_mul] using hh

end Prefix

end Bgs.PrefixCauchy

#print axioms Bgs.PrefixCauchy.unit_star_mul
#print axioms Bgs.PrefixCauchy.cauchy_den_ne
#print axioms Bgs.PrefixCauchy.cauchy_displacement
#print axioms Bgs.PrefixCauchy.unit_diagonal_mul
#print axioms Bgs.PrefixCauchy.cauchy_hermitian
#print axioms Bgs.PrefixCauchy.cauchy_inverse_ones
#print axioms Bgs.PrefixCauchy.moment_sq_expand
#print axioms Bgs.PrefixCauchy.cauchy_moment_hasSum
#print axioms Bgs.PrefixCauchy.nonzero_moment
#print axioms Bgs.PrefixCauchy.cauchy_quad_pos
#print axioms Bgs.PrefixCauchy.cauchy_quad_nonneg
#print axioms Bgs.PrefixCauchy.cauchy_det_ne_zero
#print axioms Bgs.PrefixCauchy.cauchy_inverse_ones_actual
#print axioms Bgs.PrefixCauchy.form_sub_left
#print axioms Bgs.PrefixCauchy.form_sub_right
#print axioms Bgs.PrefixCauchy.form_smul_left
#print axioms Bgs.PrefixCauchy.form_smul_right
#print axioms Bgs.PrefixCauchy.form_swap
#print axioms Bgs.PrefixCauchy.form_mulVec
#print axioms Bgs.PrefixCauchy.weighted_cauchy_lower
#print axioms Bgs.PrefixCauchy.prefix_support_obstruction
#print axioms Bgs.PrefixCauchy.weighted_moment_tail_lower
#print axioms Bgs.PrefixCauchy.cell_kernel_collision
#print axioms Bgs.PrefixCauchy.finite_abel_block
#print axioms Bgs.PrefixCauchy.finite_abel_tail_log
#print axioms Bgs.PrefixCauchy.fejer_pair_energy
#print axioms Bgs.PrefixCauchy.fejer_diagonal_floor
