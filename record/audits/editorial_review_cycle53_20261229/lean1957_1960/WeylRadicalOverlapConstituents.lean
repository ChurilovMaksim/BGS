import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Finite weighted coefficient/Sobolev algebra, bare radical autocorrelation,
synthetic charge moment and membership atom group identities. No native
semiclassical gap, Lindemann–Weierstrass formalization or BGS limit. -/
namespace Bgs.WeylRadicalOverlapConstituents
open scoped BigOperators
open Matrix

section Weyl
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Exact entrywise commutator of the finite diagonal Sobolev weight
with a general generator. No non-wrapping assumption on labels. -/
theorem weight_commutator_entry (w : I → ℂ) (L : Matrix I I ℂ) (i j : I) :
    (diagonal w*L-L*diagonal w) i j=(w i-w j)*L i j := by
  simp [Matrix.diagonal_mul,Matrix.mul_diagonal]
  ring

omit [DecidableEq I] in
/-- Actual skew-adjoint generator quadratic derivative algebra:
L* anti-self-adjoint converts the product derivative to a commutator. -/
theorem skew_weight_energy (W L : Matrix I I ℂ) (hL : Lᴴ=-L) :
    Lᴴ*W+W*L=W*L-L*W := by
  rw [hL,Matrix.neg_mul]
  abel

omit [DecidableEq I] in
/-- Weighted finite tail: if every rejected frequency has weight at least K,
its Euclidean squared mass costs at most the weighted energy. -/
theorem weighted_tail_energy (s : Finset I) (f : I → ℂ) (w : I → ℝ)
    (K : ℝ) (hK : 0<K) (h : ∀ i ∈ s,K≤w i) (_hw : ∀ i,0≤w i) :
    (∑ i ∈ s, ‖f i‖^2) ≤ (∑ i, w i^2*‖f i‖^2)/K^2 := by
  apply (le_div_iff₀ (sq_pos_of_pos hK)).2
  rw [Finset.sum_mul]
  calc
    _ ≤ ∑ i ∈ s, w i^2*‖f i‖^2 := by
      apply Finset.sum_le_sum
      intro i hi
      have hh := pow_le_pow_left₀ hK.le (h i hi) 2
      rw [mul_comm]
      exact mul_le_mul_of_nonneg_right hh (sq_nonneg _)
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _=>mul_nonneg (sq_nonneg _) (sq_nonneg _))

/-- Exact diagonal root-of-unity trace for the proper powers of the primitive
one-body Weyl seed. The nontrivial-power hypothesis is explicit. -/
theorem proper_weyl_seed_trace (n k : ℕ) (z : ℂ) (h : z^n=1) (hk : (z^k)≠1) :
    trace (diagonal (fun i : Fin n => (z^k)^i.val)) = 0 := by
  rw [Matrix.trace_diagonal,Fin.sum_univ_eq_sum_range]
  have hh : (z^k)^n=1 := by rw [← pow_mul,mul_comm, pow_mul,h,one_pow]
  -- The finite geometric-series identity in denominator-cleared form.
  apply (mul_right_cancel₀ (sub_ne_zero.mpr hk))
  rw [zero_mul,geom_sum_mul,hh,sub_self]

/-- Sequential projected-versus-free trajectories: actual finite norm
bound for arbitrary steps with given contraction property and missed mass.
No dimension or path-number multiplier. -/
theorem sequential_survival {E : Type*} [NormedAddCommGroup E]
    (x y : ℕ → E) (e : ℕ → ℝ)
    (h0 : x 0=y 0) (h : ∀ k, ‖x (k+1)-y (k+1)‖≤ ‖x k-y k‖+e k) (n : ℕ) :
    ‖x n-y n‖≤∑ k ∈ Finset.range n,e k := by
  induction n with
  | zero => simp [h0]
  | succ n ih => rw [Finset.sum_range_succ]; exact (h n).trans (add_le_add ih le_rfl)

/-- Actual norm retained by the sequential state once the exact free
trajectory is unit normalized. -/
theorem retained_state_norm {E : Type*} [NormedAddCommGroup E]
    (x y : E) (h : ‖y‖=1) (e : ℝ) (he : ‖x-y‖≤e) :
    1-e≤‖x‖ := by
  have hh := norm_sub_norm_le y x
  rw [h,norm_sub_rev] at hh
  linarith

