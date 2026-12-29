import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.InnerProductSpace.NormDet
import Mathlib.LinearAlgebra.ExteriorPower.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact finite rank-cutoff and time-block interfaces for TRACE-1833.
The dynamical count at the first squared-logarithmic block, and the
complex exterior norm identity/submultiplicativity, remain mathematical inputs.
-/
namespace Bgs.TaperedRank
open scoped BigOperators
open Module InnerProductSpace

/-- At most r entries in a sorted, zero-padded sequence can meet the
threshold. Every later entry is then strictly below it. -/
theorem later_below_threshold (s : ℕ → ℝ) (r d : ℕ) (u : ℝ)
    (hu : 0 < u) (hs : Antitone s)
    (hz : ∀ i ≥ d, s i = 0)
    (hc : ((Finset.range d).filter (fun i => u ≤ s i)).card ≤ r)
    (i : ℕ) (hi : r ≤ i) : s i < u := by
  classical
  by_contra! h
  have hid : i < d := by
    by_contra! hn
    rw [hz i hn] at h
    linarith
  have hsub : Finset.range (i+1) ⊆ (Finset.range d).filter (fun j => u ≤ s j) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), h.trans (hs (by omega))⟩
  have hh := Finset.card_le_card hsub
  rw [Finset.card_range] at hh
  omega

/-- Exact factor count at an even exterior rank. -/
theorem top_product_cutoff (s : ℕ → ℝ) (r : ℕ) (u : ℝ)
    (_h0 : 0 ≤ u) (hs0 : ∀ i, 0 ≤ s i)
    (hs1 : ∀ i, s i ≤ 1) (ht : ∀ i ≥ r, s i ≤ u) :
    (∏ i ∈ Finset.range (2*r), s i) ≤ u^r := by
  rw [show 2*r = r+r by omega, Finset.prod_range_add]
  have hfirst : (∏ i ∈ Finset.range r, s i) ≤ 1 := by
    simpa using (Finset.prod_le_prod (fun i _ => hs0 i) (fun i _ => hs1 i) :
      (∏ i ∈ Finset.range r, s i) ≤ ∏ i ∈ Finset.range r, (1:ℝ))
  have hsecond : (∏ i ∈ Finset.range r, s (r+i)) ≤ u^r := by
    simpa using (Finset.prod_le_prod (fun i _ => hs0 (r+i))
      (fun i _ => ht (r+i) (by omega)) :
      (∏ i ∈ Finset.range r, s (r+i)) ≤ ∏ i ∈ Finset.range r, u)
  have hn := Finset.prod_nonneg (s := Finset.range r) (f := fun i => s (r+i)) (fun i _ => hs0 (r+i))
  exact (mul_le_mul_of_nonneg_right hfirst hn).trans (by simpa using hsecond)

/-- Sorted singular products bound their last factor to the Rth power. -/
theorem last_factor_power_le (s : ℕ → ℝ) (R : ℕ) (hR : 0 < R)
    (hs : Antitone s) (h0 : ∀ i, 0 ≤ s i) :
    s (R-1)^R ≤ ∏ i ∈ Finset.range R, s i := by
  have hp := Finset.prod_le_prod
    (fun i (_ : i ∈ Finset.range R) => h0 (R-1))
    (fun i hi => hs (show i ≤ R-1 by
      have := Finset.mem_range.mp hi
      omega))
  simpa using hp

