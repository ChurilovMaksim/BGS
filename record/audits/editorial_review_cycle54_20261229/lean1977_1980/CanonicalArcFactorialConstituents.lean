import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Topology.Instances.Real.Lemmas

/-! Finite transport, covariance, subgroup affine and factorial counting
constituents. The literal continuous representative is used. -/
namespace Bgs.CanonicalArcFactorialConstituents
open scoped BigOperators

section Cubic
/-- The literal continuous compact weight, not a sampled or a.e. modified
representative. -/
noncomputable def canonicalWeight (x : ℝ) : ℝ := 16*(max (1-4*|x-3/2|) 0)^2

theorem canonical_weight_continuous : Continuous canonicalWeight := by
  unfold canonicalWeight
  fun_prop

theorem derivative_weight_continuous : Continuous (fun x=>x*canonicalWeight x) :=
  continuous_id.mul canonical_weight_continuous

theorem canonical_weight_breakpoints :
    canonicalWeight (5/4)=0 ∧ canonicalWeight (3/2)=16 ∧ canonicalWeight (7/4)=0 := by
  norm_num [canonicalWeight,max_def,abs_of_nonneg,abs_of_nonpos]

theorem canonical_weight_zero_outside (x : ℝ) (h : x≤5/4 ∨ 7/4≤x) :
    canonicalWeight x=0 := by
  unfold canonicalWeight
  have h' : 1-4*|x-3/2|≤0 := by
    rcases h with h|h
    · rw [abs_of_nonpos (by linarith)]
      linarith
    · rw [abs_of_nonneg (by linarith)]
      linarith
  rw [max_eq_right h']; ring

/-- Exact finite two-difference Fourier multiplier for any cyclic
translation; no a.e. representative is substituted. -/
theorem finite_second_difference {G : Type*} [AddCommGroup G] [Fintype G]
    (f χ : G→ℂ) (h : G) (hχ : ∀ x y,χ (x+y)=χ x*χ y) :
    (∑ x,(f (x+h)-2*f x+f (x-h))*χ x)=
      (χ (-h)+χ h-2)*(∑ x,f x*χ x) := by
  have hp : (∑ x,f (x+h)*χ x)=χ (-h)*(∑ x,f x*χ x) := by
    calc
      _ = ∑ x,f x*χ (x-h) := by
        simpa [add_sub_cancel_right] using Equiv.sum_comp (Equiv.addRight h) (fun x=>f x*χ (x-h))
      _ = _ := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro x _
        rw [sub_eq_add_neg,hχ]
        ring
  have hn : (∑ x,f (x-h)*χ x)=χ h*(∑ x,f x*χ x) := by
    calc
      _ = ∑ x,f x*χ (x+h) := by
        simpa [sub_eq_add_neg,add_assoc] using Equiv.sum_comp (Equiv.addRight (-h)) (fun x=>f x*χ (x+h))
      _ = _ := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro x _
        rw [hχ]; ring
  simp_rw [add_mul,sub_mul,Finset.sum_add_distrib,Finset.sum_sub_distrib,mul_assoc,← Finset.mul_sum]
  rw [hp,hn]
  ring

/-- Source row occupancy cubes are paid only once. -/
theorem sum_cube_le_cube_sum {I : Type*} (S : Finset I) (f : I→ℝ)
    (h : ∀ i∈S,0≤f i) : (∑ i∈S,(f i)^3)≤(∑ i∈S,f i)^3 := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    rw [Finset.sum_insert ha,Finset.sum_insert ha]
    have hf := h a (Finset.mem_insert_self a S)
    have hs : ∀ i∈S,0≤f i := fun i hi=>h i (Finset.mem_insert_of_mem hi)
    have hS := Finset.sum_nonneg hs
    have hh := ih hs
    nlinarith [mul_nonneg hf (sq_nonneg (∑ i∈S,f i)),mul_nonneg hS (sq_nonneg (f a))]

/-- Corrected optimizer branch: the transport cube never exceeds the
cube of true incoming energy when every bad point costs at least one. -/
theorem incoming_cube_energy {I : Type*} (S : Finset I) (x : I→ℝ)
    (h : ∀ i∈S,0≤x i) (E : ℝ) (hE : ∑ i∈S,x i≤E) :
    (∑ i∈S,(x i)^3)≤E^3 :=
  (sum_cube_le_cube_sum S x h).trans
    (pow_le_pow_left₀ (Finset.sum_nonneg h) hE _)

theorem source_cube_conservation {I J : Type*} [Fintype I] [Fintype J]
    (x : I→J→ℝ) (s : I→ℝ) (hx : ∀ i j,0≤x i j) (hs : ∀ i,∑ j,x i j≤s i) :
    (∑ j,∑ i,(x i j)^3)≤∑ i,(s i)^3 := by
  rw [Finset.sum_comm]
  exact Finset.sum_le_sum (fun i _=>incoming_cube_energy Finset.univ (x i) (fun j _=>hx i j) (s i) (hs i))

/-- Squared bad occupancy bound using first and third moments, exact
without assuming a destination occupancy cap. -/
theorem bad_occupancy_cauchy {I : Type*} [Fintype I] (b : I→ℝ) (h : ∀ i,0≤b i) :
    (∑ i,(b i)^2)^2≤(∑ i,b i)*(∑ i,(b i)^3) := by
  have hs (i : I) : Real.sqrt (b i)*Real.sqrt (b i)=b i := by
    rw [← pow_two,Real.sq_sqrt (h i)]
  have hh := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
    (fun i=>Real.sqrt (b i)) (fun i=>b i*Real.sqrt (b i))
  have h1 (i : I) : Real.sqrt (b i)*(b i*Real.sqrt (b i))=(b i)^2 := by
    calc
      _ = b i*(Real.sqrt (b i)*Real.sqrt (b i)) := by ring
      _ = _ := by rw [hs]; ring
  have h2 (i : I) : (b i*Real.sqrt (b i))^2=(b i)^3 := by
    rw [mul_pow,Real.sq_sqrt (h i)]
    ring
  simpa [h1,h2,Real.sq_sqrt,h] using hh

end Cubic

section Arc
variable {I J : Type*} [Fintype I] [Fintype J]

/-- Finite exact real-centered second moment identity. -/
theorem centered_energy (x : I→ℝ) (m N : ℝ) (hN : (Fintype.card I:ℝ)=N)
    (hm : ∑ i,x i=N*m) :
    (∑ i,(x i-m)^2)=(∑ i,x i^2)-N*m^2 := by
  have h : ∀ i,(x i-m)^2=x i^2-2*m*x i+m^2 := by intro i; ring
  simp_rw [h,Finset.sum_add_distrib,Finset.sum_sub_distrib,←Finset.mul_sum,hm]
  simp [hN]; ring

/-- Actual old-arc covariance quadratic identity for any finite
distribution including correlated and not mean-zero directions. -/
theorem covariance_trace_expansion (w : J→ℝ) (x : J→I→ℝ) (M : I→I→ℝ) :
    (∑ j,w j*(∑ a,∑ b,x j a*M a b*x j b)) =
      ∑ a,∑ b,M a b*(∑ j,w j*x j a*x j b) := by
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro b _
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- Diagonal independent covariance cap, for arbitrary real centered
directions. No finite variance law inferred without the hypothesis. -/
theorem diagonal_covariance_cap [DecidableEq I] (v x : I→ℝ) (ε : ℝ)
    (h : ∀ i,v i≤ε^2) :
    (∑ a,∑ b,x a*(if a=b then v a else 0)*x b)≤ε^2*∑ a,x a^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro a _
  rw [Finset.sum_eq_single a]
  · simp
    nlinarith [mul_le_mul_of_nonneg_right (h a) (sq_nonneg (x a))]
  · intro b _ hb; simp [Ne.symm hb]
  · simp

/-- Positive spectral cutoff rank budget: every removed eigenvalue
above threshold consumes that amount of the total trace. -/
theorem positive_cutoff_count (e : I→ℝ) (t : ℝ) (he : ∀ i,0≤e i) :
    (Finset.univ.filter (fun i=>t<e i)).card*t≤∑ i,e i := by
  classical
  let S := Finset.univ.filter (fun i=>t<e i)
  calc
    _ = ∑ i∈S,t := by simp [S]
    _ ≤ ∑ i∈S,e i := Finset.sum_le_sum (fun i hi=>(Finset.mem_filter.mp hi).2.le)
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _=>he i)

