import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.Real.Sqrt

/-! Finite bare-averaging, swapped seam, spectator and local cocycle
constituents. No spectral, analytic or deterministic native limit claimed. -/
namespace Bgs.BareSeamCocycleConstituents
open scoped BigOperators

section Bare
variable {A : Type*} [AddCommGroup A]

/-- Recursively cleared triangular bare average, with chronological
weights exactly H−1−j. -/
def triangle (f : ℕ→A) : ℕ→A
  | 0 => 0
  | n+1 => triangle f n + ∑ j∈Finset.range (n+1),f j

theorem triangular_weight_sum (f : ℕ→A) (H : ℕ) :
    triangle f H=∑ j∈Finset.range (H+1),(H-j) • f j := by
  induction H with
  | zero => simp [triangle]
  | succ n ih =>
    rw [triangle,ih]
    conv_rhs => rw [Finset.sum_range_succ]
    simp only [Nat.sub_self,zero_nsmul,add_zero]
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j hj
    have h : n+1-j=(n-j)+1 := by have hh := Finset.mem_range.mp hj; omega
    rw [h,add_nsmul,one_nsmul]

/-- Exact finite cleared coboundary before any approximation. -/
theorem triangular_coboundary (T : A→+A) (f : ℕ→A)
    (hf : ∀ j,T (f j)=f (j+1)) (n : ℕ) :
    (n+1) • f 0=(∑ j∈Finset.range (n+1),f j)+triangle f n-T (triangle f n) := by
  induction n with
  | zero => simp [triangle]
  | succ n ih =>
    simp only [triangle,map_add,map_sum,hf]
    have hshift : (∑ j∈Finset.range (n+1),f (j+1)) =
        (∑ j∈Finset.range (n+2),f j)-f 0 := by
      rw [Finset.sum_range_succ' f (n+1)]
      abel
    rw [hshift,add_nsmul,one_nsmul]
    rw [ih]
    abel

/-- The quartic-free commutator cancellation behind the bare normal form;
noncommuting operators, with the supplied exact coboundary. -/
theorem commutator_coboundary {R : Type*} [Ring R] (A B H QB : R)
    (h : QB=B+H-A) :
    (A-B)*QB-QB*(A-B)=A*QB-QB*A-(B*(H-A)-(H-A)*B) := by
  rw [h]; noncomm_ring

/-- A general weighted pair RMS bound, with actual multiplicities via a
nonnegative kernel row list. -/
theorem pair_rms_bound {I : Type*} [Fintype I] (a y : I→ℝ) :
    (∑ i,|a i| * y i)^2≤(∑ i,(a i)^2)*(∑ i,(y i)^2) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i=>|a i|) y
  simpa [sq_abs] using h

/-- Markov bad displacement count, for an arbitrary finite selected set. -/
theorem bad_displacement_count {I : Type*} [Fintype I] (a : I→ℝ) (R : ℝ) (hR : 0≤R) :
    ((Finset.univ.filter (fun i=>R < |a i|)).card:ℝ)*R^2≤∑ i,a i^2 := by
  classical
  let S := Finset.univ.filter (fun i=>R < |a i|)
  calc
    _ = ∑ i∈S,R^2 := by simp [S]
    _ ≤ ∑ i∈S,a i^2 := by
      apply Finset.sum_le_sum
      intro i hi
      have hh := pow_le_pow_left₀ hR (Finset.mem_filter.mp hi).2.le 2
      simpa [sq_abs] using hh
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun _ _ _=>sq_nonneg _)

end Bare

section Seam
variable {R : Type*} [Ring R]

/-- Geometric operator polynomial for the exact static fold. -/
def geom (A : R) : ℕ→R
  | 0=>0
  | n+1=>A*geom A n+1

