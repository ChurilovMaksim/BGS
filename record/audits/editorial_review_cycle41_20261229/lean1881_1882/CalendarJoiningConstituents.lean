import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! General finite constituents for TRACE1881/1882: actual normalized finite
Plancherel under character orthogonality; common-certificate disjoint group
estimates with a single cutoff error; real p-norm accounting; finite support
and relative-product identities. No native clean-step, continuum Gibbs
disintegration, Hopf ergodicity, Frostman theorem or BGS conclusion. -/
open scoped BigOperators ComplexConjugate
open Finset
namespace Bgs.CalendarJoiningConstituents

/-- Explicit normalized finite character coefficient. -/
noncomputable def fourierCoeff {ι κ : Type*} (K : Finset κ) (χ : ι→κ→ℂ) (F : κ→ℂ) (a : ι) : ℂ :=
  (∑ x ∈ K, F x*conj (χ a x))/(K.card:ℂ)

/-- Exact unnormalized finite Plancherel from true column character orthogonality.
The column cardinal factor is explicit rather than presumed independent of size. -/
theorem unnormalized_plancherel {ι κ : Type*} [DecidableEq κ]
    (A : Finset ι) (K : Finset κ) (χ : ι→κ→ℂ) (F : κ→ℂ)
    (horth : ∀ x ∈ K, ∀ y ∈ K, ∑ a ∈ A, conj (χ a x)*χ a y =
      if x=y then (K.card:ℂ) else 0) :
    ∑ a ∈ A, Complex.normSq (∑ x ∈ K,F x*conj (χ a x)) =
      (K.card:ℝ)*∑ x ∈ K, Complex.normSq (F x) := by
  let T := fun a : ι => ∑ x ∈ K,F x*conj (χ a x)
  have hrow : ∀ a : ι, T a*conj (T a) =
      ∑ x ∈ K,∑ y ∈ K,F x*conj (F y)*(conj (χ a x)*χ a y) := by
    intro a
    unfold T
    rw [map_sum]
    simp only [map_mul,starRingEnd_apply,star_star]
    rw [sum_mul_sum]
    apply sum_congr rfl
    intro x hx
    apply sum_congr rfl
    intro y hy
    ring
  have hsum : (∑ a ∈ A, T a*conj (T a)) =
      ∑ x ∈ K,∑ y ∈ K,F x*conj (F y)*(∑ a ∈ A,conj (χ a x)*χ a y) := by
    simp_rw [hrow]
    rw [sum_comm]
    apply sum_congr rfl
    intro x hx
    rw [sum_comm]
    apply sum_congr rfl
    intro y hy
    rw [mul_sum]
  have hdiag : (∑ x ∈ K,∑ y ∈ K,F x*conj (F y)*(∑ a ∈ A,conj (χ a x)*χ a y)) =
      (K.card:ℂ)*∑ x ∈ K,F x*conj (F x) := by
    rw [mul_sum]
    apply sum_congr rfl
    intro x hx
    calc
      ∑ y ∈ K,F x*conj (F y)*(∑ a ∈ A,conj (χ a x)*χ a y) =
        ∑ y ∈ K, (if x=y then (K.card:ℂ)*(F x*conj (F x)) else 0) := by
          apply sum_congr rfl
          intro y hy
          rw [horth x hx y hy]
          by_cases h : x=y
          · subst y; simp; ring
          · simp [h]
      _ = _ := by rw [sum_ite_eq K x (fun _ => (K.card:ℂ)*(F x*conj (F x))),if_pos hx]
  rw [hdiag] at hsum
  simp_rw [Complex.mul_conj] at hsum
  have hr := congrArg Complex.re hsum
  simp only [Complex.re_sum,Complex.ofReal_re,Complex.mul_re,Complex.natCast_re,
    Complex.natCast_im,zero_mul,sub_zero] at hr
  simpa only [T] using hr

/-- Probability-counting normalized transform: no spurious group-size factor. -/
theorem normalized_plancherel {ι κ : Type*} [DecidableEq κ]
    (A : Finset ι) (K : Finset κ) (χ : ι→κ→ℂ) (F : κ→ℂ) (hK : K.Nonempty)
    (horth : ∀ x ∈ K, ∀ y ∈ K, ∑ a ∈ A, conj (χ a x)*χ a y =
      if x=y then (K.card:ℂ) else 0) :
    ∑ a ∈ A, ‖fourierCoeff K χ F a‖^2 =
      (∑ x ∈ K, ‖F x‖^2)/(K.card:ℝ) := by
  have hk : (K.card:ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hK.card_pos)
  have h := unnormalized_plancherel A K χ F horth
  simp_rw [← Complex.normSq_eq_norm_sq] 
  unfold fourierCoeff
  simp_rw [Complex.normSq_div,Complex.normSq_natCast,← sum_div]
  rw [h]
  field_simp

/-- Uniform pointwise trace budget yields the normalized global coefficient budget. -/
theorem normalized_plancherel_sup {ι κ : Type*} [DecidableEq κ]
    (A : Finset ι) (K : Finset κ) (χ : ι→κ→ℂ) (F : κ→ℂ) (B : ℝ) (hB : 0 ≤ B)
    (hK : K.Nonempty)
    (horth : ∀ x ∈ K, ∀ y ∈ K, ∑ a ∈ A, conj (χ a x)*χ a y =
      if x=y then (K.card:ℂ) else 0)
    (hF : ∀ x ∈ K, ‖F x‖ ≤ B) :
    ∑ a ∈ A, ‖fourierCoeff K χ F a‖^2 ≤ B^2 := by
  rw [normalized_plancherel A K χ F hK horth]
  have hk : 0 < (K.card:ℝ) := by exact_mod_cast hK.card_pos
  apply (div_le_iff₀ hk).mpr
  calc
    ∑ x ∈ K, ‖F x‖^2 ≤ ∑ x ∈ K, B^2 :=
      sum_le_sum (fun x hx => by nlinarith [norm_nonneg (F x),hF x hx])
    _ = _ := by simp [nsmul_eq_mul,mul_comm]