end Arc

section Subgroup

/-- Actual modular coset enumeration, expressed by unique Euclidean
quotient and remainder without a field hypothesis. -/
theorem subgroup_coset_membership (h K b : ℕ) (hh : 0<h) (hb : b<h*K) :
    b%h<h ∧ b/h<K ∧ b%h+h*(b/h)=b := by
  refine ⟨Nat.mod_lt _ hh,?_,Nat.mod_add_div _ _⟩
  exact (Nat.div_lt_iff_lt_mul hh).2 (by simpa [Nat.mul_comm] using hb)

theorem subgroup_coset_injective (h r u v : ℕ) (hh : 0<h)
    (he : r+h*u=r+h*v) : u=v := by
  apply Nat.eq_of_mul_eq_mul_left hh
  exact Nat.add_left_cancel he

/-- Exact enumeration of the two quotient coordinates, including composite
modulus h*K. -/
def subgroupCosetEquiv (h K : ℕ) (hh : 0<h) : Fin (h*K) ≃ Fin h×Fin K where
  toFun b := (⟨b.val%h,Nat.mod_lt _ hh⟩,
    ⟨b.val/h,(subgroup_coset_membership h K b.val hh b.isLt).2.1⟩)
  invFun ru := ⟨ru.1.val+h*ru.2.val,by
    have h1 : ru.1.val+h*ru.2.val<h*(ru.2.val+1) := by
      rw [Nat.mul_add,Nat.mul_one]
      omega
    exact h1.trans_le (Nat.mul_le_mul_left h (by have hu := ru.2.isLt; omega))⟩
  left_inv b := by
    apply Fin.ext
    exact Nat.mod_add_div _ _
  right_inv ru := by
    apply Prod.ext
    · apply Fin.ext
      change (ru.1.val+h*ru.2.val)%h=ru.1.val
      simp [Nat.add_mod,Nat.mul_mod_right,Nat.mod_eq_of_lt ru.1.isLt]
    · apply Fin.ext
      change (ru.1.val+h*ru.2.val)/h=ru.2.val
      rw [Nat.add_mul_div_left _ _ hh,Nat.div_eq_of_lt ru.1.isLt,zero_add]

