import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.InnerProductSpace.NormDet
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Candidate finite complex Hilbert-space constituents of TRACE1857/1859.
This source is not declared Lean-checked until the pinned build is replayed. -/
namespace Bgs.HarmonicObservation
open Module InnerProductSpace
open scoped BigOperators

section Word
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

theorem adjoint_contraction (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖) :
    ∀ x, ‖D.adjoint x‖≤‖x‖ := by
  let := FiniteDimensional.complete ℂ E
  have hh : ‖D.toContinuousLinearMap‖ ≤ 1 :=
    ContinuousLinearMap.opNorm_le_bound _ zero_le_one (by simpa using hD)
  intro x
  have h := D.adjoint.toContinuousLinearMap.le_opNorm x
  rw [LinearMap.adjoint_toContinuousLinearMap,ContinuousLinearMap.adjoint.norm_map] at h
  exact h.trans (by simpa using mul_le_mul_of_nonneg_right hh (norm_nonneg x))

/-- The actual adjoint round-trip defect is controlled by one-step norm loss,
not by assuming (or constructing) an inverse of the native map. -/
theorem roundtrip_defect (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖) (x : E) :
    ‖x-D.adjoint (D x)‖^2 ≤ ‖x‖^2-‖D x‖^2 := by
  have hp := adjoint_contraction D hD (D x)
  have he : (inner ℂ x (D.adjoint (D x))).re = ‖D x‖^2 := by
    rw [D.adjoint_inner_right,inner_self_eq_norm_sq_to_K]
    norm_cast
  have hh : ‖x-D.adjoint (D x)‖^2 = ‖x‖^2-2*(inner ℂ x (D.adjoint (D x))).re+‖D.adjoint (D x)‖^2 := by rw [@norm_sub_sq ℂ]; rfl
  rw [he] at hh
  have hq := pow_le_pow_left₀ (norm_nonneg _) hp 2
  nlinarith

theorem backward_step (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖)
    (x y : E) (h : D x = y) (e : ℝ) (he : 0≤e)
    (hdrop : ‖x‖^2-‖y‖^2≤e^2) :
    ‖D.adjoint y-x‖≤e := by
  have hh := roundtrip_defect D hD x
  rw [h,norm_sub_rev] at hh
  nlinarith [norm_nonneg (D.adjoint y-x)]

def signedStep (b : Bool) : ℤ := if b then 1 else -1

def displacement : List Bool → ℤ
  | [] => 0
  | b::w => signedStep b+displacement w

noncomputable def letter (D : E →ₗ[ℂ] E) (b : Bool) : E →ₗ[ℂ] E :=
  if b then D else D.adjoint

noncomputable def evaluateWord (D : E →ₗ[ℂ] E) : List Bool → E →ₗ[ℂ] E
  | [] => 1
  | b::w => (letter D b)*evaluateWord D w

theorem displacement_bounds (w : List Bool) :
    -(w.length:ℤ) ≤ displacement w ∧ displacement w ≤ (w.length:ℤ) := by
  induction w with
  | nil => simp [displacement]
  | cons b w ih =>
    cases b <;> simp [displacement,signedStep] <;> omega

theorem letter_contraction (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖) (b : Bool) (x : E) :
    ‖letter D b x‖≤‖x‖ := by
  cases b <;> simp [letter,hD,adjoint_contraction D hD]

