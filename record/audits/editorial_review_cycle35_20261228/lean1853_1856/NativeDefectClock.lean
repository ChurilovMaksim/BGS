import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.InnerProductSpace.NormDet
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact finite complex Hilbert-space constituents of TRACE-1855 and
TRACE-1856; no native short-clock dynamics or robust Fejer-Riesz selection. -/
namespace Bgs.NativeDefectClock
open Module InnerProductSpace
open scoped BigOperators

section Gram
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

noncomputable def clock (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F) (j : ℕ) : E →ₗ[ℂ] F :=
    (D^j).comp Z

omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] in
theorem clock_zero (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F) :
    clock D Z 0 = Z := by
  ext x
  simp [clock]

omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] in
theorem clock_succ (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F) (j : ℕ) :
    clock D Z (j+1) = D.comp (clock D Z j) := by
  ext x
  simp [clock,pow_succ',Module.End.mul_apply]

noncomputable def mixedGram (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F) (i j : ℕ) :
    E →ₗ[ℂ] E := (clock D Z i).adjoint.comp (clock D Z j)

noncomputable def idealGram (B : E →ₗ[ℂ] E) (i j : ℕ) : E →ₗ[ℂ] E :=
    if i≤j then B^(j-i) else (B^(i-j)).adjoint

theorem idealGram_reverse (B : E →ₗ[ℂ] E) (i j : ℕ) :
    (idealGram B i j).adjoint = idealGram B j i := by
  by_cases he : i=j
  · subst j
    simp [idealGram]
  · rcases lt_or_gt_of_ne he with h|h
    · simp [idealGram,h.le,not_le.mpr h]
    · simp [idealGram,h.le,not_le.mpr h]

theorem adj_mul (A B : E →ₗ[ℂ] E) :
    (A*B).adjoint = B.adjoint*A.adjoint := LinearMap.adjoint_comp A B

noncomputable def idealEscape (B : E →ₗ[ℂ] E) (i j : ℕ) : E →ₗ[ℂ] E :=
    idealGram B (i+1) (j+1) - idealGram B (i+1) j * B -
      B.adjoint * idealGram B i (j+1) + B.adjoint * idealGram B i j * B

theorem ideal_escape_reverse (B : E →ₗ[ℂ] E) (i j : ℕ) :
    (idealEscape B i j).adjoint = idealEscape B j i := by
  simp only [idealEscape,map_add,map_sub,adj_mul,idealGram_reverse,LinearMap.adjoint_adjoint]
  noncomm_ring

theorem ideal_escape_upper (B : E →ₗ[ℂ] E) (i j : ℕ) (hij : i < j) :
    idealEscape B i j = 0 := by
  let n := j-(i+1)
  have h1 : i+1 ≤ j := by omega
  have h2 : j+1-i = n+2 := by dsimp [n]; omega
  have h3 : j-i = n+1 := by dsimp [n]; omega
  simp only [idealEscape,idealGram,if_pos (Nat.succ_le_succ hij.le),if_pos h1,
    if_pos (show i ≤ j+1 by omega),if_pos hij.le,Nat.add_sub_add_right,h2,h3]
  change B^(n+1)-B^n*B-B.adjoint*B^(n+2)+B.adjoint*B^(n+1)*B = 0
  simp only [show n+2 = (n+1)+1 by omega,pow_succ B (n+1),pow_succ B n]
  noncomm_ring

/-- Exact, noncommutative four-block cancellation in the proof of (4).
The two cross terms must be in the written order. -/
theorem ideal_escape_gram (B : E →ₗ[ℂ] E) (i j : ℕ) :
    idealEscape B i j = if i=j then (1 : E →ₗ[ℂ] E)-B.adjoint*B else 0 := by
  rcases lt_trichotomy i j with hij|hij|hij
  · rw [if_neg hij.ne,ideal_escape_upper B i j hij]
  · subst j
    simp [idealEscape,idealGram]
  · rw [if_neg hij.ne.symm,← ideal_escape_reverse B j i,ideal_escape_upper B j i hij,map_zero]

/-- Raw escaping column C_(j+1) before defect normalization. -/
noncomputable def escape (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B : E →ₗ[ℂ] E) (j : ℕ) : E →ₗ[ℂ] F :=
  clock D Z (j+1) - (clock D Z j).comp B

omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] in
theorem escape_initial (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F) (B : E →ₗ[ℂ] E) :
    D.comp Z = Z.comp B + escape D Z B 0 := by
  rw [escape,clock_succ,clock_zero]
  abel

omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] in
theorem escape_shift (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F) (B : E →ₗ[ℂ] E) (j : ℕ) :
    D.comp (escape D Z B j) = escape D Z B (j+1) := by
  ext x
  simp [escape,clock_succ]

theorem escape_foreground_orthogonal (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B : E →ₗ[ℂ] E) (j : ℕ)
    (h0 : Z.adjoint.comp (clock D Z j) = B^j)
    (h1 : Z.adjoint.comp (clock D Z (j+1)) = B^(j+1)) :
    Z.adjoint.comp (escape D Z B j) = 0 := by
  ext x
  have hh0 := LinearMap.congr_fun h0 (B x)
  have hh1 := LinearMap.congr_fun h1 x
  change Z.adjoint (clock D Z j (B x)) = (B^j) (B x) at hh0
  change Z.adjoint (clock D Z (j+1) x) = (B^(j+1)) x at hh1
  simp only [escape,LinearMap.comp_apply,LinearMap.sub_apply,map_sub,LinearMap.zero_apply]
  rw [hh0,hh1,pow_succ,Module.End.mul_apply,sub_self]

theorem escape_gram_actual (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B : E →ₗ[ℂ] E) (i j : ℕ) :
    (escape D Z B i).adjoint.comp (escape D Z B j) =
      mixedGram D Z (i+1) (j+1) - mixedGram D Z (i+1) j * B -
        B.adjoint * mixedGram D Z i (j+1) + B.adjoint * mixedGram D Z i j * B := by
  ext x
  simp [escape,mixedGram,map_sub,LinearMap.adjoint_comp,map_sub,Module.End.mul_apply]
  abel

theorem escape_gram_exact (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B : E →ₗ[ℂ] E) (i j : ℕ)
    (h : ∀ a b, a ≤ i+1 → b ≤ j+1 → mixedGram D Z a b = idealGram B a b) :
    (escape D Z B i).adjoint.comp (escape D Z B j) =
      if i=j then (1 : E →ₗ[ℂ] E)-B.adjoint*B else 0 := by
  rw [escape_gram_actual,h _ _ (by omega) (by omega),h _ _ (by omega) (by omega),
    h _ _ (by omega) (by omega),h _ _ (by omega) (by omega)]
  exact ideal_escape_gram B i j

/-- Exact output-energy decomposition for the native code: the outgoing
part is not the foreground dynamics. -/
theorem outgoing_gram (Z A : E →ₗ[ℂ] F) (B : E →ₗ[ℂ] E)
    (hz : Z.adjoint.comp Z = 1) (ha : Z.adjoint.comp A = B) :
    (A-Z.comp B).adjoint.comp (A-Z.comp B) =
      A.adjoint.comp A - B.adjoint*B := by
  have hb : A.adjoint.comp Z = B.adjoint := by rw [← ha,LinearMap.adjoint_comp,LinearMap.adjoint_adjoint]
  ext x
  have h0 := LinearMap.congr_fun hz (B x)
  have h1 := LinearMap.congr_fun ha x
  have h2 := LinearMap.congr_fun hb (B x)
  change Z.adjoint (Z (B x)) = B x at h0
  change Z.adjoint (A x) = B x at h1
  change A.adjoint (Z (B x)) = B.adjoint (B x) at h2
  simp [map_sub,LinearMap.adjoint_comp,map_sub,Module.End.mul_apply,h0,h1,h2]

end Gram

section Defects
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