omit [DecidableEq I] in
/-- Actual finite Schur squared operator estimate for nonnegative
entry majorants from row and column mass caps. No dimension factor. -/
theorem finite_schur_squared (A : Matrix I I ℝ) (x : I→ℝ) (C : ℝ)
    (hA : ∀ i j,0≤A i j) (hC : 0≤C)
    (hr : ∀ i, ∑ j,A i j≤C) (hc : ∀ j,∑ i,A i j≤C) :
    (∑ i,(∑ j,A i j*x j)^2)≤C^2*∑ j,x j^2 := by
  have hrow (i : I) :
      (∑ j,A i j*x j)^2≤C*(∑ j,A i j*x j^2) := by
    have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset I)
      (fun j=>Real.sqrt (A i j)) (fun j=>Real.sqrt (A i j)*x j)
    simp_rw [← mul_assoc,Real.mul_self_sqrt (hA i _),mul_pow,Real.sq_sqrt (hA i _)] at h
    exact h.trans (mul_le_mul_of_nonneg_right (hr i)
      (Finset.sum_nonneg (fun j _=>mul_nonneg (hA i j) (sq_nonneg _))))
  calc
    _ ≤ ∑ i,C*(∑ j,A i j*x j^2) := Finset.sum_le_sum (fun i _=>hrow i)
    _ = C*(∑ j,(∑ i,A i j)*x j^2) := by rw [← Finset.mul_sum, Finset.sum_comm]; simp_rw [← Finset.sum_mul]
    _ ≤ C*(∑ j,C*x j^2) := mul_le_mul_of_nonneg_left
        (Finset.sum_le_sum (fun j _=>mul_le_mul_of_nonneg_right (hc j) (sq_nonneg _))) hC
    _ = _ := by rw [← Finset.mul_sum,pow_two,mul_assoc]

end Weyl

section Radical
variable {A : Type*} [Fintype A] [AddCommGroup A]

/-- Exact bare arithmetic-radical phase invariance implies normalized
autocorrelation one (all complex amplitudes retained). -/
theorem radical_autocorrelation_one (b : A → ℂ) (v : A)
    (h : ∀ x,b (x+v)=b x) (hn : ∑ x, b x*star (b x)=1) :
    (∑ x, b (x+v)*star (b x))=1 := by simp_rw [h]; exact hn

/-- Complete displacement autocorrelation sum equals the full coherent
trace square, with no assumption that individual outside terms vanish. -/
theorem displacement_autocorrelation_sum (b : A → ℂ) :
    (∑ v, ∑ x, b (x+v)*star (b x))=(∑ x,b x)*star (∑ x,b x) := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_mul]
  have hh (x : A) : (∑ v, b (x+v))=∑ v,b v := Equiv.sum_comp (Equiv.addLeft x) b
  simp_rw [hh,← Finset.mul_sum,star_sum]

omit [AddCommGroup A] in
/-- Exact nonradical total cancellation given the full bare coherent mass
and the individual radical identities. -/
theorem outside_radical_zero [DecidableEq A] (K : Finset A) (C : A → ℂ)
    (h : ∑ v,C v=(K.card:ℂ)) (hk : ∀ v∈K,C v=1) :
    ∑ v ∈ (Finset.univ \ K),C v=0 := by
  have hs : (∑ v∈K,C v)=(K.card:ℂ) := by
    calc
      _ = ∑ _v∈K,(1:ℂ) := Finset.sum_congr rfl hk
      _ = _ := by simp
  have hh : (∑ v∈Finset.univ\K,C v)+(∑ v∈K,C v)=∑ v,C v := Finset.sum_sdiff K.subset_univ
  rw [hs,h] at hh
  exact add_right_cancel (hh.trans (zero_add _).symm)

