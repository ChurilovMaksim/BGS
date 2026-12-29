import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/-! Finite phase transport and charge, rank-port channel algebra, exact
matching cancellation and typical-library counting. No native analytic
spectral stability, DLR vanishing, Gibbs AEP or full BGS claim. -/
namespace Bgs.PhasePortCoverageConstituents
open scoped BigOperators
open Matrix

noncomputable section Phase
variable {I T : Type*} [Fintype I] [DecidableEq I] [Fintype T]

omit [DecidableEq I] in
/-- Matched finite transport: exact RMS Cauchy bound without a maximum
displacement assumption, before normalizing by the number of labels. -/
theorem rms_transport (δ : I → ℝ) :
    (∑ i, |δ i|)^2 ≤ (Fintype.card I : ℝ)*(∑ i, (δ i)^2) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset I) (fun i => |δ i|) (fun _ => (1:ℝ))
  simpa [mul_comm, sq_abs] using h

/-- Charge of an actual finite chronological path: outgoing minus incoming
visit counts, with every label counted exactly once. -/
def pathCharge (i j : T → I) (a : I) : ℤ :=
    (∑ t, if i t=a then 1 else 0)-(∑ t, if j t=a then 1 else 0)

theorem path_charge_balanced (i j : T → I) :
    ∑ a, pathCharge i j a = 0 := by
  classical
  unfold pathCharge
  have hh (k : T → I) : (∑ a, ∑ t, if k t=a then (1:ℤ) else 0)=(Fintype.card T:ℤ) := by
    rw [Finset.sum_comm]
    simp
  rw [Finset.sum_sub_distrib,hh i,hh j,sub_self]

/-- Absolute charge budget on the complete path, not number of distinct labels. -/
theorem path_charge_l1 (i j : T → I) :
    (∑ a, |pathCharge i j a|) ≤ 2*(Fintype.card T : ℤ) := by
  classical
  calc
    _ ≤ ∑ a, ((∑ t, if i t=a then (1:ℤ) else 0)+(∑ t, if j t=a then (1:ℤ) else 0)) := by
      apply Finset.sum_le_sum
      intro a _
      unfold pathCharge
      exact (abs_sub _ _).trans (by
        rw [abs_of_nonneg,abs_of_nonneg] <;> exact Finset.sum_nonneg (fun _ _ => by split <;> norm_num))
    _ = _ := by
      have hh (k : T → I) : (∑ a, ∑ t, if k t=a then (1:ℤ) else 0)=(Fintype.card T:ℤ) := by
        rw [Finset.sum_comm]
        simp
      rw [Finset.sum_add_distrib,hh i,hh j]
      ring

/-- Exact finite pairing of generator charges with arbitrary phase values. -/
theorem path_charge_linear (i j : T → I) (d : I → ℝ) :
    (∑ t, (d (i t)-d (j t))) = ∑ a, (pathCharge i j a : ℝ)*d a := by
  classical
  unfold pathCharge
  simp only [Int.cast_sub, Int.cast_sum, Int.cast_ite, Int.cast_one,Int.cast_zero,sub_mul]
  rw [Finset.sum_sub_distrib]
  have hh (k : T → I) : (∑ a, (∑ t, if k t=a then (1:ℝ) else 0)*d a)=∑ t,d (k t) := by
    simp_rw [Finset.sum_mul]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro t _
    simp_rw [ite_mul,one_mul,zero_mul]
    rw [Finset.sum_eq_single (k t)]
    · simp
    · intro a _ ha; simp [Ne.symm ha]
    · simp
  rw [Finset.sum_sub_distrib,hh i,hh j]

/-- Static charge characteristic multiplier before phase averaging:
the original coherent path coefficients are left intact. -/
theorem path_phase_product (i j : T → I) (d : I → ℝ) :
    (∏ t, Complex.exp (Complex.I*((d (i t)-d (j t):ℝ):ℂ))) =
      Complex.exp (Complex.I*((∑ a, (pathCharge i j a : ℝ)*d a):ℝ)) := by
  rw [← Complex.exp_sum, ← Finset.mul_sum, ← Complex.ofReal_sum, path_charge_linear]