/-- Genuine finite offset defect Gram sum. -/
noncomputable def defectCorr (B K : E →ₗ[ℂ] E) (s n : ℕ) : E →ₗ[ℂ] E :=
    ∑ j ∈ Finset.range n, (K*B^j).adjoint * (K*B^(j+s))

theorem defect_corr_term (B K : E →ₗ[ℂ] E) (hK : K.adjoint*K=1-B.adjoint*B)
    (j s : ℕ) :
    (K*B^j).adjoint*(K*B^(j+s)) =
      (B^j).adjoint*B^(j+s)-(B^(j+1)).adjoint*B^(j+1+s) := by
  rw [adj_mul,mul_assoc _ K.adjoint,← mul_assoc K.adjoint K _,hK]
  rw [show j+1+s = (j+s)+1 by omega,pow_succ' B (j+s),pow_succ' B j,adj_mul]
  noncomm_ring

theorem defect_corr_telescope (B K : E →ₗ[ℂ] E) (hK : K.adjoint*K=1-B.adjoint*B)
    (s n : ℕ) :
    defectCorr B K s n = B^s-(B^n).adjoint*B^(n+s) := by
  induction n with
  | zero => simp [defectCorr]
  | succ n ih =>
    rw [defectCorr,Finset.sum_range_succ,← defectCorr,ih,defect_corr_term B K hK]
    abel

theorem defect_encoding_gram (B K : E →ₗ[ℂ] E) (hK : K.adjoint*K=1-B.adjoint*B) (l : ℕ) :
    defectCorr B K 0 l = 1-(B^l).adjoint*B^l := by
  simpa using defect_corr_telescope B K hK 0 l

theorem defect_encoding_moment (B K : E →ₗ[ℂ] E) (hK : K.adjoint*K=1-B.adjoint*B)
    (l s : ℕ) (hs : s≤l) :
    defectCorr B K s (l-s) = B^s-(B^(l-s)).adjoint*B^l := by
  rw [defect_corr_telescope B K hK,Nat.sub_add_cancel hs]

omit [FiniteDimensional ℂ E] in
theorem contraction_power_bound (B : E →ₗ[ℂ] E) (rho : ℝ) (hr : 0≤rho)
    (hB : ∀ x, ‖B x‖≤rho*‖x‖) (j : ℕ) (x : E) :
    ‖(B^j) x‖ ≤ rho^j * ‖x‖ := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ',Module.End.mul_apply,pow_succ']
    exact (hB _).trans (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left ih hr)

/-- Exact finite factor coefficient of the actual Gram of polynomial
columns G_j. No matrix factorization existence is assumed or asserted. -/
noncomputable def factorCorr (G : ℕ → E →ₗ[ℂ] E) (s l : ℕ) : E →ₗ[ℂ] E :=
    ∑ j ∈ Finset.range (l-s), (G j).adjoint * G (j+s)

noncomputable def registerMap (G : ℕ → E →ₗ[ℂ] E) (l : ℕ) :
    E →ₗ[ℂ] PiLp 2 (fun _ : Fin l => E) where
  toFun x := WithLp.toLp 2 (fun j => G j.val x)
  map_add' x y := by ext j; simp
  map_smul' c x := by ext j; simp

noncomputable def backShift (l s : ℕ) :
    PiLp 2 (fun _ : Fin l => E) →ₗ[ℂ] PiLp 2 (fun _ : Fin l => E) where
  toFun x := WithLp.toLp 2 (fun j => if hj : j.val+s < l then x ⟨j.val+s,hj⟩ else 0)
  map_add' x y := by ext j; by_cases h : j.val+s < l <;> simp [h]
  map_smul' c x := by ext j; by_cases h : j.val+s < l <;> simp [h]

omit [FiniteDimensional ℂ E] in
theorem registerMap_apply (G : ℕ → E →ₗ[ℂ] E) (l : ℕ) (x : E) (j : Fin l) :
    registerMap G l x j = G j.val x := rfl

