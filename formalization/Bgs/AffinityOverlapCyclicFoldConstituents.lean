import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.ZMod.Basic

/-! Exact finite constituents of affinity counting, overlap Fourier/return
criteria, weighted containment and cyclic displacement folding. -/
namespace Bgs.AffinityOverlapCyclicFoldConstituents
open scoped BigOperators

section Affinity
variable {I : Type*} [Fintype I]

/-- A translated finite orbit average is unchanged by the permuted root. -/
theorem translated_root_average (p : Equiv.Perm I) (f : I→ℝ) :
    (∑ i,f (p i))=∑ i,f i := Equiv.sum_comp p f

/-- Full orbit log sum averages exactly to the number of steps times its
one-date average, even when there are short periodic orbits. -/
theorem orbit_log_sum (p : ℕ→Equiv.Perm I) (f : I→ℝ) (m : ℕ) :
    (∑ i,∑ j∈Finset.range m,f (p j i))=m*∑ i,f i := by
  rw [Finset.sum_comm]
  simp_rw [translated_root_average]
  simp

/-- Actual exceptional support bound from the uniform positive affinity floor
and weighted squared excess budget. -/
theorem weighted_exceptional_count [DecidableEq I] (W E : I→ℝ)
    (w t q B : ℝ) (hw : 0≤w) (ht : 0<t) (hW : ∀ i,w≤W i)
    (h : ∑ i,(W i)^2*(max (E i-q) 0)^2≤B) :
    ((Finset.univ.filter (fun i=>q+t<E i)).card:ℝ)*w^2*t^2≤B := by
  classical
  let S := Finset.univ.filter (fun i=>q+t<E i)
  have hs : ∀ i∈S,w^2*t^2≤(W i)^2*(max (E i-q) 0)^2 := by
    intro i hi
    have he : t≤max (E i-q) 0 := by
      have hh := (Finset.mem_filter.mp hi).2
      exact (by linarith : t≤E i-q).trans (le_max_left _ _)
    exact mul_le_mul (pow_le_pow_left₀ hw (hW i) _) (pow_le_pow_left₀ ht.le he _) (sq_nonneg _) (sq_nonneg _)
  calc
    _ = ∑ i∈S,w^2*t^2 := by simp [S,mul_assoc]
    _ ≤ ∑ i∈S,(W i)^2*(max (E i-q) 0)^2 := Finset.sum_le_sum hs
    _ ≤ ∑ i,(W i)^2*(max (E i-q) 0)^2 := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun _ _ _=>mul_nonneg (sq_nonneg _) (sq_nonneg _))
    _ ≤ B := h

omit [Fintype I] in
/-- Exact count-Cauchy version for arbitrary selected libraries. -/
theorem arbitrary_library_budget (S : Finset I) (W E : I→ℝ)
    (w q : ℝ) (hw : 0≤w) (hW : ∀ i∈S,w≤W i) :
    w^2*(∑ i∈S,max (E i-q) 0)^2 ≤
      (S.card:ℝ)*∑ i∈S,(W i)^2*(max (E i-q) 0)^2 := by
  have h1 := Finset.sum_mul_sq_le_sq_mul_sq S (fun i=>max (E i-q) 0) (fun _=>(1:ℝ))
  simp at h1
  have h2 : ∑ i∈S,w^2*(max (E i-q) 0)^2≤∑ i∈S,(W i)^2*(max (E i-q) 0)^2 := by
    apply Finset.sum_le_sum
    intro i hi
    exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hw (hW i hi) _) (sq_nonneg _)
  have h3 := mul_le_mul_of_nonneg_left h1 (sq_nonneg w)
  have h4 := mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg S.card : (0:ℝ)≤S.card)
  rw [←Finset.mul_sum] at h4
  nlinarith

omit [Fintype I] in
theorem weighted_library_cauchy (S : Finset I) (W E : I→ℝ) (q : ℝ) :
    (∑ i∈S,W i*max (E i-q) 0)^2 ≤
      (S.card:ℝ)*∑ i∈S,(W i)^2*(max (E i-q) 0)^2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq S (fun i=>W i*max (E i-q) 0) (fun _=>(1:ℝ))
  simpa [mul_pow,mul_comm] using h