/-- Every prescribed high residue has exactly h low coset representatives. -/
theorem high_residue_fibre_card (h K : ℕ) (hh : 0<h) (u : Fin K) :
    (Finset.univ.filter (fun b : Fin (h*K)=>(subgroupCosetEquiv h K hh b).2=u)).card=h := by
  classical
  let e := subgroupCosetEquiv h K hh
  have hset : Finset.map e.toEmbedding (Finset.univ.filter (fun b : Fin (h*K)=>(e b).2=u)) =
      Finset.univ.image (fun r : Fin h=>(r,u)) := by
    ext ru
    rcases ru with ⟨r,v⟩
    constructor
    · intro hv
      obtain ⟨b,hb,he⟩ := Finset.mem_map.mp hv
      have he' : (e b).2=v := congrArg Prod.snd he
      have hh' := (Finset.mem_filter.mp hb).2
      have hvu : v=u := he'.symm.trans hh'
      simp [hvu]
    · intro hv
      have hvu : v=u := by simpa [eq_comm] using hv
      refine Finset.mem_map.mpr ⟨e.symm (r,v),?_,e.apply_symm_apply _⟩
      simp [hvu]
  change (Finset.univ.filter (fun b : Fin (h*K)=>(e b).2=u)).card=h
  rw [← Finset.card_map e.toEmbedding,hset,Finset.card_image_of_injective]
  · simp
  · intro a b h; exact congrArg Prod.fst h

/-- The actual complete coset power splits in a noncommutative ring,
where all powers refer to one fixed element. -/
theorem coset_power_split {R : Type*} [Monoid R] (D : R) (r h u : ℕ) :
    D^(r+h*u)=D^r*(D^h)^u := by rw [pow_add,pow_mul]

