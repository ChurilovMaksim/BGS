import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Complex.Basic
import Mathlib.Dynamics.PeriodicPts.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Finite repeated-mark covariance, additive reroot arithmetic, half-weight
affinity and generator-phase commutator rigidity. Native analytic estimates
and the literal BGS limit remain outside these declarations. -/
namespace Bgs.RepeatedRerootRigidityConstituents
open scoped BigOperators
open Matrix

section Repeated
variable {G : Type*} [Group G]

/-- Intertwiners form an actual centralizer coset, as an equivalence of
subtypes (no chosen orthonormal basis). -/
def intertwinerEquiv (s t k : G) (hk : s*k=k*t) :
    {v : G // t*v=v*t} ≃ {p : G // s*p=p*t} where
  toFun v := ⟨k*v, by rw [← mul_assoc,hk,mul_assoc,v.property,←mul_assoc]⟩
  invFun p := ⟨k⁻¹*p, by
    have h : t*k⁻¹=k⁻¹*s := by
      calc
        _ = k⁻¹*(k*t)*k⁻¹ := by simp
        _ = k⁻¹*(s*k)*k⁻¹ := by rw [← hk]
        _ = _ := by simp [mul_assoc]
    rw [← mul_assoc,h,mul_assoc,p.property,←mul_assoc]⟩
  left_inv v := by ext; simp
  right_inv p := by ext; simp

theorem intertwiner_card [Fintype G] [DecidableEq G] (s t k : G) (hk : s*k=k*t) :
    Fintype.card {v : G // t*v=v*t} = Fintype.card {p : G // s*p=p*t} :=
  Fintype.card_congr (intertwinerEquiv s t k hk)

/-- Actual finite matrix permutation trace equals the exact number of
fixed labels, independently of any invariant basis choice. -/
theorem fixed_permutation_trace {I : Type*} [Fintype I] [DecidableEq I]
    (p : Equiv.Perm I) :
    trace (fun i j => if p i=j then (1:ℂ) else 0 : Matrix I I ℂ) = ((Finset.univ.filter (fun i => p i=i)).card : ℂ) := by
  simp [Matrix.trace, Matrix.diag, Finset.sum_boole]

end Repeated

section Fourier
variable {X C : Type*} [Fintype X] [DecidableEq X] [Fintype C] [DecidableEq C]

omit [DecidableEq C] in
/-- Full exact cross-Parseval for arbitrary complex functions, with the
character orthogonality normalization supplied explicitly. -/
theorem raw_cross_parseval (f g : X → ℂ) (χ : X → C → ℂ) (M : ℂ)
    (h : ∀ x y, (∑ c, χ x c * star (χ y c)) = if x=y then M else 0) :
    (∑ c, (∑ x, f x*χ x c)*(∑ y, star (g y)*star (χ y c))) =
      M * ∑ x, f x*star (g x) := by
  classical
  simp_rw [Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _
  rw [Finset.sum_comm]
  calc
    _ = ∑ y, (f x*star (g y))*(∑ c, χ x c*star (χ y c)) := by
      apply Finset.sum_congr rfl
      intro y _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro c _
      ring
    _ = ∑ y, (f x*star (g y))*(if x=y then M else 0) := by simp_rw [h]
    _ = _ := by
      rw [Finset.sum_eq_single x]
      · simp; ring
      · intro y _ hy
        have hn : x ≠ y := Ne.symm hy
        simp [hn]
      · simp

/-- Deleting exactly the zero Fourier coefficient removes the product of
means from an exact normalized Parseval identity. -/
theorem nonzero_calendar_covariance (A B : C → ℂ) (c₀ : C) (u v W : ℂ)
    (hA : A c₀=u) (hB : B c₀=v)
    (h : (∑ c, A c * star (B c))=W) :
    (∑ c ∈ Finset.univ.erase c₀, A c*star (B c)) = W-u*star v := by
  rw [← h, ← Finset.sum_erase_add _ _ (Finset.mem_univ c₀), hA,hB, add_sub_cancel_right]

omit [DecidableEq X] in
/-- Exact conditional operator numerator subtraction for arbitrary event
weights and the true probability p. No independence after conditioning. -/
theorem conditional_operator_subtraction {V : Type*} [AddCommGroup V] [Module ℂ V]
    (w : X → ℂ) (A : X → V) (Q : V) (p : ℂ) (hp : p≠0)
    (h : ∑ x, w x = p) :
    p⁻¹ • (∑ x, w x • A x)-Q =
      p⁻¹ • ∑ x, w x • (A x-Q) := by
  simp_rw [smul_sub]
  rw [Finset.sum_sub_distrib,← Finset.sum_smul,h,smul_sub,smul_smul,inv_mul_cancel₀ hp,one_smul]

end Fourier

section Reroot
open Function
variable {A : Type*} [AddCommGroup A]

/-- Integer lag displacement on an additive dynamics. -/
def lagDisplacement (L : A →+ A) (j : ℕ) (x : A) : A := L^[j] x-x

theorem iterate_hom_sub (L : A →+ A) (j : ℕ) (x y : A) :
    L^[j] (x-y)=L^[j] x-L^[j] y := by
  induction j with
  | zero => rfl
  | succ j ih => simp only [Function.iterate_succ_apply',ih,map_sub]

/-- Same lag fibre means the difference of roots is actually a fixed lag
point, not only a cardinality upper bound. -/
theorem equal_lag_fibre_iff (L : A →+ A) (j : ℕ) (x y : A) :
    lagDisplacement L j x=lagDisplacement L j y ↔ IsPeriodicPt L j (x-y) := by
  constructor
  · intro h
    change L^[j] (x-y)=x-y
    rw [iterate_hom_sub]
    unfold lagDisplacement at h
    calc
      _ = (L^[j] x-x)-(L^[j] y-y)+(x-y) := by abel
      _ = _ := by rw [h,sub_self,zero_add]
  · intro h
    change L^[j] (x-y)=x-y at h
    rw [iterate_hom_sub] at h
    unfold lagDisplacement
    calc
      L^[j] x-x = (L^[j] x-L^[j] y)-(x-y)+(L^[j] y-y) := by abel
      _ = _ := by rw [h,sub_self,zero_add]

/-- Exact common-lag gcd kernel for periodic displacement fibres. -/
theorem periodic_lag_gcd (L : A →+ A) (m j : ℕ) (x y : A)
    (hx : IsPeriodicPt L m x) (hy : IsPeriodicPt L m y)
    (h : lagDisplacement L j x=lagDisplacement L j y) :
    IsPeriodicPt L (m.gcd j) (x-y) := by
  have hm : IsPeriodicPt L m (x-y) := by
    change L^[m] (x-y)=x-y
    rw [iterate_hom_sub,hx.eq,hy.eq]
  exact hm.gcd ((equal_lag_fibre_iff L j x y).1 h)

/-- Actual ordered complex phase pair square; no real-only approximation. -/
theorem reroot_phase_square {I : Type*} [Fintype I] (a : I → ℂ) :
    (∑ i, a i*(star (∑ j, a j))) = ∑ i, ∑ j, a i*star (a j) := by
  simp_rw [star_sum, Finset.mul_sum]

/-- A bounded root atom pushed into a finite displacement library
pays only the fibre capacity times the atom size. -/
theorem displacement_library_mass {X Y : Type*} [Fintype X] [DecidableEq Y]
    (L : X → Y) (s : Finset Y) (w : X → ℝ) (B : ℝ) (K : ℕ)
    (hB : 0 ≤ B) (hw : ∀ x, w x ≤ B)
    (hK : ∀ y ∈ s, (Finset.univ.filter (fun x => L x=y)).card ≤ K) :
    (∑ y ∈ s, ∑ x ∈ Finset.univ.filter (fun x => L x=y), w x) ≤
       (s.card : ℝ)*(K:ℝ)*B := by
  calc
    _ ≤ ∑ y ∈ s, ∑ _x ∈ Finset.univ.filter (fun x => L x=y), B :=
      Finset.sum_le_sum (fun _ _ => Finset.sum_le_sum (fun x _ => hw x))
    _ ≤ ∑ _y ∈ s, (K:ℝ)*B := by
      apply Finset.sum_le_sum
      intro y hy
      simp only [Finset.sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast hK y hy) hB
    _ = _ := by simp [mul_assoc]

/-- Actual complex square of a complete reroot sum as an ordered-pair energy. -/
theorem reroot_ordered_pair_energy {I : Type*} [Fintype I] (a : I → ℂ) :
    ((∑ i, ∑ j, a i*star (a j))).re = ‖∑ i, a i‖^2 := by
  rw [← reroot_phase_square, ← Finset.sum_mul]
  change ((∑ i, a i)*(starRingEnd ℂ) (∑ i, a i)).re=_
  rw [Complex.mul_conj',← Complex.ofReal_pow,Complex.ofReal_re]

/-- Exact cyclic all-lag autocorrelation, including the zero lag.
Each primitive orbit is a torsor for its cyclic root shifts. -/
theorem cyclic_reroot_autocorrelation {C : Type*} [Fintype C] [AddGroup C]
    (a : C → ℂ) :
    (∑ j, ∑ x, a (x+j)*star (a x)) = (∑ x, a x)*star (∑ x, a x) := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_mul]
  have hh (x : C) : (∑ j, a (x+j)) = ∑ j, a j :=
    Equiv.sum_comp (Equiv.addLeft x) a
  simp_rw [hh, ← Finset.mul_sum, star_sum]

end Reroot

section Half
/-- Exact midpoint gap as positive squared complex Fourier discrepancy. -/
theorem fourier_center_gap {I : Type*} [Fintype I] (u v : I → ℂ) :
    (∑ i, (star (u i-v i)*u i).re) - (∑ i, (star (u i-v i)*v i).re) =
      ∑ i, ‖u i-v i‖^2 := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  have h : star (u i-v i)*u i - star (u i-v i)*v i = star (u i-v i)*(u i-v i) := by ring
  rw [← Complex.sub_re,h,mul_comm]
  change ((u i-v i)*(starRingEnd ℂ) (u i-v i)).re=_
  rw [Complex.mul_conj', ← Complex.ofReal_pow, Complex.ofReal_re]

/-- Actual finite two-tail Hellinger affinity bound, with arbitrary
selected event and nonnegative half-orbit weights. -/
theorem half_affinity_split {I : Type*} [DecidableEq I]
    (f g : I → ℝ) (s e : Finset I) (he : e ⊆ s)
    (hf : ∀ i, 0 ≤ f i) (hg : ∀ i, 0 ≤ g i) :
    (∑ i ∈ s, Real.sqrt (f i) * Real.sqrt (g i)) ≤
       Real.sqrt (∑ i ∈ e, f i)*Real.sqrt (∑ i ∈ e, g i) +
       Real.sqrt (∑ i ∈ s\e, f i)*Real.sqrt (∑ i ∈ s\e, g i) := by
  calc
    _ = (∑ i ∈ e, Real.sqrt (f i)*Real.sqrt (g i)) + ∑ i ∈ s\e, Real.sqrt (f i)*Real.sqrt (g i) := by
      rw [add_comm,Finset.sum_sdiff he]
    _ ≤ _ := add_le_add (Real.sum_sqrt_mul_sqrt_le _ hf hg) (Real.sum_sqrt_mul_sqrt_le _ hf hg)

/-- Finite bad-date cylinder coding: fixing the half-code and missing-date
labels gives an exact cardinality bound, whenever their combined code is injective. -/
theorem half_code_card {X A B : Type*} [Fintype X] [Fintype A] [Fintype B]
    (f : X → A) (g : X → B)
    (h : ∀ x y, f x=f y → g x=g y → x=y) :
    Fintype.card X ≤ Fintype.card A * Fintype.card B := by
  have hi : Function.Injective (fun x => (f x,g x)) :=
    fun x y hxy => h x y (congrArg Prod.fst hxy) (congrArg Prod.snd hxy)
  simpa using Fintype.card_le_of_injective _ hi

/-- Two separated half-orbit Gibbs tails pay the square root of the
rare-tail mass. This is an actual finite real affinity bound. -/
theorem half_affinity_tail {I : Type*} [DecidableEq I]
    (f g : I → ℝ) (s e : Finset I) (he : e⊆s)
    (hf : ∀ i, 0≤f i) (hg : ∀ i, 0≤g i)
    (C ε : ℝ) (_hC : 0≤C) (_hε : 0≤ε)
    (hfe : (∑ i ∈ e, f i)≤ε) (hge : (∑ i ∈ e, g i)≤C)
    (hfc : (∑ i ∈ s\e, f i)≤C) (hgc : (∑ i ∈ s\e, g i)≤ε) :
    (∑ i ∈ s, Real.sqrt (f i)*Real.sqrt (g i)) ≤
       2*Real.sqrt C*Real.sqrt ε := by
  refine (half_affinity_split f g s e he hf hg).trans ?_
  have h1 := mul_le_mul (Real.sqrt_le_sqrt hfe) (Real.sqrt_le_sqrt hge)
    (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  have h2 := mul_le_mul (Real.sqrt_le_sqrt hfc) (Real.sqrt_le_sqrt hgc)
    (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  linarith [mul_comm (Real.sqrt ε) (Real.sqrt C)]

end Half

section Rigidity
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Actual diagonal generator phase commutator entry, in the literal
generator basis; no assumption on spectrum simplicity is needed. -/
theorem phase_commutator_entry (U : Matrix I I ℂ) (d : I → ℂ) (i j : I) :
    (diagonal d * U - U * diagonal d) i j = (d i-d j)*U i j := by
  simp [Matrix.diagonal_mul, Matrix.mul_diagonal]
  ring

/-- Actual finite Hilbert–Schmidt squared commutator equals weighted
generator phase Dirichlet energy (before division by dimension). -/
theorem phase_commutator_energy (U : Matrix I I ℂ) (d : I → ℂ) :
    (∑ i, ∑ j, ‖(diagonal d*U-U*diagonal d) i j‖^2) =
      ∑ i, ∑ j, ‖d i-d j‖^2*‖U i j‖^2 := by
  simp_rw [phase_commutator_entry, norm_mul,mul_pow]

omit [DecidableEq I] in
/-- Exact stochastic Dirichlet form on complex vectors with specified
row and column normalization. -/
theorem stochastic_dirichlet_identity (w : Matrix I I ℝ) (d : I → ℂ)
    (hr : ∀ i, ∑ j, w i j=1) (hc : ∀ j, ∑ i, w i j=1) :
    (∑ i, ∑ j, Complex.normSq (d i-d j)*w i j) =
      2*(∑ i, Complex.normSq (d i))-2*(∑ i, ∑ j, (d i*star (d j)).re*w i j) := by
  classical
  simp_rw [Complex.normSq_sub, sub_mul,add_mul, Finset.sum_sub_distrib, Finset.sum_add_distrib]
  have h₁ : (∑ i, ∑ j, Complex.normSq (d i)*w i j) = ∑ i, Complex.normSq (d i) := by
    simp_rw [← Finset.mul_sum,hr,mul_one]
  have h₂ : (∑ i, ∑ j, Complex.normSq (d j)*w i j) = ∑ i, Complex.normSq (d i) := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum,hc,mul_one]
  rw [h₁,h₂]
  simp_rw [mul_assoc, ← Finset.mul_sum]
  change _ = 2 * (∑ i, Complex.normSq (d i))-2*(∑ i, ∑ j, (d i*(starRingEnd ℂ) (d j)).re*w i j)
  ring

/-- Co-Floquet unitary multiplier in an exact left-phase family must
commute with the unperturbed map. Actual finite matrix algebra. -/
theorem cofloquet_phase_commutes (D U V T : Matrix I I ℂ)
    (hUT : U*T=1) (_hTU : T*U=1) (hV : V=D*U) (h : V*U=U*V) :
    D*U=U*D := by
  have hh := congrArg (fun X => X*T) h
  rw [hV] at hh
  simpa only [Matrix.mul_assoc,hUT,Matrix.mul_one] using hh

/-- Exact comparison of distance to scalar circle versus complex scalar
line, at the full continuum of normalized trace magnitudes. -/
theorem scalar_circle_distance (b : ℝ) (hb : 0≤b) (hb' : b≤1) :
    2*(1-b) ≤ 2*(1-b^2) := by nlinarith [mul_nonneg hb (sub_nonneg.mpr hb')]

/-- A constant shift of the generator diagonal leaves the entire finite
Dirichlet energy unchanged. -/
theorem centered_phase_energy (U : Matrix I I ℂ) (d : I → ℂ) (c : ℂ) :
    (∑ i, ∑ j, ‖(diagonal (fun i => d i-c)*U-U*diagonal (fun i => d i-c)) i j‖^2) =
    ∑ i, ∑ j, ‖(diagonal d*U-U*diagonal d) i j‖^2 := by
  simp_rw [phase_commutator_entry]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rw [sub_sub_sub_cancel_right]

/-- The supplied positive spectral/Dirichlet gap forces exact scalarity
when the generator-diagonal phase commutator vanishes. -/
theorem phase_rigidity_from_gap (U : Matrix I I ℂ) (d : I → ℂ)
    (c : ℂ) (γ : ℝ) (hγ : 0<γ)
    (hgap : γ*(∑ i, ‖d i-c‖^2) ≤
       ∑ i, ∑ j, ‖(diagonal d*U-U*diagonal d) i j‖^2)
    (hcomm : diagonal d*U=U*diagonal d) :
    ∀ i, d i=c := by
  rw [hcomm,sub_self] at hgap
  simp at hgap
  have hsum : (∑ i, ‖d i-c‖^2) ≤ 0 := nonpos_of_mul_nonpos_right hgap hγ
  intro i
  have hi : ‖d i-c‖^2 ≤ ∑ j, ‖d j-c‖^2 :=
    Finset.single_le_sum (f := fun j => ‖d j-c‖^2) (fun j _ => sq_nonneg _) (Finset.mem_univ i)
  have h0 : ‖d i-c‖=0 := by nlinarith [norm_nonneg (d i-c)]
  exact sub_eq_zero.mp (norm_eq_zero.mp h0)

/-- Detuned root-grid phases remain distinct modulo a nonzero grid spacing
when the jitters are distinct and their difference is strictly smaller
than one grid cell. -/
theorem detuned_grid_distinct (a x y : ℝ) (k : ℤ)
    (ha : 0<a) (hxy : x ≠ y) (hd : |x-y|<a) :
    (k:ℝ)*a+x-y ≠ 0 := by
  intro h
  by_cases hk : k=0
  · subst k
    simp at h
    exact hxy (sub_eq_zero.mp h)
  · have hh : (1:ℝ)≤ |(k:ℝ)| := by
      have hkpos : (0:ℤ)< |k| := abs_pos.mpr hk
      exact_mod_cast (by omega : (1:ℤ)≤ |k|)
    have hm : a≤ |(k:ℝ)*a| := by
      rw [abs_mul,abs_of_pos ha]
      simpa using mul_le_mul_of_nonneg_right hh ha.le
    have he : (k:ℝ)*a= -(x-y) := by linarith
    rw [he,abs_neg] at hm
    linarith

/-- Exact perturbed-lattice exclusion, with a quantitative margin for a
bounded difference of phase jitters. -/
theorem detuned_lattice_forbidden (a x y δ : ℝ) (k : ℤ)
    (ha : 2/3≤a) (hx : -1/24<x ∧ x<1/24) (hy : 7/24<y ∧ y<9/24)
    (hδ : |δ|≤1/12) :
    y-x ≠ (k:ℝ)*a+δ := by
  intro hh
  have hd := abs_le.mp hδ
  by_cases hk : 1≤k
  · have hk' : (1:ℝ)≤ k := by exact_mod_cast hk
    have h := mul_le_mul_of_nonneg_right hk' (by linarith : 0≤a)
    linarith
  · have hk' : (k:ℝ)≤0 := by exact_mod_cast (by omega : k≤0)
    have h := mul_nonpos_of_nonpos_of_nonneg hk' (by linarith : 0≤a)
    linarith

end Rigidity
end Bgs.RepeatedRerootRigidityConstituents

#print axioms Bgs.RepeatedRerootRigidityConstituents.intertwiner_card
#print axioms Bgs.RepeatedRerootRigidityConstituents.fixed_permutation_trace
#print axioms Bgs.RepeatedRerootRigidityConstituents.raw_cross_parseval
#print axioms Bgs.RepeatedRerootRigidityConstituents.nonzero_calendar_covariance
#print axioms Bgs.RepeatedRerootRigidityConstituents.conditional_operator_subtraction
#print axioms Bgs.RepeatedRerootRigidityConstituents.iterate_hom_sub
#print axioms Bgs.RepeatedRerootRigidityConstituents.equal_lag_fibre_iff
#print axioms Bgs.RepeatedRerootRigidityConstituents.periodic_lag_gcd
#print axioms Bgs.RepeatedRerootRigidityConstituents.reroot_phase_square
#print axioms Bgs.RepeatedRerootRigidityConstituents.displacement_library_mass
#print axioms Bgs.RepeatedRerootRigidityConstituents.reroot_ordered_pair_energy
#print axioms Bgs.RepeatedRerootRigidityConstituents.cyclic_reroot_autocorrelation
#print axioms Bgs.RepeatedRerootRigidityConstituents.fourier_center_gap
#print axioms Bgs.RepeatedRerootRigidityConstituents.half_affinity_split
#print axioms Bgs.RepeatedRerootRigidityConstituents.half_code_card
#print axioms Bgs.RepeatedRerootRigidityConstituents.half_affinity_tail
#print axioms Bgs.RepeatedRerootRigidityConstituents.phase_commutator_entry
#print axioms Bgs.RepeatedRerootRigidityConstituents.phase_commutator_energy
#print axioms Bgs.RepeatedRerootRigidityConstituents.stochastic_dirichlet_identity
#print axioms Bgs.RepeatedRerootRigidityConstituents.cofloquet_phase_commutes
#print axioms Bgs.RepeatedRerootRigidityConstituents.scalar_circle_distance
#print axioms Bgs.RepeatedRerootRigidityConstituents.centered_phase_energy
#print axioms Bgs.RepeatedRerootRigidityConstituents.phase_rigidity_from_gap
#print axioms Bgs.RepeatedRerootRigidityConstituents.detuned_grid_distinct
#print axioms Bgs.RepeatedRerootRigidityConstituents.detuned_lattice_forbidden
