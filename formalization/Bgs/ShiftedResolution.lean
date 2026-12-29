import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.InnerProductSpace.NormDet
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Exact finite complex Hilbert-space constituents for TRACE-1834/1835.
No native hard-monitor packet or asymptotic count theorem is asserted. -/
namespace Bgs.ShiftedResolution
open Module InnerProductSpace
open scoped BigOperators

section Hilbert
variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

theorem gram_expansion (T : E →ₗ[ℂ] F) (x : E) :
    ‖T x‖^2 = ∑ i : Fin (finrank ℂ E),
        (T.singularValues i.val)^2 *
        ‖inner ℂ (T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i) x‖^2 := by
  let G := T.isSymmetric_adjoint_comp_self
  let b := G.eigenvectorBasis rfl
  have hh : (↑(‖T x‖^2):ℂ) =
      ∑ i : Fin (finrank ℂ E), (↑(T.singularValues i.val ^ 2 *
        ‖inner ℂ (b i) x‖^2):ℂ) := by
    calc
      _ = inner ℂ (T x) (T x) := by
        rw [inner_self_eq_norm_sq_to_K]; norm_cast
      _ = inner ℂ x (T.adjoint (T x)) := (T.adjoint_inner_right x _).symm
      _ = ∑ i, inner ℂ x (b i) * inner ℂ (b i) ((T.adjoint ∘ₗ T) x) :=
        (b.sum_inner_mul_inner x _).symm
      _ = _ := by
        apply Finset.sum_congr rfl
        intro i _
        rw [← b.repr_apply_apply, G.eigenvectorBasis_apply_self_apply]
        rw [b.repr_apply_apply, ← T.sq_singularValues_fin rfl i]
        rw [← inner_conj_symm x, Complex.ofReal_mul, Complex.ofReal_pow]
        rw [show (T.singularValues i.val ^ 2 : ℝ) = T.singularValues i.val ^ 2 by rfl]
        rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
        push_cast
        ac_rfl
  exact_mod_cast hh