/-- Transpose annihilator injectivity from surjectivity of the finite
constraint map, for arbitrary commutative rings; test at coordinate units. -/
theorem transpose_annihilator {R I J : Type*} [CommRing R]
    [Fintype I] [Fintype J] [DecidableEq J] (A : J→I→R) (ξ : J→R)
    (hsurj : Function.Surjective (fun x : I→R=>fun j=>∑ i,A j i*x i))
    (hξ : ∀ i,∑ j,ξ j*A j i=0) : ξ=0 := by
  classical
  funext j
  obtain ⟨x,hx⟩ := hsurj (fun k=>if k=j then 1 else 0)
  have hh : (∑ k,ξ k*(∑ i,A k i*x i))=0 := by
    simp_rw [Finset.mul_sum,← mul_assoc]
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul,hξ,zero_mul]
    simp
  have h' (k : J) : (∑ i,A k i*x i)=if k=j then 1 else 0 := congrFun hx k
  simp_rw [h'] at hh
  simpa using hh

/-- Exact modular signed-coordinate residue in a smaller quotient:
shifting by one whole subgroup stride changes only the high coordinate. -/
theorem coset_difference_divisible (h r u v : ℤ) :
    h∣(r+h*u)-(r+h*v) := by
  refine ⟨u-v,?_⟩; ring

end Subgroup

section Factorial
/-- Exact count of ordered labelled pairs, not distinct angle values;
the diagonal removal costs precisely the cardinality. -/
theorem distinct_label_pairs {I : Type*} [Fintype I] [DecidableEq I] :
    (Finset.univ.filter (fun ab:I×I=>ab.1≠ab.2)).card =
      Fintype.card I*(Fintype.card I-1) := by
  classical
  have h : (Finset.univ.filter (fun ab:I×I=>ab.1≠ab.2))=
      Finset.univ.biUnion (fun a : I=>(Finset.univ.erase a).image (fun b=>(a,b))) := by
    ext ab
    rcases ab with ⟨a,b⟩
    simp [Finset.mem_biUnion,ne_comm]
  rw [h,Finset.card_biUnion]
  · have hh (a : I) : ((Finset.univ.erase a).image (fun b=>(a,b))).card=Fintype.card I-1 := by
      rw [Finset.card_image_of_injective]
      · simp
      · intro x y h; exact congrArg Prod.snd h
    simp [hh]
  · intro a _ b _ hne
    change Disjoint _ _
    rw [Finset.disjoint_left]
    intro x hx hy
    obtain ⟨u,_,hu⟩ := Finset.mem_image.mp hx
    obtain ⟨v,_,hv⟩ := Finset.mem_image.mp hy
    exact hne (by simpa using congrArg Prod.fst (hu.trans hv.symm))

/-- Full falling-factorial count of distinct labels at arbitrary fixed
order. Coincident positions are not used in the membership condition. -/
theorem factorial_label_card {I : Type*} [Fintype I] [DecidableEq I] (k : ℕ) :
    Fintype.card (Fin k ↪ I)=(Fintype.card I).descFactorial k := by
  simp

/-- Exact upper bound for the aggregate number of ordered label tuples
with one or more bad labels; no independence among coordinates. -/
theorem bad_tuple_count {I J : Type*} [DecidableEq I] [Fintype I]
    [Fintype J] [DecidableEq J] (bad : Finset I) :
    (Finset.univ.filter (fun f:J→I=>∃ j,f j∈bad)).card ≤
      ∑ j : J,(Finset.univ.filter (fun f:J→I=>f j∈bad)).card := by
  classical
  have h : (Finset.univ.filter (fun f:J→I=>∃ j,f j∈bad)) =
      (Finset.univ : Finset J).biUnion (fun j=>(Finset.univ.filter (fun f:J→I=>f j∈bad))) := by
    ext x; simp [Finset.mem_biUnion]
  rw [h]
  exact Finset.card_biUnion_le

/-- Exact moment threshold denominator comparison for k≥2, s>k−1;
the real-power Hölder proof is separate. -/
theorem threshold_q_comparison (s k : ℝ) (hk : 2≤k) (hs : k<s+1) :
    1+(k-1)*s/(s-1)≤(k*(s-1)+1)/(s+1-k) := by
  have h1 : 0<s-1 := by linarith
  have h2 : 0<s+1-k := by linarith
  calc
    _ = ((s-1)+(k-1)*s)/(s-1) := by field_simp
    _ ≤ _ := by
      apply (div_le_div_iff₀ h1 h2).2
      nlinarith [mul_nonneg (mul_nonneg (by linarith : 0≤s) (by linarith : 0≤k-1)) (by linarith : 0≤k-2)]

end Factorial
end Bgs.CanonicalArcFactorialConstituents

#print axioms Bgs.CanonicalArcFactorialConstituents.canonical_weight_continuous
#print axioms Bgs.CanonicalArcFactorialConstituents.derivative_weight_continuous
#print axioms Bgs.CanonicalArcFactorialConstituents.canonical_weight_breakpoints
#print axioms Bgs.CanonicalArcFactorialConstituents.canonical_weight_zero_outside
#print axioms Bgs.CanonicalArcFactorialConstituents.finite_second_difference
#print axioms Bgs.CanonicalArcFactorialConstituents.sum_cube_le_cube_sum
#print axioms Bgs.CanonicalArcFactorialConstituents.incoming_cube_energy
#print axioms Bgs.CanonicalArcFactorialConstituents.source_cube_conservation
#print axioms Bgs.CanonicalArcFactorialConstituents.bad_occupancy_cauchy
#print axioms Bgs.CanonicalArcFactorialConstituents.centered_energy
#print axioms Bgs.CanonicalArcFactorialConstituents.covariance_trace_expansion
#print axioms Bgs.CanonicalArcFactorialConstituents.diagonal_covariance_cap
#print axioms Bgs.CanonicalArcFactorialConstituents.positive_cutoff_count
#print axioms Bgs.CanonicalArcFactorialConstituents.subgroup_coset_membership
#print axioms Bgs.CanonicalArcFactorialConstituents.subgroup_coset_injective
#print axioms Bgs.CanonicalArcFactorialConstituents.high_residue_fibre_card
#print axioms Bgs.CanonicalArcFactorialConstituents.coset_power_split
#print axioms Bgs.CanonicalArcFactorialConstituents.transpose_annihilator
#print axioms Bgs.CanonicalArcFactorialConstituents.coset_difference_divisible
#print axioms Bgs.CanonicalArcFactorialConstituents.distinct_label_pairs
#print axioms Bgs.CanonicalArcFactorialConstituents.factorial_label_card
#print axioms Bgs.CanonicalArcFactorialConstituents.bad_tuple_count
#print axioms Bgs.CanonicalArcFactorialConstituents.threshold_q_comparison
