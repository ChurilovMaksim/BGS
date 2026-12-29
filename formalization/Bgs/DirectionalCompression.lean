import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.InnerProductSpace.NormDet
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Exact finite complex directional Hermitian and compression geometry
constituents of TRACE-1839/1840. Native dynamics are not asserted. -/
namespace Bgs.DirectionalCompression
open Module InnerProductSpace
open scoped BigOperators

section Spectral
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

/-- Actual real Hermitian quadratic form spectral expansion. -/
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

/-- Count actual real eigenvalues of a symmetric operator at an inclusive
threshold, with multiplicity. -/
noncomputable def highIndices (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) :
    Finset (Fin (finrank ℂ E)) := Finset.univ.filter (fun i => y ≤ hH.eigenvalues rfl i)

noncomputable def highCount (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) : ℕ :=
  (highIndices H hH y).card

/-- Vectors supported on the high spectral coordinates satisfy the inclusive
quadratic lower bound. -/
theorem high_coord_lower (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) (x : E)
    (hz : ∀ i : Fin (finrank ℂ E), i ∉ highIndices H hH y →
      inner ℂ (hH.eigenvectorBasis rfl i) x = 0) :
    y*‖x‖^2 ≤ (inner ℂ x (H x)).re := by
  let b := hH.eigenvectorBasis rfl
  rw [symmetric_expansion H hH x,← b.sum_sq_norm_inner_right x,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases hi : i ∈ highIndices H hH y
  · exact mul_le_mul_of_nonneg_right (Finset.mem_filter.mp hi).2 (sq_nonneg _)
  · rw [show inner ℂ (b i) x = 0 from hz i hi]
    simp

/-- Removing every high coordinate leaves a strictly low Rayleigh quotient
on every nonzero vector, including eigenvalues exactly at the threshold. -/
theorem low_coord_strict (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) (x : E)
    (hx : x ≠ 0)
    (hz : ∀ i : Fin (finrank ℂ E), i ∈ highIndices H hH y →
      inner ℂ (hH.eigenvectorBasis rfl i) x = 0) :
    (inner ℂ x (H x)).re < y*‖x‖^2 := by
  let b := hH.eigenvectorBasis rfl
  rw [symmetric_expansion H hH x,← b.sum_sq_norm_inner_right x,Finset.mul_sum]
  apply Finset.sum_lt_sum
  · intro i _
    by_cases hi : i ∈ highIndices H hH y
    · rw [show inner ℂ (b i) x = 0 from hz i hi]
      simp
    · have hlt : hH.eigenvalues rfl i < y := by simpa [highIndices] using hi
      exact mul_le_mul_of_nonneg_right hlt.le (sq_nonneg _)
  · have hn : ∃ i, inner ℂ (b i) x ≠ 0 := by
      by_contra! h
      have hh := b.sum_sq_norm_inner_right x
      simp_rw [h,norm_zero,zero_pow (by decide : 2 ≠ 0)] at hh
      simp at hh
      exact hx (norm_eq_zero.mp (by nlinarith))
    obtain ⟨i,hi⟩ := hn
    have hnot : i ∉ highIndices H hH y := fun h => hi (hz i h)
    have hlt : hH.eigenvalues rfl i < y := by simpa [highIndices] using hnot
    exact ⟨i,Finset.mem_univ _,mul_lt_mul_of_pos_right hlt (pow_pos (norm_pos_iff.mpr hi) _)⟩

/-- Span of all high eigenvectors: actual coordinate expansion and rank. -/
noncomputable def highSynthesis (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) :
    (highIndices H hH y → ℂ) →ₗ[ℂ] E :=
  Fintype.linearCombination ℂ (fun i : highIndices H hH y => hH.eigenvectorBasis rfl i.val)

theorem highSynthesis_coord_zero (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ)
    (f : highIndices H hH y → ℂ) (i : Fin (finrank ℂ E))
    (hi : i ∉ highIndices H hH y) :
    inner ℂ (hH.eigenvectorBasis rfl i) (highSynthesis H hH y f) = 0 := by
  unfold highSynthesis
  rw [Fintype.linearCombination_apply,inner_sum]
  apply Finset.sum_eq_zero
  intro j _
  rw [inner_smul_right]
  have hne : i ≠ j.val := by
    intro he
    exact hi (he ▸ j.property)
  rw [orthonormal_iff_ite.mp (hH.eigenvectorBasis rfl).orthonormal,if_neg hne,mul_zero]

theorem highSynthesis_injective (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) :
    Function.Injective (highSynthesis H hH y) := by
  apply LinearMap.ker_eq_bot.mp
  apply LinearMap.ker_eq_bot'.mpr
  intro f hf
  let w : highIndices H hH y → E := fun i => hH.eigenvectorBasis rfl i.val
  have hw : Orthonormal ℂ w := (hH.eigenvectorBasis rfl).orthonormal.comp _ Subtype.val_injective
  ext i
  have hh := hw.inner_right_fintype f i
  rw [← Fintype.linearCombination_apply] at hh
  change inner ℂ (w i) (highSynthesis H hH y f) = f i at hh
  rw [hf,inner_zero_right] at hh
  exact hh.symm

/-- Exact high-count upper bound from a strict quadratic upper bound on
a kernel. Used in the directional power approximation. -/
theorem highCount_le_rank (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric)
    (R : E →ₗ[ℂ] E) (y : ℝ)
    (hker : ∀ x ∈ R.ker, x ≠ 0 → (inner ℂ x (H x)).re < y*‖x‖^2) :
    highCount H hH y ≤ finrank ℂ R.range := by
  let J := highSynthesis H hH y
  let K := R.rangeRestrict.comp J
  have hk : K.ker = ⊥ := by
    apply LinearMap.ker_eq_bot'.mpr
    intro f hf
    let x := J f
    have hR : R x = 0 := congrArg Subtype.val hf
    have hx : x = 0 := by
      by_contra hn
      have hlow := hker x (LinearMap.mem_ker.mpr hR) hn
      have hhigh := high_coord_lower H hH y x (highSynthesis_coord_zero H hH y f)
      exact (not_lt_of_ge hhigh) hlow
    apply (highSynthesis_injective H hH y)
    rw [map_zero]
    exact hx
  have hh := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp hk)
  rw [Module.finrank_pi,Fintype.card_coe] at hh
  exact hh