/-- Every mixed word of length at most p tracks the same guarded orbit.
There is no count of words in the bound. Rightmost letters act first. -/
theorem word_tracking (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖)
    (Y : ℤ → E) (p : ℕ) (e : ℝ) (he : 0≤e)
    (hf : ∀ t : ℤ, -(p:ℤ)≤t → t<(p:ℤ) → D (Y t)=Y (t+1))
    (hb : ∀ t : ℤ, -(p:ℤ)<t → t≤(p:ℤ) → ‖D.adjoint (Y t)-Y (t-1)‖≤e)
    (w : List Bool) (hw : w.length≤p) :
    ‖evaluateWord D w (Y 0)-Y (displacement w)‖≤(w.length:ℝ)*e := by
  induction w with
  | nil => simp [evaluateWord,displacement]
  | cons b w ih =>
    simp only [List.length_cons] at hw
    let t := displacement w
    have ht := displacement_bounds w
    have htlo : -(p:ℤ)<t := by dsimp [t]; omega
    have hthi : t<(p:ℤ) := by dsimp [t]; omega
    have hstep : ‖letter D b (Y t)-Y (signedStep b+t)‖≤e := by
      cases b
      · simpa [letter,signedStep,sub_eq_add_neg,add_comm] using hb t htlo hthi.le
      · rw [letter,if_pos rfl,signedStep,if_pos rfl,add_comm]
        rw [hf t htlo.le hthi,sub_self,norm_zero]
        exact he
    have hprop := letter_contraction D hD b (evaluateWord D w (Y 0)-Y t)
    rw [map_sub] at hprop
    have hh := ih (by omega)
    change ‖evaluateWord D w (Y 0)-Y t‖≤_ at hh
    change ‖letter D b (evaluateWord D w (Y 0))-Y (signedStep b+t)‖≤_
    have heq : letter D b (evaluateWord D w (Y 0))-Y (signedStep b+t) =
      (letter D b (evaluateWord D w (Y 0))-letter D b (Y t))+
      (letter D b (Y t)-Y (signedStep b+t)) := by abel
    rw [heq]
    exact (norm_add_le _ _).trans (by simp only [List.length_cons,Nat.cast_succ]; linarith)

theorem equal_displacement_words (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖)
    (Y : ℤ → E) (p : ℕ) (e : ℝ) (he : 0≤e)
    (hf : ∀ t : ℤ, -(p:ℤ)≤t → t<(p:ℤ) → D (Y t)=Y (t+1))
    (hb : ∀ t : ℤ, -(p:ℤ)<t → t≤(p:ℤ) → ‖D.adjoint (Y t)-Y (t-1)‖≤e)
    (w v : List Bool) (hw : w.length≤p) (hv : v.length≤p)
    (hdisp : displacement w=displacement v) :
    ‖evaluateWord D w (Y 0)-evaluateWord D v (Y 0)‖≤2*p*e := by
  have h₁ := word_tracking D hD Y p e he hf hb w hw
  have h₂ := word_tracking D hD Y p e he hf hb v hv
  rw [← hdisp] at h₂
  rw [show evaluateWord D w (Y 0)-evaluateWord D v (Y 0) =
      (evaluateWord D w (Y 0)-Y (displacement w))-
      (evaluateWord D v (Y 0)-Y (displacement w)) by abel]
  have h₃ : (w.length:ℝ)≤p := by exact_mod_cast hw
  have h₄ : (v.length:ℝ)≤p := by exact_mod_cast hv
  exact (norm_sub_le _ _).trans (by nlinarith [mul_le_mul_of_nonneg_right h₃ he,mul_le_mul_of_nonneg_right h₄ he])

/-- Buffer dynamics with only true forward shift and small norm loss:
derive the backward step, then control all equal-displacement words on
the same entire input space in the pointwise operator-norm sense. -/
theorem guarded_word_operator (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖)
    {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℂ F]
    (Y : ℤ → F →ₗ[ℂ] E) (p : ℕ) (e : ℝ) (he : 0≤e)
    (hf : ∀ t : ℤ, -(p:ℤ)≤t → t<(p:ℤ) → D.comp (Y t)=Y (t+1))
    (hdrop : ∀ t : ℤ, -(p:ℤ)≤t → t<(p:ℤ) → ∀ x,
      ‖Y t x‖^2-‖Y (t+1) x‖^2≤e^2*‖x‖^2)
    (w v : List Bool) (hw : w.length≤p) (hv : v.length≤p)
    (hdisp : displacement w=displacement v) (x : F) :
    ‖evaluateWord D w (Y 0 x)-evaluateWord D v (Y 0 x)‖≤2*p*e*‖x‖ := by
  have hf' : ∀ t : ℤ, -(p:ℤ)≤t → t<(p:ℤ) → D (Y t x)=Y (t+1) x := by
    intro t ht1 ht2
    exact LinearMap.congr_fun (hf t ht1 ht2) x
  have hb' : ∀ t : ℤ, -(p:ℤ)<t → t≤(p:ℤ) →
      ‖D.adjoint (Y t x)-Y (t-1) x‖≤e*‖x‖ := by
    intro t ht1 ht2
    have hh := hf' (t-1) (by omega) (by omega)
    rw [show t-1+1=t by omega] at hh
    have hd := hdrop (t-1) (by omega) (by omega) x
    rw [show t-1+1=t by omega] at hd
    exact backward_step D hD _ _ hh _ (mul_nonneg he (norm_nonneg x))
      (by rw [mul_pow]; exact hd)
  simpa [mul_assoc] using equal_displacement_words D hD (fun t => Y t x) p (e*‖x‖)
    (mul_nonneg he (norm_nonneg x)) hf' hb' w v hw hv hdisp