/-- Exact complete pair partition into geometric/radical retained classes;
the nonradical remainder is the negative nonradical geometric subtotal
whenever the complete outside-radical subtotal vanishes. -/
theorem retained_cross_partition {X : Type*} (s : Finset X) (geo rad : X → Bool)
    (b : X → ℂ)
    (h : ∑ x∈s.filter (fun x=>rad x=false),b x=0) :
    (∑ x∈s.filter (fun x=>geo x=false ∧ rad x=false),b x)=
      -(∑ x∈s.filter (fun x=>geo x=true),b x-
        ∑ x∈s.filter (fun x=>geo x=true ∧ rad x=true),b x) := by
  classical
  let G := s.filter (fun x=>geo x=true)
  let K := s.filter (fun x=>rad x=false)
  let GK := s.filter (fun x=>geo x=true ∧ rad x=true)
  let GN := s.filter (fun x=>geo x=true ∧ rad x=false)
  let RN := s.filter (fun x=>geo x=false ∧ rad x=false)
  have hd1 : Disjoint GK GN := by
    rw [Finset.disjoint_left]
    intro x h1 h2
    simp [GK,GN] at h1 h2
    simp_all
  have hu1 : GK∪GN=G := by ext x; cases h1 : geo x <;> cases h2 : rad x <;> simp [GK,GN,G,h1,h2]
  have hd2 : Disjoint GN RN := by
    rw [Finset.disjoint_left]
    intro x h1 h2
    simp [GN,RN] at h1 h2
    simp_all
  have hu2 : GN∪RN=K := by ext x; cases h1 : geo x <;> cases h2 : rad x <;> simp [GN,RN,K,h1,h2]
  have h1 : (∑ x∈GK,b x)+∑ x∈GN,b x=∑ x∈G,b x := by rw [← Finset.sum_union hd1,hu1]
  have h2 : (∑ x∈GN,b x)+∑ x∈RN,b x=0 := by rw [← Finset.sum_union hd2,hu2]; exact h
  change (∑ x∈RN,b x)= -((∑ x∈G,b x)-(∑ x∈GK,b x))
  linear_combination h2-h1

/-- Elementary exact evaluation bridge. A linearly independent evaluation
family, with distinguished constant character 1, cannot evaluate a
nonconstant polynomial to the constant. Independence is a hypothesis
(Lindemann–Weierstrass is NOT formalized here). -/
theorem evaluation_constant_bridge {I : Type*} [Fintype I] [DecidableEq I]
    {K : Type*} [Field K] [Algebra K ℂ]
    (a : I → K) (χ : I → ℂ) (i₀ : I) (h₀ : χ i₀=1)
    (hind : ∀ b : I→K, (∑ i, (algebraMap K ℂ) (b i)*χ i)=0 → ∀ i,b i=0)
    (c : K) (h : (∑ i,(algebraMap K ℂ) (a i)*χ i)=(algebraMap K ℂ) c) :
    ∑ i,a i=c := by
  classical
  let b : I→K := fun i=>a i-(if i=i₀ then c else 0)
  have hb : (∑ i,(algebraMap K ℂ) (b i)*χ i)=0 := by
    simp only [b,map_sub,sub_mul,Finset.sum_sub_distrib,h]
    have hs : (∑ i,(algebraMap K ℂ) (if i=i₀ then c else 0)*χ i)=(algebraMap K ℂ) c := by
      simp [apply_ite,h₀]
    rw [hs,sub_self]
  have hz := hind b hb
  have ha : ∀ i,a i=if i=i₀ then c else 0 := fun i=>sub_eq_zero.mp (hz i)
  simp [ha]

/-- Exact integer symplectic form of a radical displacement winding,
with both components even. -/
def symplecticInt (u v : ℤ×ℤ) : ℤ := u.2*v.1-u.1*v.2

theorem even_winding_symplectic (u w : ℤ×ℤ)
    (h1 : Even w.1) (h2 : Even w.2) : Even (symplecticInt u w) := by
  obtain ⟨a,ha⟩:=h1
  obtain ⟨b,hb⟩:=h2
  refine ⟨u.2*a-u.1*b,?_⟩
  unfold symplecticInt
  rw [ha,hb]
  ring

/-- The full rational-lift-cleared Weyl conjugation exponent is even,
under the actual odd-denominator even winding condition. -/
theorem radical_conjugation_exponent (Nv n w : ℤ×ℤ) (N : ℤ)
    (h1 : Even w.1) (h2 : Even w.2) :
    Even (2*symplecticInt Nv n+N*symplecticInt w n+symplecticInt Nv w) := by
  obtain ⟨a,ha⟩:=h1
  obtain ⟨b,hb⟩:=h2
  refine ⟨symplecticInt Nv n+N*(b*n.1-a*n.2)+(Nv.2*a-Nv.1*b),?_⟩
  unfold symplecticInt
  rw [ha,hb]
  ring