/-- Linearity of the actual normalized transform, retaining exactly one
common original-to-cutoff difference. -/
theorem normalized_difference {ι κ : Type*} (K : Finset κ) (χ : ι→κ→ℂ) (F G : κ→ℂ) (a : ι) :
    fourierCoeff K χ (fun x => F x-G x) a=fourierCoeff K χ F a-fourierCoeff K χ G a := by
  unfold fourierCoeff
  simp_rw [sub_mul,sum_sub_distrib,sub_div]

/-- Exact finite scalar deletion at any nonzero-character row of zero mean. -/
theorem normalized_scalar_zero {ι κ : Type*} (K : Finset κ) (χ : ι→κ→ℂ) (a : ι) (u : ℂ)
    (h : ∑ x ∈ K, χ a x=0) :
    fourierCoeff K χ (fun _ => u) a=0 := by
  unfold fourierCoeff
  rw [← mul_sum,← map_sum,h,map_zero,mul_zero,zero_div]

/-- Lp power embedding with exact cardinality exponent for every 1≤p≤2,
including empty finite sets (their total is zero). -/
theorem finite_lp_power_embedding {ι : Type*} (S : Finset ι) (x : ι→ℝ) (p : ℝ)
    (hp : 1≤p) (hp2 : p≤2) (hx : ∀ i, 0≤x i) :
    ∑ i ∈ S, (x i)^p ≤ (S.card:ℝ)^(1-p/2)*(∑ i ∈ S, (x i)^2)^(p/2) := by
  have hp0 : 0 < p := by linarith
  have hq : 1 ≤ 2/p := (le_div_iff₀ hp0).mpr (by linarith)
  have h := Real.inner_le_weight_mul_Lp_of_nonneg S (p:=2/p) hq (fun _ => (1:ℝ))
    (fun i => (x i)^p) (fun _ => zero_le_one) (fun i => Real.rpow_nonneg (hx i) _)
  simp only [one_mul,sum_const,nsmul_eq_mul,mul_one] at h
  rw [show (2/p)⁻¹=p/2 by field_simp] at h
  simp_rw [← Real.rpow_mul (hx _), show p*(2/p)=2 by field_simp, Real.rpow_two] at h
  exact h

/-- Per-group p-power budget from the true l2 bound; no charge for the number
of labels is paid in the p=2 case. -/
theorem finite_lp_budget {ι : Type*} (S : Finset ι) (x : ι→ℝ) (p B : ℝ)
    (hp : 1≤p) (hp2 : p≤2) (hx : ∀ i, 0≤x i) (hB : 0≤B)
    (hS : ∑ i ∈ S,(x i)^2≤B^2) :
    ∑ i ∈ S,(x i)^p ≤ (S.card:ℝ)^(1-p/2)*B^p := by
  calc
    ∑ i ∈ S,(x i)^p ≤ (S.card:ℝ)^(1-p/2)*(∑ i ∈ S,(x i)^2)^(p/2) :=
      finite_lp_power_embedding S x p hp hp2 hx
    _ ≤ (S.card:ℝ)^(1-p/2)*(B^2)^(p/2) := mul_le_mul_of_nonneg_left
      (Real.rpow_le_rpow (sum_nonneg (fun _ _ => sq_nonneg _)) hS (by linarith))
      (Real.rpow_nonneg (Nat.cast_nonneg _) _)
    _ = _ := by rw [← Real.rpow_two,← Real.rpow_mul hB]; ring_nf

noncomputable def lpNorm {ι : Type*} (S : Finset ι) (x : ι→ℂ) (p : ℝ) : ℝ :=
    (∑ i ∈ S, ‖x i‖^p)^(1/p)

/-- Finite complex Minkowski from positive real-norm Minkowski. -/
theorem finite_lp_minkowski {ι : Type*} (S : Finset ι) (x y : ι→ℂ) (p : ℝ) (hp : 1≤p) :
    lpNorm S (fun i => x i+y i) p ≤ lpNorm S x p+lpNorm S y p := by
  unfold lpNorm
  have h := Real.Lp_add_le_of_nonneg S (f:=fun i => ‖x i‖) (g:=fun i => ‖y i‖) hp
    (fun _ _ => norm_nonneg _) (fun _ _ => norm_nonneg _)
  apply le_trans ?_ h
  apply Real.rpow_le_rpow (sum_nonneg (fun _ _ => Real.rpow_nonneg (norm_nonneg _) _)) ?_ (by positivity)
  exact sum_le_sum (fun i hi => Real.rpow_le_rpow (norm_nonneg _) (norm_add_le _ _) (by linarith))

/-- Exact l2-to-lp finite norm factor, used once for the common unprojected cutoff. -/
theorem lp_from_l2 {ι : Type*} (S : Finset ι) (x : ι→ℂ) (p E : ℝ)
    (hp : 1≤p) (hp2 : p≤2) (hE : 0≤E)
    (h : ∑ i ∈ S,‖x i‖^2≤E^2) :
    lpNorm S x p ≤ (S.card:ℝ)^(1/p-1/2)*E := by
  have hp0 : 0<p := by linarith
  unfold lpNorm
  calc
    (∑ i ∈ S,‖x i‖^p)^(1/p) ≤ ((S.card:ℝ)^(1-p/2)*E^p)^(1/p) :=
      Real.rpow_le_rpow (sum_nonneg (fun _ _ => Real.rpow_nonneg (norm_nonneg _) _))
        (finite_lp_budget S (fun i => ‖x i‖) p E hp hp2 (fun _ => norm_nonneg _) hE h)
        (by positivity)
    _ = _ := by
      rw [Real.mul_rpow (Real.rpow_nonneg (Nat.cast_nonneg _) _) (Real.rpow_nonneg hE _),
        ← Real.rpow_mul (Nat.cast_nonneg _),← Real.rpow_mul hE]
      rw [show p*(1/p)=1 by field_simp,Real.rpow_one,show (1-p/2)*(1/p)=1/p-1/2 by field_simp]