/-- On one guarded clock family, word propagation preserves the norm of
the input up to the single word tracking error plus the clock distortion. -/
theorem guarded_word_near_norm (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖)
    (Y : ℤ → E) (p : ℕ) (e r : ℝ) (he : 0≤e) (_hr : 0≤r)
    (hf : ∀ t : ℤ, -(p:ℤ)≤t → t<(p:ℤ) → D (Y t)=Y (t+1))
    (hb : ∀ t : ℤ, -(p:ℤ)<t → t≤(p:ℤ) → ‖D.adjoint (Y t)-Y (t-1)‖≤e)
    (hclock : ∀ t : ℤ, -(p:ℤ)≤t → t≤(p:ℤ) → |‖Y t‖-‖Y 0‖|≤r)
    (w : List Bool) (hw : w.length≤p) :
    |‖evaluateWord D w (Y 0)‖-‖Y 0‖|≤p*e+r := by
  let t := displacement w
  have ht := displacement_bounds w
  have ht1 : -(p:ℤ)≤t := by dsimp [t]; omega
  have ht2 : t≤(p:ℤ) := by dsimp [t]; omega
  have htrack := word_tracking D hD Y p e he hf hb w hw
  change ‖evaluateWord D w (Y 0)-Y t‖≤_ at htrack
  have hnorm : |‖evaluateWord D w (Y 0)‖-‖Y t‖|≤(w.length:ℝ)*e :=
    (abs_norm_sub_norm_le _ _).trans htrack
  have hlen : (w.length:ℝ)≤p := by exact_mod_cast hw
  have hbound := mul_le_mul_of_nonneg_right hlen he
  rw [show ‖evaluateWord D w (Y 0)‖-‖Y 0‖ =
      (‖evaluateWord D w (Y 0)‖-‖Y t‖)+(‖Y t‖-‖Y 0‖) by ring]
  exact (abs_add_le _ _).trans (by linarith [hclock t ht1 ht2])

end Word

section Compression
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

private theorem outgoing_gram_helper (Z A : E →ₗ[ℂ] F) (B : E →ₗ[ℂ] E)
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

/-- The true Schwarz gap of a spatial compression is the outgoing energy,
so exact mixed target moments would force an invariant copy. -/
theorem compression_schwarz_gap (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (hZ : Z.adjoint.comp Z=1) (B : E →ₗ[ℂ] E)
    (hB : Z.adjoint.comp (D.comp Z)=B) :
    (D.comp Z).adjoint.comp (D.comp Z)-B.adjoint*B =
      (D.comp Z-Z.comp B).adjoint.comp (D.comp Z-Z.comp B) :=
  (outgoing_gram_helper Z (D.comp Z) B hZ hB).symm

theorem equality_forces_invariance (D : F →ₗ[ℂ] F) (Z : E →ₗ[ℂ] F)
    (hZ : Z.adjoint.comp Z=1) (B : E →ₗ[ℂ] E)
    (hB : Z.adjoint.comp (D.comp Z)=B)
    (hMix : (D.comp Z).adjoint.comp (D.comp Z)=B.adjoint*B) :
    D.comp Z=Z.comp B := by
  have hh := compression_schwarz_gap D Z hZ B hB
  rw [hMix,sub_self] at hh
  have hz : D.comp Z-Z.comp B=0 := by
    have h := LinearMap.ker_adjoint_comp_self (D.comp Z-Z.comp B)
    rw [← hh,LinearMap.ker_zero] at h
    exact LinearMap.ker_eq_top.mp h.symm
  exact sub_eq_zero.mp hz

end Compression

section Observation
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

omit [FiniteDimensional ℂ E] in
theorem contraction_powers (D : E →ₗ[ℂ] E)
    (hD : ∀ x, ‖D x‖≤‖x‖) (n : ℕ) (x : E) :
    ‖(D^n) x‖≤‖x‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ',Module.End.mul_apply]
    exact (hD _).trans ih

omit [FiniteDimensional ℂ E] in
theorem defect_inner_telescope (D K : E →ₗ[ℂ] E)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n : ℕ) (x y : E) :
    ∑ j ∈ Finset.range n, inner ℂ (K ((D^j) x)) (K ((D^j) y)) =
      inner ℂ x y-inner ℂ ((D^n) x) ((D^n) y) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih,hK,pow_succ',Module.End.mul_apply,Module.End.mul_apply]
    abel