/-- Global scalar phase shift cancels exactly on a balanced path. -/
theorem common_phase_cancels (i j : T → I) (d : I → ℝ) (c : ℝ) :
    (∑ a, (pathCharge i j a : ℝ)*(d a+c)) =
      ∑ a, (pathCharge i j a : ℝ)*d a := by
  simp_rw [mul_add,Finset.sum_add_distrib, ← Finset.sum_mul]
  have h : (∑ a, (pathCharge i j a:ℝ))=0 := by exact_mod_cast path_charge_balanced i j
  rw [h,zero_mul,add_zero]

/-- Exact distinct centered random directions covariance contraction:
arbitrary finite measures with diagonal covariance, no Gaussian assumption. -/
theorem diagonal_covariance_quadratic {X : Type*} [Fintype X]
    (w : X → ℝ) (f : I → X → ℝ) (b v : I → ℝ)
    (h : ∀ i j, (∑ x, w x*f i x*f j x)=if i=j then v i else 0) :
    (∑ x, w x*(∑ i,b i*f i x)^2)=∑ i,b i^2*v i := by
  classical
  calc
    _ = ∑ x, ∑ i, ∑ j, (b i*b j)*(w x*f i x*f j x) := by
      apply Finset.sum_congr rfl
      intro x _
      rw [pow_two,Finset.sum_mul,Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.mul_sum,Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = ∑ i, ∑ j, b i*b j*(∑ x, w x*f i x*f j x) := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_comm]
      simp_rw [← Finset.mul_sum]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro i _
      simp_rw [h]
      rw [Finset.sum_eq_single i]
      · simp [pow_two]
      · intro j _ hji; simp [Ne.symm hji]
      · simp

/-- Low-charge second moment is bounded by maximum absolute charge times
the unsigned visit budget, using actual finite charge vector. -/
theorem path_charge_square_budget (i j : T → I) (K : ℝ) (hK : 0≤K)
    (h : ∀ a, |(pathCharge i j a:ℝ)|≤K) :
    (∑ a, (pathCharge i j a:ℝ)^2) ≤ 2*(Fintype.card T:ℝ)*K := by
  calc
    _ ≤ ∑ a, |(pathCharge i j a:ℝ)| * K := by
      apply Finset.sum_le_sum
      intro a _
      rw [← sq_abs]
      simpa only [pow_two] using mul_le_mul_of_nonneg_left (h a) (abs_nonneg (pathCharge i j a:ℝ))
    _ = (∑ a, |(pathCharge i j a:ℝ)|)*K := (Finset.sum_mul _ _ _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast path_charge_l1 i j) hK

/-- Actual coupled integer count-vector mismatch probability is bounded
by the sum of the individual expected absolute count differences.
The same origin/sample weight is used in every term. -/
theorem count_vector_union {X J : Type*} [Fintype X] [Fintype J]
    (μ : X → ℝ) (f g : X → J → ℤ) (hμ : ∀ x,0≤μ x) :
    (∑ x,μ x*(if ∃ j,f x j≠g x j then 1 else 0)) ≤
      ∑ j,∑ x, μ x*|((f x j-g x j:ℤ):ℝ)| := by
  classical
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum]
  apply Finset.sum_le_sum
  intro x _
  apply mul_le_mul_of_nonneg_left _ (hμ x)
  by_cases h : ∃ j,f x j≠g x j
  · obtain ⟨j,hj⟩ := h
    rw [if_pos ⟨j,hj⟩]
    have hh : (1:ℤ)≤ |f x j-g x j| := by
      have hpos := abs_pos.mpr (sub_ne_zero.mpr hj)
      omega
    exact (by exact_mod_cast hh : (1:ℝ)≤ |((f x j-g x j:ℤ):ℝ)|).trans
      (Finset.single_le_sum (f := fun j=> |((f x j-g x j:ℤ):ℝ)|) (fun j _=>abs_nonneg _) (Finset.mem_univ j))
  · rw [if_neg h]
    exact Finset.sum_nonneg (fun _ _=>abs_nonneg _)

end Phase