/-- Complete common-certificate finite l^p estimate with a single common
unprojected cutoff error. Each label receives one certificate before estimating. -/
theorem common_calendar_lp {ι κ : Type*} [DecidableEq κ]
    (S : Finset ι) (I : Finset κ) (assign : ι→κ)
    (C D : ι→ℂ) (B : κ→ℝ) (p E : ℝ)
    (hp : 1≤p) (hp2 : p≤2) (hE : 0≤E) (hB : ∀ i∈I,0≤B i)
    (hm : ∀ a∈S,assign a∈I)
    (hgroup : ∀ i∈I, ∑ a ∈ S with assign a=i,‖D a‖^2≤(B i)^2)
    (herror : ∑ a∈S,‖C a-D a‖^2≤E^2) :
    lpNorm S C p ≤ (∑ i ∈ I, ((S.filter (fun a=>assign a=i)).card:ℝ)^(1-p/2)*(B i)^p)^(1/p)
      +(S.card:ℝ)^(1/p-1/2)*E := by
  have hD : lpNorm S D p ≤
      (∑ i ∈ I, ((S.filter (fun a=>assign a=i)).card:ℝ)^(1-p/2)*(B i)^p)^(1/p) := by
    unfold lpNorm
    apply Real.rpow_le_rpow (sum_nonneg (fun _ _ => Real.rpow_nonneg (norm_nonneg _) _)) ?_ (by positivity)
    rw [← sum_fiberwise_of_maps_to hm (fun a => ‖D a‖^p)]
    exact sum_le_sum (fun i hi=>finite_lp_budget (S.filter (fun a=>assign a=i)) (fun a=>‖D a‖) p (B i)
      hp hp2 (fun _=>norm_nonneg _) (hB i hi) (hgroup i hi))
  have he := lp_from_l2 S (fun a => C a-D a) p E hp hp2 hE herror
  have ht := finite_lp_minkowski S D (fun a=>C a-D a) p hp
  have hEq : (fun a=>D a+(C a-D a))=C := by funext a; ring
  rw [hEq] at ht
  linarith

/-- L2 special case for a uniform certificate library, with exact sqrt-cardinality
only on the library (not on the displacement count). -/
theorem common_calendar_uniform_l2 {ι κ : Type*} [DecidableEq κ]
    (S : Finset ι) (I : Finset κ) (assign : ι→κ)
    (C D : ι→ℂ) (B E : ℝ) (hB : 0≤B) (hE : 0≤E)
    (hm : ∀ a∈S,assign a∈I)
    (hgroup : ∀ i∈I,∑ a∈ S with assign a=i,‖D a‖^2≤B^2)
    (herror : ∑ a∈S,‖C a-D a‖^2≤E^2) :
    lpNorm S C 2 ≤ Real.sqrt (I.card:ℝ)*B+E := by
  have ht := common_calendar_lp S I assign C D (fun _=>B) 2 E (by norm_num) (by norm_num)
    hE (fun _ _=>hB) hm hgroup herror
  norm_num [Real.rpow_two,Real.rpow_zero,Real.sqrt_eq_rpow] at ht ⊢
  rw [Real.mul_rpow (Nat.cast_nonneg _) (sq_nonneg B),← Real.rpow_two,← Real.rpow_mul hB] at ht
  norm_num at ht
  exact ht

/-- Every Boolean mask of a prescribed length, with both choices once. -/
def masks : ℕ → List (List Bool)
  | 0 => [[]]
  | n+1 => (masks n).map (fun ys => false::ys) ++ (masks n).map (fun ys=>true::ys)

/-- Selected-coordinate Möbius difference, with zero substitution elsewhere. -/
noncomputable def booleanTerm (f : List ℕ→ℂ) : List ℕ→List Bool→ℂ
  | [],[] => f []
  | _a::xs,false::ys => booleanTerm (fun z=>f (0::z)) xs ys
  | a::xs,true::ys => booleanTerm (fun z=>f (a::z)-f (0::z)) xs ys
  | _,_ => 0

def selectedTotal : List ℕ→List Bool→ℕ
  | _a::xs,false::ys => selectedTotal xs ys
  | a::xs,true::ys => a+selectedTotal xs ys
  | _,_=>0

def selectedCount : List Bool→ℕ
  | []=>0
  | false::xs=>selectedCount xs
  | true::xs=>1+selectedCount xs

/-- Complete exact Boolean Möbius reconstruction, not merely threshold
vanishing for one full selected subset. -/
theorem boolean_reconstruction (f : List ℕ→ℂ) (xs : List ℕ) :
    ((masks xs.length).map (booleanTerm f xs)).sum=f xs := by
  induction xs generalizing f with
  | nil => simp [masks,booleanTerm]
  | cons a xs ih =>
    simp only [List.length_cons,masks,List.map_append,List.sum_append,List.map_map]
    change ((masks xs.length).map (booleanTerm (fun z=>f (0::z)) xs)).sum+
      ((masks xs.length).map (booleanTerm (fun z=>f (a::z)-f (0::z)) xs)).sum=f (a::xs)
    rw [ih,ih]
    ring