omit [FiniteDimensional ℂ E] in
theorem observation_energy (D K : E →ₗ[ℂ] E)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n : ℕ) (x : E) :
    ∑ j ∈ Finset.range n, ‖K ((D^j) x)‖^2 = ‖x‖^2-‖(D^n) x‖^2 := by
  have hh := defect_inner_telescope D K hK n x x
  simp only [inner_self_eq_norm_sq_to_K] at hh
  exact_mod_cast hh

omit [FiniteDimensional ℂ E] in
theorem observation_energy_segment (D K : E →ₗ[ℂ] E)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n s : ℕ) (x : E) :
    ∑ j ∈ Finset.range s, ‖K ((D^(n+j)) x)‖^2 =
      ‖(D^n) x‖^2-‖(D^(n+s)) x‖^2 := by
  have h := observation_energy D K hK s ((D^n) x)
  simp_rw [← Module.End.mul_apply,← pow_add,add_comm _ n] at h
  exact h

omit [FiniteDimensional ℂ E] in
theorem finite_correlation_cauchy {ι : Type*} [Fintype ι] (u v : ι → E) :
    ‖∑ j, inner ℂ (u j) (v j)‖^2 ≤
       (∑ j, ‖u j‖^2)*(∑ j, ‖v j‖^2) := by
  have h₁ := norm_sum_le Finset.univ (fun j => inner ℂ (u j) (v j))
  have h₂ : (∑ j, ‖inner ℂ (u j) (v j)‖)≤∑ j, ‖u j‖*‖v j‖ :=
    Finset.sum_le_sum (fun j _ => norm_inner_le_norm (u j) (v j))
  have h₃ := pow_le_pow_left₀ (norm_nonneg _) (h₁.trans h₂) 2
  exact h₃.trans (Finset.sum_mul_sq_le_sq_mul_sq _ _ _)

omit [FiniteDimensional ℂ E] in
theorem observation_offset_identity (D K : E →ₗ[ℂ] E)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n s : ℕ) (x : E) :
    inner ℂ x ((D^s) x) =
      (∑ j ∈ Finset.range n, inner ℂ (K ((D^j) x)) (K ((D^(j+s)) x)))+
        inner ℂ ((D^n) x) ((D^(n+s)) x) := by
  have h := defect_inner_telescope D K hK n x ((D^s) x)
  simp_rw [← Module.End.mul_apply,← pow_add] at h
  exact (eq_sub_iff_add_eq.mp h).symm

omit [FiniteDimensional ℂ E] in
/-- Missing coefficient at and beyond cutoff has an all-lag bound,
using terminal survival and contraction on the full raw orbit. -/
theorem late_moment_bound (D : E →ₗ[ℂ] E) (hD : ∀ x, ‖D x‖≤‖x‖)
    (n s : ℕ) (hs : n≤s) (x : E) (e : ℝ) (hx : ‖x‖=1)
    (hterm : ‖(D^n) x‖≤e) :
    ‖inner ℂ x ((D^s) x)‖≤e := by
  rw [← Nat.sub_add_cancel hs,pow_add,Module.End.mul_apply]
  have hh : ‖inner ℂ x ((D^(s-n)) ((D^n) x))‖ ≤ ‖x‖*‖(D^(s-n)) ((D^n) x)‖ := norm_inner_le_norm _ _
  rw [hx,one_mul] at hh
  exact hh.trans ((contraction_powers D hD _ _).trans hterm)

