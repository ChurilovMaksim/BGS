import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite occupation-weighted Abel summation, hybrid Taylor remainder and exact
full-pair accounting. TRACE1848 finite native prefix refinement: this formalizes
the general algebraic components, not the native angular transport or Weyl cancellation. -/
open scoped BigOperators
open Finset
namespace Bgs.OccupiedCombPrefix

/-- Exact finite summation by parts with all endpoints present (zero-based dates). -/
theorem abel_identity (d f : ℕ → ℝ) (m : ℕ) :
    ∑ i ∈ range (m+1), d i*f i =
      (∑ i ∈ range (m+1), d i)*f m+
      ∑ i ∈ range m, (∑ j ∈ range (i+1), d j)*(f i-f (i+1)) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ (fun i => d i*f i) (m+1), ih, sum_range_succ d (m+1),
      sum_range_succ (fun i => (∑ j ∈ range (i+1), d j)*(f i-f (i+1))) m]
    ring

/-- The full finite weighted-occupancy bound on any ordered segment. Nonnegative
decreasing weights remove the prefix discrepancy cost exactly at its first endpoint. -/
theorem abel_occupancy (d f : ℕ → ℝ) (m : ℕ) (ρ B : ℝ)
    (hprefix : ∀ i ≤ m, ∑ j ∈ range (i+1), d j ≤ ρ*(i+1:ℝ)+B)
    (hf : 0 ≤ f m) (hmono : ∀ i < m, f (i+1) ≤ f i) :
    ∑ i ∈ range (m+1), d i*f i ≤ ρ*(∑ i ∈ range (m+1), f i)+B*f 0 := by
  rw [abel_identity]
  have h1 := mul_le_mul_of_nonneg_right (hprefix m le_rfl) hf
  have h2 : ∑ i ∈ range m, (∑ j ∈ range (i+1), d j)*(f i-f (i+1)) ≤
      ∑ i ∈ range m, (ρ*(i+1:ℝ)+B)*(f i-f (i+1)) := by
    apply sum_le_sum
    intro i hi
    have hi' := mem_range.mp hi
    exact mul_le_mul_of_nonneg_right (hprefix i hi'.le) (sub_nonneg.mpr (hmono i hi'))
  have he : (ρ*(m+1:ℝ)+B)*f m+
      (∑ i ∈ range m, (ρ*(i+1:ℝ)+B)*(f i-f (i+1))) =
      ρ*(∑ i ∈ range (m+1), f i)+B*f 0 := by
    clear hprefix hf hmono h1 h2
    induction m with
    | zero => simp; ring
    | succ m ih =>
      rw [sum_range_succ (fun i => (ρ*(i+1:ℝ)+B)*(f i-f (i+1))) m, sum_range_succ f (m+1)]
      push_cast
      linarith [show (ρ*((m:ℝ)+1+1)+B)*f (m+1)+(ρ*((m:ℝ)+1)+B)*(f m-f (m+1)) =
        (ρ*((m:ℝ)+1)+B)*f m+ρ*f (m+1) by ring]
  rw [← he]
  linarith

