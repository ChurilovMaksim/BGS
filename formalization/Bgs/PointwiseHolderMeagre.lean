import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
import Mathlib.Topology.Baire.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Continuity + no uniformly Hölder open patch implies meagreness of
pointwise Hölder centers. The meagre conclusion does not need completeness
or Baire; Baire is needed for density of its residual complement.
No condition for a particular edge or a particular coupling is asserted. -/
set_option autoImplicit false
namespace Bgs.PointwiseHolderMeagre
open Set Topology
variable {X Y : Type*} [PseudoMetricSpace X] [PseudoMetricSpace Y]

def boundOn (f : X → Y) (β C : ℝ) (U : Set X) : Prop :=
  ∀ x ∈ U, ∀ y ∈ U, dist (f x) (f y) ≤ C*(dist x y)^β

def centers (f : X → Y) (β C r : ℝ) : Set X :=
  {x | ∀ y, dist x y < r → dist (f x) (f y) ≤ C*(dist x y)^β}

/-- Center-specific modulus and neighborhood; no pairwise control on the
other two points in that neighborhood is built into this definition. -/
def pointwiseHolder (f : X → Y) (β : ℝ) : Set X :=
  {x | ∃ C : ℝ, 0 ≤ C ∧ ∃ r : ℝ, 0 < r ∧ x ∈ centers f β C r}

def noOpenPatch (f : X → Y) (β : ℝ) : Prop :=
  ∀ U : Set X, IsOpen U → U.Nonempty → ∀ C : ℝ, 0 ≤ C → ¬ boundOn f β C U

theorem closed_centers (f : X → Y) (hf : Continuous f) {β : ℝ}
    (hβ : 0 ≤ β) (C r : ℝ) : IsClosed (centers f β C r) := by
  have he : centers f β C r =
      ⋂ y : X, ({x : X | r ≤ dist x y} ∪
        {x : X | dist (f x) (f y) ≤ C*(dist x y)^β}) := by
    ext x
    simp only [centers,mem_ofPred_eq,mem_iInter,mem_union]
    constructor
    · intro h y
      by_cases hy : dist x y < r
      · exact Or.inr (h y hy)
      · exact Or.inl (le_of_not_gt hy)
    · intro h y hy
      rcases h y with hfar | hgood
      · exact False.elim ((not_le_of_gt hy) hfar)
      · exact hgood
  rw [he]
  apply isClosed_iInter
  intro y
  have hd : Continuous fun x : X => dist x y := continuous_id.dist continuous_const
  have hdf : Continuous fun x : X => dist (f x) (f y) := hf.dist continuous_const
  exact (isClosed_le continuous_const hd).union
    (isClosed_le hdf (continuous_const.mul ((Real.continuous_rpow_const hβ).comp hd)))

theorem countable_levels (f : X → Y) (β : ℝ) :
    pointwiseHolder f β = ⋃ n : ℕ, ⋃ m : ℕ, centers f β n (1/((m:ℝ)+1)) := by
  ext x
  simp only [pointwiseHolder,mem_ofPred_eq,mem_iUnion]
  constructor
  · rintro ⟨C,hC,r,hr,hx⟩
    obtain ⟨n,hn⟩ := exists_nat_ge C
    obtain ⟨m,hm⟩ := exists_nat_one_div_lt hr
    refine ⟨n,m,?_⟩
    intro y hy
    exact (hx y (lt_trans hy hm)).trans
      (mul_le_mul_of_nonneg_right hn (Real.rpow_nonneg dist_nonneg _))
  · rintro ⟨n,m,hm⟩
    exact ⟨n,Nat.cast_nonneg _,1/((m:ℝ)+1),by positivity,hm⟩

theorem nowhere_dense_centers (f : X → Y) (hf : Continuous f) {β : ℝ}
    (hβ : 0 ≤ β) (hno : noOpenPatch f β) {C r : ℝ} (hC : 0 ≤ C) (hr : 0 < r) :
    IsNowhereDense (centers f β C r) := by
  apply (closed_centers f hf hβ C r).isNowhereDense_iff.mpr
  apply Set.eq_empty_iff_forall_notMem.mpr
  intro x hx
  let V := interior (centers f β C r) ∩ Metric.ball x (r/2)
  have hopen : IsOpen V := isOpen_interior.inter Metric.isOpen_ball
  have hne : V.Nonempty := ⟨x,hx,Metric.mem_ball_self (by linarith)⟩
  apply hno V hopen hne C hC
  intro a ha b hb
  have hcenter : a ∈ centers f β C r := interior_subset ha.1
  apply hcenter b
  have ha' := Metric.mem_ball.mp ha.2
  have hb' := Metric.mem_ball.mp hb.2
  rw [dist_comm b x] at hb'
  calc dist a b ≤ dist a x+dist x b := dist_triangle _ _ _
       _ < r := by linarith