section Port
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Actual rank-port phase factor is unitary for an orthogonal idempotent
and a unit modulus complex phase. -/
theorem phase_port_unitary (P : Matrix I I ℂ) (ζ : ℂ)
    (hP : P*P=P) (hH : Pᴴ=P) (hζ : ‖ζ‖=1) :
    (1+(ζ-1) • P)*(1+(ζ-1) • P)ᴴ=1 := by
  have hζ' : ζ*star ζ=1 := by
    change ζ*(starRingEnd ℂ) ζ=1
    rw [Complex.mul_conj',hζ]
    norm_num
  rw [Matrix.conjTranspose_add,Matrix.conjTranspose_one,Matrix.conjTranspose_smul,hH]
  simp only [Matrix.add_mul,Matrix.mul_add,Matrix.one_mul,Matrix.mul_one,
    Matrix.smul_mul,Matrix.mul_smul,hP]
  simp only [star_sub,star_one,smul_add,smul_smul]
  have he : (star ζ-1)+(ζ-1)+(ζ-1)*(star ζ-1)=0 := by rw [sub_mul,mul_sub]; linear_combination hζ'
  have he' : (star ζ-1) • P+(ζ-1) • P+((ζ-1)*(star ζ-1)) • P=0 := by
    rw [← add_smul,← add_smul,he,zero_smul]
  rw [mul_comm (star ζ-1) (ζ-1)]
  calc
    _ = 1+((star ζ-1) • P+(ζ-1) • P+((ζ-1)*(star ζ-1)) • P) := by abel
    _ = _ := by rw [he',add_zero]

/-- Exact trace scalar for a rank-port from its trace, not any Haar averaging. -/
theorem phase_port_trace (P : Matrix I I ℂ) (ζ r : ℂ)
    (hr : trace P=r) :
    trace (1+(ζ-1) • P)=(Fintype.card I:ℂ)+(ζ-1)*r := by
  rw [trace_add,trace_smul,hr,trace_one]
  rfl

/-- Exact trace intensity of a rank-r phase port under a unit phase.
No randomness or asymptotic replacement is needed. -/
theorem phase_port_intensity (n r : ℝ) (ζ : ℂ) (hζ : Complex.normSq ζ=1) :
    Complex.normSq ((n:ℂ)+(ζ-1)*(r:ℂ)) = n^2-2*r*(n-r)*(1-ζ.re) := by
  rw [Complex.normSq_apply] at hζ ⊢
  simp only [Complex.add_re,Complex.add_im,Complex.mul_re,Complex.mul_im,Complex.sub_re,
    Complex.sub_im,Complex.one_re,Complex.one_im,Complex.ofReal_re,Complex.ofReal_im]
  nlinarith [congrArg (fun x => x*r^2) hζ]

/-- Exact product on scalar/traceless reducing pieces for arbitrary
noncommuting chronological operators on the complementary part. -/
theorem two_sector_product {R : Type*} [Ring R] (P A B : R)
    (hP : P*P=P) (hAP : A*P=0) (_hPA : P*A=0) (_hBP : B*P=0) (hPB : P*B=0) :
    (P+A)*(P+B)=P+A*B := by
  rw [add_mul,mul_add,mul_add,hP,hAP,hPB,add_zero,zero_add]

/-- Actual repeated scalar/traceless channel product, in a fixed reducing
decomposition. No Haar invariance is inferred. -/
theorem channel_product (P Q : Matrix I I ℂ) (hP : P*P=P) (hQ : Q*Q=Q)
    (hPQ : P*Q=0) (hQP : Q*P=0) (hI : P+Q=1) (xs : List ℂ) :
    (xs.map (fun a => P+a • Q)).prod = P+xs.prod • Q := by
  induction xs with
  | nil => simp [hI]
  | cons a xs ih =>
    simp only [List.map_cons,List.prod_cons,ih,Matrix.add_mul,Matrix.mul_add,
      Matrix.smul_mul,Matrix.mul_smul,hP,hQ,hPQ,hQP,smul_zero,add_zero,zero_add,smul_smul]
    rw [mul_comm xs.prod a]

/-- Exact finite coordinate-port multiplier on a matrix unit: endpoints
with equal selected status get factor one, mixed status averages to zero. -/
theorem coordinate_port_unit_multiplier (s t : Bool) (ζ : ℂ) (hζ : ζ*star ζ=1) :
    (if s then ζ else 1)*star (if t then ζ else 1) =
      if s=t then 1 else if s then ζ else star ζ := by
  change ζ*(starRingEnd ℂ) ζ=1 at hζ
  cases s <;> cases t <;> simp [hζ]

/-- Arbitrary nonnegative clock weights preserve the retained-fraction
intensity bound without claiming convergence of the original pin. -/
theorem retained_positive_clock_sum {T : Type*} [Fintype T]
    (w x a : T → ℝ) (c : ℝ) (hw : ∀ t, 0≤w t) (hx : ∀ t, 0≤x t)
    (ha : ∀ t, c≤a t ∧ a t≤1) :
    c*(∑ t,w t*x t) ≤ ∑ t,w t*(1+a t*(x t-1)) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro t _
  rw [mul_left_comm]
  apply mul_le_mul_of_nonneg_left _ (hw t)
  have h1 := mul_le_mul_of_nonneg_right (ha t).1 (hx t)
  linarith [(ha t).2]

/-- Exact rank of the diagonal-coordinate conditional expectation
on the full matrix-unit label space: N rather than N². -/
theorem coordinate_port_rank :
    (diagonal (fun x : I×I => if x.1=x.2 then (1:ℂ) else 0)).rank = Fintype.card I := by
  rw [Matrix.rank_diagonal]
  let e : {x : I×I // (if x.1=x.2 then (1:ℂ) else 0)≠0} ≃ I :=
    { toFun := fun x=>x.1.1
      invFun := fun i=>⟨(i,i),by simp⟩
      left_inv := by
        intro x
        have h : x.1.1=x.1.2 := by
          by_contra hn
          exact x.property (if_neg hn)
        apply Subtype.ext
        exact Prod.ext rfl h
      right_inv := fun _=>rfl }
  exact Fintype.card_congr e

omit [DecidableEq I] in
/-- Any chronological term containing one such rank-limited operator retains
its rank cap, including arbitrary preceding and following factors. -/
theorem rank_port_word (A D B : Matrix I I ℂ) :
    (A*D*B).rank ≤ D.rank :=
  (Matrix.rank_mul_le_left (A*D) B).trans (Matrix.rank_mul_le_right A D)

/-- Exact finite average of the coordinate phase multiplier under a unit
phase with zero mean and prescribed mass; mixed endpoints vanish. -/
theorem coordinate_port_average {X : Type*} [Fintype X]
    (μ : X → ℂ) (ζ : X → ℂ) (hμ : ∑ x,μ x=1)
    (hζ : ∀ x,ζ x*star (ζ x)=1)
    (hzero : ∑ x,μ x*ζ x=0) (hzero' : ∑ x,μ x*star (ζ x)=0)
    (s t : Bool) :
    (∑ x,μ x*((if s then ζ x else 1)*star (if t then ζ x else 1))) =
      if s=t then 1 else 0 := by
  change (∑ x,μ x*(starRingEnd ℂ) (ζ x))=0 at hzero'
  simp_rw [coordinate_port_unit_multiplier _ _ _ (hζ _)]
  cases s <;> cases t <;> simp [hμ,hzero,hzero']

end Port

section Hamming
variable {B I : Type*} [DecidableEq B] [Fintype I]

/-- Actual alternating subset sum cancels every nonempty matching; the
empty transposition list alone survives. Arbitrary finite labels. -/
theorem matching_subset_cancellation (s : Finset B) :
    (∑ t ∈ s.powerset, (-1:ℤ)^t.card) = if s=∅ then 1 else 0 := by
  classical
  have h := Finset.prod_sub (f := fun _ : B => (1:ℤ)) (g := fun _ => (1:ℤ)) s
  simp only [Finset.prod_const_one,mul_one,sub_self] at h
  rw [← h]
  by_cases hs : s=∅
  · simp [hs]
  · obtain ⟨i,hi⟩ := Finset.nonempty_iff_ne_empty.mpr hs
    rw [if_neg hs, Finset.prod_eq_zero hi (rfl : (0:ℤ)=0)]

/-- Exact paired-sum cancellation and defect marker factorization with
arbitrary additive groups (not just integer shadows). -/
theorem opposite_pair_defect {A : Type*} [AddCommGroup A] [DecidableEq A]
    (pairs : I → A) (single target : A) (z : ℂ) :
    (if (∑ i,(pairs i+(-pairs i)))+single=target then 1 else z) =
      (if single=target then 1 else z) := by simp only [add_neg_cancel,Finset.sum_const_zero,zero_add]

/-- Hamming defects for identical target calendars split across two
disjoint date blocks, with exact cardinality, no independence. -/
theorem hamming_defect_union {A T : Type*} [DecidableEq A] [DecidableEq T]
    (s t : Finset T) (hst : Disjoint s t) (f g : T → A) :
    ((s∪t).filter (fun i => f i≠g i)).card =
      (s.filter (fun i => f i≠g i)).card+(t.filter (fun i => f i≠g i)).card := by
  rw [Finset.filter_union, Finset.card_union_of_disjoint]
  exact hst.mono (Finset.filter_subset _ _) (Finset.filter_subset _ _)

/-- Exact scalar factor of the actual paired/singleton mask at one
matrix entry. Pair charges vanish on the allowed opposite-pair graph. -/
theorem paired_activity_entry {A : Type*} [AddCommGroup A] [DecidableEq A]
    (pairCharge singleton target : A) (w z : ℂ) :
    (if pairCharge=0 then w*(if pairCharge+singleton=target then 1 else z) else 0) =
      (if pairCharge=0 then w*(if singleton=target then 1 else z) else 0) := by
  by_cases h : pairCharge=0 <;> simp [h]

end Hamming

section Coverage
variable {X Y T : Type*} [Fintype X] [Fintype Y] [DecidableEq Y] [Fintype T] [DecidableEq T]

omit [Fintype Y] [Fintype T] [DecidableEq T] in
/-- Finite template-library capacity: union of all admitted targets for
a fixed source, without any disjointness assumption. -/
theorem template_union_card (L : Finset T) (F : T → Finset Y) (K : ℕ)
    (h : ∀ t ∈ L,(F t).card≤K) :
    (L.biUnion F).card≤L.card*K := by
  calc
    _ ≤ ∑ t ∈ L,(F t).card := Finset.card_biUnion_le
    _ ≤ ∑ _t ∈ L,K := Finset.sum_le_sum h
    _ = _ := by simp

/-- One bad typical-root contribution is counted once, even when the
template library has many members. Exact finite weighted bound. -/
theorem typical_target_mass (F : Finset Y) (good : Y → Bool) (w : Y → ℝ)
    (p B : ℝ) (hp : 0≤p) (hw : ∀ y,0≤w y)
    (hgood : ∀ y,good y=true→w y≤p)
    (hbad : (∑ y ∈ Finset.univ.filter (fun y=>good y=false),w y)≤B) :
    (∑ y ∈ F,w y) ≤ (F.card:ℝ)*p+B := by
  classical
  have hdis : Disjoint (F.filter (fun y=>good y=true)) (F.filter (fun y=>good y=false)) := by
    rw [Finset.disjoint_left]
    intro y h1 h2
    simp_all
  have hcov : (F.filter (fun y=>good y=true))∪(F.filter (fun y=>good y=false))=F := by
    ext y; cases h : good y <;> simp [h]
  rw [← hcov, Finset.sum_union hdis]
  have h1 : (∑ y ∈ F.filter (fun y=>good y=true),w y)≤(F.card:ℝ)*p := by
    calc
      _ ≤ ∑ _y ∈ F.filter (fun y=>good y=true),p := Finset.sum_le_sum (fun y hy=>hgood y (Finset.mem_filter.mp hy).2)
      _ ≤ _ := by
        simp only [Finset.sum_const,nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast (Finset.card_filter_le F (fun y=>good y=true))) hp
  have h2 : (∑ y ∈ F.filter (fun y=>good y=false),w y)≤B :=
    (Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset_filter _ (Finset.subset_univ _)) (fun y _ _=>hw y)).trans hbad
  have hc : ((F.filter (fun y=>good y=true))∪(F.filter (fun y=>good y=false))).card=F.card := congrArg Finset.card hcov
  rw [hc]
  exact add_le_add h1 h2

/-- With arbitrary nonnegative source probability weights totaling one,
a uniform target bound integrates once, not once per source. -/
theorem integrate_conditional_target (μ q : X → ℝ) (B : ℝ)
    (hμ : ∀ x,0≤μ x) (h : ∑ x,μ x=1) (hq : ∀ x,q x≤B) :
    (∑ x,μ x*q x)≤B := by
  calc
    _ ≤ ∑ x,μ x*B := Finset.sum_le_sum (fun x _=>mul_le_mul_of_nonneg_left (hq x) (hμ x))
    _ = _ := by rw [← Finset.sum_mul,h,one_mul]

/-- Actual finite bad-cell fibre capacity from an injection into the
specified k bad-date cells, with K labels per cell. -/
theorem bad_cell_fibre_card (k K : ℕ) (code : X → (Fin k → Fin K))
    (h : Function.Injective code) :
    Fintype.card X ≤ K^k := by
  simpa [Fintype.card_pi_const] using Fintype.card_le_of_injective code h

/-- The full -I affine template library has exactly one parameter v=x+y
for every source-target pair, over arbitrary additive groups. -/
theorem inversion_template_unique {A : Type*} [AddCommGroup A] (x y : A) :
    ∃! v : A, y=-x+v := by
  refine ⟨x+y,?_,?_⟩
  · abel
  · intro v hv
    rw [hv]
    abel

end Coverage
end Bgs.PhasePortCoverageConstituents

#print axioms Bgs.PhasePortCoverageConstituents.rms_transport
#print axioms Bgs.PhasePortCoverageConstituents.path_charge_balanced
#print axioms Bgs.PhasePortCoverageConstituents.path_charge_l1
#print axioms Bgs.PhasePortCoverageConstituents.path_charge_linear
#print axioms Bgs.PhasePortCoverageConstituents.path_phase_product
#print axioms Bgs.PhasePortCoverageConstituents.common_phase_cancels
#print axioms Bgs.PhasePortCoverageConstituents.diagonal_covariance_quadratic
#print axioms Bgs.PhasePortCoverageConstituents.path_charge_square_budget
#print axioms Bgs.PhasePortCoverageConstituents.count_vector_union
#print axioms Bgs.PhasePortCoverageConstituents.phase_port_unitary
#print axioms Bgs.PhasePortCoverageConstituents.phase_port_trace
#print axioms Bgs.PhasePortCoverageConstituents.phase_port_intensity
#print axioms Bgs.PhasePortCoverageConstituents.two_sector_product
#print axioms Bgs.PhasePortCoverageConstituents.channel_product
#print axioms Bgs.PhasePortCoverageConstituents.coordinate_port_unit_multiplier
#print axioms Bgs.PhasePortCoverageConstituents.retained_positive_clock_sum
#print axioms Bgs.PhasePortCoverageConstituents.coordinate_port_rank
#print axioms Bgs.PhasePortCoverageConstituents.rank_port_word
#print axioms Bgs.PhasePortCoverageConstituents.coordinate_port_average
#print axioms Bgs.PhasePortCoverageConstituents.matching_subset_cancellation
#print axioms Bgs.PhasePortCoverageConstituents.opposite_pair_defect
#print axioms Bgs.PhasePortCoverageConstituents.hamming_defect_union
#print axioms Bgs.PhasePortCoverageConstituents.paired_activity_entry
#print axioms Bgs.PhasePortCoverageConstituents.template_union_card
#print axioms Bgs.PhasePortCoverageConstituents.typical_target_mass
#print axioms Bgs.PhasePortCoverageConstituents.integrate_conditional_target
#print axioms Bgs.PhasePortCoverageConstituents.bad_cell_fibre_card
#print axioms Bgs.PhasePortCoverageConstituents.inversion_template_unique