omit [FiniteDimensional ℂ E] in
theorem backShift_apply (l s : ℕ) (x : PiLp 2 (fun _ : Fin l => E)) (j : Fin l) :
    backShift (E:=E) l s x j = if hj : j.val+s < l then x ⟨j.val+s,hj⟩ else 0 := rfl

theorem factor_corr_register (G : ℕ → E →ₗ[ℂ] E) (l s : ℕ) :
    (registerMap G l).adjoint.comp ((backShift (E:=E) l s).comp (registerMap G l)) =
      factorCorr G s l := by
  ext x
  apply ext_inner_right ℂ
  intro y
  rw [LinearMap.comp_apply,LinearMap.adjoint_inner_left]
  simp only [LinearMap.comp_apply, PiLp.inner_apply, registerMap_apply,backShift_apply]
  unfold factorCorr
  rw [LinearMap.sum_apply,sum_inner]
  simp only [Module.End.mul_apply,LinearMap.adjoint_inner_left]
  have hh (i : Fin l) :
      inner ℂ (if hi : i.val+s < l then G (i.val+s) x else 0) (G i.val y) =
        if i.val < l-s then inner ℂ (G (i.val+s) x) (G i.val y) else 0 := by
    by_cases h : i.val+s < l
    · simp [h,show i.val < l-s by omega]
    · simp [h,show ¬i.val < l-s by omega]
  simp_rw [hh]
  rw [Fin.sum_univ_eq_sum_range (fun j => if j < l-s then inner ℂ (G (j+s) x) (G j y) else 0)]
  rw [← Finset.sum_filter]
  congr 1
  ext j
  simp
  omega

end Defects

section Error
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

theorem adjoint_contraction (B : E →ₗ[ℂ] E) (hB : ∀ x, ‖B x‖≤‖x‖) :
    ∀ x, ‖B.adjoint x‖≤‖x‖ := by
  let := FiniteDimensional.complete ℂ E
  have hh : ‖B.toContinuousLinearMap‖ ≤ 1 :=
    ContinuousLinearMap.opNorm_le_bound _ zero_le_one (by simpa using hB)
  intro x
  have h := B.adjoint.toContinuousLinearMap.le_opNorm x
  rw [LinearMap.adjoint_toContinuousLinearMap,ContinuousLinearMap.adjoint.norm_map] at h
  exact h.trans (by simpa using mul_le_mul_of_nonneg_right hh (norm_nonneg x))

omit [FiniteDimensional ℂ E] in
theorem map_error_mul_right (A B T : E →ₗ[ℂ] E) (e : ℝ) (he : 0≤e)
    (h : ∀ x, ‖(A-B) x‖≤e*‖x‖) (hT : ∀ x, ‖T x‖≤‖x‖) (x : E) :
    ‖(A*T-B*T) x‖≤e*‖x‖ := by
  change ‖A (T x)-B (T x)‖≤_
  exact (h (T x)).trans (mul_le_mul_of_nonneg_left (hT x) he)

omit [FiniteDimensional ℂ E] in
theorem map_error_mul_left (A B T : E →ₗ[ℂ] E) (e : ℝ)
    (h : ∀ x, ‖(A-B) x‖≤e*‖x‖) (hT : ∀ x, ‖T x‖≤‖x‖) (x : E) :
    ‖(T*A-T*B) x‖≤e*‖x‖ := by
  change ‖T (A x)-T (B x)‖≤_
  rw [← map_sub]
  exact (hT _).trans (h x)