/-- Generic Hermitian count comparison across agreement on a rank-k kernel.
This is rank k, not twice the rank of the Hermitian perturbation. -/
theorem highCount_compare (H K : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (hK : K.IsSymmetric)
    (R : E →ₗ[ℂ] E) (y : ℝ)
    (hagree : ∀ x ∈ R.ker, (inner ℂ x (K x)).re = (inner ℂ x (H x)).re) :
    highCount K hK y ≤ highCount H hH y + finrank ℂ R.range := by
  let J := highSynthesis K hK y
  let b := hH.eigenvectorBasis rfl
  let P : E →ₗ[ℂ] (highIndices H hH y → ℂ) :=
    LinearMap.pi fun i => (innerSL ℂ (b i.val)).toLinearMap
  let L := (P.comp J).prod (R.rangeRestrict.comp J)
  have hl : L.ker = ⊥ := by
    apply LinearMap.ker_eq_bot'.mpr
    intro f hf
    let x := J f
    have hR : R x = 0 := congrArg (fun z => z.2.val) hf
    have hz : ∀ i : Fin (finrank ℂ E), i ∈ highIndices H hH y →
        inner ℂ (b i) x = 0 := by
      intro i hi
      exact congrFun (congrArg Prod.fst hf) ⟨i,hi⟩
    have hx : x = 0 := by
      by_contra hn
      have hlow := low_coord_strict H hH y x hn hz
      have hhigh := high_coord_lower K hK y x (highSynthesis_coord_zero K hK y f)
      rw [hagree x (LinearMap.mem_ker.mpr hR)] at hhigh
      exact (not_lt_of_ge hhigh) hlow
    apply (highSynthesis_injective K hK y)
    rw [map_zero]
    exact hx
  have hh := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp hl)
  rw [Module.finrank_pi,Module.finrank_prod,Module.finrank_pi,Fintype.card_coe,Fintype.card_coe] at hh
  exact hh

/-- The actual directional Hermitian part, not the generally nonnormal
operator itself. -/
noncomputable def directional (A : E →ₗ[ℂ] E) (z : ℂ) : E →ₗ[ℂ] E :=
  (1/2:ℂ) • (star z • A + z • A.adjoint)

theorem directional_symmetric (A : E →ₗ[ℂ] E) (z : ℂ) : (directional A z).IsSymmetric := by
  rw [LinearMap.isSymmetric_iff_isSelfAdjoint,LinearMap.isSelfAdjoint_iff']
  change star (directional A z) = directional A z
  simp only [directional,star_smul,star_add,star_star,← LinearMap.star_eq_adjoint]
  rw [add_comm,show star (1/2:ℂ) = 1/2 by norm_num [Complex.ext_iff]]

/-- Genuine directional expectation equals the real part of the rotated
complex expectation. The choice of phase is unrestricted. -/
theorem directional_quadratic (A : E →ₗ[ℂ] E) (z : ℂ) (v : E) :
    (inner ℂ v (directional A z v)).re = ((star z)*inner ℂ v (A v)).re := by
  change (inner ℂ v ((1/2:ℂ) • (star z • A v+z • A.adjoint v))).re = _
  rw [inner_smul_right,inner_add_right,inner_smul_right,inner_smul_right,A.adjoint_inner_right]
  have hc : inner ℂ (A v) v = (starRingEnd ℂ) (inner ℂ v (A v)) :=
    (inner_conj_symm (A v) v).symm
  rw [hc]
  have he : z * (starRingEnd ℂ) (inner ℂ v (A v)) =
      (starRingEnd ℂ) (star z * inner ℂ v (A v)) := by simp
  rw [he,Complex.add_conj]
  have hcast : (1/2:ℂ) = ((1/2:ℝ):ℂ) := by norm_num
  rw [hcast,← Complex.ofReal_mul,Complex.ofReal_re]
  ring_nf


noncomputable def directionalCount (A : E →ₗ[ℂ] E) (z : ℂ) (y : ℝ) : ℕ :=
  highCount (directional A z) (directional_symmetric A z) y

/-- Exact directional count stability under an arbitrary-magnitude rank
perturbation, with no factor of two. -/
theorem directional_count_stability (A R : E →ₗ[ℂ] E) (z : ℂ) (y : ℝ) :
    directionalCount (A+R) z y ≤ directionalCount A z y + finrank ℂ R.range ∧
    directionalCount A z y ≤ directionalCount (A+R) z y + finrank ℂ R.range := by
  have hagree : ∀ x ∈ R.ker,
      (inner ℂ x (directional (A+R) z x)).re = (inner ℂ x (directional A z x)).re := by
    intro x hx
    rw [directional_quadratic,directional_quadratic]
    change (star z * inner ℂ x (A x+R x)).re = _
    rw [LinearMap.mem_ker.mp hx,add_zero]
  exact ⟨highCount_compare _ _ _ _ R y hagree,
    highCount_compare _ _ _ _ R y (fun x hx => (hagree x hx).symm)⟩

/-- Actual high subspace injects into a range of dimension equal to the
count, and intersects any sufficiently low-codimension G nontrivially. -/
theorem high_intersects (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ)
    (G : Submodule ℂ E) (hcod : finrank ℂ Gᗮ < highCount H hH y) :
    ∃ x ∈ G, x ≠ 0 ∧ y*‖x‖^2 ≤ (inner ℂ x (H x)).re := by
  let J := highSynthesis H hH y
  let K := Gᗮ.orthogonalProjectionOnto.toLinearMap.comp J
  have hk : K.ker ≠ ⊥ := by
    intro he
    have hh := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp he)
    rw [Module.finrank_pi,Fintype.card_coe] at hh
    exact (not_le_of_gt hcod) hh
  obtain ⟨f,hf,hfn⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hk
  let x := J f
  have hn : x ≠ 0 := by
    intro hx
    apply hfn
    apply highSynthesis_injective H hH y
    rw [map_zero]
    exact hx
  have hp : Gᗮ.orthogonalProjectionOnto x = 0 := LinearMap.mem_ker.mp hf
  have hg : x ∈ G := by
    rw [← Submodule.orthogonal_orthogonal G]
    exact Submodule.orthogonalProjectionOnto_eq_zero_iff.mp hp
  exact ⟨x,hg,hn,high_coord_lower H hH y x (highSynthesis_coord_zero H hH y f)⟩

end Spectral

section Dirichlet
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
      ring_nf
    exact sub_nonneg.mp (he ▸ div_nonneg hh hden.le)

/-- Exact mixed Poincare estimate via the positive ground state. This is
a proof of the sharp coercive constant, not just of one test vector. -/
theorem dirichlet_poincare_ground_state (u v : ℕ → ℝ) (T : ℕ) (lam : ℝ)
    (hu0 : u 0 = 0) (hv0 : v 0 = 0) (huT : u (T+1) = 0)
    (hu : ∀ j, 0 < j → j ≤ T → 0 < u j)
    (hrec : ∀ j < T, 2*u (j+1)-u j-u (j+2) = lam*u (j+1)) :
    lam*(∑ j ∈ Finset.range T, (v (j+1))^2) ≤
      (∑ j ∈ Finset.range T, (v (j+1)-v j)^2)+v T^2 := by
  let g : ℕ → ℝ := fun j => (1-u (j+1)/u j)*(v j)^2
  have hg0 : g 0 = 0 := by simp [g,hv0]
  have hgT : g T = v T^2 := by simp [g,huT]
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
    convert he using 1; ring_nf
  have hsum : (∑ j ∈ Finset.range T, (g j-g (j+1))) = -v T^2 := by
    have he : (∑ j ∈ Finset.range T, (g j-g (j+1))) =
        -(∑ j ∈ Finset.range T, (g (j+1)-g j)) := by
      rw [← Finset.sum_neg_distrib]
      apply Finset.sum_congr rfl
      intro j _
      ring_nf
    rw [he]
    rw [Finset.sum_range_sub,hgT,hg0,sub_zero]
  have hh := Finset.sum_le_sum (s:=Finset.range T) (fun j hj => ht j (Finset.mem_range.mp hj))
  rw [Finset.sum_add_distrib,← Finset.mul_sum,hsum] at hh
  linarith