/-- Exact logical nonvanishing consequence of the independence bridge;
the external independence theorem remains an explicit premise. -/
theorem evaluation_nonzero_bridge {I : Type*} [Fintype I] [DecidableEq I]
    {K : Type*} [Field K] [Algebra K ℂ]
    (a : I→K) (χ : I→ℂ) (i₀ : I) (h₀ : χ i₀=1)
    (hind : ∀ b : I→K, (∑ i,(algebraMap K ℂ) (b i)*χ i)=0 → ∀ i,b i=0)
    (hbare : (∑ i,a i)≠0) :
    (∑ i,(algebraMap K ℂ) (a i)*χ i)≠0 := by
  intro h
  exact hbare (evaluation_constant_bridge a χ i₀ h₀ hind 0 (by simpa using h))

end Radical

section Rate
variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J] [DecidableEq J]

omit [DecidableEq I] [DecidableEq J] in
/-- Finite arc-incidence double counting: if every spectral label has the
same incidence number over sampled centers, average mass is exact. -/
theorem uniform_arc_incidence (w : I → ℝ) (E : J → I → Bool) (k : ℕ)
    (h : ∀ i,(Finset.univ.filter (fun j=>E j i=true)).card=k) :
    (∑ j,∑ i,if E j i then w i else 0)=(k:ℝ)*∑ i,w i := by
  classical
  rw [Finset.sum_comm,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_filter]
  simp [h]

/-- The single-cut algebraic ceiling is the product of two positive terms,
not a bound on actual spectral motion. -/
theorem single_cut_product_ceiling (b r n β C : ℝ) (_hβ : 0≤β) (_hC : 0<C)
    (hn : 0<n) (hr : 0<r) (h : r/n≤C*β^2) :
    b^4/n ≤ C*(b*β)^2*(b^2/r) := by
  have h1 := (div_le_iff₀ hn).mp h
  rw [← mul_div_assoc]
  apply (div_le_div_iff₀ hn hr).2
  have hh := mul_le_mul_of_nonneg_right h1 (sq_nonneg (b^2))
  nlinarith

omit [DecidableEq I] in
/-- Exact synthetic isotropic ordered-pair squared-charge aggregate.
The distinct-pair restriction is harmless on the diagonal. -/
theorem isotropic_pair_energy (d : I → ℝ) :
    (∑ i,∑ j, (d i-d j)^2)=
      2*(Fintype.card I:ℝ)*∑ i,(d i)^2-2*(∑ i,d i)^2 := by
  classical
  simp_rw [sub_sq,Finset.sum_add_distrib,Finset.sum_sub_distrib]
  have h1 : (∑ i,∑ _j : I,(d i)^2)=(Fintype.card I:ℝ)*∑ i,(d i)^2 := by
    simp [Finset.mul_sum]
  have h2 : (∑ _i : I,∑ j,(d j)^2)=(Fintype.card I:ℝ)*∑ j,(d j)^2 := by simp
  rw [h1,h2]
  simp_rw [mul_assoc,← Finset.mul_sum,← Finset.sum_mul]
  ring

/-- Sum on all ordered distinct pairs equals the full synthetic charge
energy, since same-index displacement is exactly zero. -/
theorem distinct_pair_energy (d : I → ℝ) :
    (∑ i,∑ j∈Finset.univ.erase i,(d i-d j)^2)=
      2*(Fintype.card I:ℝ)*∑ i,(d i)^2-2*(∑ i,d i)^2 := by
  rw [← isotropic_pair_energy]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ i)]
  simp

/-- Normalized ordered-distinct synthetic charge squared projection
for an arbitrary centered phase direction. -/
theorem centered_synthetic_pair_covariance (d : I → ℝ)
    (hN : 2≤Fintype.card I) (hc : ∑ i,d i=0) :
    (∑ i,∑ j∈Finset.univ.erase i,(d i-d j)^2)/
      ((Fintype.card I:ℝ)*((Fintype.card I:ℝ)-1)) =
      2/(Fintype.card I-1:ℝ)*∑ i,(d i)^2 := by
  rw [distinct_pair_energy,hc,zero_pow (by decide : 2≠0),mul_zero,sub_zero]
  have hN' : (2:ℝ)≤Fintype.card I := by exact_mod_cast hN
  have hn : (Fintype.card I:ℝ)≠0 := by linarith
  have hn' : (Fintype.card I:ℝ)-1≠0 := by linarith
  field_simp

end Rate

section Atoms
variable {I G : Type*} [Group G]

/-- Actual subset action in the product group (not a scalar shadow). -/
def subsetAction (S : I → Bool) (u : G) : I → G := fun i=>if S i then u else 1