set_option maxHeartbeats 1200000 in
theorem escape_gram_four_error (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B : E →ₗ[ℂ] E) (i j : ℕ) (e : ℝ) (he : 0≤e)
    (hB : ∀ x, ‖B x‖≤‖x‖)
    (h : ∀ a b, a ≤ i+1 → b ≤ j+1 → ∀ x,
      ‖(mixedGram D Z a b-idealGram B a b) x‖≤e*‖x‖) (x : E) :
    ‖(((escape D Z B i).adjoint.comp (escape D Z B j)) -
      (if i=j then 1-B.adjoint*B else 0)) x‖ ≤ 4*e*‖x‖ := by
  rw [escape_gram_actual,← ideal_escape_gram B i j]
  unfold idealEscape
  let A := mixedGram D Z (i+1) (j+1)-idealGram B (i+1) (j+1)
  let C := (mixedGram D Z (i+1) j-idealGram B (i+1) j)*B
  let J := B.adjoint*(mixedGram D Z i (j+1)-idealGram B i (j+1))
  let K := B.adjoint*(mixedGram D Z i j-idealGram B i j)*B
  have heq : mixedGram D Z (i+1) (j+1)-mixedGram D Z (i+1) j*B-
      B.adjoint*mixedGram D Z i (j+1)+B.adjoint*mixedGram D Z i j*B-
      (idealGram B (i+1) (j+1)-idealGram B (i+1) j*B-
        B.adjoint*idealGram B i (j+1)+B.adjoint*idealGram B i j*B) = A-C-J+K := by
    unfold A C J K
    simp only [sub_mul,mul_sub]
    abel
  rw [heq]
  change ‖A x-C x-J x+K x‖≤_
  have hA := h (i+1) (j+1) (by omega) (by omega) x
  have hC : ‖C x‖≤e*‖x‖ := (h (i+1) j (by omega) (by omega) (B x)).trans
    (mul_le_mul_of_nonneg_left (hB x) he)
  have hBstar := adjoint_contraction B hB
  have hJ : ‖J x‖≤e*‖x‖ := (hBstar _).trans (h i (j+1) (by omega) (by omega) x)
  have hK : ‖K x‖≤e*‖x‖ := (hBstar _).trans
    ((h i j (by omega) (by omega) (B x)).trans (mul_le_mul_of_nonneg_left (hB x) he))
  have hstep := norm_sub_le (A x-C x) (J x)
  have hstep' := norm_sub_le (A x) (C x)
  have hlast := norm_add_le (A x-C x-J x) (K x)
  linarith

end Error

section Normalized
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

/-- A strict contraction's actual defect has an inverse, with the exact
inverse norm bound (given its true Gram identity). -/
theorem strict_defect_inverse (B K : E →ₗ[ℂ] E) (rho : ℝ)
    (hr0 : 0≤rho) (hr : rho<1) (hB : ∀ x, ‖B x‖≤rho*‖x‖)
    (hK : K.adjoint*K=1-B.adjoint*B) :
    ∃ G : E →ₗ[ℂ] E, K*G=1 ∧ G*K=1 ∧
      ∀ x, ‖G x‖≤(1/Real.sqrt (1-rho^2))*‖x‖ := by
  have ha (x : E) : ‖K x‖^2 = ‖x‖^2-‖B x‖^2 := by
    have hh := congrArg (fun A : E →ₗ[ℂ] E => (inner ℂ (A x) x).re) hK
    change (inner ℂ (K.adjoint (K x)) x).re = (inner ℂ (x-B.adjoint (B x)) x).re at hh
    rw [K.adjoint_inner_left,inner_sub_left,B.adjoint_inner_left,Complex.sub_re,
      inner_self_eq_norm_sq_to_K,inner_self_eq_norm_sq_to_K,inner_self_eq_norm_sq_to_K] at hh
    exact_mod_cast hh
  have hc : 0 < 1-rho^2 := by nlinarith
  have hl (x : E) : Real.sqrt (1-rho^2)*‖x‖≤‖K x‖ := by
    have h := ha x
    have h1 := hB x
    have h2 := pow_le_pow_left₀ (norm_nonneg (B x)) h1 2
    have h3 := Real.sq_sqrt hc.le
    have h4 : (Real.sqrt (1-rho^2)*‖x‖)^2≤‖K x‖^2 := by
      rw [mul_pow,h3]
      rw [mul_pow] at h2
      nlinarith
    nlinarith [norm_nonneg (K x),mul_nonneg (Real.sqrt_nonneg (1-rho^2)) (norm_nonneg x)]
  have hi : Function.Injective K := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    have hh := hl x
    rw [hx,norm_zero] at hh
    have hp := Real.sqrt_pos.2 hc
    exact norm_eq_zero.mp (by nlinarith [norm_nonneg x])
  let e := LinearEquiv.ofInjectiveEndo K hi
  let G := e.symm.toLinearMap
  have hL : K*G=1 := by ext x; exact e.apply_symm_apply x
  have hR : G*K=1 := by ext x; exact e.symm_apply_apply x
  refine ⟨G,hL,hR,?_⟩
  intro x
  have hh := hl (G x)
  have he : K (G x)=x := e.apply_symm_apply x
  rw [he] at hh
  rw [one_div,mul_comm,← div_eq_mul_inv]
  exact (le_div_iff₀ (Real.sqrt_pos.2 hc)).2 (by simpa [mul_comm] using hh)