theorem pointwise_meagre (f : X → Y) (hf : Continuous f) {β : ℝ}
    (hβ : 0 ≤ β) (hno : noOpenPatch f β) : IsMeagre (pointwiseHolder f β) := by
  rw [countable_levels]
  exact isMeagre_iUnion fun n => isMeagre_iUnion fun m =>
    (nowhere_dense_centers f hf hβ hno (Nat.cast_nonneg n)
      (show 0 < 1/((m:ℝ)+1) by positivity)).isMeagre

/-- Countably many pointwise exponents may be ruled out simultaneously. -/
theorem countable_pointwise_meagre (f : X → Y) (hf : Continuous f) (β : ℕ → ℝ)
    (hβ : ∀ i, 0 ≤ β i) (hno : ∀ i, noOpenPatch f (β i)) :
    IsMeagre (⋃ i, pointwiseHolder f (β i)) :=
  isMeagre_iUnion fun i => pointwise_meagre f hf (hβ i) (hno i)

theorem dense_complement [BaireSpace X] (f : X → Y) (hf : Continuous f) {β : ℝ}
    (hβ : 0 ≤ β) (hno : noOpenPatch f β) : Dense (pointwiseHolder f β)ᶜ :=
  dense_of_mem_residual (pointwise_meagre f hf hβ hno)

/-- The non-Hölder set itself (not just a subset of it) is G-delta. -/
theorem complement_gdelta (f : X → Y) (hf : Continuous f) {β : ℝ} (hβ : 0 ≤ β) :
    IsGδ (pointwiseHolder f β)ᶜ := by
  rw [countable_levels]
  simp only [compl_iUnion]
  exact .iInter fun n : ℕ => .iInter_of_isOpen fun m : ℕ =>
    (closed_centers f hf hβ n (1/((m:ℝ)+1))).isOpen_compl

/-- Shrink the ball to radius at most one before lowering the exponent. -/
theorem lower_exponent (f : X → Y) {β γ : ℝ} (hβ : 0 ≤ β) (h : β ≤ γ) :
    pointwiseHolder f γ ⊆ pointwiseHolder f β := by
  rintro x ⟨C,hC,r,hr,hx⟩
  refine ⟨C,hC,min r 1,lt_min hr zero_lt_one,?_⟩
  intro y hy
  have hh := lt_min_iff.mp hy
  have hp := Real.rpow_le_rpow_of_exponent_ge' (dist_nonneg : 0 ≤ dist x y) hh.2.le hβ h
  exact (hx y hh.1).trans (mul_le_mul_of_nonneg_left hp hC)

/-- Points having *some* real exponent strictly above the proposed threshold.
This does not require the threshold itself to be attained. -/
def improves (f : X → Y) (α : ℝ) : Set X :=
  {x | ∃ γ : ℝ, α < γ ∧ x ∈ pointwiseHolder f γ}

theorem improves_eq (f : X → Y) {α : ℝ} (hα : 0 ≤ α) :
    improves f α = ⋃ n : ℕ, pointwiseHolder f (α+1/((n:ℝ)+1)) := by
  ext x
  simp only [improves,mem_ofPred_eq,mem_iUnion]
  constructor
  · rintro ⟨γ,hγ,hx⟩
    obtain ⟨n,hn⟩ := exists_nat_one_div_lt (sub_pos.mpr hγ)
    refine ⟨n,lower_exponent f (β:=α+1/((n:ℝ)+1)) (γ:=γ) (by positivity) ?_ hx⟩
    linarith
  · rintro ⟨n,hn⟩
    exact ⟨_,lt_add_of_pos_right _ (by positivity),hn⟩

/-- At a Baire source, absence of uniform improvements on open patches at
the countable cofinal sequence of exponents leaves a dense G-delta of
centers with NO pointwise improvement at any real exponent above α. -/
theorem no_improvement (f : X → Y) (hf : Continuous f) {α : ℝ} (hα : 0 ≤ α)
    (hno : ∀ n : ℕ, noOpenPatch f (α+1/((n:ℝ)+1))) :
    IsMeagre (improves f α) ∧ IsGδ (improves f α)ᶜ := by
  rw [improves_eq f hα]
  constructor
  · exact countable_pointwise_meagre f hf _ (fun n => by positivity) hno
  · simp only [compl_iUnion]
    exact .iInter fun n : ℕ => complement_gdelta f hf (by positivity)

theorem dense_no_improvement [BaireSpace X] (f : X → Y) (hf : Continuous f)
    {α : ℝ} (hα : 0 ≤ α) (hno : ∀ n : ℕ, noOpenPatch f (α+1/((n:ℝ)+1))) :
    Dense (improves f α)ᶜ := dense_of_mem_residual (no_improvement f hf hα hno).1

#print axioms no_improvement
#print axioms dense_no_improvement
#print axioms closed_centers
#print axioms pointwise_meagre
#print axioms countable_pointwise_meagre
#print axioms dense_complement
end Bgs.PointwiseHolderMeagre