noncomputable def dirAngle (T : ℕ) : ℝ := Real.pi / ((T:ℝ)+1)
noncomputable def dirSine (T j : ℕ) : ℝ := Real.sin ((j:ℝ)*dirAngle T)

theorem dirAngle_mul (T : ℕ) : ((T:ℝ)+1)*dirAngle T = Real.pi := by
  unfold dirAngle
  have h : (0:ℝ) < (T:ℝ)+1 := by positivity
  field_simp

theorem dirSine_zero (T : ℕ) : dirSine T 0 = 0 := by simp [dirSine]

theorem dirSine_terminal (T : ℕ) : dirSine T (T+1) = 0 := by
  unfold dirSine
  push_cast
  rw [dirAngle_mul,Real.sin_pi]

theorem dirSine_recurrence (T j : ℕ) :
    2*dirSine T (j+1)-dirSine T j-dirSine T (j+2) =
      (2-2*Real.cos (dirAngle T))*dirSine T (j+1) := by
  unfold dirSine
  push_cast
  let a := ((j:ℝ)+1)*dirAngle T
  let b := dirAngle T
  have h1 : (j:ℝ)*dirAngle T = a-b := by dsimp [a,b]; ring_nf
  have h2 : ((j:ℝ)+2)*dirAngle T = a+b := by dsimp [a,b]; ring_nf
  rw [h1,h2,Real.sin_sub,Real.sin_add]
  change 2*Real.sin a - (Real.sin a*Real.cos b - Real.cos a*Real.sin b) -
    (Real.sin a*Real.cos b+Real.cos a*Real.sin b) =
      (2-2*Real.cos b)*Real.sin a
  ring_nf

theorem dirSine_pos (T j : ℕ) (hj : 0 < j) (hjt : j ≤ T) : 0 < dirSine T j := by
  unfold dirSine dirAngle
  apply Real.sin_pos_of_pos_of_lt_pi
  · exact mul_pos (by exact_mod_cast hj) (div_pos Real.pi_pos (by positivity))
  · have hp : (0:ℝ) < (T:ℝ)+1 := by positivity
    rw [← mul_div_assoc]
    apply (div_lt_iff₀ hp).mpr
    have hn : (j:ℝ) ≤ T := by exact_mod_cast hjt
    nlinarith [Real.pi_pos]

/-- Sharp Dirichlet/Dirichlet energy inequality (both zero ends).
This differs from the mixed bound of TRACE-1835. -/
theorem dirichlet_poincare (v : ℕ → ℝ) (T : ℕ) (hv0 : v 0 = 0) :
    (2-2*Real.cos (dirAngle T)) * (∑ j ∈ Finset.range T, (v (j+1))^2) ≤
      (∑ j ∈ Finset.range T, (v (j+1)-v j)^2)+v T^2 := by
  apply dirichlet_poincare_ground_state (dirSine T) v T _ (dirSine_zero T) hv0
    (dirSine_terminal T) (dirSine_pos T)
  intro j _
  exact dirSine_recurrence T j

/-- Adjacency form of the sharp two-Dirichlet estimate. -/
theorem dirichlet_adjacent (v : ℕ → ℝ) (T : ℕ) (hv0 : v 0 = 0) :
    (∑ j ∈ Finset.range T, v (j+1)*v j) ≤
      Real.cos (dirAngle T) * (∑ j ∈ Finset.range T, (v (j+1))^2) := by
  have htel : (∑ j ∈ Finset.range T, ((v (j+1))^2-(v j)^2)) = v T^2 := by
    rw [Finset.sum_range_sub (fun j => (v j)^2) T]
    simp [hv0]
  have hsq : (∑ j ∈ Finset.range T, (v (j+1)-v j)^2)+v T^2 =
      2*(∑ j ∈ Finset.range T, (v (j+1))^2)-
        2*(∑ j ∈ Finset.range T, v (j+1)*v j) := by
    have hterm : ∀ j : ℕ, (v (j+1)-v j)^2 =
        2*(v (j+1))^2-2*v (j+1)*v j-((v (j+1))^2-(v j)^2) := by
      intro j
      ring_nf
    simp_rw [hterm]
    rw [Finset.sum_sub_distrib,Finset.sum_sub_distrib,← Finset.mul_sum]
    have he : (∑ j ∈ Finset.range T, 2*v (j+1)*v j) = 2*(∑ j ∈ Finset.range T,v (j+1)*v j) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      ring_nf
    rw [htel,he]
    ring_nf
  have hh := dirichlet_poincare v T hv0
  rw [hsq] at hh
  linarith

theorem dirAngle_cos_nonneg (T : ℕ) (hT : 0 < T) : 0 ≤ Real.cos (dirAngle T) := by
  apply Real.cos_nonneg_of_mem_Icc
  have hp : (0:ℝ) < (T:ℝ)+1 := by positivity
  have hθ : 0 ≤ dirAngle T := (div_pos Real.pi_pos hp).le
  have hh : dirAngle T ≤ Real.pi/2 := by
    unfold dirAngle
    apply (div_le_iff₀ hp).mpr
    have hn : (1:ℝ) ≤ T := by exact_mod_cast hT
    nlinarith [Real.pi_pos]
  exact ⟨by linarith [Real.pi_pos],hh⟩