/-- Independent finite normalization bound for an actual truncated
correlation a: with mass B and |a|≤B, renormalizing costs at most 1−B. -/
theorem normalize_correlation (a : ℂ) (B : ℝ) (hB : 0 < B) (h1 : B≤1)
    (ha : ‖a‖≤B) : ‖a/(B:ℂ)-a‖≤1-B := by
  have he : a/(B:ℂ)-a=((1-B:ℝ):ℂ)*(a/(B:ℂ)) := by
    push_cast
    field_simp [show (B:ℂ) ≠ 0 by exact_mod_cast hB.ne']
  rw [he,norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sub_nonneg.mpr h1)]
  have hh : ‖a/(B:ℂ)‖≤1 := by
    rw [norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hB]
    exact (div_le_iff₀ hB).2 (by simpa using ha)
  simpa using mul_le_mul_of_nonneg_left hh (sub_nonneg.mpr h1)

omit [FiniteDimensional ℂ E] in
theorem finite_correlation_cauchy_range (u v : ℕ → E) (s : ℕ) :
    ‖∑ j ∈ Finset.range s, inner ℂ (u j) (v j)‖^2 ≤
      (∑ j ∈ Finset.range s, ‖u j‖^2)*(∑ j ∈ Finset.range s, ‖v j‖^2) := by
  have h₁ := norm_sum_le (Finset.range s) (fun j => inner ℂ (u j) (v j))
  have h₂ : (∑ j ∈ Finset.range s, ‖inner ℂ (u j) (v j)‖)≤
      ∑ j ∈ Finset.range s, ‖u j‖*‖v j‖ :=
    Finset.sum_le_sum (fun j _ => norm_inner_le_norm (u j) (v j))
  have h₃ := pow_le_pow_left₀ (norm_nonneg _) (h₁.trans h₂) 2
  exact h₃.trans (Finset.sum_mul_sq_le_sq_mul_sq _ _ _)

omit [FiniteDimensional ℂ E] in
/-- Finite correlation tail bound with the actual two energy budgets.
A tail of any length costs no length multiplier. -/
theorem finite_tail_bound (u v : ℕ → E) (s : ℕ) (e : ℝ) (he : 0≤e)
    (hu : (∑ j ∈ Finset.range s, ‖u j‖^2)≤1)
    (hv : (∑ j ∈ Finset.range s, ‖v j‖^2)≤e^2) :
    ‖∑ j ∈ Finset.range s, inner ℂ (u j) (v j)‖ ≤ e := by
  have h := finite_correlation_cauchy_range u v s
  have hnon : 0 ≤ ∑ j ∈ Finset.range s, ‖v j‖^2 := by positivity
  have h₂ := mul_le_mul_of_nonneg_right hu hnon
  nlinarith [norm_nonneg (∑ j ∈ Finset.range s, inner ℂ (u j) (v j))]

/-- Collect the genuine finite truncation errors: the scalar coefficient
normalization is derived, not an assumed target bound. -/
theorem normalized_observation_bound (moment a tail terminal : ℂ) (B e : ℝ)
    (_he : 0≤e) (hB : 0<B) (hB1 : B≤1) (hBmass : 1-B≤e^2)
    (ha : ‖a‖≤B) (ht : ‖tail‖≤e) (hend : ‖terminal‖≤e^2)
    (hm : moment=a+tail+terminal) :
    ‖moment-a/(B:ℂ)‖≤e+2*e^2 := by
  have hn := normalize_correlation a B hB hB1 ha
  have heq : moment-a/(B:ℂ)=(a-a/(B:ℂ))+tail+terminal := by rw [hm]; abel
  rw [heq]
  have h₁ := norm_add_le (a-a/(B:ℂ)+tail) terminal
  have h₂ := norm_add_le (a-a/(B:ℂ)) tail
  rw [norm_sub_rev] at h₂
  linarith