/-- Exact discriminant scaling for every Pell-form power with determinant
one. This is the annihilator arithmetic, not the analytic Haar approximation. -/
theorem annihilator_quadratic_scale (a b x y : ℤ) (h : a*a-2*b*b=1) :
    2*((a-1)*x+b*y)^2-(2*b*x+(a-1)*y)^2=(2-2*a)*(2*x*x-y*y) := by
  linear_combination (2*x*x-y*y)*h

/-- Exact determinant-one Pell multiplication preserves the power form. -/
theorem pell_power_multiply (a b c d : ℤ) (h : a*a-2*b*b=1) (h' : c*c-2*d*d=1) :
    (a*c+2*b*d)^2-2*(a*d+b*c)^2=1 := by
  linear_combination (c*c-2*d*d)*h+h'

/-- The anisotropic quadratic form controls the Euclidean frequency size. -/
theorem quadratic_frequency_floor (x y D q : ℤ) (hD : 0≤D) (hq : q≠0)
    (h : 2*x*x-y*y= -D*q) :
    D≤2*(x*x+y*y) := by
  have hh : 1≤|q| := by
    by_contra! hc
    have hz : |q|=0 := by have hn := abs_nonneg q; omega
    exact hq (abs_eq_zero.mp hz)
  have hq' : |2*x*x-y*y|=D*|q| := by rw [h,neg_mul,abs_neg,abs_mul,abs_of_nonneg hD]
  have hd := mul_le_mul_of_nonneg_left hh hD
  have hu : |2*x*x-y*y|≤2*(x*x+y*y) := by
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg x,sq_nonneg y]
  nlinarith

end Affinity

section Overlap
variable {I A : Type*} [Fintype I] [Fintype A]

/-- Actual finite intensity overlap Fourier identity, before any spectral
asymptotic or probabilistic interpretation. -/
theorem overlap_fourier (p : I→A→ℝ) (z : A→ℂ) :
    (∑ a,∑ b, (∑ i,(p i a:ℂ)*(p i b:ℂ))*(z a*star (z b))) =
      ∑ i,(∑ a,(p i a:ℂ)*z a)*star (∑ b,(p i b:ℂ)*z b) := by
  simp_rw [Finset.sum_mul,star_sum,star_mul,Complex.star_def,Complex.conj_ofReal,Finset.mul_sum]
  calc
    _ = ∑ a,∑ i,∑ b,(p i a:ℂ)*(p i b:ℂ)*(z a*(starRingEnd ℂ) (z b)) := by
      apply Finset.sum_congr rfl
      intro a _
      rw [Finset.sum_comm]
    _ = ∑ i,∑ a,∑ b,(p i a:ℂ)*(p i b:ℂ)*(z a*(starRingEnd ℂ) (z b)) := by rw [Finset.sum_comm]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro a _
      apply Finset.sum_congr rfl
      intro b _
      ring

/-- Exact total mass of the overlap Gram without presuming p is unistochastic;
the actual row normalization is explicit. -/
theorem overlap_total_mass (p : I→A→ℝ) (h : ∀ i,∑ a,p i a=1) :
    (∑ a,∑ b,∑ i,p i a*p i b)=Fintype.card I := by
  calc
    _ = ∑ a,∑ i,∑ b,p i a*p i b := by
      apply Finset.sum_congr rfl
      intro a _
      rw [Finset.sum_comm]
    _ = ∑ i,∑ a,∑ b,p i a*p i b := by rw [Finset.sum_comm]
    _ = _ := by simp [← Finset.mul_sum,h]

/-- The actual coherent diagonal return bounds the unweighted trace square. -/
theorem diagonal_return_trace_bound (a : I→ℂ) :
    ‖∑ i,a i‖^2 ≤ (Fintype.card I:ℝ)*∑ i,‖a i‖^2 := by
  exact (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) _).trans (by
    have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i=>‖a i‖) (fun _=>(1:ℝ))
    simpa [mul_comm] using h)