/-- Actual low-singular coordinate subspace, without an assumed min-max
conclusion. A strict lower bound on the kernel of R limits the inclusive
small singular count to the genuine rank of R. -/
theorem lowCount_le_rank (A : E →ₗ[ℂ] F) (R : E →ₗ[ℂ] E) (x b : ℝ)
    (hx : 0 ≤ x) (hxb : x < b)
    (hker : ∀ v ∈ R.ker, b*‖v‖ ≤ ‖A v‖) :
    ((Finset.univ.filter (fun i : Fin (finrank ℂ E) =>
      A.singularValues i.val ≤ x)).card) ≤ finrank ℂ R.range := by
  classical
  let I := Finset.univ.filter (fun i : Fin (finrank ℂ E) =>
    A.singularValues i.val ≤ x)
  let a := A.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let w : I → E := fun i => a i.val
  have hw : Orthonormal ℂ w := a.orthonormal.comp _ Subtype.val_injective
  let J := Fintype.linearCombination ℂ w
  let K := R.rangeRestrict.comp J
  have hk : K.ker = ⊥ := by
    apply LinearMap.ker_eq_bot'.mpr
    intro f hf
    let y := J f
    have hr : R y = 0 := congrArg Subtype.val hf
    have hy : y ∈ R.ker := LinearMap.mem_ker.mpr hr
    have hup : ‖A y‖^2 ≤ x^2*‖y‖^2 := by
      rw [gram_expansion A y, ← a.sum_sq_norm_inner_right y, Finset.mul_sum]
      apply Finset.sum_le_sum
      intro i _
      by_cases hi : i ∈ I
      · apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
        exact pow_le_pow_left₀ (A.singularValues_nonneg _) (Finset.mem_filter.mp hi).2 2
      · have hz : inner ℂ (a i) y = 0 := by
          change inner ℂ (a i) (J f) = 0
          rw [Fintype.linearCombination_apply,inner_sum]
          apply Finset.sum_eq_zero
          intro k _
          rw [inner_smul_right]
          have hne : i ≠ k.val := by
            intro he
            apply hi
            rw [he]
            exact k.property
          change f k * inner ℂ (a i) (a k.val) = 0
          rw [orthonormal_iff_ite.mp a.orthonormal,if_neg hne,mul_zero]
        rw [show inner ℂ (A.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i) y = 0 from hz]
        simp
    have hlo := hker y hy
    have hz : y = 0 := by
      by_contra hn
      have hp := norm_pos_iff.mpr hn
      have hb : 0 ≤ b*‖y‖ := mul_nonneg (hx.trans hxb.le) (norm_nonneg _)
      have hlo' := pow_le_pow_left₀ hb hlo 2
      have hstrict : x^2 * ‖y‖^2 < b^2 * ‖y‖^2 :=
        mul_lt_mul_of_pos_right (pow_lt_pow_left₀ hxb hx (by omega)) (pow_pos hp _)
      rw [mul_pow] at hlo'
      exact (not_lt_of_ge (hlo'.trans hup)) hstrict
    ext i
    have hh := hw.inner_right_fintype f i
    rw [← Fintype.linearCombination_apply ℂ w f] at hh
    change inner ℂ (w i) y = f i at hh
    rw [hz,inner_zero_right] at hh
    exact hh.symm
  have hdim := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp hk)
  rw [Module.finrank_pi,Fintype.card_coe] at hdim
  exact hdim

/-- Left inverse up to low-rank and small error, including nonnormal A. -/
theorem approximate_left_inverse_count (A B R Err : E →ₗ[ℂ] E) (M e x b : ℝ)
    (hM : 0 < M) (_he : 0 ≤ e) (hx : 0 ≤ x) (hxb : x < b)
    (hgap : M*b ≤ 1-e)
    (hB : ∀ v, ‖B v‖ ≤ M*‖v‖)
    (hErr : ∀ v, ‖Err v‖ ≤ e*‖v‖)
    (hEq : B.comp A = LinearMap.id - R + Err) :
    ((Finset.univ.filter (fun i : Fin (finrank ℂ E) =>
      A.singularValues i.val ≤ x)).card) ≤ finrank ℂ R.range := by
  apply lowCount_le_rank A R x b hx hxb
  intro v hv
  have h0 : R v = 0 := LinearMap.mem_ker.mp hv
  have h1 := congrArg (fun L : E →ₗ[ℂ] E => L v) hEq
  change B (A v) = v - R v + Err v at h1
  rw [h0,sub_zero] at h1
  have h2 : ‖v‖ ≤ ‖B (A v)‖ + ‖Err v‖ := by
    have heq : v = B (A v) - Err v := by rw [h1]; abel
    conv_lhs => rw [heq]
    exact norm_sub_le _ _
  have h3 := hB (A v)
  have h4 := hErr v
  have h5 : (1-e)*‖v‖ ≤ M*‖A v‖ := by linarith
  have hh : M*(b*‖v‖) ≤ M*‖A v‖ := by
    rw [← mul_assoc]
    exact (mul_le_mul_of_nonneg_right hgap (norm_nonneg v)).trans h5
  exact le_of_mul_le_mul_left hh hM

/-- The actual geometric polynomial, written recursively to avoid
a zero-length exception. -/
noncomputable def shiftedSum (D : E →ₗ[ℂ] E) (z : ℂ) : ℕ → E →ₗ[ℂ] E
  | 0 => 0
  | t+1 => D^t + z • shiftedSum D z t

omit [FiniteDimensional ℂ E] in
/-- Identify the recursive polynomial with the source's formula (4). -/
theorem shiftedSum_eq_sum (D : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) :
    shiftedSum D z t = ∑ j ∈ Finset.range t, z^(t-1-j) • D^j := by
  induction t with
  | zero => simp [shiftedSum]
  | succ t ih =>
    rw [shiftedSum,ih,Finset.sum_range_succ,Finset.smul_sum]
    simp only [Nat.succ_sub_one,tsub_self,pow_zero,one_smul]
    rw [add_comm]
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    have hh := Finset.mem_range.mp hj
    rw [smul_smul,show t-j = (t-1-j)+1 by omega,pow_succ,mul_comm]

omit [FiniteDimensional ℂ E] in
/-- Exact shifted geometric telescoping; written in left-inverse order,
so no adjoint singular-spectrum equality is needed for the rank estimate. -/
theorem shiftedSum_mul (D : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) :
    shiftedSum D z t * (D-z • 1) = D^t-z^t • 1 := by
  induction t with
  | zero => simp [shiftedSum]
  | succ t ih =>
    rw [shiftedSum,add_mul,smul_mul_assoc,ih,mul_sub,mul_smul_comm,mul_one,
      ← pow_succ,smul_sub,smul_smul,pow_succ',sub_add_eq_add_sub]
    rw [show z*z^t = z^(t+1) by rw [pow_succ']]
    abel

omit [FiniteDimensional ℂ E] in
/-- Triangle/geometric estimate of the actual polynomial: norm at most
1/(1-r) for a contraction and 0≤|z|=r<1. -/
theorem shiftedSum_norm (D : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) (r : ℝ)
    (hr : ‖z‖ = r) (hr1 : r < 1)
    (hc : ∀ n v, ‖(D^n) v‖ ≤ ‖v‖) (v : E) :
    ‖shiftedSum D z t v‖ ≤ (1-r)⁻¹ * ‖v‖ := by
  have hr0 : 0 ≤ r := hr ▸ norm_nonneg z
  have hp : 0 < 1-r := sub_pos.mpr hr1
  induction t with
  | zero =>
    simp only [shiftedSum,LinearMap.zero_apply,norm_zero]
    exact mul_nonneg (le_of_lt (inv_pos.mpr hp)) (norm_nonneg _)
  | succ t ih =>
    rw [shiftedSum]
    change ‖(D^t) v + z • shiftedSum D z t v‖ ≤ _
    have h := norm_add_le ((D^t) v) (z • shiftedSum D z t v)
    rw [norm_smul,hr] at h
    refine h.trans ((add_le_add (hc t v) (mul_le_mul_of_nonneg_left ih hr0)).trans ?_)
    have he : ‖v‖ + r*((1-r)⁻¹*‖v‖) = (1-r)⁻¹*‖v‖ := by
      field_simp
      ring
    exact he.le

omit [FiniteDimensional ℂ E] in
theorem contraction_powers (D : E →ₗ[ℂ] E)
    (hc : ∀ v, ‖D v‖ ≤ ‖v‖) (n : ℕ) (v : E) : ‖(D^n) v‖ ≤ ‖v‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ']
    change ‖D ((D^n) v)‖ ≤ ‖v‖
    exact (hc _).trans ih

/-- Entire finite interior upper count (strict threshold, including nonnormal
operators), from one rank approximation to the power. The source's native
short-log rank approximation remains a separate input. -/
theorem interior_count (D J : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) (r e x : ℝ)
    (hr : ‖z‖ = r) (hr1 : r < 1) (hx : 0 ≤ x)
    (hgap : x < (1-r)*(r^t-e))
    (hD : ∀ v, ‖D v‖ ≤ ‖v‖)
    (hJ : ∀ v, ‖(D^t-J) v‖ ≤ e*‖v‖) :
    ((Finset.univ.filter (fun i : Fin (finrank ℂ E) =>
      (D-z • 1).singularValues i.val ≤ x)).card) ≤ finrank ℂ J.range := by
  apply lowCount_le_rank (D-z • 1) J x _ hx hgap
  intro v hv
  have hj := LinearMap.mem_ker.mp hv
  have hp := hJ v
  change ‖(D^t) v-J v‖ ≤ e*‖v‖ at hp
  rw [hj,sub_zero] at hp
  have heq := congrArg (fun L : E →ₗ[ℂ] E => L v) (shiftedSum_mul D z t)
  change shiftedSum D z t ((D-z • 1) v) = (D^t) v-z^t • v at heq
  have hnorm := shiftedSum_norm D z t r hr hr1 (contraction_powers D hD) ((D-z • 1) v)
  have hlo : r^t*‖v‖ ≤ ‖(D^t) v‖ + ‖shiftedSum D z t ((D-z • 1) v)‖ := by
    rw [heq]
    have h := norm_sub_le ((D^t) v) ((D^t) v-z^t • v)
    rw [sub_sub_cancel,norm_smul,norm_pow,hr] at h
    exact h
  have hh : (r^t-e)*‖v‖ ≤ (1-r)⁻¹*‖(D-z • 1) v‖ := by linarith
  have hpos : 0 < 1-r := sub_pos.mpr hr1
  have hmul := mul_le_mul_of_nonneg_left hh hpos.le
  have hcancel : (1-r)*((1-r)⁻¹*‖(D-z • 1) v‖) = ‖(D-z • 1) v‖ := by
    rw [← mul_assoc,mul_inv_cancel₀ hpos.ne',one_mul]
  rw [hcancel] at hmul
  simpa only [mul_assoc] using hmul

theorem singularValue_basis_norm (T : E →ₗ[ℂ] F)
    (i : Fin (finrank ℂ E)) :
    T.singularValues i.val =
      ‖T (T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i)‖ := by
  let G := T.isSymmetric_adjoint_comp_self
  let x := G.eigenvectorBasis rfl i
  have hx : ‖x‖ = 1 := (G.eigenvectorBasis rfl).norm_eq_one i
  have hG := G.apply_eigenvectorBasis rfl i
  change (T.adjoint ∘ₗ T) x = (↑(G.eigenvalues rfl i):ℂ) • x at hG
  have hi : ((‖T x‖ : ℝ):ℂ)^2 = ↑(G.eigenvalues rfl i) := by
    calc
      _ = inner ℂ (T x) (T x) := (inner_self_eq_norm_sq_to_K (𝕜 := ℂ) _).symm
      _ = inner ℂ x (T.adjoint (T x)) := (T.adjoint_inner_right x (T x)).symm
      _ = inner ℂ x ((T.adjoint ∘ₗ T) x) := rfl
      _ = inner ℂ x ((↑(G.eigenvalues rfl i):ℂ) • x) := by rw [hG]
      _ = _ := by rw [inner_smul_right, inner_self_eq_norm_sq_to_K, hx]; simp
  have hr : ‖T x‖^2 = G.eigenvalues rfl i := by
    exact_mod_cast hi
  have hsq := T.sq_singularValues_fin rfl i
  change T.singularValues i.val ^ 2 = G.eigenvalues rfl i at hsq
  exact le_antisymm (le_of_sq_le_sq (hsq.trans hr.symm).le (norm_nonneg _))
    (le_of_sq_le_sq (hr.trans hsq.symm).le (T.singularValues_nonneg _))

/-- The actual singular list of a contraction is bounded by one, with
zero padding included. -/
theorem contraction_singularValues (T : E →ₗ[ℂ] F)
    (hc : ∀ x, ‖T x‖ ≤ ‖x‖) (i : ℕ) : T.singularValues i ≤ 1 := by
  by_cases hi : i < finrank ℂ E
  · have hh := singularValue_basis_norm T ⟨i,hi⟩
    rw [hh]
    exact (hc _).trans_eq ((T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl).norm_eq_one _)
  · rw [T.singularValues_of_finrank_le (by omega)]
    norm_num

/-- Exact general polynomial coefficients, including both endpoints. -/
noncomputable def previousCoeff (c : ℕ → ℂ) : ℕ → ℂ
  | 0 => 0
  | n+1 => c n

omit [FiniteDimensional ℂ E] in
theorem shifted_polynomial (D : E →ₗ[ℂ] E) (z : ℂ) (c : ℕ → ℂ) (t : ℕ) :
    (∑ j ∈ Finset.range t, c j • D^j) * (D-z • 1) =
      (∑ j ∈ Finset.range t, (previousCoeff c j-z*c j) • D^j) +
        previousCoeff c t • D^t := by
  induction t with
  | zero => simp [previousCoeff]
  | succ t ih =>
    rw [Finset.sum_range_succ,add_mul,ih,smul_mul_assoc,mul_sub,mul_smul_comm,mul_one,
      smul_sub,smul_smul,← pow_succ D t,Finset.sum_range_succ,previousCoeff,sub_smul]
    rw [mul_comm (c t) z]
    abel
/-- The constant continuation cancels all late coefficients exactly at any
nonzero phase; it is not an approximation or an orthogonality premise. -/
theorem continued_coeff_cancel (z : ℂ) (u : ℕ → ℝ) (j : ℕ)
    (hz : z ≠ 0) (h : u (j+1) = u j) :
    previousCoeff (fun i => (z⁻¹)^i*(u i:ℂ)) (j+1) -
      z*((z⁻¹)^(j+1)*(u (j+1):ℂ)) = 0 := by
  rw [previousCoeff,h,pow_succ]
  calc
    _ = ((z⁻¹)^j*(u j:ℂ))*(1-z*z⁻¹) := by ring
    _ = 0 := by simp [hz]

end Hilbert

section MixedBoundary
/-- Discrete integration by parts with actual Dirichlet and Neumann endpoints. -/
theorem mixed_energy_identity (u : ℕ → ℝ) (T : ℕ) (lam : ℝ)
    (h0 : u 0 = 0) (hT : u (T+1) = u T)
    (hrec : ∀ j < T, 2*u (j+1)-u j-u (j+2) = lam*u (j+1)) :
    (∑ j ∈ Finset.range T, (u (j+1)-u j)^2) =
      lam * ∑ j ∈ Finset.range T, u (j+1)^2 := by
  let f : ℕ → ℝ := fun j => u j*u (j+1)-u j^2
  have htel : (∑ j ∈ Finset.range T, (f (j+1)-f j)) = 0 := by
    rw [Finset.sum_range_sub]
    simp [f,h0,hT,pow_two]
  have hterm : ∀ j < T,
      (u (j+1)-u j)^2 =
       lam*u (j+1)^2 + (f (j+1)-f j) := by
    intro j hj
    have hh := congrArg (fun x => u (j+1)*x) (hrec j hj)
    dsimp [f]
    nlinarith
  calc
    _ = ∑ j ∈ Finset.range T, (lam*u (j+1)^2 + (f (j+1)-f j)) := by
      apply Finset.sum_congr rfl
      intro j hj
      exact hterm j (Finset.mem_range.mp hj)
    _ = _ := by rw [Finset.sum_add_distrib,← Finset.mul_sum,htel,add_zero]

/-- Native mixed angle; denominator is strictly positive even for T=0. -/
noncomputable def mixedAngle (T : ℕ) : ℝ := Real.pi / (2*(T:ℝ)+1)
noncomputable def mixedSine (T j : ℕ) : ℝ := Real.sin ((j:ℝ)*mixedAngle T)

theorem mixedAngle_mul (T : ℕ) : (2*(T:ℝ)+1)*mixedAngle T = Real.pi := by
  unfold mixedAngle
  have h : (0:ℝ) < 2*(T:ℝ)+1 := by positivity
  field_simp

theorem mixedSine_zero (T : ℕ) : mixedSine T 0 = 0 := by
  simp [mixedSine]

theorem mixedSine_neumann (T : ℕ) : mixedSine T (T+1) = mixedSine T T := by
  unfold mixedSine
  push_cast
  have hh := mixedAngle_mul T
  have he : ((T:ℝ)+1)*mixedAngle T = Real.pi-(T:ℝ)*mixedAngle T := by nlinarith
  rw [he,Real.sin_pi_sub]

theorem mixedSine_recurrence (T j : ℕ) :
    2*mixedSine T (j+1)-mixedSine T j-mixedSine T (j+2) =
      (2*Real.sin (mixedAngle T/2))^2*mixedSine T (j+1) := by
  unfold mixedSine
  push_cast
  let a := ((j:ℝ)+1)*mixedAngle T
  let b := mixedAngle T
  have h1 : (j:ℝ)*mixedAngle T = a-b := by dsimp [a,b]; ring
  have h2 : ((j:ℝ)+2)*mixedAngle T = a+b := by dsimp [a,b]; ring
  rw [h1,h2,Real.sin_sub,Real.sin_add]
  change 2*Real.sin a - (Real.sin a*Real.cos b - Real.cos a*Real.sin b) -
    (Real.sin a*Real.cos b+Real.cos a*Real.sin b) =
      (2*Real.sin (b/2))^2*Real.sin a
  have hc : Real.cos b = 1-2*Real.sin (b/2)^2 := by
    have hh := Real.cos_two_mul' (b/2)
    rw [show 2*(b/2)=b by ring] at hh
    nlinarith [Real.sin_sq_add_cos_sq (b/2)]
  rw [hc]
  ring

theorem mixedSine_energy (T : ℕ) :
    (∑ j ∈ Finset.range T, (mixedSine T (j+1)-mixedSine T j)^2) =
      (2*Real.sin (mixedAngle T/2))^2 * ∑ j ∈ Finset.range T, (mixedSine T (j+1))^2 := by
  exact mixed_energy_identity (mixedSine T) T _ (mixedSine_zero T)
    (mixedSine_neumann T) (fun j _ => mixedSine_recurrence T j)

/-- Exact normalization of the mixed-boundary sine vector, at arbitrary
positive length, not just numerical agreement for a fixed T. -/
theorem mixedSine_normSq (T : ℕ) (hT : 0 < T) :
    (∑ j ∈ Finset.range T, (mixedSine T (j+1))^2) = (2*(T:ℝ)+1)/4 := by
  let b := mixedAngle T
  have hb : 0 < b := div_pos Real.pi_pos (by positivity)
  have hbpi : b < Real.pi := by
    apply (div_lt_iff₀ (by positivity : 0 < 2*(T:ℝ)+1)).mpr
    have hn : (0:ℝ) < T := by exact_mod_cast hT
    nlinarith [Real.pi_pos]
  have hs : Real.sin b ≠ 0 := (Real.sin_pos_of_pos_of_lt_pi hb hbpi).ne'
  let f : ℕ → ℝ := fun j => Real.sin ((2*(j:ℝ)+1)*b)
  have htel : (∑ j ∈ Finset.range T, (f (j+1)-f j)) = -Real.sin b := by
    rw [Finset.sum_range_sub]
    have hh : (2*(T:ℝ)+1)*b = Real.pi := mixedAngle_mul T
    simp [f,hh]
  have hdiff : ∀ j : ℕ, f (j+1)-f j =
      2*Real.sin b*(1-2*(mixedSine T (j+1))^2) := by
    intro j
    let a := ((j:ℝ)+1)*b
    have he1 : (2*((j:ℝ)+1)+1)*b = 2*a+b := by dsimp [a]; ring
    have he2 : (2*(j:ℝ)+1)*b = 2*a-b := by dsimp [a]; ring
    dsimp [f,mixedSine]
    push_cast
    rw [he1,he2,Real.sin_add,Real.sin_sub,Real.cos_two_mul']
    rw [show Real.cos a ^ 2 - Real.sin a ^ 2 = 1-2*Real.sin a^2 by nlinarith [Real.sin_sq_add_cos_sq a]]
    change Real.sin (2*a)*Real.cos b + (1-2*Real.sin a^2)*Real.sin b -
      (Real.sin (2*a)*Real.cos b-(1-2*Real.sin a^2)*Real.sin b) =
        2*Real.sin b*(1-2*Real.sin a^2)
    ring
  have hsum : (∑ j ∈ Finset.range T, 2*Real.sin b*(1-2*(mixedSine T (j+1))^2)) =
      -Real.sin b := by simpa only [hdiff] using htel
  rw [← Finset.mul_sum,Finset.sum_sub_distrib,← Finset.mul_sum] at hsum
  simp only [Finset.sum_const,Finset.card_range,nsmul_eq_mul,mul_one] at hsum
  have hh : (2*Real.sin b) * ((T:ℝ)-2*(∑ j ∈ Finset.range T,(mixedSine T (j+1))^2)) =
      (2*Real.sin b)*(-1/2) := by linarith
  have h := mul_left_cancel₀ (mul_ne_zero (by norm_num) hs) hh
  linarith

/-- Pointwise ground-state estimate, with the first Dirichlet edge
handled without division by zero. -/
theorem weighted_edge (u v : ℕ → ℝ) (j : ℕ)
    (hu0 : u 0 = 0) (hv0 : v 0 = 0)
    (hup : 0 < u (j+1)) (huj : j ≠ 0 → 0 < u j) :
    (1-u j/u (j+1))*(v (j+1))^2 +
      (1-u (j+1)/u j)*(v j)^2 ≤ (v (j+1)-v j)^2 := by
  by_cases hj : j = 0
  · subst j
    simp [hu0,hv0]
  · have hpos := huj hj
    have hh := sq_nonneg (u j*v (j+1)-u (j+1)*v j)
    have hden : 0 < u j*u (j+1) := mul_pos hpos hup
    have he : (v (j+1)-v j)^2 -
        ((1-u j/u (j+1))*(v (j+1))^2+
          (1-u (j+1)/u j)*(v j)^2) =
          (u j*v (j+1)-u (j+1)*v j)^2/(u j*u (j+1)) := by
      field_simp [hpos.ne',hup.ne']
      ring
    exact sub_nonneg.mp (he ▸ div_nonneg hh hden.le)

/-- Exact mixed Poincare estimate via the positive ground state. This is
a proof of the sharp coercive constant, not just of one test vector. -/
theorem mixed_poincare_ground_state (u v : ℕ → ℝ) (T : ℕ) (lam : ℝ)
    (hu0 : u 0 = 0) (hv0 : v 0 = 0) (huT : u (T+1) = u T)
    (hu : ∀ j, 0 < j → j ≤ T → 0 < u j)
    (hrec : ∀ j < T, 2*u (j+1)-u j-u (j+2) = lam*u (j+1)) :
    lam*(∑ j ∈ Finset.range T, (v (j+1))^2) ≤
      ∑ j ∈ Finset.range T, (v (j+1)-v j)^2 := by
  let g : ℕ → ℝ := fun j => (1-u (j+1)/u j)*(v j)^2
  have hg0 : g 0 = 0 := by simp [g,hv0]
  have hgT : g T = 0 := by
    by_cases hz : T = 0
    · simpa only [hz] using hg0
    · simp [g,huT,div_self (hu T (by omega) le_rfl).ne']
  have ht : ∀ j < T, lam*(v (j+1))^2 + (g j-g (j+1)) ≤
      (v (j+1)-v j)^2 := by
    intro j hj
    have hp := hu (j+1) (by omega) (by omega)
    have he := weighted_edge u v j hu0 hv0 hp (fun hn => hu j (by omega) (by omega))
    have hr : lam = 2-u j/u (j+1)-u (j+2)/u (j+1) := by
      have hh := hrec j hj
      field_simp [hp.ne']
      nlinarith
    -- Rewrite both edge potentials using the actual recurrence.
    rw [hr]
    dsimp [g]
    convert he using 1; ring
  have hsum : (∑ j ∈ Finset.range T, (g j-g (j+1))) = 0 := by
    have he : (∑ j ∈ Finset.range T, (g j-g (j+1))) =
        -(∑ j ∈ Finset.range T, (g (j+1)-g j)) := by
      rw [← Finset.sum_neg_distrib]
      apply Finset.sum_congr rfl
      intro j _
      ring
    rw [he]
    rw [Finset.sum_range_sub,hgT,hg0,sub_zero,neg_zero]
  have hh := Finset.sum_le_sum (s:=Finset.range T) (fun j hj => ht j (Finset.mem_range.mp hj))
  rw [Finset.sum_add_distrib,← Finset.mul_sum,hsum,add_zero] at hh
  exact hh

theorem mixedSine_pos (T j : ℕ) (hj : 0 < j) (hjt : j ≤ T) : 0 < mixedSine T j := by
  unfold mixedSine mixedAngle
  apply Real.sin_pos_of_pos_of_lt_pi
  · exact mul_pos (by exact_mod_cast hj) (div_pos Real.pi_pos (by positivity))
  · have hp : (0:ℝ) < 2*(T:ℝ)+1 := by positivity
    rw [← mul_div_assoc]
    apply (div_lt_iff₀ hp).mpr
    have hn : (j:ℝ) ≤ T := by exact_mod_cast hjt
    have hpos : (0:ℝ) < T := by exact_mod_cast (hj.trans_le hjt)
    nlinarith [Real.pi_pos]

/-- Every real scalar sequence at mixed boundaries has the sharp sine
energy lower bound. Equality is attained by mixedSine_energy. -/
theorem mixed_poincare (v : ℕ → ℝ) (T : ℕ) (hv0 : v 0 = 0) :
    (2*Real.sin (mixedAngle T/2))^2 * (∑ j ∈ Finset.range T, (v (j+1))^2) ≤
      ∑ j ∈ Finset.range T, (v (j+1)-v j)^2 := by
  apply mixed_poincare_ground_state (mixedSine T) v T _ (mixedSine_zero T) hv0
    (mixedSine_neumann T) (mixedSine_pos T)
  intro j _
  exact mixedSine_recurrence T j

/-- The reversed clock has a zero *terminal* value. This is the actual
orientation needed by the defect-observation backward shift. -/
theorem mixed_poincare_backward (v : ℕ → ℝ) (T : ℕ) (hvT : v T = 0) :
    (2*Real.sin (mixedAngle T/2))^2 * (∑ j ∈ Finset.range T, (v j)^2) ≤
      ∑ j ∈ Finset.range T, (v (j+1)-v j)^2 := by
  let w : ℕ → ℝ := fun j => v (T-j)
  have hh := mixed_poincare w T (by simpa [w] using hvT)
  have hleft : (∑ j ∈ Finset.range T, (w (j+1))^2) = ∑ j ∈ Finset.range T, (v j)^2 := by
    rw [← Finset.sum_range_reflect (fun j => (v j)^2) T]
    apply Finset.sum_congr rfl
    intro j hj
    have := Finset.mem_range.mp hj
    simp [w,show T-(j+1) = T-1-j by omega]
  have hright : (∑ j ∈ Finset.range T, (w (j+1)-w j)^2) =
      ∑ j ∈ Finset.range T, (v (j+1)-v j)^2 := by
    rw [← Finset.sum_range_reflect (fun j => (v (j+1)-v j)^2) T]
    apply Finset.sum_congr rfl
    intro j hj
    have := Finset.mem_range.mp hj
    simp only [w,show T-(j+1) = T-1-j by omega,show T-j = T-1-j+1 by omega]
    ring
  simpa only [hleft,hright] using hh

theorem mixedSine_threshold_nonneg (T : ℕ) : 0 ≤ 2*Real.sin (mixedAngle T/2) := by
  have hp : (0:ℝ) < 2*(T:ℝ)+1 := by positivity
  have ha : 0 ≤ mixedAngle T := (div_pos Real.pi_pos hp).le
  have ha' : mixedAngle T ≤ Real.pi := by
    unfold mixedAngle
    apply (div_le_iff₀ hp).mpr
    nlinarith [Real.pi_pos, Nat.cast_nonneg (α:=ℝ) T]
  exact mul_nonneg (by norm_num) (Real.sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith [Real.pi_pos]))

end MixedBoundary

section Observation
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

omit [FiniteDimensional ℂ E] in
/-- Every actual complex phase-one (or any unit phase) vector clock has
mixed coercivity, with a true terminal zero. Using scalar norms and reverse
triangle makes the result valid for arbitrary vector entries. -/
theorem mixed_clock_coercive (v : ℕ → E) (z : ℂ) (T : ℕ)
    (hz : ‖z‖ = 1) (hvT : v T = 0) :
    (2*Real.sin (mixedAngle T/2))^2*(∑ j ∈ Finset.range T, ‖v j‖^2) ≤
      ∑ j ∈ Finset.range T, ‖v (j+1)-z • v j‖^2 := by
  have h := mixed_poincare_backward (fun j => ‖v j‖) T (by simp [hvT])
  refine h.trans (Finset.sum_le_sum ?_)
  intro j _
  have hh := abs_norm_sub_norm_le (v (j+1)) (z • v j)
  rw [norm_smul,hz,one_mul] at hh
  have hsq := pow_le_pow_left₀ (abs_nonneg _) hh 2
  simpa only [sq_abs] using hsq

omit [FiniteDimensional ℂ E] in
/-- Exact defect observation energy telescopes at arbitrary finite time;
the defect relation is explicit and no normality is assumed. -/
theorem defect_observation_energy (D F0 : E →ₗ[ℂ] E) (T : ℕ) (v : E)
    (hF : ∀ x, ‖F0 x‖^2 = ‖x‖^2-‖D x‖^2) :
    (∑ j ∈ Finset.range T, ‖F0 ((D^j) v)‖^2) =
      ‖v‖^2-‖(D^T) v‖^2 := by
  induction T with
  | zero => simp
  | succ T ih =>
    rw [Finset.sum_range_succ,ih,hF,pow_succ' D T]
    change ‖v‖^2 - ‖(D^T) v‖^2 + (‖(D^T) v‖^2-‖D ((D^T) v)‖^2) = ‖v‖^2-‖D ((D^T) v)‖^2
    ring

omit [FiniteDimensional ℂ E] in
/-- Exact observation intertwining coefficient, including phase; terminal
correction is then bounded separately rather than dropped. -/
theorem defect_observation_intertwine (D F0 : E →ₗ[ℂ] E) (z : ℂ) (v : E) (j : ℕ) :
    F0 ((D^j) ((D-z • 1) v)) = F0 ((D^(j+1)) v)-z • F0 ((D^j) v) := by
  change F0 ((D^j) (D v-z • v)) = _
  rw [map_sub,map_smul,map_sub,map_smul,pow_succ]
  rfl

/-- A genuine complex linear defect operator exists for every finite
contraction, constructed in the actual Gram eigenbasis. This eliminates
the defect identity as an assumption from the final edge-count theorem. -/
theorem exists_defect (D : E →ₗ[ℂ] E) (hc : ∀ v, ‖D v‖ ≤ ‖v‖) :
    ∃ F0 : E →ₗ[ℂ] E, ∀ x, ‖F0 x‖^2 = ‖x‖^2-‖D x‖^2 := by
  let b := D.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let c : Fin (finrank ℂ E) → ℝ := fun i => Real.sqrt (1-D.singularValues i.val^2)
  let F0 : E →ₗ[ℂ] E := ∑ i, (innerSL ℂ (b i)).toLinearMap.smulRight ((c i:ℂ) • b i)
  have hc0 : ∀ i, 0 ≤ c i := fun _ => Real.sqrt_nonneg _
  have hc2 : ∀ i, c i^2 = 1-D.singularValues i.val^2 := by
    intro i
    exact Real.sq_sqrt (sub_nonneg.mpr (by
      have hh := pow_le_pow_left₀ (D.singularValues_nonneg i.val)
        (contraction_singularValues D hc _) 2
      simpa using hh))
  refine ⟨F0,?_⟩
  intro x
  have hex : F0 x = ∑ i, (inner ℂ (b i) x*(c i:ℂ)) • b i := by
    dsimp only [F0]
    rw [LinearMap.sum_apply]
    apply Finset.sum_congr rfl
    intro i _
    change (inner ℂ (b i) x) • ((c i:ℂ) • b i) = _
    rw [smul_smul]
  rw [← b.sum_sq_norm_inner_right (F0 x),← b.sum_sq_norm_inner_right x,gram_expansion D x,
    ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [hex,b.orthonormal.inner_right_fintype]
  rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (hc0 i),mul_pow,hc2]
  change ‖inner ℂ (b i) x‖^2 * (1-D.singularValues i.val^2) =
    ‖inner ℂ (b i) x‖^2 - D.singularValues i.val^2*‖inner ℂ (b i) x‖^2
  ring

omit [FiniteDimensional ℂ E] in
/-- Complete finite defect-observation inequality for the unit edge.
The real mixed coercivity is used on the actual complex vector clock. -/
theorem unit_observation_sq (D F0 : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) (v : E)
    (hz : ‖z‖ = 1) (hF : ∀ x, ‖F0 x‖^2 = ‖x‖^2-‖D x‖^2) :
    (2*Real.sin (mixedAngle (t+1)/2))^2*(‖v‖^2-‖(D^(t+1)) v‖^2) ≤
      (‖(D-z • 1) v‖+‖(D^(t+1)) v‖)^2 := by
  let T := t+1
  let a : ℕ → E := fun j => F0 ((D^j) v)
  let w : ℕ → E := fun j => if j<T then a j else 0
  let A := D-z • 1
  let b : ℕ → E := fun j => F0 ((D^j) (A v))
  have hb : ∀ j, b j = a (j+1)-z • a j :=
    fun j => defect_observation_intertwine D F0 z v j
  have hw : w T = 0 := by simp [w]
  have hnorm : (∑ j ∈ Finset.range T, ‖w j‖^2) =
      ‖v‖^2-‖(D^T) v‖^2 := by
    calc
      _ = ∑ j ∈ Finset.range T, ‖F0 ((D^j) v)‖^2 := by
        apply Finset.sum_congr rfl
        intro j hj
        simp [w,a,Finset.mem_range.mp hj]
      _ = _ := defect_observation_energy D F0 T v hF
  have hl := mixed_clock_coercive w z T hz hw
  rw [hnorm] at hl
  have hs : (∑ j ∈ Finset.range T, ‖w (j+1)-z • w j‖^2) =
      (∑ j ∈ Finset.range t, ‖b j‖^2)+‖-z • a t‖^2 := by
    change (∑ j ∈ Finset.range (t+1), ‖w (j+1)-z • w j‖^2) = _
    rw [Finset.sum_range_succ]
    have hlast : w (t+1)-z • w t = (-z) • a t := by
      simp [w,T,neg_smul]
    rw [hlast]
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    have h1 : j<T := by have := Finset.mem_range.mp hj; dsimp [T]; omega
    have h2 : j+1<T := by have := Finset.mem_range.mp hj; dsimp [T]; omega
    simp [w,h1,h2,hb]
  rw [hs] at hl
  have hsum : (∑ j ∈ Finset.range t, ‖b j‖^2)+‖b t‖^2 ≤ ‖A v‖^2 := by
    rw [← Finset.sum_range_succ]
    change (∑ j ∈ Finset.range (t+1), ‖F0 ((D^j) (A v))‖^2) ≤ _
    rw [defect_observation_energy D F0 (t+1) (A v) hF]
    exact sub_le_self _ (sq_nonneg _)
  have hbt : ‖b t‖ ≤ ‖A v‖ := by
    have hnon := Finset.sum_nonneg (s:=Finset.range t) (f:=fun j => ‖b j‖^2)
      (fun j _ => sq_nonneg _)
    exact le_of_sq_le_sq (by linarith) (norm_nonneg _)
  have hFcon : ∀ x, ‖F0 x‖ ≤ ‖x‖ := fun x =>
    le_of_sq_le_sq (by rw [hF]; exact sub_le_self _ (sq_nonneg _)) (norm_nonneg _)
  have hat : ‖a T‖ ≤ ‖(D^T) v‖ := hFcon _
  have hlast : ‖(-z) • a t‖ ≤ ‖b t‖ + ‖a T‖ := by
    have hEq : (-z) • a t = b t-a T := by rw [hb]; dsimp [T]; rw [neg_smul]; abel
    rw [hEq]
    exact norm_sub_le _ _
  have hlast2 := pow_le_pow_left₀ (norm_nonneg _) hlast 2
  have hcross : 2*‖b t‖*‖a T‖ ≤ 2*‖A v‖*‖(D^T) v‖ := by
    exact mul_le_mul (mul_le_mul_of_nonneg_left hbt (by norm_num)) hat
      (norm_nonneg _) (by positivity)
  have ht2 := pow_le_pow_left₀ (norm_nonneg _) hat 2
  have hh : (∑ j ∈ Finset.range t, ‖b j‖^2)+‖(-z) • a t‖^2 ≤
      (‖A v‖+‖(D^T) v‖)^2 := by nlinarith
  exact hl.trans hh

/-- Entire finite unit-circle upper count with the sharp mixed-boundary
coercivity, from only ordinary contraction and a power-rank approximation.
The native approximation remains a mathematical input. -/
theorem unit_edge_count (D J : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) (e x : ℝ)
    (hz : ‖z‖ = 1) (he : 0 ≤ e) (he1 : e ≤ 1) (hx : 0 ≤ x)
    (hgap : x < 2*Real.sin (mixedAngle (t+1)/2)*Real.sqrt (1-e^2)-e)
    (hD : ∀ v, ‖D v‖ ≤ ‖v‖)
    (hJ : ∀ v, ‖(D^(t+1)-J) v‖ ≤ e*‖v‖) :
    ((Finset.univ.filter (fun i : Fin (finrank ℂ E) =>
      (D-z • 1).singularValues i.val ≤ x)).card) ≤ finrank ℂ J.range := by
  obtain ⟨F0,hF⟩ := exists_defect D hD
  apply lowCount_le_rank (D-z • 1) J x _ hx hgap
  intro v hv
  have hj := LinearMap.mem_ker.mp hv
  have ht := hJ v
  change ‖(D^(t+1)) v-J v‖ ≤ e*‖v‖ at ht
  rw [hj,sub_zero] at ht
  let s := 2*Real.sin (mixedAngle (t+1)/2)
  have hs : 0 ≤ s := mixedSine_threshold_nonneg _
  have h1 := unit_observation_sq D F0 z t v hz hF
  change s^2*(‖v‖^2-‖(D^(t+1)) v‖^2) ≤ _ at h1
  have hh := pow_le_pow_left₀ (norm_nonneg _) ht 2
  rw [mul_pow] at hh
  have h2 : s^2*((1-e^2)*‖v‖^2) ≤ s^2*(‖v‖^2-‖(D^(t+1)) v‖^2) :=
    mul_le_mul_of_nonneg_left (by nlinarith) (sq_nonneg _)
  have h3 := pow_le_pow_left₀ (add_nonneg (norm_nonneg ((D-z • 1) v)) (norm_nonneg ((D^(t+1)) v)))
    (add_le_add (le_refl ‖(D-z • 1) v‖) ht) 2
  have hsqrt : (Real.sqrt (1-e^2))^2 = 1-e^2 := Real.sq_sqrt (sub_nonneg.mpr (by nlinarith))
  have hsq : (s*Real.sqrt (1-e^2)*‖v‖)^2 ≤ (‖(D-z • 1) v‖+e*‖v‖)^2 := by
    rw [mul_pow,mul_pow,hsqrt,mul_assoc]
    exact h2.trans (h1.trans h3)
  have heq := le_of_sq_le_sq hsq (add_nonneg (norm_nonneg _) (mul_nonneg he (norm_nonneg _)))
  change (s*Real.sqrt (1-e^2)-e)*‖v‖ ≤ _
  nlinarith

end Observation

section Covariance
/-- Positive diagonal mass extraction. This is the finite quantitative
spectral counting inequality shared by both shifted lower-count proofs. -/
theorem weighted_low_count {ι : Type*} [Fintype ι] (s w : ι → ℝ)
    (x C : ℝ) (hx : 0 < x) (_hs : ∀ i, 0 ≤ s i)
    (hw : ∀ i, 0 ≤ w i) (hcap : ∀ i, w i ≤ C) :
    (∑ i, w i) - (∑ i, (s i)^2*w i)/x^2 ≤
      C * ((Finset.univ.filter (fun i => s i ≤ x)).card:ℝ) := by
  classical
  let L := Finset.univ.filter (fun i => s i ≤ x)
  let H := Finset.univ.filter (fun i => ¬s i ≤ x)
  have hmass : (∑ i ∈ L,w i)+(∑ i ∈ H,w i) = ∑ i,w i := by
    exact Finset.sum_filter_add_sum_filter_not _ _ _
  have henergy : x^2*(∑ i ∈ H,w i) ≤ ∑ i,(s i)^2*w i := by
    rw [Finset.mul_sum]
    refine (Finset.sum_le_sum (s:=H) (g:=fun i => (s i)^2*w i) (fun i hi => ?_)).trans ?_
    · have he : x < s i := lt_of_not_ge (Finset.mem_filter.mp hi).2
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hx.le he.le 2) (hw i)
    · exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
        (fun i _ _ => mul_nonneg (sq_nonneg _) (hw i))
  have hH : (∑ i ∈ H,w i) ≤ (∑ i,(s i)^2*w i)/x^2 := by
    apply (le_div_iff₀ (pow_pos hx _)).mpr
    simpa only [mul_comm] using henergy
  have hL : (∑ i ∈ L,w i) ≤ C*(L.card:ℝ) := by
    calc
      _ ≤ ∑ _i ∈ L,C := Finset.sum_le_sum (fun i _ => hcap i)
      _ = _ := by simp [mul_comm]
  change _ ≤ C*(L.card:ℝ)
  linarith

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

/-- Genuine finite family of test vectors with nonnegative weights. A cap on
each Gram-eigenvector-coordinate mass yields the actual inclusive
singular count via Parseval and Gram spectral expansion. No independence
of the vectors is assumed. -/
theorem finite_frame_count {ι : Type*} [Fintype ι] (A : E →ₗ[ℂ] F)
    (v : ι → E) (p : ι → ℝ) (x C : ℝ)
    (hx : 0 < x) (hp : ∀ i, 0 ≤ p i)
    (hcap : ∀ j : Fin (finrank ℂ E),
      (∑ i, p i*‖inner ℂ (A.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl j) (v i)‖^2) ≤ C) :
    (∑ i,p i*‖v i‖^2) - (∑ i,p i*‖A (v i)‖^2)/x^2 ≤
      C * ((Finset.univ.filter (fun j : Fin (finrank ℂ E) =>
        A.singularValues j.val ≤ x)).card:ℝ) := by
  classical
  let b := A.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let w : Fin (finrank ℂ E) → ℝ := fun j => ∑ i,p i*‖inner ℂ (b j) (v i)‖^2
  have hmass : (∑ j,w j) = ∑ i,p i*‖v i‖^2 := by
    dsimp [w]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    rw [← Finset.mul_sum,b.sum_sq_norm_inner_right]
  have henergy : (∑ j,(A.singularValues j.val)^2*w j) = ∑ i,p i*‖A (v i)‖^2 := by
    dsimp [w]
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    rw [gram_expansion A (v i),Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    change (A.singularValues j.val)^2 * (p i*‖inner ℂ (b j) (v i)‖^2) =
      p i * ((A.singularValues j.val)^2 * ‖inner ℂ (b j) (v i)‖^2)
    ring
  have hh := weighted_low_count (fun j : Fin (finrank ℂ E) => A.singularValues j.val)
    w x C hx (fun j => A.singularValues_nonneg j.val)
    (fun j => Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (sq_nonneg _))) hcap
  simpa only [hmass,henergy] using hh

/-- The adjoint inherits the ordinary operator norm bound by testing it
against itself. -/
theorem adjoint_norm_bound (L : E →ₗ[ℂ] E) (M : ℝ)
    (_hM : 0 ≤ M) (hL : ∀ x, ‖L x‖ ≤ M*‖x‖) (x : E) :
    ‖L.adjoint x‖ ≤ M*‖x‖ := by
  by_cases hh : L.adjoint x = 0
  · rw [hh,norm_zero]
    exact mul_nonneg _hM (norm_nonneg _)
  · have hp := norm_pos_iff.mpr hh
    have hc := norm_inner_le_norm (𝕜 := ℂ) (L (L.adjoint x)) x
    rw [← L.adjoint_inner_right] at hc
    rw [inner_self_eq_norm_sq_to_K,norm_pow] at hc
    change ‖((‖L.adjoint x‖ : ℝ):ℂ)‖^2 ≤ _ at hc
    rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (norm_nonneg _)] at hc
    have h := hc.trans (mul_le_mul_of_nonneg_right (hL _) (norm_nonneg _))
    apply le_of_mul_le_mul_right _ hp
    nlinarith

/-- Bessel subframe bound plus actual bounded polynomial image generates
the covariance cap automatically; this is the shared source lower-count
argument, independent of packet mutual orthogonality. -/
theorem frame_count_from_bessel {ι : Type*} [Fintype ι] (A : E →ₗ[ℂ] F)
    (L : E →ₗ[ℂ] E) (g : ι → E) (p : ι → ℝ) (x M : ℝ)
    (hx : 0 < x) (hM : 0 ≤ M) (hp : ∀ i, 0 ≤ p i)
    (hB : ∀ y, (∑ i,p i*‖inner ℂ y (g i)‖^2) ≤ ‖y‖^2)
    (hL : ∀ y, ‖L y‖ ≤ M*‖y‖) :
    (∑ i,p i*‖L (g i)‖^2) - (∑ i,p i*‖A (L (g i))‖^2)/x^2 ≤
      M^2 * ((Finset.univ.filter (fun j : Fin (finrank ℂ E) =>
        A.singularValues j.val ≤ x)).card:ℝ) := by
  apply finite_frame_count A (fun i => L (g i)) p x (M^2) hx hp
  intro j
  let b := A.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl j
  change (∑ i,p i*‖inner ℂ b (L (g i))‖^2) ≤ M^2
  simp_rw [← L.adjoint_inner_left]
  refine (hB _).trans ?_
  have h := adjoint_norm_bound L M hM hL b
  rw [show ‖b‖ = 1 from (A.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl).norm_eq_one j,mul_one] at h
  exact pow_le_pow_left₀ (norm_nonneg _) h 2

end Covariance

end Bgs.ShiftedResolution

#print axioms Bgs.ShiftedResolution.gram_expansion
#print axioms Bgs.ShiftedResolution.lowCount_le_rank
#print axioms Bgs.ShiftedResolution.approximate_left_inverse_count
#print axioms Bgs.ShiftedResolution.shiftedSum_eq_sum
#print axioms Bgs.ShiftedResolution.shiftedSum_mul
#print axioms Bgs.ShiftedResolution.shiftedSum_norm
#print axioms Bgs.ShiftedResolution.contraction_powers
#print axioms Bgs.ShiftedResolution.interior_count
#print axioms Bgs.ShiftedResolution.singularValue_basis_norm
#print axioms Bgs.ShiftedResolution.contraction_singularValues
#print axioms Bgs.ShiftedResolution.shifted_polynomial
#print axioms Bgs.ShiftedResolution.continued_coeff_cancel
#print axioms Bgs.ShiftedResolution.mixed_energy_identity
#print axioms Bgs.ShiftedResolution.mixedAngle_mul
#print axioms Bgs.ShiftedResolution.mixedSine_zero
#print axioms Bgs.ShiftedResolution.mixedSine_neumann
#print axioms Bgs.ShiftedResolution.mixedSine_recurrence
#print axioms Bgs.ShiftedResolution.mixedSine_energy
#print axioms Bgs.ShiftedResolution.mixedSine_normSq
#print axioms Bgs.ShiftedResolution.weighted_edge
#print axioms Bgs.ShiftedResolution.mixed_poincare_ground_state
#print axioms Bgs.ShiftedResolution.mixedSine_pos
#print axioms Bgs.ShiftedResolution.mixed_poincare
#print axioms Bgs.ShiftedResolution.mixed_poincare_backward
#print axioms Bgs.ShiftedResolution.mixedSine_threshold_nonneg
#print axioms Bgs.ShiftedResolution.mixed_clock_coercive
#print axioms Bgs.ShiftedResolution.defect_observation_energy
#print axioms Bgs.ShiftedResolution.defect_observation_intertwine
#print axioms Bgs.ShiftedResolution.exists_defect
#print axioms Bgs.ShiftedResolution.unit_observation_sq
#print axioms Bgs.ShiftedResolution.unit_edge_count
#print axioms Bgs.ShiftedResolution.weighted_low_count
#print axioms Bgs.ShiftedResolution.finite_frame_count
#print axioms Bgs.ShiftedResolution.adjoint_norm_bound
#print axioms Bgs.ShiftedResolution.frame_count_from_bessel