noncomputable def normEscape (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B G : E →ₗ[ℂ] E) (j : ℕ) : E →ₗ[ℂ] F := (escape D Z B j).comp G

theorem norm_escape_orthogonal (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B G : E →ₗ[ℂ] E) (j : ℕ)
    (h0 : Z.adjoint.comp (clock D Z j) = B^j)
    (h1 : Z.adjoint.comp (clock D Z (j+1)) = B^(j+1)) :
    Z.adjoint.comp (normEscape D Z B G j)=0 := by
  rw [normEscape,← LinearMap.comp_assoc,escape_foreground_orthogonal D Z B j h0 h1]
  simp

omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] in
theorem norm_escape_initial (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B K G : E →ₗ[ℂ] E) (hG : G*K=1) :
    D.comp Z = Z.comp B + (normEscape D Z B G 0).comp K := by
  have he : G.comp K=LinearMap.id := hG
  rw [normEscape,LinearMap.comp_assoc,he,LinearMap.comp_id]
  exact escape_initial D Z B

omit [FiniteDimensional ℂ E] [FiniteDimensional ℂ F] in
theorem norm_escape_shift (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B G : E →ₗ[ℂ] E) (j : ℕ) :
    D.comp (normEscape D Z B G j)=normEscape D Z B G (j+1) := by
  rw [normEscape,normEscape,← LinearMap.comp_assoc,escape_shift D Z B j]

theorem normalized_defect_gram (B K G : E →ₗ[ℂ] E)
    (hK : K.adjoint*K=1-B.adjoint*B) (hG : K*G=1) :
    G.adjoint*(1-B.adjoint*B)*G=1 := by
  rw [← hK,← mul_assoc G.adjoint K.adjoint,← adj_mul,mul_assoc,hG,LinearMap.adjoint_one,mul_one]

/-- Norm bound for the actual normalized escape-column Gram block.
The factor d² comes solely from the inverse defect, not target dimension. -/
theorem norm_escape_gram_error (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (B K G : E →ₗ[ℂ] E) (i j : ℕ) (e d : ℝ) (he : 0≤e) (hd : 0≤d)
    (hK : K.adjoint*K=1-B.adjoint*B) (hG : K*G=1)
    (hGn : ∀ x, ‖G x‖≤d*‖x‖) (hGadj : ∀ x, ‖G.adjoint x‖≤d*‖x‖)
    (hB : ∀ x, ‖B x‖≤‖x‖)
    (h : ∀ a b, a ≤ i+1 → b ≤ j+1 → ∀ x,
      ‖(mixedGram D Z a b-idealGram B a b) x‖≤e*‖x‖)
    (x : E) :
    ‖((normEscape D Z B G i).adjoint.comp (normEscape D Z B G j) -
      (if i=j then 1 else 0)) x‖ ≤ 4*e*d^2*‖x‖ := by
  let A := (escape D Z B i).adjoint.comp (escape D Z B j)
  let C := (if i=j then (1:E→ₗ[ℂ]E)-B.adjoint*B else 0)
  have hC : G.adjoint*C*G=(if i=j then 1 else 0) := by
    by_cases h : i=j
    · simpa [C,h] using normalized_defect_gram B K G hK hG
    · simp [C,h]
  rw [← hC]
  have hEq : (normEscape D Z B G i).adjoint.comp (normEscape D Z B G j) -
     G.adjoint*C*G = G.adjoint*(A-C)*G := by
    ext y
    simp [normEscape,LinearMap.adjoint_comp,A,Module.End.mul_apply,map_sub]
  rw [hEq]
  change ‖G.adjoint ((A-C) (G x))‖≤_
  have h4 := escape_gram_four_error D Z B i j e he hB h (G x)
  have h1 := hGadj ((A-C) (G x))
  calc
    _ ≤ d*‖(A-C) (G x)‖ := h1
    _ ≤ d*(4*e*‖G x‖) := mul_le_mul_of_nonneg_left h4 hd
    _ ≤ d*(4*e*(d*‖x‖)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hGn x) (by positivity)) hd
    _ = _ := by ring