omit [Fintype I] in
/-- The finite cosine-translated Abel polynomial is always dominated by
its central value when all return coefficients are nonnegative. -/
theorem translated_positive_return (s : Finset I) (w T c : I→ℝ)
    (hw : ∀ i∈s,0≤w i) (hT : ∀ i∈s,0≤T i) (hc : ∀ i∈s,c i≤1) :
    (∑ i∈s,w i*T i*c i)≤∑ i∈s,w i*T i := by
  apply Finset.sum_le_sum
  intro i hi
  simpa using mul_le_mul_of_nonneg_left (hc i hi) (mul_nonneg (hw i hi) (hT i hi))

omit [Fintype I] in
/-- Positive Fejér block implication at arbitrary translations, with the
actual weight lower bound supplied on the retained middle interval. -/
theorem fejer_middle_block (s t : Finset I) (w T : I→ℝ)
    (hst : s⊆t) (hw : ∀ i∈t,0≤w i) (hT : ∀ i∈t,0≤T i)
    (hhalf : ∀ i∈s,1/2≤w i) (B : ℝ) (hB : ∑ i∈t,w i*T i≤B) :
    (∑ i∈s,T i)≤2*B := by
  have h : (1/2:ℝ)*(∑ i∈s,T i)≤∑ i∈s,w i*T i := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun i hi=>mul_le_mul_of_nonneg_right (hhalf i hi) (hT i (hst hi)))
  have hh := Finset.sum_le_sum_of_subset_of_nonneg hst (fun i hi _=>mul_nonneg (hw i hi) (hT i hi))
  linarith

/-- Weighted cluster lower bound under exact finite partition, supplying
only normalized row mass. This is the companion's obstruction algebra. -/
theorem cluster_weighted_floor {J : Type*} [Fintype J] [DecidableEq J]
    (cluster : A→J) (p : I→A→ℝ) (h : ∀ i,∑ a,p i a=1) :
    (Fintype.card I:ℝ)≤(Fintype.card J:ℝ)*
      ∑ i,∑ j,(∑ a∈Finset.univ.filter (fun a=>cluster a=j),p i a)^2 := by
  classical
  rw [Finset.mul_sum]
  have hsum (i : I) : (∑ j,∑ a∈Finset.univ.filter (fun a=>cluster a=j),p i a)=1 := by
    simp_rw [Finset.sum_filter]
    rw [Finset.sum_comm]
    simp [h]
  calc
    _ = ∑ _i : I,(1:ℝ) := by simp
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      have hh := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
        (fun j=>∑ a∈Finset.univ.filter (fun a=>cluster a=j),p i a) (fun _=>(1:ℝ))
      simpa [hsum i,mul_comm] using hh

end Overlap

section Weighted
variable {I J : Type*} [Fintype I] [Fintype J]

/-- Actual weighted-row containment, over ANY commutative ring, no rank
or division assumption. -/
theorem weighted_row_containment {R : Type*} [CommRing R]
    (A : J→I→R) (b l : J→R) (ε x : I→R)
    (hA : ∀ j,∑ i,A j i*x i=b j) (hl : ∀ i,∑ j,l j*A j i=ε i) :
    (∑ i,ε i*x i)=∑ j,l j*b j := by
  simp_rw [← hl,Finset.sum_mul]
  rw [Finset.sum_comm]
  simp_rw [mul_assoc,← Finset.mul_sum,hA]

/-- Atom-constant weighted row gives zero when the partition fibers have
zero total, with potentially arbitrary modular weight values. -/
theorem atom_constant_zero {R : Type*} [CommRing R] [DecidableEq J]
    (a : I→J) (w : J→R) (x : I→R)
    (h : ∀ j,∑ i∈Finset.univ.filter (fun i=>a i=j),x i=0) :
    (∑ i,w (a i)*x i)=0 := by
  classical
  calc
    _ = ∑ i,∑ j,if a i=j then w j*x i else 0 := by simp
    _ = _ := by
      rw [Finset.sum_comm]
      simp_rw [← Finset.sum_filter,← Finset.mul_sum,h,mul_zero]
      simp