theorem geometric_matrix_factor (A : R) (n : ℕ) :
    (A-1)*geom A n=A^n-1 := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    rw [geom,pow_succ']
    calc
      _ = A*((A-1)*geom A n)+A-1 := by noncomm_ring
      _ = _ := by rw [ih]; noncomm_ring

/-- Scalar factorization transfers to a kernel equivalence when the
remaining endomorphism is injective. No p-adic valuation is assumed. -/
theorem scalar_kernel_unit_factor {A : Type*} [AddCommGroup A]
    (C : A→+A) (hC : Function.Injective C) (k : ℕ) (x : A) :
    C (k • x)=0 ↔ k • x=0 := by
  constructor
  · intro h; apply hC; simpa using h
  · intro h; simp [h]

/-- Exact p-power scalar kernel congruence, valid at all exponents.
The unit-factor arithmetic determining s is separate. -/
theorem prime_power_kernel_divisibility (p n s x : ℕ) (hp : 0<p) (hs : s≤n) :
    p^n∣p^s*x ↔ p^(n-s)∣x := by
  have hn : n=s+(n-s) := by omega
  nth_rewrite 1 [hn,pow_add]
  constructor
  · rintro ⟨k,h⟩
    refine ⟨k,?_⟩
    apply Nat.eq_of_mul_eq_mul_left (pow_pos hp s)
    simpa [mul_assoc] using h
  · rintro ⟨k,h⟩
    refine ⟨k,?_⟩
    rw [h,mul_assoc]

/-- Exact ordered retained-pair cardinality for an arbitrary finite
difference aperture, including all repeated diagonal labels. -/
def aperturePairEquiv {A : Type*} [AddCommGroup A] (G : A→Prop) :
    {ab:A×A // G (ab.2-ab.1)} ≃ A×{r:A // G r} where
  toFun ab := (ab.1.1,⟨ab.1.2-ab.1.1,ab.2⟩)
  invFun ar := ⟨(ar.1,ar.1+ar.2.1),by simpa using ar.2.2⟩
  left_inv ab := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · simp
  right_inv ar := by
    apply Prod.ext
    · rfl
    · apply Subtype.ext; simp

theorem aperture_pair_card {A : Type*} [AddCommGroup A] [Fintype A]
    (G : A→Prop) [DecidablePred G] :
    Fintype.card {ab:A×A // G (ab.2-ab.1)} =
      Fintype.card A*Fintype.card {r:A // G r} := by
  rw [Fintype.card_congr (aperturePairEquiv G),Fintype.card_prod]

/-- Cyclic seam commutation persists under compression and all powers. -/
theorem commute_compression (P Q S : R) (hP : Commute S P) (hQ : Commute S Q) (n : ℕ) :
    Commute S ((P*Q*P)^n) := ((hP.mul_right hQ).mul_right hP).pow_right n

/-- Exact plus-minus two-sector trace algebra. The concrete reduction of
the native broad mask is an independent geometric statement. -/
theorem signed_seam_block {I J : Type*} [Fintype I] [Fintype J]
    (P : Matrix I I ℂ) (Q : Matrix J J ℂ) :
    Matrix.trace (Matrix.fromBlocks P 0 0 (-Q))=Matrix.trace P-Matrix.trace Q := by
  simp [Matrix.trace,Fintype.sum_sum_type,Finset.sum_neg_distrib,sub_eq_add_neg]

/-- Subtraction of the known plus-sector scalar contribution, with no
positivity assumption on the remaining signed traces. -/
theorem scalar_seam_subtract {I J : Type*} [Fintype I] [Fintype J]
    (P : Matrix I I ℂ) (Q : Matrix J J ℂ) :
    Matrix.trace (Matrix.fromBlocks (Matrix.fromBlocks (1:Matrix Unit Unit ℂ) 0 0 P) 0 0 (-Q))-1 =
      Matrix.trace P-Matrix.trace Q := by
  rw [signed_seam_block]
  simp [Matrix.trace,Fintype.sum_sum_type]
  ring

/-- Symmetric aperture: swapping ordered labels negates the difference. -/
theorem symmetric_mask_swap {A : Type*} [AddCommGroup A] (G : A→Prop)
    (h : ∀ a,G (-a)↔G a) (a b : A) : G (b-a)↔G (a-b) := by
  rw [← neg_sub]
  exact h (a-b)

end Seam

section Spectator
variable {I J : Type*} [Fintype I] [Fintype J]

/-- Exact orthogonal block square accumulation when each block
individually has an error bound with a uniform coefficient. -/
theorem orthogonal_block_budget (err src : I→ℝ) (C : ℝ)
    (h : ∀ i,err i^2≤C^2*src i^2) :
    (∑ i,err i^2)≤C^2*∑ i,src i^2 := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i _=>h i)

/-- Exact re-centering of a modular spectral lift: phases agree whenever
the supplied character kills modulus multiples. -/
theorem centered_lift_character (χ : ℤ→ℂ) (N a b c k : ℤ)
    (h : c-b=a+N*k) (hχ : ∀ x y,χ (x+y)=χ x*χ y)
    (hN : ∀ k,χ (N*k)=1) : χ (c-b)=χ a := by
  rw [h,hχ,hN,mul_one]

/-- Finite Fourier-weighted operator estimate in scalar slices;
all spectator coordinates can have arbitrary cardinality. -/
theorem sliced_calendar_bound (w e : I→ℂ) (ε : ℝ)
    (h : ∀ i,‖e i‖≤ε) :
    ‖∑ i,w i*e i‖≤(∑ i,‖w i‖)*ε := by
  rw [Finset.sum_mul]
  refine (norm_sum_le _ _).trans ?_
  apply Finset.sum_le_sum
  intro i _
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_left (h i) (norm_nonneg _)

/-- Exact componentwise slice product removes the spectator dimension
from the actual finite coefficient once a unit scalar coefficient is given. -/
theorem spectator_unit_coefficient (a : I→ℂ) (b u v : J→ℂ)
    (hb : ∑ j,star (v j)*b j*u j=1) :
    (∑ i,∑ j,a i*(star (v j)*b j*u j))=∑ i,a i := by
  simp_rw [← Finset.mul_sum,hb,mul_one]

/-- Bare scalar commutator conjugation cancels the correlated phase exactly. -/
theorem scalar_projective_cancel (γ x : ℂ) (h : star γ*γ=1) :
    star γ*x*γ=x := by
  calc
    _ = (star γ*γ)*x := by ring
    _ = _ := by rw [h,one_mul]

/-- Exact aggregation of signed actual charge into arbitrary coincidence
classes, with no independence assumption on their representatives. -/
theorem charge_partition [DecidableEq J] (cl : I→J) (b : I→ℤ) :
    (∑ j,∑ i∈Finset.univ.filter (fun i=>cl i=j),b i)=∑ i,b i := by
  classical
  simp_rw [Finset.sum_filter]
  rw [Finset.sum_comm]
  simp

theorem nonzero_total_charge_some_class [DecidableEq J] (cl : I→J) (b : I→ℤ)
    (h : ∑ i,b i≠0) : ∃ j,(∑ i∈Finset.univ.filter (fun i=>cl i=j),b i)≠0 := by
  by_contra! hh
  exact h (by rw [← charge_partition cl b]; simp [hh])

end Spectator

section Cocycle
variable {R : Type*} [CommRing R]

/-- Closed bridge coordinates encode the exact two-step mark recurrence
over any modular ring without using division. -/
theorem coordinate_mark_reconstruct (y : ℕ→R) (t : ℕ) :
    let x := fun t=>y (t+1)-6*y t
    let b := fun t=>y (t+2)-6*y (t+1)+y t
    x (t+1)= -y t+b t ∧ y (t+1)=x t+6*y t := by
  dsimp; constructor <;> ring

/-- Exact adjacent-product shift in the finite cocycle sum, with both
boundary terms kept instead of silently discarded. -/
theorem adjacent_shift (y : ℕ→R) (n : ℕ) :
    (∑ t∈Finset.range n,y (t+1)*y (t+2)) -
      (∑ t∈Finset.range n,y t*y (t+1)) =
      y n*y (n+1)-y 0*y 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [Finset.sum_range_succ]
    calc
      _ = ((∑ t∈Finset.range n,y (t+1)*y (t+2))-
          (∑ t∈Finset.range n,y t*y (t+1))) + y (n+1)*y (n+2)-y n*y (n+1) := by ring
      _ = _ := by rw [ih]; ring

/-- Exact cleared quadratic chain cocycle for a closed coordinate path;
the source division by 2 is only valid when 2 is a modular unit. -/
theorem cocycle_quadratic_chain (y : ℕ→R) (n : ℕ)
    (h0 : y 0=0) (hn : y n=0) :
    (∑ t∈Finset.range n,y (t+1)*(y (t+2)-6*y (t+1)+y t)) =
      2*(∑ t∈Finset.range n,y t*y (t+1)-3*∑ t∈Finset.range n,(y (t+1))^2) := by
  have h := adjacent_shift y n
  rw [h0,hn,zero_mul,zero_mul,sub_self] at h
  simp_rw [mul_add,mul_sub,Finset.sum_add_distrib,Finset.sum_sub_distrib]
  have ht : (∑ j∈Finset.range n,y (j+1)*(6*y (j+1))) =
      6*(∑ j∈Finset.range n,y (j+1)^2) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [ht,sub_eq_zero.mp h]
  have hrev : (∑ t∈Finset.range n,y (t+1)*y t)=∑ t∈Finset.range n,y t*y (t+1) :=
    Finset.sum_congr rfl (fun _ _=>mul_comm _ _)
  rw [hrev]
  ring

/-- A nonzero harmonic of an odd modulus has proper index at least three;
expressed here with its exact gcd divisor input. -/
theorem odd_proper_divisor_budget (N g k : ℕ) (h : N=g*k) (hn : N%2=1)
    (hk : 1<k) : 3*g≤N := by
  have hkodd : k%2=1 := by
    by_contra! hh
    have he : k%2=0 := by omega
    rw [h,Nat.mul_mod,he,mul_zero,Nat.zero_mod] at hn
    omega
  have : 3≤k := by omega
  rw [h]
  simpa [Nat.mul_comm] using Nat.mul_le_mul_left g this

/-- Exact generic finite scalar Fourier energy bound; use the source's
orthogonality and pair count as explicit inputs, not an asserted Gauss sum. -/
theorem fibre_energy_count {I : Type*} [Fintype I] (s : Finset I) (f : I→ℂ)
    (h : ∀ i∈s,‖f i‖≤1) : ‖∑ i∈s,f i‖≤s.card := by
  refine (norm_sum_le _ _).trans ?_
  simpa using Finset.sum_le_sum h

/-- Exact finite composite Gauss pair energy expansion with potentially
nontrivial congruence fibres. The orthogonality relation is explicit. -/
theorem gauss_cross_energy {X Y : Type*} [Fintype X] [Fintype Y]
    (a : X→ℂ) (χ : X→Y→ℂ) (rel : X→X→Bool)
    (h : ∀ x k,∑ y,χ x y*star (χ k y)=if rel x k then (Fintype.card Y:ℂ) else 0) :
    (∑ y,(∑ x,a x*χ x y)*star (∑ x,a x*χ x y)) =
      (Fintype.card Y:ℂ)*∑ x,∑ k,if rel x k then a x*star (a k) else 0 := by
  classical
  simp_rw [star_sum,star_mul,Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ x,∑ k,∑ y,a x*star (a k)*(χ x y*star (χ k y)) := by
      apply Finset.sum_congr rfl
      intro x _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro k _
      apply Finset.sum_congr rfl
      intro y _
      ring
    _ = _ := by
      simp_rw [← Finset.mul_sum,h]
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro x _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro k _
      cases rel x k
      · simp
      · simp; ring

/-- The actual absolute bound on the surviving congruence pair sum
when each fibre has at most g labels and phases have modulus one. -/
theorem gauss_congruence_pair_count {X : Type*} [Fintype X]
    (a : X→ℂ) (rel : X→X→Bool) (g : ℕ)
    (ha : ∀ x,‖a x‖=1)
    (hg : ∀ x,(Finset.univ.filter (fun k=>rel x k=true)).card≤g) :
    ‖∑ x,∑ k,if rel x k then a x*star (a k) else 0‖≤(Fintype.card X:ℝ)*g := by
  classical
  refine (norm_sum_le _ _).trans ?_
  calc
    _ ≤ ∑ x,(g:ℝ) := by
      apply Finset.sum_le_sum
      intro x _
      rw [← Finset.sum_filter]
      refine (norm_sum_le _ _).trans ?_
      simp [ha]
      exact_mod_cast hg x
    _ = _ := by simp

/-- Exact normalized phase-grid Fourier l1 budget from the supplied
Parseval l2 identity, including sparse indicator functions. -/
theorem phase_grid_l1 {I : Type*} [Fintype I] (f : I→ℂ)
    (m : ℝ) (h : (Fintype.card I:ℝ)*∑ i,‖f i‖^2≤m) :
    (∑ i,‖f i‖)^2≤m := by
  have hh := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i=>‖f i‖) (fun _=>(1:ℝ))
  exact (by simpa [mul_comm] using hh : (∑ i,‖f i‖)^2≤(Fintype.card I:ℝ)*∑ i,‖f i‖^2).trans h

end Cocycle
end Bgs.BareSeamCocycleConstituents

#print axioms Bgs.BareSeamCocycleConstituents.triangular_weight_sum
#print axioms Bgs.BareSeamCocycleConstituents.triangular_coboundary
#print axioms Bgs.BareSeamCocycleConstituents.commutator_coboundary
#print axioms Bgs.BareSeamCocycleConstituents.pair_rms_bound
#print axioms Bgs.BareSeamCocycleConstituents.bad_displacement_count
#print axioms Bgs.BareSeamCocycleConstituents.geometric_matrix_factor
#print axioms Bgs.BareSeamCocycleConstituents.scalar_kernel_unit_factor
#print axioms Bgs.BareSeamCocycleConstituents.prime_power_kernel_divisibility
#print axioms Bgs.BareSeamCocycleConstituents.aperture_pair_card
#print axioms Bgs.BareSeamCocycleConstituents.commute_compression
#print axioms Bgs.BareSeamCocycleConstituents.signed_seam_block
#print axioms Bgs.BareSeamCocycleConstituents.scalar_seam_subtract
#print axioms Bgs.BareSeamCocycleConstituents.symmetric_mask_swap
#print axioms Bgs.BareSeamCocycleConstituents.orthogonal_block_budget
#print axioms Bgs.BareSeamCocycleConstituents.centered_lift_character
#print axioms Bgs.BareSeamCocycleConstituents.sliced_calendar_bound
#print axioms Bgs.BareSeamCocycleConstituents.spectator_unit_coefficient
#print axioms Bgs.BareSeamCocycleConstituents.scalar_projective_cancel
#print axioms Bgs.BareSeamCocycleConstituents.charge_partition
#print axioms Bgs.BareSeamCocycleConstituents.nonzero_total_charge_some_class
#print axioms Bgs.BareSeamCocycleConstituents.coordinate_mark_reconstruct
#print axioms Bgs.BareSeamCocycleConstituents.adjacent_shift
#print axioms Bgs.BareSeamCocycleConstituents.cocycle_quadratic_chain
#print axioms Bgs.BareSeamCocycleConstituents.odd_proper_divisor_budget
#print axioms Bgs.BareSeamCocycleConstituents.fibre_energy_count
#print axioms Bgs.BareSeamCocycleConstituents.gauss_cross_energy
#print axioms Bgs.BareSeamCocycleConstituents.gauss_congruence_pair_count
#print axioms Bgs.BareSeamCocycleConstituents.phase_grid_l1