/-- Every shifted finite energy segment lying inside the prefix is
controlled by the whole prefix, with no count factor. -/
theorem shifted_energy_le (f : ℕ → ℝ) (hf : ∀ j, 0≤f j)
    (a b n : ℕ) (h : a+b≤n) :
    (∑ j ∈ Finset.range b, f (a+j))≤∑ j ∈ Finset.range n, f j := by
  calc
    _ ≤ (∑ j ∈ Finset.range a, f j)+(∑ j ∈ Finset.range b, f (a+j)) :=
      le_add_of_nonneg_left (Finset.sum_nonneg (fun j _ => hf j))
    _ = ∑ j ∈ Finset.range (a+b), f j := by rw [Finset.sum_range_add]
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono h) (fun j _ _ => hf j)

omit [FiniteDimensional ℂ E] in
theorem finite_correlation_budget (Y : ℕ → E) (n s : ℕ) (hs : s≤n)
    (B : ℝ) (hB : 0≤B) (henergy : (∑ j ∈ Finset.range n, ‖Y j‖^2)≤B) :
    ‖∑ j ∈ Finset.range (n-s), inner ℂ (Y j) (Y (j+s))‖≤B := by
  have hleft := (shifted_energy_le (fun j => ‖Y j‖^2) (fun j => sq_nonneg _) 0 (n-s) n
    (by omega)).trans henergy
  simp only [zero_add] at hleft
  have hright := (shifted_energy_le (fun j => ‖Y j‖^2) (fun j => sq_nonneg _) s (n-s) n
    (by omega)).trans henergy
  have hright' : (∑ j ∈ Finset.range (n-s), ‖Y (j+s)‖^2)≤B := by
    simpa [add_comm] using hright
  have h := finite_correlation_cauchy_range Y (fun j => Y (j+s)) (n-s)
  have hprod := mul_le_mul hleft hright' (by positivity :
    0≤∑ j ∈ Finset.range (n-s), ‖Y (j+s)‖^2) hB
  have hsq := h.trans hprod
  nlinarith [norm_nonneg (∑ j ∈ Finset.range (n-s), inner ℂ (Y j) (Y (j+s)))]

/-- The actual observation prefix coefficient is an autocorrelation of
the true defective orbit, with the normalization given by the exact energy. -/
noncomputable def observationCoefficient (D K : E →ₗ[ℂ] E) (n s : ℕ) (x : E) : ℂ :=
    (∑ j ∈ Finset.range (n-s), inner ℂ (K ((D^j) x)) (K ((D^(j+s)) x))) /
      ((1-‖(D^n) x‖^2:ℝ):ℂ)

omit [FiniteDimensional ℂ E] in
theorem observation_coefficient_late_zero (D K : E →ₗ[ℂ] E) (n s : ℕ) (x : E) (hs : n≤s) :
    observationCoefficient D K n s x=0 := by simp [observationCoefficient,Nat.sub_eq_zero_of_le hs]

omit [FiniteDimensional ℂ E] in
theorem observation_coefficient_zero_one (D K : E →ₗ[ℂ] E)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n : ℕ) (x : E) (hx : ‖x‖=1) (ht : ‖(D^n) x‖<1) :
    observationCoefficient D K n 0 x=1 := by
  have h := observation_offset_identity D K hK n 0 x
  simp only [pow_zero,Module.End.one_apply,add_zero,inner_self_eq_norm_sq_to_K,hx] at h
  have ha : (∑ j ∈ Finset.range n, inner ℂ (K ((D^j) x)) (K ((D^j) x))) =
      ((1-‖(D^n) x‖^2:ℝ):ℂ) := by
    push_cast
    simpa using (eq_sub_of_add_eq h.symm)
  simp only [observationCoefficient,Nat.sub_zero,add_zero,ha]
  have hn : (1-‖(D^n) x‖^2:ℝ) ≠ 0 := by nlinarith [norm_nonneg ((D^n) x)]
  exact div_self (by exact_mod_cast hn)