omit [Fintype I] in
/-- Finite low-layer coefficient Cauchy estimate, with actual radial
weights and explicit lower bound rho^J on those weights. -/
theorem low_layer_radial_cauchy (s : Finset I) (c r : I→ℝ) (ρ : ℝ)
    (hρ : 0≤ρ) (hr : ∀ i∈s,ρ≤r i) (hc : ∀ i∈s,0≤c i) :
    ρ^2*(∑ i∈s,c i)^2≤(s.card:ℝ)*∑ i∈s,(r i*c i)^2 := by
  have h : ρ*(∑ i∈s,c i)≤∑ i∈s,r i*c i := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun i hi=>mul_le_mul_of_nonneg_right (hr i hi) (hc i hi))
  have hh := pow_le_pow_left₀ (mul_nonneg hρ (Finset.sum_nonneg hc)) h 2
  rw [mul_pow] at hh
  exact hh.trans (by
    have hp := Finset.sum_mul_sq_le_sq_mul_sq s (fun i=>r i*c i) (fun _=>(1:ℝ))
    simpa [mul_comm] using hp)

/-- Finite polynomial radial Parseval under explicit unit circle quadrature
orthogonality, exact weighted complex coefficient identity. -/
theorem finite_polynomial_parseval [DecidableEq I] (c : I→ℂ) (χ : J→I→ℂ)
    (h : ∀ i k,∑ j,χ j i*star (χ j k)=if i=k then (Fintype.card J:ℂ) else 0) :
    (∑ j,(∑ i,c i*χ j i)*star (∑ i,c i*χ j i)) =
      (Fintype.card J:ℂ)*∑ i,c i*star (c i) := by
  classical
  simp_rw [star_sum,star_mul,Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ i,∑ k,∑ j,c i*star (c k)*(χ j i*star (χ j k)) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro k _
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = _ := by
      simp_rw [← Finset.mul_sum,h]
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_eq_single i]
      · simp; ring
      · intro k _ hk; simp [Ne.symm hk]
      · simp

end Weighted

section Fold
variable {A : Type*} [AddCommGroup A]

/-- Affine block update, retaining arbitrary common integer q. -/
def evolve (T : A→+A) (w : ℕ→A) (q K : A) : ℕ→A
  | 0=>K
  | n+1=>T (evolve T w q K n)+w n-q

/-- The exact recurrence comparison between the arbitrary initial K and
the zero-start forced chronology, and the affine common q sum. -/
theorem affine_evolution_split (T : A→+A) (w : ℕ→A) (q K : A) (n : ℕ) :
    evolve T w q K n=evolve T (fun _=>0) 0 K n + evolve T w 0 0 n - evolve T (fun _=>q) 0 0 n := by
  induction n with
  | zero => simp [evolve]
  | succ n ih =>
    simp only [evolve,map_add,map_sub,add_zero,sub_zero,ih]
    abel

/-- Exact constant-input geometric map is additive. -/
theorem geometric_input_add (T : A→+A) (q r : A) (n : ℕ) :
    evolve T (fun _=>q+r) 0 0 n =
      evolve T (fun _=>q) 0 0 n + evolve T (fun _=>r) 0 0 n := by
  induction n with
  | zero => simp [evolve]
  | succ n ih => simp only [evolve,sub_zero,ih,map_add]; abel

theorem geometric_input_neg (T : A→+A) (q : A) (n : ℕ) :
    evolve T (fun _=> -q) 0 0 n = -evolve T (fun _=>q) 0 0 n := by
  induction n with
  | zero => simp [evolve]
  | succ n ih => simp only [evolve,sub_zero,ih,map_neg]; abel