theorem subset_commutator (S T : I→Bool) (u v : G) :
    subsetAction S u*subsetAction T v*(subsetAction S u)⁻¹*(subsetAction T v)⁻¹ =
      subsetAction (fun i=>S i&&T i) (u*v*u⁻¹*v⁻¹) := by
  funext i
  simp only [subsetAction,Pi.mul_apply,Pi.inv_apply]
  by_cases hs : S i=true <;> by_cases ht : T i=true <;> simp_all

theorem subset_difference (S T : I→Bool) (u : G) :
    subsetAction S u*(subsetAction (fun i=>S i&&T i) u)⁻¹ =
      subsetAction (fun i=>S i&& !T i) u := by
  funext i
  simp only [subsetAction,Pi.mul_apply,Pi.inv_apply]
  by_cases hs : S i=true <;> by_cases ht : T i=true <;> simp_all

/-- Actual inverse-closed activation is multiplicative on a fixed subset. -/
theorem subset_action_mul (S : I→Bool) (u v : G) :
    subsetAction S (u*v)=subsetAction S u*subsetAction S v := by
  funext i
  simp only [subsetAction,Pi.mul_apply]
  cases S i <;> simp

/-- Exact atomic refinement: if an imposed opposite pair crosses two
original membership atoms, adding its pair row isolates either endpoint. -/
theorem cross_pair_singleton [DecidableEq I] (F : List (I→Bool)) (i j : I)
    (hij : ∃ s ∈ F,s i≠s j) (k : I)
    (hk : ∀ s∈F,s i=s k) (hp : (k=i ∨ k=j)) : k=i := by
  rcases hp with hi|hj
  · exact hi
  · subst k
    obtain ⟨s,hs,hne⟩:=hij
    exact False.elim (hne (hk s hs))

/-- Original atom-preserving permutation satisfying newly refined pair-row
cannot remain a derangement when the pair crosses atoms. -/
theorem cross_pair_fixed [DecidableEq I] (F : List (I→Bool)) (p : Equiv.Perm I)
    (i j : I) (hij : ∃ s∈F,s i≠s j)
    (h : ∀ s∈F,∀ k,s k=s (p k))
    (hp : p i=i ∨ p i=j) : p i=i :=
  cross_pair_singleton F i j hij (p i) (fun s hs=>h s hs i) hp

/-- Exact word displacement bound in a metric space for arbitrary
isometries. This is the dimension-free telescoping step, not Haar averaging. -/
theorem isometry_word_movement {X : Type*} [PseudoMetricSpace X]
    (f : List (X→X)) (x : X) (ε : ℝ)
    (hf : ∀ g∈f,Isometry g) (h : ∀ g∈f,dist (g x) x≤ε) :
    dist (f.foldr (fun g y=>g y) x) x≤f.length*ε := by
  induction f with
  | nil => simp
  | cons g f ih =>
    have hg := hf g (by simp)
    have hh := h g (by simp)
    have hr := ih (fun a ha=>hf a (by simp [ha])) (fun a ha=>h a (by simp [ha]))
    simp only [List.foldr_cons,List.length_cons,Nat.cast_add,Nat.cast_one,add_mul,one_mul]
    calc
      _ ≤ dist (g (f.foldr (fun g y=>g y) x)) (g x)+dist (g x) x := dist_triangle _ _ _
      _ ≤ _ := by rw [hg.dist_eq]; exact add_le_add hr hh

def shiftMatrix {J : Type*} [DecidableEq J] (p : Equiv.Perm J) : Matrix J J ℂ :=
  fun i j=>if i=p j then 1 else 0

/-- Exact shift of a diagonal by a finite permutation matrix, proving
the actual finite conjugation identity used in the single commutator construction. -/
theorem permute_diagonal {J : Type*} [Fintype J] [DecidableEq J]
    (p : Equiv.Perm J) (d : J→ℂ) :
    (shiftMatrix p*diagonal d)*
      shiftMatrix p.symm =
      diagonal (fun i=>d (p.symm i)) := by
  ext i j
  rw [Matrix.mul_apply]
  simp_rw [Matrix.mul_diagonal,shiftMatrix]
  rw [Finset.sum_eq_single (p.symm i)]
  · by_cases h : i=j
    · subst j; simp
    · have hn : p.symm i ≠ p.symm j := fun h'=>h (p.symm.injective h')
      simp [hn,h]
  · intro k _ hk
    have hn : i≠p k := fun h=>hk (by simpa using (congrArg p.symm h).symm)
    simp [hn]
  · simp