omit [FiniteDimensional ℂ E] in
/-- Full finite early-lag observation estimate, deriving all tail/mass
hypotheses from the actual contraction orbit and its true terminal error. -/
theorem all_lag_observation_early (D K : E →ₗ[ℂ] E)
    (hD : ∀ x, ‖D x‖≤‖x‖)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n s : ℕ) (hs : s≤n) (x : E) (hx : ‖x‖=1) (e : ℝ) (he : 0≤e) (he1 : e<1)
    (hterm : ‖(D^n) x‖≤e) :
    ‖inner ℂ x ((D^s) x)-observationCoefficient D K n s x‖≤e+2*e^2 := by
  let Y : ℕ → E := fun j => K ((D^j) x)
  let B : ℝ := 1-‖(D^n) x‖^2
  let a : ℂ := ∑ j ∈ Finset.range (n-s), inner ℂ (Y j) (Y (j+s))
  let tail : ℂ := ∑ j ∈ Finset.range s, inner ℂ (Y (n-s+j)) (Y (n+j))
  let terminal : ℂ := inner ℂ ((D^n) x) ((D^(n+s)) x)
  have hmass : (∑ j ∈ Finset.range n, ‖Y j‖^2)=B := by
    simpa [Y,B,hx] using observation_energy D K hK n x
  have hterm2 := pow_le_pow_left₀ (norm_nonneg _) hterm 2
  have hB : 0<B := by dsimp [B]; nlinarith [norm_nonneg ((D^n) x)]
  have hB1 : B≤1 := by dsimp [B]; nlinarith
  have hBmass : 1-B≤e^2 := by dsimp [B]; linarith
  have ha : ‖a‖≤B := finite_correlation_budget Y n s hs B hB.le hmass.le
  have htleft : (∑ j ∈ Finset.range s, ‖Y (n-s+j)‖^2)≤1 :=
    (shifted_energy_le (fun j => ‖Y j‖^2) (fun j => sq_nonneg _) (n-s) s n
      (by omega)).trans (hmass.le.trans hB1)
  have htright : (∑ j ∈ Finset.range s, ‖Y (n+j)‖^2)≤e^2 := by
    change (∑ j ∈ Finset.range s, ‖K ((D^(n+j)) x)‖^2)≤_
    rw [observation_energy_segment D K hK]
    nlinarith [sq_nonneg ‖(D^(n+s)) x‖]
  have ht : ‖tail‖≤e := finite_tail_bound (fun j => Y (n-s+j)) (fun j => Y (n+j)) s e he htleft htright
  have hlate : ‖(D^(n+s)) x‖≤e := by
    rw [Nat.add_comm n s,pow_add,Module.End.mul_apply]
    exact (contraction_powers D hD s _).trans hterm
  have hend : ‖terminal‖≤e^2 := by
    exact (norm_inner_le_norm _ _).trans (by
      simpa [pow_two] using mul_le_mul hterm hlate (norm_nonneg _) he)
  have hsplit : (∑ j ∈ Finset.range n, inner ℂ (Y j) (Y (j+s))) = a+tail := by
    calc
      _ = ∑ j ∈ Finset.range ((n-s)+s), inner ℂ (Y j) (Y (j+s)) := by rw [Nat.sub_add_cancel hs]
      _ = (∑ j ∈ Finset.range (n-s), inner ℂ (Y j) (Y (j+s)))+
          (∑ j ∈ Finset.range s, inner ℂ (Y (n-s+j)) (Y (n-s+j+s))) := by
        rw [Finset.sum_range_add]
      _ = a+tail := by
        unfold a tail
        apply congrArg ((∑ j ∈ Finset.range (n-s), inner ℂ (Y j) (Y (j+s))) + ·)
        apply Finset.sum_congr rfl
        intro j _
        rw [show n-s+j+s=n+j by omega]
  have hm := observation_offset_identity D K hK n s x
  change inner ℂ x ((D^s) x)=(∑ j ∈ Finset.range n, inner ℂ (Y j) (Y (j+s)))+terminal at hm
  rw [hsplit] at hm
  change ‖inner ℂ x ((D^s) x)-a/(B:ℂ)‖≤_
  exact normalized_observation_bound _ a tail terminal B e he hB hB1 hBmass ha ht hend hm