/-- Exact geometric telescoping of a power minus identity, including all
integer lattice coordinates; no field or diagonalization assumption. -/
theorem geometric_power_difference (T : A→+A) (K : A) (n : ℕ) :
    evolve T (fun _=>0) 0 K n-K =
      evolve T (fun _=>T K-K) 0 0 n := by
  induction n with
  | zero => simp [evolve]
  | succ n ih =>
    simp only [evolve,add_zero,sub_zero]
    rw [← ih,map_sub]
    abel

/-- Exact proper-period subgroup fold: forced total belongs to the image
of the geometric map iff a closed affine block recurrence exists. -/
theorem cyclic_fold_iff (T : A→+A) (w : ℕ→A) (n : ℕ) :
    (∃ q,evolve T w 0 0 n=evolve T (fun _=>q) 0 0 n) ↔
      ∃ q K,evolve T w q K n=K := by
  have hz : evolve T (fun _=>0) 0 0 n=0 := by
    induction n with
    | zero => rfl
    | succ n ih => simp [evolve,ih]
  constructor
  · rintro ⟨q,h⟩
    refine ⟨q,0,?_⟩
    rw [affine_evolution_split,h,hz,zero_add,sub_self]
  · rintro ⟨q,K,h⟩
    rw [affine_evolution_split] at h
    refine ⟨q+ -(T K-K),?_⟩
    rw [geometric_input_add,geometric_input_neg,← geometric_power_difference]
    -- all terms in the closed recurrence are retained, with no uniqueness claim
    have hh : evolve T w 0 0 n= evolve T (fun _=>q) 0 0 n + -(evolve T (fun _=>0) 0 K n-K) := by
      calc
        _ = (evolve T (fun _=>0) 0 K n+evolve T w 0 0 n-evolve T (fun _=>q) 0 0 n)
          +(evolve T (fun _=>q) 0 0 n-evolve T (fun _=>0) 0 K n) := by abel
        _ = _ := by rw [h]; abel
    exact hh

/-- Exact reconstruction of a common seam offset from equal cyclic differences. -/
theorem seam_offset_difference (a b c d : A) (h : b-a=d-c) : b-d=a-c := by
  calc
    b-d = (b-a)+(a-d) := by abel
    _ = (d-c)+(a-d) := by rw [h]
    _ = a-c := by abel

/-- Exact transported difference label with shared linear map. -/
theorem transported_difference (T : A→+A) (u v a b r : A) (h : v-u=r) :
    (T v+b)-(T u+a)=T r+(b-a) := by
  rw [←h,map_sub]
  abel

/-- The cyclic sum of all successive differences is zero, for arbitrary
finite cycles represented by a permutation. -/
theorem cyclic_difference_sum {I : Type*} [Fintype I] (p : Equiv.Perm I) (K : I→A) :
    (∑ i,(K (p i)-K i))=0 := by
  rw [Finset.sum_sub_distrib,Equiv.sum_comp p K,sub_self]

/-- Shifted centre update is exact if both actual path and difference
innovation recurrences hold. -/
theorem center_transport (T : A→+A) (d₁ d₂ n₁ n₂ r : A) :
    (T d₂+n₂)-(T d₁+n₁)-(T r+n₂-n₁)=T (d₂-d₁-r) := by
  simp_rw [map_sub]
  abel

end Fold
end Bgs.AffinityOverlapCyclicFoldConstituents


#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.translated_root_average
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.orbit_log_sum
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.weighted_exceptional_count
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.arbitrary_library_budget
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.weighted_library_cauchy
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.annihilator_quadratic_scale
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.pell_power_multiply
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.quadratic_frequency_floor
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.overlap_fourier
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.overlap_total_mass
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.diagonal_return_trace_bound
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.translated_positive_return
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.fejer_middle_block
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.cluster_weighted_floor
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.weighted_row_containment
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.atom_constant_zero
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.low_layer_radial_cauchy
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.finite_polynomial_parseval
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.affine_evolution_split
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.geometric_input_add
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.geometric_input_neg
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.geometric_power_difference
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.cyclic_fold_iff
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.seam_offset_difference
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.transported_difference
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.cyclic_difference_sum
#print axioms Bgs.AffinityOverlapCyclicFoldConstituents.center_transport