end Normalized

section Blocks
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- Dimension-free actual block estimate: a p by p matrix of operations each
bounded by e has total Hilbert direct-sum norm at most p e. -/
theorem block_norm_bound (p : ℕ) (A : Fin p → Fin p → E →ₗ[ℂ] E)
    (e : ℝ) (he : 0≤e) (h : ∀ i j x, ‖A i j x‖≤e*‖x‖)
    (x : PiLp 2 (fun _:Fin p => E)) :
    ‖(WithLp.toLp 2 (fun i : Fin p => ∑ j : Fin p, A i j (x j)) :
       PiLp 2 (fun _:Fin p=>E))‖ ≤ (p:ℝ)*e*‖x‖ := by
  let y : PiLp 2 (fun _:Fin p=>E) := WithLp.toLp 2 (fun i => ∑ j, A i j (x j))
  change ‖y‖ ≤ _
  have hrow (i : Fin p) : ‖y i‖≤e*(∑ j,‖x j‖) := by
    change ‖∑ j : Fin p, A i j (x j)‖≤_
    exact (norm_sum_le _ _).trans (by rw [Finset.mul_sum]; exact Finset.sum_le_sum (fun j _ => h i j _))
  have hs : (∑ j : Fin p, ‖x j‖)^2≤(p:ℝ)*‖x‖^2 := by
    have hh := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
      (fun j : Fin p => (1:ℝ)) (fun j => ‖x j‖)
    simpa [PiLp.norm_sq_eq_of_L2] using hh
  have hh : ‖y‖^2≤((p:ℝ)*e*‖x‖)^2 := by
    rw [PiLp.norm_sq_eq_of_L2]
    calc
      _ ≤ ∑ i : Fin p, (e*(∑ j : Fin p, ‖x j‖))^2 :=
        Finset.sum_le_sum (fun i _ => pow_le_pow_left₀ (norm_nonneg _) (hrow i) 2)
      _ = (p:ℝ)*e^2*(∑ j : Fin p, ‖x j‖)^2 := by simp [mul_pow]; ring
      _ ≤ (p:ℝ)*e^2*((p:ℝ)*‖x‖^2) := mul_le_mul_of_nonneg_left hs (by positivity)
      _ = _ := by ring
  nlinarith [norm_nonneg y,mul_nonneg (mul_nonneg (Nat.cast_nonneg p) he) (norm_nonneg x)]

end Blocks

section ShiftPowers
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

omit [FiniteDimensional ℂ E] in
theorem backShift_zero (l : ℕ) :
    backShift (E:=E) l 0 = 1 := by
  ext x j
  simp [backShift_apply,j.isLt]