/-- Exact diagonal commutator formula from prescribed cyclic ratios.
Existence of determinant-normalizing ratios is separate from this
finite identity. -/
theorem diagonal_shift_commutator {J : Type*} [Fintype J] [DecidableEq J]
    (p : Equiv.Perm J) (d e lam : J→ℂ)
    (h : ∀ i,d i*e (p.symm i)=lam i) :
    diagonal d*((shiftMatrix p*diagonal e)*
      shiftMatrix p.symm) =
      diagonal lam := by
  rw [permute_diagonal,Matrix.diagonal_mul_diagonal]
  congr 1
  funext i
  exact h i

/-- Prefix-product construction of cyclic diagonal ratios. The total
product-one condition provides the wrap endpoint, without a dimension-
dependent approximation. -/
def phasePrefix {G : Type*} [CommGroup G] (roots : ℕ→G) (n : ℕ) : G :=
    ∏ i∈Finset.range n, roots i

theorem phase_prefix_ratio {G : Type*} [CommGroup G] (roots : ℕ→G) (j : ℕ) :
    phasePrefix roots (j+1)*(phasePrefix roots j)⁻¹=roots j := by
  unfold phasePrefix
  rw [Finset.prod_range_succ]
  rw [mul_comm (∏ i∈Finset.range j,roots i) (roots j),mul_assoc,mul_inv_cancel,mul_one]

theorem phase_prefix_wrap {G : Type*} [CommGroup G] (roots : ℕ→G) (n : ℕ)
    (h : ∏ i∈Finset.range n, roots i=1) :
    phasePrefix roots n=phasePrefix roots 0 := by simp [phasePrefix,h]

end Atoms
end Bgs.WeylRadicalOverlapConstituents

#print axioms Bgs.WeylRadicalOverlapConstituents.weight_commutator_entry
#print axioms Bgs.WeylRadicalOverlapConstituents.skew_weight_energy
#print axioms Bgs.WeylRadicalOverlapConstituents.weighted_tail_energy
#print axioms Bgs.WeylRadicalOverlapConstituents.proper_weyl_seed_trace
#print axioms Bgs.WeylRadicalOverlapConstituents.sequential_survival
#print axioms Bgs.WeylRadicalOverlapConstituents.retained_state_norm
#print axioms Bgs.WeylRadicalOverlapConstituents.finite_schur_squared
#print axioms Bgs.WeylRadicalOverlapConstituents.radical_autocorrelation_one
#print axioms Bgs.WeylRadicalOverlapConstituents.displacement_autocorrelation_sum
#print axioms Bgs.WeylRadicalOverlapConstituents.outside_radical_zero
#print axioms Bgs.WeylRadicalOverlapConstituents.retained_cross_partition
#print axioms Bgs.WeylRadicalOverlapConstituents.evaluation_constant_bridge
#print axioms Bgs.WeylRadicalOverlapConstituents.even_winding_symplectic
#print axioms Bgs.WeylRadicalOverlapConstituents.radical_conjugation_exponent
#print axioms Bgs.WeylRadicalOverlapConstituents.evaluation_nonzero_bridge
#print axioms Bgs.WeylRadicalOverlapConstituents.uniform_arc_incidence
#print axioms Bgs.WeylRadicalOverlapConstituents.single_cut_product_ceiling
#print axioms Bgs.WeylRadicalOverlapConstituents.isotropic_pair_energy
#print axioms Bgs.WeylRadicalOverlapConstituents.distinct_pair_energy
#print axioms Bgs.WeylRadicalOverlapConstituents.centered_synthetic_pair_covariance
#print axioms Bgs.WeylRadicalOverlapConstituents.subset_commutator
#print axioms Bgs.WeylRadicalOverlapConstituents.subset_difference
#print axioms Bgs.WeylRadicalOverlapConstituents.subset_action_mul
#print axioms Bgs.WeylRadicalOverlapConstituents.cross_pair_singleton
#print axioms Bgs.WeylRadicalOverlapConstituents.cross_pair_fixed
#print axioms Bgs.WeylRadicalOverlapConstituents.isometry_word_movement
#print axioms Bgs.WeylRadicalOverlapConstituents.permute_diagonal
#print axioms Bgs.WeylRadicalOverlapConstituents.diagonal_shift_commutator
#print axioms Bgs.WeylRadicalOverlapConstituents.phase_prefix_ratio
#print axioms Bgs.WeylRadicalOverlapConstituents.phase_prefix_wrap