/-- Any submultiplicative nonnegative norm-bound sequence propagates the
single block bound, including the shorter remaining block. -/
theorem all_blocks_bound (w : ℕ → ℝ) (m t : ℕ) (u : ℝ)
    (_hm : 0 < m) (hu : 0 ≤ u) (hw0 : ∀ n, 0 ≤ w n)
    (hw1 : ∀ n, w n ≤ 1)
    (hmul : ∀ a b, w (a+b) ≤ w a * w b)
    (hb : w m ≤ u) : w t ≤ u^(t/m) := by
  have hpow : ∀ k : ℕ, w (k*m) ≤ u^k := by
    intro k
    induction k with
    | zero => simpa using hw1 0
    | succ k ih =>
      rw [Nat.succ_mul, pow_succ]
      exact (hmul (k*m) m).trans
        (mul_le_mul ih hb (hw0 m) (pow_nonneg hu k))
  have ht : t = t/m*m + t%m := by
    calc
      t = t % m + m * (t / m) := (Nat.mod_add_div t m).symm
      _ = t/m*m + t%m := by ac_rfl
  calc
    w t = w (t/m*m + t%m) := by rw [← ht]
    _ ≤ w (t/m*m)*w (t%m) := hmul _ _
    _ ≤ u^(t/m)*1 := mul_le_mul (hpow _) (hw1 _) (hw0 _) (pow_nonneg hu _)
    _ = _ := mul_one _

/-- Extracting the even-rank root does not cost a new power of the threshold. -/
theorem even_root_cutoff (x u : ℝ) (r k : ℕ)
    (hr : 0 < r) (hx : 0 ≤ x) (hu : 0 ≤ u)
    (h : x^(2*r) ≤ u^(r*k)) : x ≤ Real.sqrt (u^k) := by
  have hp : (x^2)^r ≤ (u^k)^r := by
    rw [← pow_mul, ← pow_mul, mul_comm k r]
    exact h
  have hsq : x^2 ≤ u^k := by
    by_contra! hbad
    exact (not_lt_of_ge hp) (pow_lt_pow_left₀ hbad (pow_nonneg hu k) (by omega))
  exact (Real.le_sqrt hx (pow_nonneg hu k)).mpr hsq

/-- Free algebraic functoriality over complex vector spaces: no Hilbert
norm instance on a complex exterior power is asserted. -/
theorem exterior_map_power {E : Type*} [AddCommGroup E] [Module ℂ E]
    (D : E →ₗ[ℂ] E) (R t : ℕ) :
    exteriorPower.map R (D^t) = (exteriorPower.map R D)^t := by
  induction t with
  | zero => change exteriorPower.map R (D^0) = (exteriorPower.map R D)^0
            simp only [pow_zero]
            change exteriorPower.map R LinearMap.id = LinearMap.id
            exact exteriorPower.map_id
  | succ t ih =>
    rw [pow_succ, pow_succ]
    change exteriorPower.map R ((D^t).comp D) =
      ((exteriorPower.map R D)^t).comp (exteriorPower.map R D)
    rw [exteriorPower.map_comp, ih]

/-- From ordered finite singular lists and the explicit exterior norm
bridge, derive the time-uniform rank bound of TRACE-1833 Section 4. -/
theorem rank_cutoff_from_exterior (s : ℕ → ℕ → ℝ) (w : ℕ → ℝ)
    (r m d t : ℕ) (u : ℝ) (hr : 0 < r) (hm : 0 < m)
    (hu : 0 < u) (_hu1 : u ≤ 1)
    (hs0 : ∀ n i, 0 ≤ s n i) (hs1 : ∀ n i, s n i ≤ 1)
    (hs : ∀ n, Antitone (s n))
    (hz : ∀ i ≥ d, s m i = 0)
    (hc : ((Finset.range d).filter (fun i => u ≤ s m i)).card ≤ r)
    (hw0 : ∀ n, 0 ≤ w n) (hw1 : ∀ n, w n ≤ 1)
    (hmul : ∀ a b, w (a+b) ≤ w a * w b)
    (hbridge : ∀ n, w n = ∏ i ∈ Finset.range (2*r), s n i) :
    s t (2*r-1) ≤ Real.sqrt (u^(t/m)) := by
  have ht : ∀ i ≥ r, s m i ≤ u := fun i hi =>
    le_of_lt (later_below_threshold (s m) r d u hu (hs m) hz hc i hi)
  have hb : w m ≤ u^r := by
    rw [hbridge]
    exact top_product_cutoff (s m) r u (le_of_lt hu) (hs0 m) (hs1 m) ht
  have hp := all_blocks_bound w m t (u^r) hm (pow_nonneg (le_of_lt hu) _) hw0 hw1 hmul hb
  have hlast := last_factor_power_le (s t) (2*r) (by omega) (hs t) (hs0 t)
  rw [← hbridge] at hlast
  apply even_root_cutoff (s t (2*r-1)) u r (t/m) hr (hs0 _ _) (le_of_lt hu)
  exact hlast.trans (by simpa [← pow_mul] using hp)