/-- Genuine arbitrary-mask support threshold: a Möbius term vanishes below the
total selected length even if the pattern function has no restriction elsewhere. -/
theorem boolean_under_total (f : List ℕ→ℂ) (xs : List ℕ) (ys : List Bool) (T : ℕ)
    (h : ∀ z, z.sum<T → f z=0) (hs : selectedTotal xs ys<T) :
    booleanTerm f xs ys=0 := by
  induction xs generalizing ys f T with
  | nil =>
    cases ys with
    | nil => simpa [booleanTerm] using h [] hs
    | cons b ys => simp [booleanTerm]
  | cons a xs ih =>
    cases ys with
    | nil => simp [booleanTerm]
    | cons b ys =>
      cases b
      · exact ih _ _ _ (fun z hz => h (0::z) (by simpa using hz)) hs
      · have hs' : selectedTotal xs ys<T-a := by
          simp only [selectedTotal] at hs
          omega
        apply ih _ _ (T-a) _ hs'
        intro z hz
        have h1 : (a::z).sum<T := by simp only [List.sum_cons]; omega
        have h2 : (0::z).sum<T := by simp only [List.sum_cons]; omega
        rw [h _ h1,h _ h2,sub_zero]

/-- Exact coefficient norm with one factor two per selected coordinate. -/
theorem boolean_term_norm (f : List ℕ→ℂ) (xs : List ℕ) (ys : List Bool) (M : ℝ)
    (hM : 0≤M) (hf : ∀ z,‖f z‖≤M) :
    ‖booleanTerm f xs ys‖≤(2:ℝ)^(selectedCount ys)*M := by
  induction xs generalizing ys f M with
  | nil =>
    cases ys with
    | nil => simpa [booleanTerm,selectedCount] using hf []
    | cons b ys => simp [booleanTerm]; positivity
  | cons a xs ih =>
    cases ys with
    | nil => simp [booleanTerm,selectedCount,hM]
    | cons b ys =>
      cases b
      · exact ih _ _ _ hM (fun z=>hf (0::z))
      · have hfb : ∀ z, ‖f (a::z)-f (0::z)‖≤2*M := by
          intro z
          linarith [norm_sub_le (f (a::z)) (f (0::z)),hf (a::z),hf (0::z)]
        have h := ih (fun z=>f (a::z)-f (0::z)) ys (2*M) (by positivity) hfb
        simp only [booleanTerm,selectedCount,pow_add,pow_one]
        linarith [h]

/-- A zero-coordinate difference vanishes at any depth; proof uses linearity
of the recursive difference, rather than ignoring missing mask entries. -/
theorem boolean_congr (f g : List ℕ→ℂ) (xs : List ℕ) (ys : List Bool)
    (h : ∀ z,f z=g z) : booleanTerm f xs ys=booleanTerm g xs ys := by simp_rw [funext h]

theorem boolean_zero_function (xs : List ℕ) (ys : List Bool) :
    booleanTerm (fun _=>0) xs ys=0 := by
  induction xs generalizing ys with
  | nil => cases ys <;> rfl
  | cons a xs ih =>
    cases ys with
    | nil => rfl
    | cons b ys => cases b <;> simp [booleanTerm,ih]

theorem boolean_selected_head_zero (f : List ℕ→ℂ) (xs : List ℕ) (ys : List Bool) :
    booleanTerm f (0::xs) (true::ys)=0 := by
  simp only [booleanTerm,sub_self]
  exact boolean_zero_function xs ys

/-- Length split used by the summed Boolean long-run estimate. -/
theorem length_trigger_exp_split (b B T q L : ℝ) (hb : 0≤b)
    (hT : T≤B) (hL : q*L≤B) :
    Real.exp (-b*B)≤Real.exp (-b*T/2)*Real.exp (-b*q*L/2) := by
  rw [← Real.exp_add]
  apply Real.exp_le_exp.mpr
  nlinarith [mul_le_mul_of_nonneg_left hT hb,mul_le_mul_of_nonneg_left hL hb]

/-- Exact complex grouping for the pattern pushforward. -/
theorem pattern_pushforward {ι κ : Type*} [DecidableEq κ] (S : Finset ι) (I : Finset κ)
    (P : ι→κ) (C : ι→ℂ) (f : κ→ℂ) (h : ∀ a∈S,P a∈I) :
    ∑ a∈S,C a*f (P a) = ∑ j∈I,(∑ a∈S with P a=j,C a)*f j := by
  rw [← sum_fiberwise_of_maps_to h (fun a=>C a*f (P a))]
  apply sum_congr rfl
  intro j hj
  rw [sum_mul]
  apply sum_congr rfl
  intro a ha
  rw [(mem_filter.mp ha).2]

/-- Every bounded pattern test is controlled by the pushforward total variation,
not by sign of a larger cover sum. -/
theorem pattern_tv_upper {ι κ : Type*} [DecidableEq κ] (S : Finset ι) (I : Finset κ)
    (P : ι→κ) (C : ι→ℂ) (f : κ→ℂ) (h : ∀ a∈S,P a∈I) (hf : ∀ j∈I,‖f j‖≤1) :
    ‖∑ a∈S,C a*f (P a)‖≤∑ j∈I,‖∑ a∈S with P a=j,C a‖ := by
  rw [pattern_pushforward S I P C f h]
  calc
    ‖∑ j∈I,(∑ a∈S with P a=j,C a)*f j‖ ≤
      ∑ j∈I, ‖(∑ a∈S with P a=j,C a)*f j‖ := norm_sum_le _ _
    _ ≤ _ := by apply sum_le_sum; intro j hj; rw [norm_mul]; exact mul_le_of_le_one_right (norm_nonneg _) (hf j hj)

/-- Phase-aligning each pushforward subtotal is a bounded complex test. -/
noncomputable def aligningPhase (z : ℂ) : ℂ := if z=0 then 0 else conj z/(‖z‖:ℂ)