/-- Shifted reciprocal weights around the occupied ray stay below four thirds of
the unshifted reciprocal. -/
theorem reciprocal_shift (j : ℕ) (c : ℝ) (_hc : 0 ≤ c) (hc' : c ≤ 1/4) :
    0 < (j:ℝ)+1-c ∧ 1/((j:ℝ)+1-c) ≤ (4/3)*(1/((j:ℝ)+1)) := by
  have hj : 0 ≤ (j:ℝ) := Nat.cast_nonneg _
  have hden : 0 < (j:ℝ)+1-c := by linarith
  refine ⟨hden,?_⟩
  have hp : 0 < (j:ℝ)+1 := by positivity
  rw [show (4/3:ℝ)*(1/((j:ℝ)+1)) = (4/3)/((j:ℝ)+1) by ring]
  apply (div_le_div_iff₀ hden hp).mpr
  linarith

theorem reciprocal_shift_mono (j : ℕ) (c : ℝ) (hc' : c ≤ 1/4) :
    1/(((j+1:ℕ):ℝ)+1-c) ≤ 1/((j:ℝ)+1-c) := by
  have hj : 0 ≤ (j:ℝ) := Nat.cast_nonneg _
  have h0 : 0 < (j:ℝ)+1-c := by linarith
  apply one_div_le_one_div_of_le h0
  push_cast
  linarith

/-- Actual weighted harmonic bound on a ray segment, with occupied multiplicities
rather than charging a worst multiplicity at every tooth. -/
theorem harmonic_occupancy (d : ℕ → ℝ) (m : ℕ) (ρ B c H : ℝ)
    (hρ : 0 ≤ ρ) (hB : 0 ≤ B) (hc : 0 ≤ c) (hc' : c ≤ 1/4)
    (hprefix : ∀ i ≤ m, ∑ j ∈ range (i+1), d j ≤ ρ*(i+1:ℝ)+B)
    (hH : ∑ j ∈ range (m+1), 1/((j:ℝ)+1) ≤ H) :
    ∑ j ∈ range (m+1), d j*(1/((j:ℝ)+1-c)) ≤ (4/3)*(ρ*H+B) := by
  let f := fun j : ℕ => 1/((j:ℝ)+1-c)
  have hf : 0 ≤ f m := by
    exact (one_div_pos.mpr (reciprocal_shift m c hc hc').1).le
  have hA := abel_occupancy d f m ρ B hprefix hf (fun i hi => reciprocal_shift_mono i c hc')
  have hsum : ∑ j ∈ range (m+1), f j ≤ (4/3)*H := by
    calc
      ∑ j ∈ range (m+1), f j ≤ ∑ j ∈ range (m+1), (4/3)*(1/((j:ℝ)+1)) :=
        sum_le_sum (fun j _ => (reciprocal_shift j c hc hc').2)
      _ = (4/3)*(∑ j ∈ range (m+1), 1/((j:ℝ)+1)) := (mul_sum ..).symm
      _ ≤ (4/3)*H := mul_le_mul_of_nonneg_left hH (by norm_num)
  have hfirst : f 0 ≤ 4/3 := by
    simpa [f] using (reciprocal_shift 0 c hc hc').2
  have h1 := mul_le_mul_of_nonneg_left hsum hρ
  have h2 := mul_le_mul_of_nonneg_left hfirst hB
  linarith

/-- Unshifted harmonic bound, with coefficient one in place of four thirds. -/
theorem harmonic_occupancy_unshifted (d : ℕ → ℝ) (m : ℕ) (ρ B H : ℝ)
    (hρ : 0 ≤ ρ)
    (hprefix : ∀ i ≤ m, ∑ j ∈ range (i+1), d j ≤ ρ*(i+1:ℝ)+B)
    (hH : ∑ j ∈ range (m+1), 1/((j:ℝ)+1) ≤ H) :
    ∑ j ∈ range (m+1), d j*(1/((j:ℝ)+1)) ≤ ρ*H+B := by
  have h := abel_occupancy d (fun j => 1/((j:ℝ)+1)) m ρ B hprefix (by positivity)
    (fun i _ => by
      have hp : 0 < (i:ℝ)+1 := by positivity
      apply one_div_le_one_div_of_le hp
      push_cast
      linarith)
  simp only [Nat.cast_zero,zero_add,div_one,mul_one] at h
  linarith [mul_le_mul_of_nonneg_left hH hρ]

/-- Source hybrid remainder function on nonnegative displacements. -/
noncomputable def hybrid (h : ℝ) : ℝ := min (40*h^2) (500*h)

theorem hybrid_small (h : ℝ) (h0 : 0 ≤ h) (hh : h ≤ 25/2) :
    hybrid h = 40*h^2 := by
  apply min_eq_left
  nlinarith [mul_nonneg h0 (show 0 ≤ 25/2-h by linarith)]

theorem hybrid_large (h : ℝ) (hh : 25/2 ≤ h) : hybrid h = 500*h := by
  apply min_eq_right
  have h0 : 0 ≤ h := by linarith
  nlinarith [mul_nonneg h0 (show 0 ≤ h-25/2 by linarith)]

theorem hybrid_nonneg (h : ℝ) (h0 : 0 ≤ h) : 0 ≤ hybrid h := by
  exact le_min (by positivity) (by positivity)

theorem hybrid_monotone (x y : ℝ) (hx : 0 ≤ x) (hxy : x ≤ y) : hybrid x ≤ hybrid y := by
  unfold hybrid
  exact min_le_min (by nlinarith) (by linarith)

theorem hybrid_one_sided (x y : ℝ) (hx : 0 ≤ x) (hxy : x ≤ y) :
    hybrid y-hybrid x ≤ 1000*(y-x) := by
  by_cases hsmall : y ≤ 25/2
  · rw [hybrid_small x hx (hxy.trans hsmall),hybrid_small y (hx.trans hxy) hsmall]
    nlinarith [mul_nonneg (show 0 ≤ y-x by linarith) (show 0 ≤ 25-x-y by linarith)]
  · by_cases hlarge : 25/2 ≤ x
    · rw [hybrid_large x hlarge,hybrid_large y (hlarge.trans hxy)]
      linarith
    · have hylarge : 25/2 ≤ y := by linarith
      have hxsmall : x ≤ 25/2 := by linarith
      rw [hybrid_small x hx hxsmall,hybrid_large y hylarge]
      nlinarith [sq_nonneg (x-25/2)]

/-- Global 1000-Lipschitz bound, including either side of the crossover. -/
theorem hybrid_lipschitz (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    |hybrid x-hybrid y| ≤ 1000*|x-y| := by
  rcases le_total x y with h|h
  · rw [abs_of_nonpos (sub_nonpos.mpr (hybrid_monotone x y hx h)),abs_of_nonpos (sub_nonpos.mpr h)]
    linarith [hybrid_one_sided x y hx h]
  · rw [abs_of_nonneg (sub_nonneg.mpr (hybrid_monotone y x hy h)),abs_of_nonneg (sub_nonneg.mpr h)]
    linarith [hybrid_one_sided y x hy h]

/-- Exact Taylor remainder split retaining a mean-only exceptional leg and a
genuine mean-square regular leg, no unjustified RMS bound on the exceptional leg. -/
theorem hybrid_two_legs (u v : ℝ) :
    hybrid (2*|u+v|) ≤ 2000*|u|+160*v^2 := by
  have h := hybrid_lipschitz (2*|u+v|) (2*|v|) (by positivity) (by positivity)
  have h0 := le_abs_self (hybrid (2*|u+v|)-hybrid (2*|v|))
  have hd := abs_abs_sub_abs_le_abs_sub (u+v) v
  rw [show u+v-v=u by ring] at hd
  have he : abs (2*abs (u+v)-2*abs v) ≤ 2*|u| := by
    rw [← mul_sub,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    exact mul_le_mul_of_nonneg_left hd (by norm_num)
  have hφ : hybrid (2*|v|) ≤ 160*v^2 := by
    calc
      hybrid (2*|v|) ≤ 40*(2*|v|)^2 := min_le_left _ _
      _ = 160*v^2 := by rw [mul_pow,sq_abs]; ring
  linarith [mul_le_mul_of_nonneg_left he (by norm_num : (0:ℝ)≤1000)]

/-- A common global hybrid row is valid whenever the quadratic branch is proved up
to at least the crossover and the linear one for all nonnegative displacements. -/
theorem hybrid_row_from_branches (R h H : ℝ) (hh : 0 ≤ h) (hH : 25/2 ≤ H)
    (hquad : h ≤ H → R ≤ 40*h^2) (hlin : R ≤ 500*h) : R ≤ hybrid h := by
  by_cases hc : h ≤ 25/2
  · rw [hybrid_small h hh hc]
    exact hquad (hc.trans hH)
  · rw [hybrid_large h (by linarith)]
    exact hlin

/-- Restore both orientations of a symmetric row charge, including exact zero
self-pairing as encoded by the partition identity. -/
theorem ordered_pair_restore {ι : Type*} (S : Finset ι) (R C : ι → ι → ℝ)
    (h : ∀ a ∈ S, ∀ b ∈ S, R a b=C a b+C b a) :
    ∑ a ∈ S, ∑ b ∈ S, R a b = 2*∑ a ∈ S, ∑ b ∈ S, C a b := by
  calc
    ∑ a ∈ S, ∑ b ∈ S, R a b =
      ∑ a ∈ S, ∑ b ∈ S, (C a b+C b a) := sum_congr rfl (fun a ha => sum_congr rfl (h a ha))
    _ = _ := by simp_rw [sum_add_distrib]; rw [sum_comm (s:=S) (t:=S) (f:=fun a b => C b a)]; ring

/-- Complete signed finite remainder from charged rows with the source hybrid
envelope and common matching. Both orientations and normalization are explicit. -/
theorem normalized_remainder {ι : Type*} (S : Finset ι) (R C : ι → ι → ℝ)
    (u v : ι → ℝ) (N U V : ℝ) (hN : 0 < N)
    (hpart : ∀ a ∈ S, ∀ b ∈ S, R a b=C a b+C b a)
    (hrow : ∀ a ∈ S, |∑ b ∈ S, C a b| ≤ hybrid (2*|u a+v a|))
    (hU : (∑ a ∈ S, |u a|)/N ≤ U) (hV : (∑ a ∈ S, (v a)^2)/N ≤ V) :
    |(∑ a ∈ S, ∑ b ∈ S, R a b)/N| ≤ 8*(500*U+40*V) := by
  rw [ordered_pair_restore S R C hpart, abs_div, abs_of_pos hN, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)]
  apply (div_le_iff₀ hN).mpr
  have h1 : |∑ a ∈ S, ∑ b ∈ S, C a b| ≤ ∑ a ∈ S, |∑ b ∈ S, C a b| := by
    exact abs_sum_le_sum_abs _ _
  have h2 : ∑ a ∈ S, |∑ b ∈ S, C a b| ≤ 2000*(∑ a ∈ S, |u a|)+160*(∑ a ∈ S, (v a)^2) := by
    calc
      ∑ a ∈ S, |∑ b ∈ S, C a b| ≤ ∑ a ∈ S, (2000*|u a|+160*(v a)^2) :=
        sum_le_sum (fun a ha => le_trans (hrow a ha) (hybrid_two_legs (u a) (v a)))
      _ = _ := by rw [sum_add_distrib,← mul_sum,← mul_sum]
  have hu := (div_le_iff₀ hN).mp hU
  have hv := (div_le_iff₀ hN).mp hV
  nlinarith

/-- Exact conservative coefficients from the two occupied rays in the actual 41-comb
geometry, for all n≤32. The phase input π may be any p≥3.1. -/
theorem literal_row_constants (H B p : ℝ) (_hH : 0 ≤ H) (_hB : 0 ≤ B)
    (hH' : H ≤ 129) (hB' : B ≤ 257) (hp : 31/10 ≤ p) :
    (16/1000)*B + (p/(4*(2*p*(41/5))))*(4/3)*((41/5)*H+B) < 40 ∧
    2*H/p + ((2*p*(41/5))/p+B)/4 +
      (4*p/(2*p*(41/5)))*((41/5)*H+B) < 500 ∧
    25/2 < (2*p*(41/5))/4 := by
  have hpn : 0 < p := by linarith
  have ha : p/(4*(2*p*(41/5))) * (4/3) = (1/6)/(41/5) := by field_simp; ring
  have hb : (2*p*(41/5))/p = (82/5:ℝ) := by field_simp; ring
  have hc : (4*p/(2*p*(41/5))) = (10/41:ℝ) := by field_simp; ring
  have hd : 2*H/p ≤ 86 := by
    apply (div_le_iff₀ hpn).mpr
    linarith
  rw [ha,hb,hc]
  constructor
  · linarith
  · constructor <;> linarith

/-- Near-row estimate: product bound with the minimum of the height and
derivative estimates has the claimed linear quotient without a cutoff singularity. -/
theorem near_row_budget (h H M : ℝ) (hh : 0 ≤ h) (_hH : 0 ≤ H) (hM : 0 ≤ M) (p : ℝ) (hp : 0 < p) :
    (h/p+M)*min (h/4) (2*H) ≤ (2*H/p+M/4)*h := by
  have h1 := mul_le_mul_of_nonneg_left (min_le_right (h/4) (2*H)) (show 0 ≤ h/p by positivity)
  have h2 := mul_le_mul_of_nonneg_left (min_le_left (h/4) (2*H)) hM
  calc
    (h/p+M)*min (h/4) (2*H) =
      (h/p)*min (h/4) (2*H)+M*min (h/4) (2*H) := by ring
    _ ≤ h/p*(2*H)+M*(h/4) := add_le_add h1 h2
    _ = _ := by ring

end Bgs.OccupiedCombPrefix

#print axioms Bgs.OccupiedCombPrefix.abel_identity
#print axioms Bgs.OccupiedCombPrefix.abel_occupancy
#print axioms Bgs.OccupiedCombPrefix.reciprocal_shift
#print axioms Bgs.OccupiedCombPrefix.reciprocal_shift_mono
#print axioms Bgs.OccupiedCombPrefix.harmonic_occupancy
#print axioms Bgs.OccupiedCombPrefix.harmonic_occupancy_unshifted
#print axioms Bgs.OccupiedCombPrefix.hybrid_small
#print axioms Bgs.OccupiedCombPrefix.hybrid_large
#print axioms Bgs.OccupiedCombPrefix.hybrid_nonneg
#print axioms Bgs.OccupiedCombPrefix.hybrid_monotone
#print axioms Bgs.OccupiedCombPrefix.hybrid_one_sided
#print axioms Bgs.OccupiedCombPrefix.hybrid_lipschitz
#print axioms Bgs.OccupiedCombPrefix.hybrid_two_legs
#print axioms Bgs.OccupiedCombPrefix.hybrid_row_from_branches
#print axioms Bgs.OccupiedCombPrefix.ordered_pair_restore
#print axioms Bgs.OccupiedCombPrefix.normalized_remainder
#print axioms Bgs.OccupiedCombPrefix.literal_row_constants
#print axioms Bgs.OccupiedCombPrefix.near_row_budget