/-- Sine norm normalization for the two-Dirichlet clock. -/
theorem dirSine_normSq (T : ℕ) (hT : 0 < T) :
    (∑ j ∈ Finset.range T, (dirSine T (j+1))^2) = ((T:ℝ)+1)/2 := by
  let b := dirAngle T
  have hb : 0 < b := div_pos Real.pi_pos (by positivity)
  have hbpi : b < Real.pi := by
    apply (div_lt_iff₀ (by positivity : 0 < (T:ℝ)+1)).mpr
    have hn : (0:ℝ) < T := by exact_mod_cast hT
    nlinarith [Real.pi_pos]
  have hs : Real.sin b ≠ 0 := (Real.sin_pos_of_pos_of_lt_pi hb hbpi).ne'
  let f : ℕ → ℝ := fun j => Real.sin ((2*(j:ℝ)+1)*b)
  have htel : (∑ j ∈ Finset.range T, (f (j+1)-f j)) = -2*Real.sin b := by
    rw [Finset.sum_range_sub]
    have hh : ((T:ℝ)+1)*b = Real.pi := dirAngle_mul T
    have he : (2*(T:ℝ)+1)*b = 2*Real.pi-b := by nlinarith
    dsimp [f]
    push_cast
    rw [he,Real.sin_sub,Real.sin_two_pi,Real.cos_two_pi]
    ring_nf
  have hdiff : ∀ j : ℕ, f (j+1)-f j =
      2*Real.sin b*(1-2*(dirSine T (j+1))^2) := by
    intro j
    let a := ((j:ℝ)+1)*b
    have he1 : (2*((j:ℝ)+1)+1)*b = 2*a+b := by dsimp [a]; ring_nf
    have he2 : (2*(j:ℝ)+1)*b = 2*a-b := by dsimp [a]; ring_nf
    dsimp [f,dirSine]
    push_cast
    rw [he1,he2,Real.sin_add,Real.sin_sub,Real.cos_two_mul']
    rw [show Real.cos a ^ 2 - Real.sin a ^ 2 = 1-2*Real.sin a^2 by nlinarith [Real.sin_sq_add_cos_sq a]]
    change Real.sin (2*a)*Real.cos b + (1-2*Real.sin a^2)*Real.sin b -
      (Real.sin (2*a)*Real.cos b-(1-2*Real.sin a^2)*Real.sin b) =
        2*Real.sin b*(1-2*Real.sin a^2)
    ring_nf
  have hsum : (∑ j ∈ Finset.range T, 2*Real.sin b*(1-2*(dirSine T (j+1))^2)) =
      -2*Real.sin b := by simpa only [hdiff] using htel
  rw [← Finset.mul_sum,Finset.sum_sub_distrib,← Finset.mul_sum] at hsum
  simp only [Finset.sum_const,Finset.card_range,nsmul_eq_mul,mul_one] at hsum
  have hh : (2*Real.sin b) * ((T:ℝ)-2*(∑ j ∈ Finset.range T,(dirSine T (j+1))^2)) =
      (2*Real.sin b)*(-1) := by linarith
  have h := mul_left_cancel₀ (mul_ne_zero (by norm_num) hs) hh
  linarith

end Dirichlet

section Clock
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

omit [FiniteDimensional ℂ E] in
/-- Every actual finite complex vector clock, any unit phase, with the
terminal zero, satisfies the two-Dirichlet sharp adjacency bound. -/
theorem dirichlet_vector_clock (v : ℕ → E) (z : ℂ) (T : ℕ)
    (hz : ‖z‖ = 1) (hvT : v T = 0) :
    (∑ j ∈ Finset.range T, (star z*inner ℂ (v j) (v (j+1))).re) ≤
      Real.cos (dirAngle T)*(∑ j ∈ Finset.range T, ‖v j‖^2) := by
  let w : ℕ → ℝ := fun j => ‖v (T-j)‖
  have hw : w 0 = 0 := by simp [w,hvT]
  have hh := dirichlet_adjacent w T hw
  have hl : (∑ j ∈ Finset.range T, w (j+1)*w j) =
      ∑ j ∈ Finset.range T, ‖v j‖*‖v (j+1)‖ := by
    rw [← Finset.sum_range_reflect (fun j => ‖v j‖*‖v (j+1)‖) T]
    apply Finset.sum_congr rfl
    intro j hj
    have := Finset.mem_range.mp hj
    simp [w,show T-(j+1) = T-1-j by omega,show T-j = T-1-j+1 by omega]
  have hr : (∑ j ∈ Finset.range T, (w (j+1))^2) =
      ∑ j ∈ Finset.range T, ‖v j‖^2 := by
    rw [← Finset.sum_range_reflect (fun j => ‖v j‖^2) T]
    apply Finset.sum_congr rfl
    intro j hj
    have := Finset.mem_range.mp hj
    simp [w,show T-(j+1) = T-1-j by omega]
  rw [hl,hr] at hh
  refine (Finset.sum_le_sum ?_).trans hh
  intro j _
  calc
    _ ≤ ‖star z*inner ℂ (v j) (v (j+1))‖ := Complex.re_le_norm _
    _ = ‖inner ℂ (v j) (v (j+1))‖ := by rw [norm_mul,norm_star,hz,one_mul]
    _ ≤ _ := norm_inner_le_norm _ _

omit [FiniteDimensional ℂ E] in
/-- Bilinear defect telescoping: the exact observation inner product,
not just its diagonal norm. -/
theorem defect_inner_telescope (D F0 : E →ₗ[ℂ] E) (T : ℕ) (x y : E)
    (hF : ∀ a b, inner ℂ (F0 a) (F0 b) =
      inner ℂ a b-inner ℂ (D a) (D b)) :
    (∑ j ∈ Finset.range T, inner ℂ (F0 ((D^j) x)) (F0 ((D^j) y))) =
      inner ℂ x y-inner ℂ ((D^T) x) ((D^T) y) := by
  induction T with
  | zero => simp
  | succ T ih =>
    rw [Finset.sum_range_succ,ih,hF,pow_succ' D T]
    change inner ℂ x y - inner ℂ ((D^T) x) ((D^T) y) +
      (inner ℂ ((D^T) x) ((D^T) y)-inner ℂ (D ((D^T) x)) (D ((D^T) y))) =
        inner ℂ x y-inner ℂ (D ((D^T) x)) (D ((D^T) y))
    abel

omit [FiniteDimensional ℂ E] in
/-- Exact defect contraction follows from the form identity. -/
theorem defect_contraction (D F0 : E →ₗ[ℂ] E)
    (hF : ∀ a b, inner ℂ (F0 a) (F0 b) =
      inner ℂ a b-inner ℂ (D a) (D b)) (x : E) :
    ‖F0 x‖ ≤ ‖x‖ := by
  have h := hF x x
  simp only [inner_self_eq_norm_sq_to_K] at h
  have hh : ‖F0 x‖^2 = ‖x‖^2-‖D x‖^2 := by exact_mod_cast h
  exact le_of_sq_le_sq (hh.le.trans (sub_le_self _ (sq_nonneg _))) (norm_nonneg _)

section Gram
variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]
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
  ring_nf


end Gram

/-- Existence of an actual complex defect operator with the complete
bilinear identity, using polarization via ext_inner_map. -/
theorem exists_defect_bilinear (D : E →ₗ[ℂ] E) (hc : ∀ x, ‖D x‖ ≤ ‖x‖) :
    ∃ F0 : E →ₗ[ℂ] E, ∀ x y, inner ℂ (F0 x) (F0 y) =
      inner ℂ x y-inner ℂ (D x) (D y) := by
  obtain ⟨F0,hF⟩ := exists_defect D hc
  have he : F0.adjoint.comp F0 + D.adjoint.comp D = LinearMap.id := by
    apply (ext_inner_map _ _).mp
    intro x
    change inner ℂ (F0.adjoint (F0 x)+D.adjoint (D x)) x = inner ℂ x x
    rw [inner_add_left,F0.adjoint_inner_left,D.adjoint_inner_left]
    have hh : (‖F0 x‖^2:ℝ)+‖D x‖^2 = ‖x‖^2 := by rw [hF]; ring_nf
    simp only [inner_self_eq_norm_sq_to_K]
    exact_mod_cast hh
  refine ⟨F0,?_⟩
  intro x y
  have hh := congrArg (fun L : E →ₗ[ℂ] E => inner ℂ (L x) y) he
  change inner ℂ (F0.adjoint (F0 x)+D.adjoint (D x)) y = inner ℂ x y at hh
  rw [inner_add_left,F0.adjoint_inner_left,D.adjoint_inner_left] at hh
  exact eq_sub_of_add_eq hh

omit [FiniteDimensional ℂ E] in
theorem contraction_powers (D : E →ₗ[ℂ] E)
    (hc : ∀ x, ‖D x‖ ≤ ‖x‖) (n : ℕ) (x : E) : ‖(D^n) x‖ ≤ ‖x‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ']
    change ‖D ((D^n) x)‖ ≤ ‖x‖
    exact (hc _).trans ih

/-- Entire finite directional upper transfer in source equation (3):
the actual rotated Hermitian Rayleigh quotient on a vector with small
power survival is controlled by the sharp two-Dirichlet clock constant
and the two distinct terminal errors. -/
theorem directional_power_bound (D : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) (e : ℝ)
    (hz : ‖z‖ = 1) (he : 0 ≤ e)
    (hD : ∀ x, ‖D x‖ ≤ ‖x‖) (x : E)
    (hsmall : ‖(D^(t+1)) x‖ ≤ e*‖x‖) :
    (inner ℂ x (directional D z x)).re ≤
      (Real.cos (dirAngle (t+1))+e+e^2)*‖x‖^2 := by
  obtain ⟨F0,hF⟩ := exists_defect_bilinear D hD
  let T := t+1
  let a : ℕ → E := fun j => F0 ((D^j) x)
  let w : ℕ → E := fun j => if j<T then a j else 0
  let h := Real.cos (dirAngle T)
  have hc : 0 ≤ h := dirAngle_cos_nonneg T (by dsimp [T]; omega)
  have hw : w T = 0 := by simp [w]
  have hnorm : (∑ j ∈ Finset.range T, ‖w j‖^2) ≤ ‖x‖^2 := by
    have hh := defect_inner_telescope D F0 T x x hF
    simp only [inner_self_eq_norm_sq_to_K] at hh
    have hr : (∑ j ∈ Finset.range T, ‖a j‖^2) = ‖x‖^2-‖(D^T) x‖^2 := by
      exact_mod_cast hh
    have hj : (∑ j ∈ Finset.range T, ‖w j‖^2) = ∑ j ∈ Finset.range T, ‖a j‖^2 := by
      apply Finset.sum_congr rfl
      intro j hj
      simp [w,Finset.mem_range.mp hj]
    rw [hj,hr]
    exact sub_le_self _ (sq_nonneg _)
  have hclock := dirichlet_vector_clock w z T hz hw
  have hclock' : (∑ j ∈ Finset.range T, (star z*inner ℂ (w j) (w (j+1))).re) ≤
      h*‖x‖^2 := hclock.trans (mul_le_mul_of_nonneg_left hnorm hc)
  have hObs : (∑ j ∈ Finset.range T, (star z*inner ℂ (a j) (a (j+1))).re) =
      (star z * inner ℂ x (D x)).re -
        (star z * inner ℂ ((D^T) x) ((D^(T+1)) x)).re := by
    have heq := defect_inner_telescope D F0 T x (D x) hF
    have heq' : (∑ j ∈ Finset.range T, inner ℂ (a j) (a (j+1))) =
        inner ℂ x (D x)-inner ℂ ((D^T) x) ((D^(T+1)) x) := by
      simp only [a,pow_succ]
      exact heq
    have hh := congrArg (fun c : ℂ => (star z*c).re) heq'
    rw [Finset.mul_sum,Complex.re_sum,mul_sub,Complex.sub_re] at hh
    exact hh
  have hcut : (∑ j ∈ Finset.range T, (star z*inner ℂ (a j) (a (j+1))).re) =
      (∑ j ∈ Finset.range T, (star z*inner ℂ (w j) (w (j+1))).re) +
        (star z*inner ℂ (a t) (a T)).re := by
    change (∑ j ∈ Finset.range (t+1), _) = (∑ j ∈ Finset.range (t+1), _) + _
    rw [Finset.sum_range_succ,Finset.sum_range_succ]
    have hlast : (star z*inner ℂ (w t) (w (t+1))).re = 0 := by simp [w,T]
    rw [hlast,add_zero]
    congr 1
    apply Finset.sum_congr rfl
    intro j hj
    have h1 : j<T := by have := Finset.mem_range.mp hj; dsimp [T]; omega
    have h2 : j+1<T := by have := Finset.mem_range.mp hj; dsimp [T]; omega
    simp [w,h1,h2]
  have hFcon := defect_contraction D F0 hF
  have hat : ‖a t‖ ≤ ‖x‖ := (hFcon _).trans (contraction_powers D hD t x)
  have haT : ‖a T‖ ≤ e*‖x‖ := (hFcon _).trans hsmall
  have hre : ∀ u v : E, (star z*inner ℂ u v).re ≤ ‖u‖*‖v‖ := by
    intro u v
    calc
      _ ≤ ‖star z*inner ℂ u v‖ := Complex.re_le_norm _
      _ = ‖inner ℂ u v‖ := by rw [norm_mul,norm_star,hz,one_mul]
      _ ≤ _ := norm_inner_le_norm _ _
  have hedge : (star z*inner ℂ (a t) (a T)).re ≤ e*‖x‖^2 := by
    refine (hre _ _).trans ((mul_le_mul hat haT (norm_nonneg _) (norm_nonneg _)).trans ?_)
    ring_nf
    rfl
  have hmore : ‖(D^(T+1)) x‖ ≤ e*‖x‖ := by
    rw [pow_succ' D T]
    exact (hD _).trans hsmall
  have hterminal : (star z * inner ℂ ((D^T) x) ((D^(T+1)) x)).re ≤ e^2*‖x‖^2 := by
    refine (hre _ _).trans ((mul_le_mul hsmall hmore (norm_nonneg _) (mul_nonneg he (norm_nonneg _))).trans ?_)
    ring_nf
    rfl
  rw [hcut] at hObs
  rw [directional_quadratic]
  change _ ≤ (h+e+e^2)*‖x‖^2
  nlinarith

/-- Strict comparison with the finite directional bound yields the actual
inclusive Hermitian count at most the power-approximant rank. -/
theorem directional_power_count (D J : E →ₗ[ℂ] E) (z : ℂ) (t : ℕ) (e y : ℝ)
    (hz : ‖z‖ = 1) (he : 0 ≤ e)
    (hgap : Real.cos (dirAngle (t+1))+e+e^2 < y)
    (hD : ∀ x, ‖D x‖ ≤ ‖x‖)
    (hJ : ∀ x, ‖(D^(t+1)-J) x‖ ≤ e*‖x‖) :
    directionalCount D z y ≤ finrank ℂ J.range := by
  apply highCount_le_rank (directional D z) (directional_symmetric D z) J y
  intro x hx hn
  have h := hJ x
  change ‖(D^(t+1)) x-J x‖ ≤ e*‖x‖ at h
  rw [LinearMap.mem_ker.mp hx,sub_zero] at h
  exact (directional_power_bound D z t e hz he hD x h).trans_lt
    (mul_lt_mul_of_pos_right hgap (pow_pos (norm_pos_iff.mpr hn) _))

end Clock

section Compression
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

/-- Codimension of a simultaneous intersection is bounded by the sum of
actual codimensions. No position or genericity assumption. -/
theorem codim_inf_le (G H : Submodule ℂ E) :
    finrank ℂ (G ⊓ H)ᗮ ≤ finrank ℂ Gᗮ + finrank ℂ Hᗮ := by
  have h := Submodule.finrank_sup_add_finrank_inf_eq G H
  have hG := G.finrank_add_finrank_orthogonal
  have hH := H.finrank_add_finrank_orthogonal
  have hI := (G ⊓ H).finrank_add_finrank_orthogonal
  have hsup := Submodule.finrank_le (G ⊔ H)
  omega

/-- Deletion plus arbitrary perturbation costs at most codim deletion +
actual rank of perturbation. -/
theorem codim_inf_ker_le (G : Submodule ℂ E) (R : E →ₗ[ℂ] E) :
    finrank ℂ (G ⊓ R.ker)ᗮ ≤ finrank ℂ Gᗮ + finrank ℂ R.range := by
  have h := codim_inf_le G R.ker
  have h1 := R.finrank_range_add_finrank_ker
  have h2 := R.ker.finrank_add_finrank_orthogonal
  omega

/-- High spectral span has exactly the inclusive multiplicity. -/
theorem high_span_dimension (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ) :
    finrank ℂ (highSynthesis H hH y).range = highCount H hH y := by
  have h := (highSynthesis H hH y).finrank_range_add_finrank_ker
  rw [LinearMap.ker_eq_bot.mpr (highSynthesis_injective H hH y),finrank_bot,add_zero,
    Module.finrank_pi,Fintype.card_coe] at h
  exact h

/-- Removing the complete high spectral span leaves strictly smaller
directional support on every nonzero vector, with no invariant requirement. -/
theorem high_span_orthogonal_strict (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ)
    (x : E) (hx : x ≠ 0) (horth : x ∈ (highSynthesis H hH y).rangeᗮ) :
    (inner ℂ x (H x)).re < y*‖x‖^2 := by
  apply low_coord_strict H hH y x hx
  intro i hi
  let k : highIndices H hH y := ⟨i,hi⟩
  let f : highIndices H hH y → ℂ := fun j => if j=k then 1 else 0
  have hf : highSynthesis H hH y f = hH.eigenvectorBasis rfl i := by
    classical
    unfold highSynthesis
    rw [Fintype.linearCombination_apply]
    simp [f,Finset.sum_ite_eq',k]
  have hm : hH.eigenvectorBasis rfl i ∈ (highSynthesis H hH y).range :=
    ⟨f,hf⟩
  exact horth _ hm

omit [FiniteDimensional ℂ E] in
/-- Selected orthonormal frame gives an exact compressed matrix whenever
its diagonal values and both off-diagonal entries are prescribed. This
is the actual projection identity, not merely a small residual. -/
noncomputable def frameProject {ι : Type*} [Fintype ι] (v : ι → E) : E →ₗ[ℂ] E :=
  ∑ i, (innerSL ℂ (v i)).toLinearMap.smulRight (v i)

omit [FiniteDimensional ℂ E] in
theorem frameProject_apply {ι : Type*} [Fintype ι] (v : ι → E) (x : E) :
    frameProject v x = ∑ i, inner ℂ (v i) x • v i := by
  unfold frameProject
  rw [LinearMap.sum_apply]
  rfl

omit [FiniteDimensional ℂ E] in
theorem scalar_compression_exact {ι : Type*} [Fintype ι] [DecidableEq ι] (v : ι → E)
    (A : E →ₗ[ℂ] E) (w : ℂ)
    (_hv : Orthonormal ℂ v)
    (hA : ∀ i j, inner ℂ (v i) (A (v j)) = if i=j then w else 0) :
    (frameProject v).comp (A.comp (frameProject v)) = w • frameProject v := by
  classical
  ext x
  change frameProject v (A (frameProject v x)) = w • frameProject v x
  simp_rw [frameProject_apply]
  rw [map_sum]
  simp_rw [map_smul,inner_sum,inner_smul_right,hA]
  simp only [mul_ite,mul_zero]
  rw [Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [smul_smul,mul_comm]
  simp

omit [FiniteDimensional ℂ E] in
/-- The selected frame's projector has exact rank equal to its number of
orthonormal vectors. -/
theorem frameProject_rank {ι : Type*} [Fintype ι] (v : ι → E)
    (hv : Orthonormal ℂ v) : finrank ℂ (frameProject v).range = Fintype.card ι := by
  let J := Fintype.linearCombination ℂ v
  have hj : J.ker = ⊥ := by
    apply LinearMap.ker_eq_bot'.mpr
    intro f hf
    ext i
    have hh := hv.inner_right_fintype f i
    rw [← Fintype.linearCombination_apply] at hh
    change inner ℂ (v i) (J f) = f i at hh
    rw [hf,inner_zero_right] at hh
    exact hh.symm
  have he : (frameProject v).range = J.range := by
    apply le_antisymm
    · intro x hx
      obtain ⟨y,hy⟩ := LinearMap.mem_range.mp hx
      refine ⟨fun i => inner ℂ (v i) y,?_⟩
      rw [← hy,frameProject_apply]
      rfl
    · intro x hx
      obtain ⟨f,hf⟩ := LinearMap.mem_range.mp hx
      refine ⟨J f,?_⟩
      rw [← hf,frameProject_apply]
      change (∑ i, inner ℂ (v i) ((Fintype.linearCombination ℂ v) f) • v i) = _
      rw [Fintype.linearCombination_apply]
      simp_rw [hv.inner_right_fintype]
  rw [he]
  have hh := J.finrank_range_add_finrank_ker
  rw [hj,finrank_bot,add_zero,Module.finrank_pi] at hh
  exact hh

omit [FiniteDimensional ℂ E] in
/-- The selected frame's map really is a projection. -/
theorem frameProject_idempotent {ι : Type*} [Fintype ι] (v : ι → E)
    (hv : Orthonormal ℂ v) : (frameProject v).comp (frameProject v) = frameProject v := by
  classical
  have hh := scalar_compression_exact v (LinearMap.id : E →ₗ[ℂ] E) 1 hv
    (fun i j => orthonormal_iff_ite.mp hv i j)
  simpa using hh

omit [FiniteDimensional ℂ E] in
/-- The actual matrix of frameProject is Hermitian: it is the orthogonal
projection onto the chosen span, not merely an idempotent. -/
theorem frameProject_symmetric {ι : Type*} [Fintype ι] (v : ι → E) :
    (frameProject v).IsSymmetric := by
  intro x y
  rw [frameProject_apply,frameProject_apply,sum_inner,inner_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [inner_smul_left,inner_smul_right,inner_conj_symm]
  ring_nf

omit [FiniteDimensional ℂ E] in
/-- If the perturbation vanishes on the selected frame then the same
non-invariant compression realizes both operators exactly. -/
theorem compression_perturbation_unchanged {ι : Type*} [Fintype ι] (v : ι → E)
    (A R : E →ₗ[ℂ] E) (hR : ∀ i, R (v i) = 0) :
    (frameProject v).comp ((A+R).comp (frameProject v)) =
      (frameProject v).comp (A.comp (frameProject v)) := by
  ext x
  have hh : R (frameProject v x) = 0 := by
    rw [frameProject_apply,map_sum]
    simp [map_smul,hR]
  change frameProject v (A (frameProject v x)+R (frameProject v x)) = _
  rw [hh,add_zero]
  rfl

/-- The full inclusive Hermitian count bounds the dimension of any
subspace with the stated lower Rayleigh bound. -/
theorem subspace_lower_count (H : E →ₗ[ℂ] E) (hH : H.IsSymmetric) (y : ℝ)
    (G : Submodule ℂ E)
    (hG : ∀ v ∈ G, y*‖v‖^2 ≤ (inner ℂ v (H v)).re) :
    finrank ℂ G ≤ highCount H hH y := by
  let b := hH.eigenvectorBasis rfl
  let P : G →ₗ[ℂ] (highIndices H hH y → ℂ) :=
    LinearMap.pi fun i => ((innerSL ℂ (b i.val)).toLinearMap).comp G.subtype
  have hp : P.ker = ⊥ := by
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hn
    have hne : (x:E) ≠ 0 := by exact_mod_cast hn
    have hz : ∀ i : Fin (finrank ℂ E), i ∈ highIndices H hH y →
        inner ℂ (b i) (x:E) = 0 := by
      intro i hi
      exact congrFun hx ⟨i,hi⟩
    exact (not_lt_of_ge (hG x x.property)) (low_coord_strict H hH y x hne hz)
  have hh := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp hp)
  rw [Module.finrank_pi,Fintype.card_coe] at hh
  exact hh

/-- Erasing a strict directional supporting half-plane by any additive
operator requires at least the original inclusive count in rank. -/
theorem erasure_rank_necessary (A R : E →ₗ[ℂ] E) (z : ℂ) (y : ℝ)
    (hstrict : ∀ x : E, x ≠ 0 →
      (star z*inner ℂ x ((A+R) x)).re < y*‖x‖^2) :
    directionalCount A z y ≤ finrank ℂ R.range := by
  have hh : directionalCount (A+R) z y = 0 := by
    have h := highCount_le_rank (directional (A+R) z) (directional_symmetric (A+R) z)
      (0 : E →ₗ[ℂ] E) y (fun x _ hx => by rw [directional_quadratic];exact hstrict x hx)
    have hzero : (0 : E →ₗ[ℂ] E).range = ⊥ := by ext x; simp
    rw [hzero,finrank_bot] at h
    exact Nat.eq_zero_of_le_zero h
  have he := (directional_count_stability A R z y).2
  rw [hh,zero_add] at he
  exact he

/-- Scalar compression rank obstruction on the actual outer boundary.
A genuine orthogonal frame projector with exact compressed scalar yζ
cannot have rank exceeding that direction's inclusive eigenvalue count. -/
theorem scalar_compression_rank_bound {ι : Type*} [Fintype ι] (v : ι → E)
    (A : E →ₗ[ℂ] E) (z : ℂ) (y : ℝ) (hz : ‖z‖ = 1)
    (hv : Orthonormal ℂ v)
    (hA : (frameProject v).comp (A.comp (frameProject v)) =
      ((y:ℂ)*z) • frameProject v) :
    Fintype.card ι ≤ directionalCount A z y := by
  let S := frameProject v
  have hp := frameProject_idempotent v hv
  have hs := frameProject_symmetric v
  have hG : ∀ x ∈ S.range, y*‖x‖^2 ≤
      (inner ℂ x (directional A z x)).re := by
    intro x hx
    obtain ⟨a,ha⟩ := LinearMap.mem_range.mp hx
    have hSx : S x = x := by rw [← ha]; exact congrArg (fun L : E →ₗ[ℂ] E => L a) hp
    have hh := congrArg (fun L : E →ₗ[ℂ] E => L x) hA
    change S (A (S x)) = ((y:ℂ)*z) • S x at hh
    rw [hSx] at hh
    have hinner : inner ℂ x (A x) = ((y:ℂ)*z)*inner ℂ x x := by
      calc
        _ = inner ℂ (S x) (A x) := by rw [hSx]
        _ = inner ℂ x (S (A x)) := hs _ _
        _ = _ := by rw [hh,inner_smul_right]
    rw [directional_quadratic,hinner]
    have hz' : star z*z = 1 := by
      have hh := Complex.mul_conj z
      rw [Complex.normSq_eq_norm_sq,hz,one_pow,mul_comm] at hh
      exact hh
    rw [show star z*((y:ℂ)*z*inner ℂ x x) =
        (star z*z)*(y:ℂ)*inner ℂ x x by ring_nf,hz',one_mul,inner_self_eq_norm_sq_to_K]
    change y*‖x‖^2 ≤ (((y:ℂ)*((‖x‖:ℝ):ℂ)^2)).re
    norm_cast
  have hh := subspace_lower_count (directional A z) (directional_symmetric A z) y S.range hG
  rw [frameProject_rank v hv] at hh
  exact hh

omit [FiniteDimensional ℂ E] in
/-- The excluded span of a finite family has dimension at most its
cardinality, whether or not its vectors are independent. -/
theorem span_family_dim_le {ι : Type*} [Fintype ι] (v : ι → E) :
    finrank ℂ (Submodule.span ℂ (Set.range v)) ≤ Fintype.card ι := by
  classical
  exact (finrank_span_le_card _).trans (by
    rw [Set.toFinset_range]
    exact Finset.card_image_le.trans (by simp))

/-- Exact budget of the three spans used in inductive scalar/diagonal
compression, including an independently prescribed deletion G. -/
theorem compression_step_budget {ι : Type*} [Fintype ι] (v : ι → E)
    (A : E →ₗ[ℂ] E) (G : Submodule ℂ E) :
    let S := (Submodule.span ℂ (Set.range v) ⊔
      Submodule.span ℂ (Set.range (fun i => A (v i)))) ⊔
        Submodule.span ℂ (Set.range (fun i => A.adjoint (v i)))
    finrank ℂ (G ⊓ Sᗮ)ᗮ ≤ finrank ℂ Gᗮ + 3*Fintype.card ι := by
  let V := Submodule.span ℂ (Set.range v)
  let W := Submodule.span ℂ (Set.range (fun i => A (v i)))
  let Z := Submodule.span ℂ (Set.range (fun i => A.adjoint (v i)))
  have h1 := span_family_dim_le v
  have h2 := span_family_dim_le (fun i => A (v i))
  have h3 := span_family_dim_le (fun i => A.adjoint (v i))
  have h4 := Submodule.finrank_sup_add_finrank_inf_eq V W
  have h5 := Submodule.finrank_sup_add_finrank_inf_eq (V ⊔ W) Z
  have hh := codim_inf_le G ((V ⊔ W) ⊔ Z)ᗮ
  rw [Submodule.orthogonal_orthogonal] at hh
  change finrank ℂ (G ⊓ ((V ⊔ W) ⊔ Z)ᗮ)ᗮ ≤ _
  change finrank ℂ V ≤ _ at h1
  change finrank ℂ W ≤ _ at h2
  change finrank ℂ Z ≤ _ at h3
  omega

/-- A new frame vector chosen in the three-span orthogonal complement
has all three required vanishing matrix elements with every old vector. -/
theorem compression_step_orthogonality {ι : Type*} [Fintype ι] (v : ι → E)
    (A : E →ₗ[ℂ] E) (x : E)
    (hx : x ∈ ((Submodule.span ℂ (Set.range v) ⊔
      Submodule.span ℂ (Set.range (fun i => A (v i)))) ⊔
        Submodule.span ℂ (Set.range (fun i => A.adjoint (v i))))ᗮ) :
    ∀ i, inner ℂ (v i) x = 0 ∧ inner ℂ (v i) (A x) = 0 ∧ inner ℂ x (A (v i)) = 0 := by
  intro i
  let V := Submodule.span ℂ (Set.range v)
  let W := Submodule.span ℂ (Set.range (fun i => A (v i)))
  let Z := Submodule.span ℂ (Set.range (fun i => A.adjoint (v i)))
  have hV : v i ∈ V := Submodule.subset_span (Set.mem_range_self i)
  have hW : A (v i) ∈ W := Submodule.subset_span (Set.mem_range_self i)
  have hZ : A.adjoint (v i) ∈ Z := Submodule.subset_span (Set.mem_range_self i)
  have hv := hx (v i) (show v i ∈ (V ⊔ W) ⊔ Z from Submodule.mem_sup_left (Submodule.mem_sup_left hV))
  have hw := hx (A (v i)) (show A (v i) ∈ (V ⊔ W) ⊔ Z from Submodule.mem_sup_left (Submodule.mem_sup_right hW))
  have hz := hx (A.adjoint (v i)) (show A.adjoint (v i) ∈ (V ⊔ W) ⊔ Z from Submodule.mem_sup_right hZ)
  refine ⟨hv,?_,?_⟩
  · rw [← A.adjoint_inner_left]
    exact hz
  · rw [← inner_conj_symm x,hw,map_zero]

end Compression

end Bgs.DirectionalCompression

#print axioms Bgs.DirectionalCompression.symmetric_expansion
#print axioms Bgs.DirectionalCompression.high_coord_lower
#print axioms Bgs.DirectionalCompression.low_coord_strict
#print axioms Bgs.DirectionalCompression.highSynthesis_coord_zero
#print axioms Bgs.DirectionalCompression.highSynthesis_injective
#print axioms Bgs.DirectionalCompression.highCount_le_rank
#print axioms Bgs.DirectionalCompression.highCount_compare
#print axioms Bgs.DirectionalCompression.directional_symmetric
#print axioms Bgs.DirectionalCompression.directional_quadratic
#print axioms Bgs.DirectionalCompression.directional_count_stability
#print axioms Bgs.DirectionalCompression.high_intersects
#print axioms Bgs.DirectionalCompression.weighted_edge
#print axioms Bgs.DirectionalCompression.dirichlet_poincare_ground_state
#print axioms Bgs.DirectionalCompression.dirAngle_mul
#print axioms Bgs.DirectionalCompression.dirSine_zero
#print axioms Bgs.DirectionalCompression.dirSine_terminal
#print axioms Bgs.DirectionalCompression.dirSine_recurrence
#print axioms Bgs.DirectionalCompression.dirSine_pos
#print axioms Bgs.DirectionalCompression.dirichlet_poincare
#print axioms Bgs.DirectionalCompression.dirichlet_adjacent
#print axioms Bgs.DirectionalCompression.dirAngle_cos_nonneg
#print axioms Bgs.DirectionalCompression.dirSine_normSq
#print axioms Bgs.DirectionalCompression.dirichlet_vector_clock
#print axioms Bgs.DirectionalCompression.defect_inner_telescope
#print axioms Bgs.DirectionalCompression.defect_contraction
#print axioms Bgs.DirectionalCompression.gram_expansion
#print axioms Bgs.DirectionalCompression.singularValue_basis_norm
#print axioms Bgs.DirectionalCompression.contraction_singularValues
#print axioms Bgs.DirectionalCompression.exists_defect
#print axioms Bgs.DirectionalCompression.exists_defect_bilinear
#print axioms Bgs.DirectionalCompression.contraction_powers
#print axioms Bgs.DirectionalCompression.directional_power_bound
#print axioms Bgs.DirectionalCompression.directional_power_count
#print axioms Bgs.DirectionalCompression.codim_inf_le
#print axioms Bgs.DirectionalCompression.codim_inf_ker_le
#print axioms Bgs.DirectionalCompression.high_span_dimension
#print axioms Bgs.DirectionalCompression.high_span_orthogonal_strict
#print axioms Bgs.DirectionalCompression.frameProject_apply
#print axioms Bgs.DirectionalCompression.scalar_compression_exact
#print axioms Bgs.DirectionalCompression.frameProject_rank
#print axioms Bgs.DirectionalCompression.frameProject_idempotent
#print axioms Bgs.DirectionalCompression.frameProject_symmetric
#print axioms Bgs.DirectionalCompression.compression_perturbation_unchanged
#print axioms Bgs.DirectionalCompression.subspace_lower_count
#print axioms Bgs.DirectionalCompression.erasure_rank_necessary
#print axioms Bgs.DirectionalCompression.scalar_compression_rank_bound
#print axioms Bgs.DirectionalCompression.span_family_dim_le
#print axioms Bgs.DirectionalCompression.compression_step_budget
#print axioms Bgs.DirectionalCompression.compression_step_orthogonality