/-- Nuclear remainder of a rank-<R truncation: only the discarded
indices in the finite Hilbert dimension are summed. -/
theorem nuclear_tail_bound (s : ℕ → ℝ) (R d : ℕ) (_hR : 0 < R) (u : ℝ)
    (hu : 0 ≤ u) (hs : Antitone s) (hb : s (R-1) ≤ u) :
    (∑ i ∈ (Finset.range d).filter (fun i => R-1 ≤ i), s i) ≤ (d:ℝ)*u := by
  classical
  have hsum : (∑ i ∈ (Finset.range d).filter (fun i => R-1 ≤ i), s i) ≤
      ∑ i ∈ (Finset.range d).filter (fun i => R-1 ≤ i), u := by
    apply Finset.sum_le_sum
    intro i hi
    exact (hs (Finset.mem_filter.mp hi).2).trans hb
  refine hsum.trans ?_
  simp only [Finset.sum_const, nsmul_eq_mul]
  have hcard := Finset.card_filter_le (s := Finset.range d) (p := fun i => R-1 ≤ i)
  rw [Finset.card_range] at hcard
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) hu


section Hilbert

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

/-- An actual singular value equals the norm of the image of its unit
Gram eigenvector, including multiplicity. -/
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

/-- This is an actual finite-dimensional complex norm determinant,
not an assumed exterior-power bound. -/
theorem contraction_normDet_le_one (T : E →ₗ[ℂ] F)
    (hc : ∀ x, ‖T x‖ ≤ ‖x‖) : T.normDet ≤ 1 := by
  rw [T.normDet_eq_prod_singularValues]
  simpa using
    (Finset.prod_le_prod (fun i _ => T.singularValues_nonneg i)
      (fun i _ => contraction_singularValues T hc i) :
      (∏ i ∈ Finset.range (finrank ℂ E), T.singularValues i) ≤
      ∏ i ∈ Finset.range (finrank ℂ E), (1:ℝ))

/-- If a block contracts the R-dimensional volume on every R-subspace,
then the next block contracts the volume of every R-column map. The
rank-deficient case is treated by its zero determinant, not by division. -/
theorem volume_comp_bound {U : Type*} [NormedAddCommGroup U]
    [InnerProductSpace ℂ U] [FiniteDimensional ℂ U]
    (D : E →ₗ[ℂ] E) (X : U →ₗ[ℂ] E) (R : ℕ) (u : ℝ)
    (hR : finrank ℂ U = R) (_hu : 0 ≤ u)
    (hc : ∀ S : Submodule ℂ E, finrank ℂ S = R → (D.domRestrict S).normDet ≤ u) :
    (D ∘ₗ X).normDet ≤ u * X.normDet := by
  by_cases hk : X.ker = ⊥
  · have hdim := X.finrank_range_add_finrank_ker
    rw [hk, finrank_bot, add_zero, hR] at hdim
    rw [LinearMap.normDet_comp]
    exact mul_le_mul_of_nonneg_right (hc X.range hdim) X.normDet_nonneg
  · rw [LinearMap.normDet_comp, X.normDet_eq_zero_iff_ker_ne_bot.mpr hk]
    simp