theorem aligning_phase (z : ℂ) : ‖aligningPhase z‖≤1 ∧ z*aligningPhase z=(‖z‖:ℂ) := by
  unfold aligningPhase
  by_cases h : z=0
  · simp [h]
  · rw [if_neg h]
    have hn : 0<‖z‖ := norm_pos_iff.mpr h
    constructor
    · rw [norm_div,Complex.norm_conj,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hn,div_self hn.ne']
    · rw [← mul_div_assoc,Complex.mul_conj,Complex.normSq_eq_norm_sq]
      push_cast
      field_simp [ne_of_gt hn]

theorem pattern_tv_attained {ι κ : Type*} [DecidableEq κ] (S : Finset ι) (I : Finset κ)
    (P : ι→κ) (C : ι→ℂ) (h : ∀ a∈S,P a∈I) :
    ∃ f : κ→ℂ,(∀ j∈I,‖f j‖≤1) ∧
      (∑ a∈S,C a*f (P a))=(↑(∑ j∈I,‖∑ a∈S with P a=j,C a‖):ℂ) := by
  let f := fun j=>aligningPhase (∑ a∈S with P a=j,C a)
  refine ⟨f,fun j hj=>(aligning_phase _).1,?_⟩
  rw [pattern_pushforward S I P C f h]
  push_cast
  exact sum_congr rfl (fun j hj=>(aligning_phase _).2)

/-- Finite folded cardinality budget yields the actual at-least-half blank
exponent in the same-orbit excision. -/
theorem folded_exponent (m g k B E P : ℝ) (hk : 2≤k) (hB : 0≤B)
    (hm : m=k*g) (hE : E=m-B) (hP : E/k≤P) :
    g+E-P-m≤-B/2 := by
  have hk0 : 0<k := by linarith
  have he := (div_le_iff₀ hk0).mp hP
  have hBk : B/k≤B/2 := div_le_div_of_nonneg_left hB (by norm_num) hk
  have hh : g+E-E/k-m= -B+B/k := by rw [hE,hm]; field_simp; ring
  linarith

/-- Finite product measure on independent stable/unstable axes has
factor masses given exactly by product of the two separate factor masses. -/
theorem product_factor_mass {ι κ α β : Type*} [DecidableEq α] [DecidableEq β]
    (S : Finset ι) (U : Finset κ) (s : ι→α) (u : κ→β)
    (w : ι→ℝ) (v : κ→ℝ) (a : α) (b : β) :
    ∑ i∈S with s i=a,∑ j∈U with u j=b,w i*v j =
      (∑ i∈S with s i=a,w i)*(∑ j∈U with u j=b,v j) := by
  simp_rw [← mul_sum]
  rw [sum_mul]

/-- Exact normalized finite product disintegration in a positive real-sum fibre. -/
theorem product_conditional_mass (w v M N : ℝ) (_hM : 0<M) (_hN : 0<N) :
    w*v/(M*N)=(w/M)*(v/N) := by ring

/-- Positive densities with the same zero sets retain the same support after
normalizing each positive factor fibre. This is the finite measure-class analogue. -/
theorem finite_conditional_support (w v M N : ℝ) (hM : 0<M) (hN : 0<N)
    (h : 0<w ↔ 0<v) :
    0<w/M ↔ 0<v/N := by
  rw [lt_div_iff₀ hM,lt_div_iff₀ hN,zero_mul,zero_mul]
  exact h

/-- A nonnegative finite mixture of mutually equivalent positive branch masses
has exactly the support of any chosen branch, with actual positive weights. -/
theorem mixture_support {ι : Type*} (S : Finset ι) (i₀ : ι) (w K : ι→ℝ)
    (hi₀ : i₀∈S) (hw : ∀ i∈S,0<w i) (hK : ∀ i∈S,0≤K i)
    (he : ∀ i∈S,0<K i↔0<K i₀) :
    0<∑ i∈S,w i*K i ↔ 0<K i₀ := by
  constructor
  · intro h
    by_contra! hn
    have hz : ∀ i∈S,K i=0 := by
      intro i hi
      have hni : ¬0<K i := fun hp=>not_lt_of_ge hn ((he i hi).mp hp)
      linarith [hK i hi]
    have h0 : ∑ i∈S,w i*K i=0 := by apply sum_eq_zero; intro i hi; rw [hz i hi,mul_zero]
    linarith
  · intro h
    exact sum_pos' (fun i hi=>mul_nonneg (hw i hi).le (hK i hi))
      ⟨i₀,hi₀,mul_pos (hw i₀ hi₀) h⟩

/-- Finite products preserve common support exactly, including arbitrary
finite numbers of shores. -/
theorem product_support {ι : Type*} (S : Finset ι) (a b : ι→ℝ)
    (ha : ∀ i∈S,0≤a i) (hb : ∀ i∈S,0≤b i)
    (h : ∀ i∈S,0<a i↔0<b i) :
    0<∏ i∈S,a i ↔ 0<∏ i∈S,b i := by
  constructor <;> intro hp
  · apply prod_pos
    intro i hi
    have hpos : 0<a i := by
      by_contra! hn
      have hz : a i=0 := by linarith [ha i hi]
      rw [prod_eq_zero hi hz] at hp
      linarith
    exact (h i hi).mp hpos
  · apply prod_pos
    intro i hi
    have hpos : 0<b i := by
      by_contra! hn
      have hz : b i=0 := by linarith [hb i hi]
      rw [prod_eq_zero hi hz] at hp
      linarith
    exact (h i hi).mpr hpos

/-- The same real-sum branch in all shores versus independently mixing branches:
under positive branch weights and common branch support their finite mass classes
coincide, although their actual masses need not be equal. -/
theorem common_branch_product_support {ι κ : Type*} (S : Finset ι) (R : Finset κ)
    (i₀ : ι) (w : ι→ℝ) (K : ι→κ→ℝ)
    (hi₀ : i₀∈S) (hw : ∀ i∈S,0<w i) (hK : ∀ i∈S,∀ j∈R,0≤K i j)
    (he : ∀ i∈S,∀ j∈R,0<K i j↔0<K i₀ j) :
    0<∑ i∈S,w i*(∏ j∈R,K i j) ↔ 0<∏ j∈R,(∑ i∈S,w i*K i j) := by
  have hleft := mixture_support S i₀ w (fun i=>∏ j∈R,K i j) hi₀ hw
    (fun i hi=>prod_nonneg (hK i hi))
    (fun i hi=>product_support R (K i) (K i₀) (hK i hi) (hK i₀ hi₀) (he i hi))
  have hright := product_support R (fun j=>∑ i∈S,w i*K i j) (K i₀)
    (fun j hj=>sum_nonneg (fun i hi=>mul_nonneg (hw i hi).le (hK i hi j hj))) (hK i₀ hi₀)
    (fun j hj=>mixture_support S i₀ w (fun i=>K i j) hi₀ hw (fun i hi=>hK i hi j hj) (fun i hi=>he i hi j hj))
  exact hleft.trans hright.symm

/-- Finite product support version of the final Hopf/Fubini constant step.
A quantity that depends only on either axis on product support is constant.
This is not the continuum ergodic proof that obtains these dependencies. -/
theorem product_axis_constant {ι κ : Type*} (S : Finset ι) (U : Finset κ)
    (w : ι→ℝ) (v : κ→ℝ) (F : ι→κ→ℝ) (g : ι→ℝ) (h : κ→ℝ)
    (i₀ : ι) (j₀ : κ) (hi₀ : i₀∈S) (hj₀ : j₀∈U)
    (hwi : 0<w i₀) (hvj : 0<v j₀)
    (hleft : ∀ i∈S,∀ j∈U,0<w i→0<v j→F i j=g i)
    (hright : ∀ i∈S,∀ j∈U,0<w i→0<v j→F i j=h j) :
    ∀ i∈S,∀ j∈U,0<w i→0<v j→F i j=F i₀ j₀ := by
  intro i hi j hj hwi' hvj'
  rw [hleft i hi j hj hwi' hvj',← hleft i hi j₀ hj₀ hwi' hvj,
    hright i hi j₀ hj₀ hwi' hvj,hright i₀ hi₀ j₀ hj₀ hwi hvj]

/-- Exact scalar coefficient elimination for an arbitrary finite shore. -/
theorem shore_sum_eliminate {ι : Type*} (S : Finset ι) (a y : ι→ℝ) (b : ℝ) :
    ∑ i∈S,a i*y i = b*(∑ i∈S,y i)+∑ i∈S,(a i-b)*y i := by
  rw [mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  ring

/-- The finite two-by-two adjugate formula when determinant is a unit.
This applies to an actual finite cyclic grid only when the determinant
is invertible there, not just nonsingular over the rational numbers. -/
theorem matrix2_unit_surjective {R : Type*} [CommRing R]
    (a b c d u : R) (h : (a*d-b*c)*u=1) (y₁ y₂ : R) :
    ∃ x₁ x₂,a*x₁+b*x₂=y₁ ∧ c*x₁+d*x₂=y₂ := by
  refine ⟨u*(d*y₁-b*y₂),u*(a*y₂-c*y₁),?_,?_⟩
  · calc
      a*(u*(d*y₁-b*y₂))+b*(u*(a*y₂-c*y₁))=(a*d-b*c)*u*y₁ := by ring
      _ = _ := by rw [h,one_mul]
  · calc
      c*(u*(d*y₁-b*y₂))+d*(u*(a*y₂-c*y₁))=(a*d-b*c)*u*y₂ := by ring
      _ = _ := by rw [h,one_mul]

/-- Every unequal integer clock pair is nonsingular on the stable and unstable
eigen-coordinate axes for hyperbolic λ>1; signed negative dates are included. -/
theorem hyperbolic_clock_nonsingular (l : ℝ) (hl : 1<l) (m n : ℤ) (h : m≠n) :
    (l^m-l^n)*(l^(-m)-l^(-n))≠0 := by
  have hp : 0<l := by linarith
  have ho : l≠1 := ne_of_gt hl
  have h1 : l^m-l^n≠0 := sub_ne_zero.mpr (fun he=>h ((zpow_right_inj₀ hp ho).mp he))
  have h2 : l^(-m)-l^(-n)≠0 := sub_ne_zero.mpr (fun he=>h (neg_injective ((zpow_right_inj₀ hp ho).mp he)))
  exact mul_ne_zero h1 h2

/-- Full finite rank criterion for two independent dates in the eigen-coordinates.
The two axial factors being nonzero supplies an explicit inverse to the difference. -/
theorem hyperbolic_clock_inverse (l : ℝ) (hl : 1<l) (m n : ℤ) (h : m≠n)
    (y₁ y₂ : ℝ) :
    ∃ x₁ x₂,(l^m-l^n)*x₁=y₁ ∧ (l^(-m)-l^(-n))*x₂=y₂ := by
  have hp := hyperbolic_clock_nonsingular l hl m n h
  have h1 : l^m-l^n≠0 := fun z=>hp (by rw [z,zero_mul])
  have h2 : l^(-m)-l^(-n)≠0 := fun z=>hp (by rw [z,mul_zero])
  refine ⟨y₁/(l^m-l^n),y₂/(l^(-m)-l^(-n)),?_,?_⟩
  · field_simp
  · field_simp

/-- Uniform common-certificate l1 estimate, with the displacement cardinality
charged only through the actual global l2-to-l1 inequality. -/
theorem common_calendar_uniform_l1 {ι κ : Type*} [DecidableEq κ]
    (S : Finset ι) (I : Finset κ) (assign : ι→κ)
    (C D : ι→ℂ) (B E : ℝ) (hB : 0≤B) (hE : 0≤E)
    (hm : ∀ a∈S,assign a∈I)
    (hgroup : ∀ i∈I,∑ a∈ S with assign a=i,‖D a‖^2≤B^2)
    (herror : ∑ a∈S,‖C a-D a‖^2≤E^2) :
    ∑ a∈S,‖C a‖≤Real.sqrt (S.card:ℝ)*(Real.sqrt (I.card:ℝ)*B+E) := by
  have h := common_calendar_uniform_l2 S I assign C D B E hB hE hm hgroup herror
  have h1 := finite_lp_power_embedding S (fun a=>‖C a‖) 1 (by norm_num) (by norm_num) (fun _=>norm_nonneg _)
  norm_num [Real.rpow_one,← Real.sqrt_eq_rpow] at h1
  have h2 : ∑ a∈S,‖C a‖≤Real.sqrt (S.card:ℝ)*lpNorm S C 2 := by
    unfold lpNorm
    rw [show (1/(2:ℝ))=1/2 by rfl,← Real.sqrt_eq_rpow]
    simp_rw [Real.rpow_two]
    exact h1
  exact le_trans h2 (mul_le_mul_of_nonneg_left h (Real.sqrt_nonneg _))

/-- Exact finite rectangle product-class comparison from separable two-sided
cell bounds and true normalization; the marginal comparator loses at most C^4
on each cell. This is the finite algebraic stage of the Gibbs measure-class proof. -/
theorem rectangle_product_class {ι κ : Type*} (S : Finset ι) (U : Finset κ)
    (w : ι→κ→ℝ) (a : ι→ℝ) (b : κ→ℝ) (C : ℝ) (hC : 1≤C)
    (ha : ∀ i∈S,0≤a i) (hb : ∀ j∈U,0≤b j)
    (hn : ∑ i∈S,∑ j∈U,w i j=1)
    (hlo : ∀ i∈S,∀ j∈U,a i*b j/C≤w i j)
    (hhi : ∀ i∈S,∀ j∈U,w i j≤C*a i*b j) :
    ∀ i∈S,∀ j∈U,
      (∑ y∈U,w i y)*(∑ x∈S,w x j)/C^4 ≤ w i j ∧
      w i j≤C^4*(∑ y∈U,w i y)*(∑ x∈S,w x j) := by
  have hc : 0<C := by linarith
  let A:=∑ i∈S,a i
  let B:=∑ j∈U,b j
  have hA : 0≤A := sum_nonneg ha
  have hB : 0≤B := sum_nonneg hb
  have hrlo : ∀ i∈S, a i*B/C≤∑ j∈U,w i j := by
    intro i hi
    have h := sum_le_sum (hlo i hi)
    rw [← sum_div,← mul_sum] at h
    exact h
  have hrhi : ∀ i∈S, ∑ j∈U,w i j≤C*a i*B := by
    intro i hi
    have h:=sum_le_sum (hhi i hi)
    rw [← mul_sum] at h
    exact h
  have hclo : ∀ j∈U,A*b j/C≤∑ i∈S,w i j := by
    intro j hj
    have h:=sum_le_sum (fun i hi=>hlo i hi j hj)
    rw [← sum_div,← sum_mul] at h
    exact h
  have hchi : ∀ j∈U,∑ i∈S,w i j≤C*A*b j := by
    intro j hj
    calc
      ∑ i∈S,w i j≤∑ i∈S,C*a i*b j := sum_le_sum (fun i hi=>hhi i hi j hj)
      _=C*A*b j := by rw [← sum_mul,← mul_sum]
  have hablo : 1/C≤A*B := by
    have hh:=sum_le_sum hrhi
    rw [hn,← sum_mul,← mul_sum] at hh
    have hh' : 1≤C*(A*B) := by simpa [A,mul_assoc] using hh
    exact (div_le_iff₀ hc).mpr (by linarith)
  have habhi : A*B≤C := by
    have hh:=sum_le_sum hrlo
    rw [← sum_div,← sum_mul,hn] at hh
    have hh' : A*B/C≤1 := hh
    simpa using (div_le_iff₀ hc).mp hh'
  intro i hi j hj
  have hai:=ha i hi
  have hbj:=hb j hj
  let R:=∑ y∈U,w i y
  let D:=∑ x∈S,w x j
  have hr0 : 0≤R := (by positivity : 0≤a i*B/C).trans (hrlo i hi)
  have hd0 : 0≤D := (by positivity : 0≤A*b j/C).trans (hclo j hj)
  have hab0 : 0≤a i*b j := mul_nonneg (ha i hi) (hb j hj)
  have hp1 : R*D≤(C*a i*B)*(C*A*b j) :=
    mul_le_mul (hrhi i hi) (hchi j hj) hd0 (by positivity)
  have hp2 : (a i*B/C)*(A*b j/C)≤R*D :=
    mul_le_mul (hrlo i hi) (hclo j hj) (by positivity) hr0
  have hmid1 : (C*a i*B)*(C*A*b j)≤C^3*(a i*b j) := by
    have hh:=mul_le_mul_of_nonneg_left habhi (show 0≤C^2*(a i*b j) by positivity)
    nlinarith
  have hmid2 : (a i*b j)/C^3≤(a i*B/C)*(A*b j/C) := by
    have hh:=mul_le_mul_of_nonneg_left hablo (show 0≤(a i*b j)/C^2 by positivity)
    calc
      a i*b j/C^3=(a i*b j/C^2)*(1/C) := by ring
      _≤(a i*b j/C^2)*(A*B) := hh
      _=_ := by ring
  refine ⟨?_,?_⟩
  · apply (div_le_iff₀ (by positivity : 0<C^4)).mpr
    have hh: C^3*(a i*b j)≤C^4*w i j := by
      have h := (div_le_iff₀ hc).mp (hlo i hi j hj)
      have := mul_le_mul_of_nonneg_left h (show 0≤C^3 by positivity)
      nlinarith
    simpa [mul_comm (C^4) (w i j)] using (hp1.trans hmid1).trans hh
  · have hh := (div_le_iff₀ (by positivity : 0<C^3)).mp (hmid2.trans hp2)
    have hh' := mul_le_mul_of_nonneg_left hh hc.le
    have h := hhi i hi j hj
    nlinarith

/-- Uniform finite fibre cardinality budget, irrespective of the order or
orientation of the discrete rank projection. -/
theorem finite_uniform_fiber_bound {ι κ : Type*} [DecidableEq κ]
    (S : Finset ι) (U : Finset κ) (P : ι→κ) (K : ℕ)
    (h : ∀ i∈S,P i∈U) (hk : ∀ j∈U,(S.filter (fun i=>P i=j)).card≤K) :
    S.card≤U.card*K := by
  have he : ∑ j∈U,∑ i∈S with P i=j,(1:ℕ)=∑ i∈S,(1:ℕ) := sum_fiberwise_of_maps_to' h (fun _=>(1:ℕ))
  have hsum : ∑ j∈U,(S.filter (fun i=>P i=j)).card=S.card := by simpa using he
  rw [← hsum]
  calc
    ∑ j∈U,(S.filter (fun i=>P i=j)).card≤∑ j∈U,K := sum_le_sum hk
    _=_ := by simp

def chosenZero : List ℕ→List Bool→Bool
  | _a::xs,false::ys=>chosenZero xs ys
  | a::xs,true::ys=>(a==0)||chosenZero xs ys
  | _,_=>false

/-- A selected zero at any position cancels the complete Möbius coefficient. -/
theorem boolean_selected_zero (f : List ℕ→ℂ) (xs : List ℕ) (ys : List Bool)
    (h : chosenZero xs ys=true) : booleanTerm f xs ys=0 := by
  induction xs generalizing ys f with
  | nil => cases ys <;> simp [chosenZero] at h
  | cons a xs ih =>
    cases ys with
    | nil => simp [chosenZero] at h
    | cons b ys =>
      cases b
      · exact ih _ _ h
      · simp only [chosenZero,Bool.or_eq_true,beq_iff_eq] at h
        rcases h with h|h
        · subst a
          exact boolean_selected_head_zero f xs ys
        · exact ih _ _ h

end Bgs.CalendarJoiningConstituents

#print axioms Bgs.CalendarJoiningConstituents.unnormalized_plancherel
#print axioms Bgs.CalendarJoiningConstituents.normalized_plancherel
#print axioms Bgs.CalendarJoiningConstituents.normalized_plancherel_sup
#print axioms Bgs.CalendarJoiningConstituents.normalized_difference
#print axioms Bgs.CalendarJoiningConstituents.normalized_scalar_zero
#print axioms Bgs.CalendarJoiningConstituents.finite_lp_power_embedding
#print axioms Bgs.CalendarJoiningConstituents.finite_lp_budget
#print axioms Bgs.CalendarJoiningConstituents.finite_lp_minkowski
#print axioms Bgs.CalendarJoiningConstituents.lp_from_l2
#print axioms Bgs.CalendarJoiningConstituents.common_calendar_lp
#print axioms Bgs.CalendarJoiningConstituents.common_calendar_uniform_l2
#print axioms Bgs.CalendarJoiningConstituents.boolean_reconstruction
#print axioms Bgs.CalendarJoiningConstituents.boolean_under_total
#print axioms Bgs.CalendarJoiningConstituents.boolean_term_norm
#print axioms Bgs.CalendarJoiningConstituents.boolean_congr
#print axioms Bgs.CalendarJoiningConstituents.boolean_zero_function
#print axioms Bgs.CalendarJoiningConstituents.boolean_selected_head_zero
#print axioms Bgs.CalendarJoiningConstituents.length_trigger_exp_split
#print axioms Bgs.CalendarJoiningConstituents.pattern_pushforward
#print axioms Bgs.CalendarJoiningConstituents.pattern_tv_upper
#print axioms Bgs.CalendarJoiningConstituents.aligning_phase
#print axioms Bgs.CalendarJoiningConstituents.pattern_tv_attained
#print axioms Bgs.CalendarJoiningConstituents.folded_exponent
#print axioms Bgs.CalendarJoiningConstituents.product_factor_mass
#print axioms Bgs.CalendarJoiningConstituents.product_conditional_mass
#print axioms Bgs.CalendarJoiningConstituents.finite_conditional_support
#print axioms Bgs.CalendarJoiningConstituents.mixture_support
#print axioms Bgs.CalendarJoiningConstituents.product_support
#print axioms Bgs.CalendarJoiningConstituents.common_branch_product_support
#print axioms Bgs.CalendarJoiningConstituents.product_axis_constant
#print axioms Bgs.CalendarJoiningConstituents.shore_sum_eliminate
#print axioms Bgs.CalendarJoiningConstituents.matrix2_unit_surjective
#print axioms Bgs.CalendarJoiningConstituents.hyperbolic_clock_nonsingular
#print axioms Bgs.CalendarJoiningConstituents.hyperbolic_clock_inverse
#print axioms Bgs.CalendarJoiningConstituents.common_calendar_uniform_l1
#print axioms Bgs.CalendarJoiningConstituents.rectangle_product_class
#print axioms Bgs.CalendarJoiningConstituents.finite_uniform_fiber_bound
#print axioms Bgs.CalendarJoiningConstituents.boolean_selected_zero