omit [FiniteDimensional ℂ E] in
/-- One true finite observation coefficient sequence controls *all*
positive lags uniformly, even beyond the finite prefix length. -/
theorem all_lag_observation (D K : E →ₗ[ℂ] E)
    (hD : ∀ x, ‖D x‖≤‖x‖)
    (hK : ∀ x y, inner ℂ (K x) (K y)=inner ℂ x y-inner ℂ (D x) (D y))
    (n : ℕ) (x : E) (hx : ‖x‖=1) (e : ℝ) (he : 0≤e) (he1 : e<1)
    (hterm : ‖(D^n) x‖≤e) :
    ∀ s : ℕ, ‖inner ℂ x ((D^s) x)-observationCoefficient D K n s x‖≤e+2*e^2 := by
  intro s
  by_cases hs : s≤n
  · exact all_lag_observation_early D K hD hK n s hs x hx e he he1 hterm
  · rw [observation_coefficient_late_zero D K n s x (by omega),sub_zero]
    exact (late_moment_bound D hD n s (by omega) x e hx hterm).trans (by nlinarith)

omit [FiniteDimensional ℂ E] in
/-- The actual norm-square polynomial expansion uses all ordered coefficient
pairs and is manifestly positive on every unit phase. -/
theorem observation_poly_expand (Y : ℕ → E) (n : ℕ) (z : ℂ) :
    ((‖∑ j ∈ Finset.range n, z^j • Y j‖^2:ℝ):ℂ) =
      ∑ i ∈ Finset.range n, ∑ j ∈ Finset.range n,
        star (z^i) * z^j * inner ℂ (Y i) (Y j) := by
  rw [show ((‖∑ j ∈ Finset.range n, z^j • Y j‖^2:ℝ):ℂ) =
      inner ℂ (∑ j ∈ Finset.range n, z^j • Y j) (∑ j ∈ Finset.range n, z^j • Y j) by
        rw [inner_self_eq_norm_sq_to_K]; norm_cast]
  rw [sum_inner]
  apply Finset.sum_congr rfl
  intro i _
  rw [inner_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [inner_smul_left,inner_smul_right]
  change star (z^i) * (z^j * inner ℂ (Y i) (Y j)) = _
  ring

end Observation
end Bgs.HarmonicObservation

#print axioms Bgs.HarmonicObservation.adjoint_contraction
#print axioms Bgs.HarmonicObservation.roundtrip_defect
#print axioms Bgs.HarmonicObservation.backward_step
#print axioms Bgs.HarmonicObservation.displacement_bounds
#print axioms Bgs.HarmonicObservation.letter_contraction
#print axioms Bgs.HarmonicObservation.word_tracking
#print axioms Bgs.HarmonicObservation.equal_displacement_words
#print axioms Bgs.HarmonicObservation.guarded_word_operator
#print axioms Bgs.HarmonicObservation.guarded_word_near_norm
#print axioms Bgs.HarmonicObservation.compression_schwarz_gap
#print axioms Bgs.HarmonicObservation.equality_forces_invariance
#print axioms Bgs.HarmonicObservation.contraction_powers
#print axioms Bgs.HarmonicObservation.defect_inner_telescope
#print axioms Bgs.HarmonicObservation.observation_energy
#print axioms Bgs.HarmonicObservation.observation_energy_segment
#print axioms Bgs.HarmonicObservation.finite_correlation_cauchy
#print axioms Bgs.HarmonicObservation.observation_offset_identity
#print axioms Bgs.HarmonicObservation.late_moment_bound
#print axioms Bgs.HarmonicObservation.normalize_correlation
#print axioms Bgs.HarmonicObservation.finite_correlation_cauchy_range
#print axioms Bgs.HarmonicObservation.finite_tail_bound
#print axioms Bgs.HarmonicObservation.normalized_observation_bound
#print axioms Bgs.HarmonicObservation.shifted_energy_le
#print axioms Bgs.HarmonicObservation.finite_correlation_budget
#print axioms Bgs.HarmonicObservation.observation_coefficient_late_zero
#print axioms Bgs.HarmonicObservation.observation_coefficient_zero_one
#print axioms Bgs.HarmonicObservation.all_lag_observation_early
#print axioms Bgs.HarmonicObservation.all_lag_observation
#print axioms Bgs.HarmonicObservation.observation_poly_expand