/-- An ordinary orthogonal range restriction of a contraction is still a
contraction, so the residual factor cannot enlarge volume. -/
theorem contraction_comp_normDet {U : Type*} [NormedAddCommGroup U]
    [InnerProductSpace ℂ U] [FiniteDimensional ℂ U]
    (D : E →ₗ[ℂ] E) (X : U →ₗ[ℂ] E)
    (hc : ∀ x, ‖D x‖ ≤ ‖x‖) :
    (D ∘ₗ X).normDet ≤ X.normDet := by
  rw [LinearMap.normDet_comp]
  have h := contraction_normDet_le_one (D.domRestrict X.range)
      (fun x => hc x)
  exact (mul_le_mul_of_nonneg_right h X.normDet_nonneg).trans_eq (one_mul _)

/-- Iterating the actual complex determinant factorization accumulates
the single block contraction exponentially. -/
theorem volume_blocks_bound {U : Type*} [NormedAddCommGroup U]
    [InnerProductSpace ℂ U] [FiniteDimensional ℂ U]
    (D : E →ₗ[ℂ] E) (X : U →ₗ[ℂ] E) (R k : ℕ) (u : ℝ)
    (hR : finrank ℂ U = R) (hu : 0 ≤ u)
    (hc : ∀ S : Submodule ℂ E, finrank ℂ S = R → (D.domRestrict S).normDet ≤ u) :
    ((D^k) ∘ₗ X).normDet ≤ u^k * X.normDet := by
  induction k with
  | zero =>
    simp only [pow_zero, one_mul]
    change (LinearMap.id ∘ₗ X).normDet ≤ X.normDet
    simp
  | succ k ih =>
    rw [pow_succ', pow_succ']
    change (D ∘ₗ ((D^k) ∘ₗ X)).normDet ≤ u * u^k * X.normDet
    calc
      _ ≤ u * ((D^k) ∘ₗ X).normDet :=
        volume_comp_bound D ((D^k) ∘ₗ X) R u hR hu hc
      _ ≤ u * (u^k * X.normDet) := mul_le_mul_of_nonneg_left ih hu
      _ = _ := by ring

/-- The actual singular list inherits the finite cutoff once the explicit
complex exterior norm product and submultiplicativity are provided. -/
theorem rank_cutoff_actual (D : E →ₗ[ℂ] E) (r m t : ℕ) (u : ℝ)
    (hr : 0 < r) (hm : 0 < m) (hu : 0 < u) (hu1 : u ≤ 1)
    (hc : ∀ n x, ‖(D^n) x‖ ≤ ‖x‖)
    (hcount : ((Finset.range (finrank ℂ E)).filter
      (fun i => u ≤ (D^m).singularValues i)).card ≤ r)
    (w : ℕ → ℝ) (hw0 : ∀ n, 0 ≤ w n) (hw1 : ∀ n, w n ≤ 1)
    (hmul : ∀ a b, w (a+b) ≤ w a*w b)
    (hbridge : ∀ n, w n = ∏ i ∈ Finset.range (2*r), (D^n).singularValues i) :
    (D^t).singularValues (2*r-1) ≤ Real.sqrt (u^(t/m)) := by
  exact rank_cutoff_from_exterior (fun n i => (D^n).singularValues i) w
    r m (finrank ℂ E) t u hr hm hu hu1
    (fun n => (D^n).singularValues_nonneg)
    (fun n => contraction_singularValues (D^n) (hc n))
    (fun n => (D^n).singularValues_antitone)
    (fun i hi => (D^m).singularValues_of_finrank_le hi)
    hcount hw0 hw1 hmul hbridge