omit [FiniteDimensional ℂ E] in
theorem backShift_add (l s t : ℕ) :
    backShift (E:=E) l (s+t) = backShift l s * backShift l t := by
  ext x j
  simp only [Module.End.mul_apply,backShift_apply]
  by_cases h : j.val+s < l
  · rw [dif_pos h]
    by_cases h' : (j.val+s)+t < l
    · have h'' : j.val+(s+t) < l := by omega
      rw [dif_pos h',dif_pos h'']
      exact congrArg (fun k : Fin l => x k) (Fin.ext (by change j.val+(s+t) = j.val+s+t; omega))
    · have h'' : ¬ j.val+(s+t) < l := by omega
      rw [dif_neg h',dif_neg h'']
  · have h' : ¬ j.val+(s+t) < l := by omega
    rw [dif_neg h,dif_neg h']

omit [FiniteDimensional ℂ E] in
theorem backShift_power (l s : ℕ) :
    (backShift (E:=E) l 1)^s = backShift l s := by
  induction s with
  | zero => rw [pow_zero,backShift_zero]
  | succ s ih => rw [pow_succ,ih,← backShift_add]

/-- True compressed powers of the backward shift, not powers of a one-step
compression: the strict-defect coefficient identity. -/
theorem defect_register_power (B K : E →ₗ[ℂ] E) (hK : K.adjoint*K=1-B.adjoint*B)
    (l s : ℕ) (hs : s≤l) :
    (registerMap (fun j => K*B^j) l).adjoint.comp
      (((backShift (E:=E) l 1)^s).comp (registerMap (fun j => K*B^j) l)) =
      B^s-(B^(l-s)).adjoint*B^l := by
  rw [backShift_power,factor_corr_register]
  change defectCorr B K s (l-s)=_
  exact defect_encoding_moment B K hK l s hs

end ShiftPowers
end Bgs.NativeDefectClock

#print axioms Bgs.NativeDefectClock.clock_zero
#print axioms Bgs.NativeDefectClock.clock_succ
#print axioms Bgs.NativeDefectClock.idealGram_reverse
#print axioms Bgs.NativeDefectClock.adj_mul
#print axioms Bgs.NativeDefectClock.ideal_escape_reverse
#print axioms Bgs.NativeDefectClock.ideal_escape_upper
#print axioms Bgs.NativeDefectClock.ideal_escape_gram
#print axioms Bgs.NativeDefectClock.escape_initial
#print axioms Bgs.NativeDefectClock.escape_shift
#print axioms Bgs.NativeDefectClock.escape_foreground_orthogonal
#print axioms Bgs.NativeDefectClock.escape_gram_actual
#print axioms Bgs.NativeDefectClock.escape_gram_exact
#print axioms Bgs.NativeDefectClock.outgoing_gram
#print axioms Bgs.NativeDefectClock.defect_corr_term
#print axioms Bgs.NativeDefectClock.defect_corr_telescope
#print axioms Bgs.NativeDefectClock.defect_encoding_gram
#print axioms Bgs.NativeDefectClock.defect_encoding_moment
#print axioms Bgs.NativeDefectClock.contraction_power_bound
#print axioms Bgs.NativeDefectClock.registerMap_apply
#print axioms Bgs.NativeDefectClock.backShift_apply
#print axioms Bgs.NativeDefectClock.factor_corr_register
#print axioms Bgs.NativeDefectClock.adjoint_contraction
#print axioms Bgs.NativeDefectClock.map_error_mul_right
#print axioms Bgs.NativeDefectClock.map_error_mul_left
#print axioms Bgs.NativeDefectClock.escape_gram_four_error
#print axioms Bgs.NativeDefectClock.strict_defect_inverse
#print axioms Bgs.NativeDefectClock.norm_escape_orthogonal
#print axioms Bgs.NativeDefectClock.norm_escape_initial
#print axioms Bgs.NativeDefectClock.norm_escape_shift
#print axioms Bgs.NativeDefectClock.normalized_defect_gram
#print axioms Bgs.NativeDefectClock.norm_escape_gram_error
#print axioms Bgs.NativeDefectClock.block_norm_bound
#print axioms Bgs.NativeDefectClock.backShift_zero
#print axioms Bgs.NativeDefectClock.backShift_add
#print axioms Bgs.NativeDefectClock.backShift_power
#print axioms Bgs.NativeDefectClock.defect_register_power