/-- An actual complex norm determinant at full even ambient rank decays
under the one-block count, using the zero-padded Mathlib singular list. -/
theorem contraction_normDet_cutoff (T : E →ₗ[ℂ] F) (r : ℕ) (u : ℝ)
    (hR : finrank ℂ E = 2*r) (hu : 0 < u)
    (hc : ∀ x, ‖T x‖ ≤ ‖x‖)
    (hcount : ((Finset.range (finrank ℂ E)).filter
      (fun i => u ≤ T.singularValues i)).card ≤ r) :
    T.normDet ≤ u^r := by
  rw [T.normDet_eq_prod_singularValues,hR]
  apply top_product_cutoff _ _ _ (le_of_lt hu) T.singularValues_nonneg
    (contraction_singularValues T hc)
  intro i hi
  exact le_of_lt (later_below_threshold T.singularValues r (finrank ℂ E) u hu
    T.singularValues_antitone (fun j hj => T.singularValues_of_finrank_le hj)
    hcount i hi)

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
theorem spectral_floor (T : E →ₗ[ℂ] F) (j : ℕ) (x : E)
    (h : ∀ i : Fin (finrank ℂ E), j < i.val →
      inner ℂ (T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i) x = 0) :
    (T.singularValues j)^2 * ‖x‖^2 ≤ ‖T x‖^2 := by
  let b := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  rw [gram_expansion T x, ← b.sum_sq_norm_inner_right x, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases hi : j < i.val
  · rw [show inner ℂ (b i) x = 0 from h i hi]
    simp
  · apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    exact pow_le_pow_left₀ (T.singularValues_nonneg _) (T.singularValues_antitone (by omega)) 2

theorem spectral_ceiling (T : E →ₗ[ℂ] F) (j : ℕ) (x : E)
    (h : ∀ i : Fin (finrank ℂ E), i.val < j →
      inner ℂ (T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i) x = 0) :
    ‖T x‖^2 ≤ (T.singularValues j)^2 * ‖x‖^2 := by
  let b := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  rw [gram_expansion T x, ← b.sum_sq_norm_inner_right x, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases hi : i.val < j
  · rw [show inner ℂ (b i) x = 0 from h i hi]
    simp
  · apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    exact pow_le_pow_left₀ (T.singularValues_nonneg _) (T.singularValues_antitone (by omega)) 2

theorem restriction_singular_le (T : E →ₗ[ℂ] F) (S : Submodule ℂ E) (j : ℕ) :
    (T.domRestrict S).singularValues j ≤ T.singularValues j := by
  by_cases hj : j < finrank ℂ S
  · have hjE : j < finrank ℂ E := hj.trans_le (Submodule.finrank_le S)
    let L := T.domRestrict S
    let b := L.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
    let a := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
    let v : Fin (j+1) → S := fun i => b (Fin.castLE (by omega) i)
    have hv : Orthonormal ℂ v := b.orthonormal.comp _ (Fin.castLE_injective (by omega))
    let J : (Fin (j+1) → ℂ) →ₗ[ℂ] S := Fintype.linearCombination ℂ v
    let P : E →ₗ[ℂ] (Fin j → ℂ) :=
      LinearMap.pi fun i => (innerSL ℂ (a (Fin.castLE (by omega) i))).toLinearMap
    let K := P.comp (S.subtype.comp J)
    have hK : K.ker ≠ ⊥ := by
      intro hk
      have hh := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp hk)
      simp at hh
    obtain ⟨f, hf, hfne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hK
    let y := J f
    have hy : y ≠ 0 := by
      intro hz
      apply hfne
      ext i
      have hh := hv.inner_right_fintype f i
      rw [← Fintype.linearCombination_apply ℂ v f] at hh
      change inner ℂ (v i) y = f i at hh
      rw [hz,inner_zero_right] at hh
      exact hh.symm
    have hlow : ∀ i : Fin (finrank ℂ S), j < i.val →
        inner ℂ (b i) y = 0 := by
      intro i hi
      change inner ℂ (b i) (J f) = 0
      rw [Fintype.linearCombination_apply]
      rw [inner_sum]
      apply Finset.sum_eq_zero
      intro k _
      rw [inner_smul_right]
      have hne : i ≠ Fin.castLE (by omega : j+1 ≤ finrank ℂ S) k := by
        intro he
        have := congrArg Fin.val he
        simp at this
        omega
      change f k * inner ℂ (b i) (b (Fin.castLE (by omega) k)) = 0
      rw [orthonormal_iff_ite.mp b.orthonormal, if_neg hne, mul_zero]
    have hhigh : ∀ i : Fin (finrank ℂ E), i.val < j →
        inner ℂ (a i) (y : E) = 0 := by
      intro i hi
      let k : Fin j := ⟨i.val,hi⟩
      have hh := congrFun (LinearMap.mem_ker.mp hf) k
      change inner ℂ (a (Fin.castLE (by omega) k)) (y : E) = 0 at hh
      have he : Fin.castLE (by omega : j ≤ finrank ℂ E) k = i := Fin.ext rfl
      simpa only [he] using hh
    have h1 := spectral_floor L j y hlow
    have h2 := spectral_ceiling T j (y : E) hhigh
    change (L.singularValues j)^2 * ‖(y : E)‖^2 ≤ ‖T (y : E)‖^2 at h1
    have hn : 0 < ‖(y : E)‖^2 := by
      exact pow_pos (norm_pos_iff.mpr (by exact_mod_cast hy)) 2
    have hsq := le_of_mul_le_mul_right (h1.trans h2) hn
    exact le_of_sq_le_sq hsq (T.singularValues_nonneg _)
  · rw [(T.domRestrict S).singularValues_of_finrank_le (by omega)]
    exact T.singularValues_nonneg _

theorem restriction_volume_le (T : E →ₗ[ℂ] F) (S : Submodule ℂ E) :
    (T.domRestrict S).normDet ≤ ∏ i ∈ Finset.range (finrank ℂ S), T.singularValues i := by
  rw [LinearMap.normDet_eq_prod_singularValues]
  exact Finset.prod_le_prod (fun i _ => (T.domRestrict S).singularValues_nonneg i)
    (fun i _ => restriction_singular_le T S i)

theorem head_subspace (T : E →ₗ[ℂ] F) (R : ℕ) (hR : 0 < R)
    (hRE : R ≤ finrank ℂ E) :
    ∃ S : Submodule ℂ E, finrank ℂ S = R ∧
      ∀ y : S, (T.singularValues (R-1))^2 * ‖y‖^2 ≤ ‖T y‖^2 := by
  let b := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let v : Fin R → E := fun i => b (Fin.castLE hRE i)
  have hv : Orthonormal ℂ v := b.orthonormal.comp _ (Fin.castLE_injective _)
  let J := Fintype.linearCombination ℂ v
  have hJ : J.ker = ⊥ := by
    apply LinearMap.ker_eq_bot'.mpr
    intro f hf
    ext i
    have hh := hv.inner_right_fintype f i
    rw [← Fintype.linearCombination_apply ℂ v f] at hh
    change inner ℂ (v i) (J f) = f i at hh
    rw [hf,inner_zero_right] at hh
    exact hh.symm
  have hdim := J.finrank_range_add_finrank_ker
  rw [hJ,finrank_bot,add_zero] at hdim
  have hd : finrank ℂ (Fin R → ℂ) = R := by simp
  rw [hd] at hdim
  refine ⟨J.range,hdim,?_⟩
  intro y
  have hy : (y : E) ∈ J.range := y.property
  obtain ⟨f,hf⟩ := LinearMap.mem_range.mp hy
  apply spectral_floor T (R-1) (y : E)
  intro i hi
  rw [← hf]
  rw [Fintype.linearCombination_apply]
  rw [inner_sum]
  apply Finset.sum_eq_zero
  intro k _
  rw [inner_smul_right]
  have hne : i ≠ Fin.castLE hRE k := by
    intro he
    have := congrArg Fin.val he
    simp at this
    omega
  change f k * inner ℂ (b i) (b (Fin.castLE hRE k)) = 0
  rw [orthonormal_iff_ite.mp b.orthonormal,if_neg hne,mul_zero]


theorem head_subspace_volume (T : E →ₗ[ℂ] F) (R : ℕ) (hR : 0 < R)
    (hRE : R ≤ finrank ℂ E) :
    ∃ S : Submodule ℂ E, finrank ℂ S = R ∧
      (T.singularValues (R-1))^R ≤ (T.domRestrict S).normDet := by
  obtain ⟨S,hd,hs⟩ := head_subspace T R hR hRE
  refine ⟨S,hd,?_⟩
  rw [LinearMap.normDet_eq_prod_singularValues, ← hd]
  have hp : (∏ i ∈ Finset.range (finrank ℂ S), T.singularValues (finrank ℂ S-1)) =
      T.singularValues (finrank ℂ S-1) ^ finrank ℂ S := by simp
  rw [← hp]
  apply Finset.prod_le_prod (fun _ _ => T.singularValues_nonneg _)
  intro i hi
  have hi' := Finset.mem_range.mp hi
  let L := T.domRestrict S
  let k : Fin (finrank ℂ S) := ⟨i,hi'⟩
  let x := L.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl k
  have hx : ‖x‖ = 1 := (L.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl).norm_eq_one _
  have hh := hs x
  rw [hx,one_pow,mul_one] at hh
  have he := singularValue_basis_norm L k
  change L.singularValues i = ‖L x‖ at he
  change T.singularValues (finrank ℂ S-1) ≤ L.singularValues i
  rw [hd,he]
  exact le_of_sq_le_sq hh (norm_nonneg _)

/-- Fully unconditional finite-dimensional complex rank propagation from
the one-time singular count and the ordinary contraction premise.
Uses actual norm determinants and Gram min-max, not an assumed exterior bridge. -/
theorem rank_cutoff_via_volume (D : E →ₗ[ℂ] E) (r m t : ℕ) (u : ℝ)
    (hr : 0 < r) (_hm : 0 < m) (hu : 0 < u) (_hu1 : u ≤ 1)
    (hc : ∀ n x, ‖(D^n) x‖ ≤ ‖x‖)
    (hcount : ((Finset.range (finrank ℂ E)).filter
      (fun i => u ≤ (D^m).singularValues i)).card ≤ r) :
    (D^t).singularValues (2*r-1) ≤ Real.sqrt (u^(t/m)) := by
  by_cases hdim : 2*r ≤ finrank ℂ E
  · have hblock : ∀ S : Submodule ℂ E, finrank ℂ S = 2*r →
        ((D^m).domRestrict S).normDet ≤ u^r := by
      intro S hS
      have hh := restriction_volume_le (D^m) S
      rw [hS] at hh
      refine hh.trans (top_product_cutoff _ _ _ (le_of_lt hu) (D^m).singularValues_nonneg
        (contraction_singularValues (D^m) (hc m)) ?_)
      intro i hi
      exact le_of_lt (later_below_threshold (D^m).singularValues r (finrank ℂ E) u hu
        (D^m).singularValues_antitone (fun j hj => (D^m).singularValues_of_finrank_le hj)
        hcount i hi)
    obtain ⟨S,hS,hlo⟩ := head_subspace_volume (D^t) (2*r) (by omega) hdim
    have hh := volume_blocks_bound (D^m) S.subtype (2*r) (t/m) (u^r) hS
      (pow_nonneg (le_of_lt hu) _) hblock
    rw [LinearMap.normDet_subtype,mul_one,← pow_mul] at hh
    have hpow : t = t % m + m*(t/m) := (Nat.mod_add_div t m).symm
    have hvol : ((D^t).domRestrict S).normDet ≤ u^(r*(t/m)) := by
      have he : D^t = (D^(t%m))*((D^m)^(t/m)) := by
        rw [← pow_mul, ← pow_add, ← hpow]
      rw [he]
      change ((D^(t%m)) ∘ₗ (((D^m)^(t/m)) ∘ₗ S.subtype)).normDet ≤ _
      apply (contraction_comp_normDet _ _ (hc _)).trans
      simpa only [pow_mul] using hh
    exact even_root_cutoff _ _ _ _ hr ((D^t).singularValues_nonneg _) (le_of_lt hu) (hlo.trans hvol)
  · rw [(D^t).singularValues_of_finrank_le (by omega)]
    exact Real.sqrt_nonneg _

omit [FiniteDimensional ℂ E] in
theorem contraction_powers (D : E →ₗ[ℂ] E)
    (hc : ∀ x, ‖D x‖ ≤ ‖x‖) (n : ℕ) (x : E) : ‖(D^n) x‖ ≤ ‖x‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ']
    change ‖D ((D^n) x)‖ ≤ ‖x‖
    exact (hc _).trans ih

/-- Complete finite count-to-rank and nuclear-tail implication using only an
actual complex finite-dimensional contraction and the one-block count.
The SVD trace-norm identity and the dynamical count itself are external. -/
theorem rank_and_tail_from_contraction (D : E →ₗ[ℂ] E) (r m t : ℕ) (u : ℝ)
    (hr : 0 < r) (hm : 0 < m) (hu : 0 < u) (hu1 : u ≤ 1)
    (hc : ∀ x, ‖D x‖ ≤ ‖x‖)
    (hcount : ((Finset.range (finrank ℂ E)).filter
      (fun i => u ≤ (D^m).singularValues i)).card ≤ r) :
    (D^t).singularValues (2*r-1) ≤ Real.sqrt (u^(t/m)) ∧
    (∑ i ∈ (Finset.range (finrank ℂ E)).filter (fun i => 2*r-1 ≤ i),
      (D^t).singularValues i) ≤ (finrank ℂ E : ℝ)*Real.sqrt (u^(t/m)) := by
  classical
  have hh := rank_cutoff_via_volume D r m t u hr hm hu hu1 (contraction_powers D hc) hcount
  exact ⟨hh,nuclear_tail_bound (D^t).singularValues (2*r) (finrank ℂ E) (by omega) (Real.sqrt (u^(t/m))) (Real.sqrt_nonneg _)
      (D^t).singularValues_antitone hh⟩

end Hilbert

end Bgs.TaperedRank

#print axioms Bgs.TaperedRank.later_below_threshold
#print axioms Bgs.TaperedRank.top_product_cutoff
#print axioms Bgs.TaperedRank.last_factor_power_le
#print axioms Bgs.TaperedRank.all_blocks_bound
#print axioms Bgs.TaperedRank.even_root_cutoff
#print axioms Bgs.TaperedRank.exterior_map_power
#print axioms Bgs.TaperedRank.rank_cutoff_from_exterior
#print axioms Bgs.TaperedRank.nuclear_tail_bound
#print axioms Bgs.TaperedRank.singularValue_basis_norm
#print axioms Bgs.TaperedRank.contraction_singularValues
#print axioms Bgs.TaperedRank.contraction_normDet_le_one
#print axioms Bgs.TaperedRank.volume_comp_bound
#print axioms Bgs.TaperedRank.contraction_comp_normDet
#print axioms Bgs.TaperedRank.volume_blocks_bound
#print axioms Bgs.TaperedRank.rank_cutoff_actual
#print axioms Bgs.TaperedRank.contraction_normDet_cutoff
#print axioms Bgs.TaperedRank.gram_expansion
#print axioms Bgs.TaperedRank.spectral_floor
#print axioms Bgs.TaperedRank.spectral_ceiling
#print axioms Bgs.TaperedRank.restriction_singular_le
#print axioms Bgs.TaperedRank.restriction_volume_le
#print axioms Bgs.TaperedRank.head_subspace
#print axioms Bgs.TaperedRank.head_subspace_volume
#print axioms Bgs.TaperedRank.rank_cutoff_via_volume
#print axioms Bgs.TaperedRank.contraction_powers
#print axioms Bgs.TaperedRank.rank_and_tail_from_contraction
