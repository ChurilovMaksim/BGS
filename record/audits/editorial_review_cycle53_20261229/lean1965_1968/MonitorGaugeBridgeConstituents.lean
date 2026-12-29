import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.ZMod.Basic

/-! Finite asynchronous soft monitor, signed-incidence, Weyl bridge and
mixed phase stripping consequences. Native semiclassical inputs are separate. -/
namespace Bgs.MonitorGaugeBridgeConstituents
open scoped BigOperators

section Soft
variable {I : Type*} [Fintype I]

/-- Finite coordinate decomposition of a single complex soft monitor step. -/
def softStep (B F : I → Bool) (z : ℂ) (x : I → ℂ) : I → ℂ :=
  fun i => if B i then x i else if F i then z*x i else 0

theorem soft_loss_identity (B F : I → Bool) (z : ℂ) (x : I → ℂ) :
    (∑ i, (‖x i‖^2-‖softStep B F z x i‖^2)) =
      ∑ i, if B i then 0 else if F i then (1-‖z‖^2)*‖x i‖^2 else ‖x i‖^2 := by
  apply Finset.sum_congr rfl
  intro i _
  cases hB : B i <;> cases hF : F i <;> (simp [softStep,hB,hF,mul_pow] <;> ring)

theorem soft_loss_lower (B F : I → Bool) (z : ℂ) (x : I → ℂ) :
    (1-‖z‖^2)*(∑ i, if B i then 0 else ‖x i‖^2) ≤
      ∑ i, (‖x i‖^2-‖softStep B F z x i‖^2) := by
  rw [soft_loss_identity,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  cases B i <;> cases F i <;> simp
  nlinarith [sq_nonneg ‖z‖,sq_nonneg ‖x i‖,mul_nonneg (sq_nonneg ‖z‖) (sq_nonneg ‖x i‖)]

theorem soft_loss_upper (B F : I → Bool) (z : ℂ) (x : I → ℂ) :
    (∑ i, (‖x i‖^2-‖softStep B F z x i‖^2)) ≤
      ∑ i, if B i then 0 else ‖x i‖^2 := by
  rw [soft_loss_identity]
  apply Finset.sum_le_sum
  intro i _
  cases B i <;> cases F i <;> simp
  nlinarith [mul_nonneg (sq_nonneg ‖z‖) (sq_nonneg ‖x i‖)]

theorem soft_step_movement (B F : I → Bool) (z : ℂ) (x : I → ℂ) (hz : ‖z‖≤1) :
    (∑ i, ‖softStep B F z x i-x i‖^2) ≤ 4*(∑ i, if B i then 0 else ‖x i‖^2) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  cases hB : B i <;> cases hF : F i <;> simp [softStep,hB,hF]
  · nlinarith [sq_nonneg ‖x i‖]
  · rw [← sub_one_mul,norm_mul,mul_pow]
    have h : ‖z-1‖≤2 := (norm_sub_le z 1).trans (by simp; linarith)
    have hh := pow_le_pow_left₀ (norm_nonneg _) h 2
    nlinarith [mul_le_mul_of_nonneg_right hh (sq_nonneg ‖x i‖)]

/-- The two witness losses fit the source's uniform constant 8. -/
theorem witness_triple_square (a b c : ℝ) :
    (a+b)^2+(a+2*b+c)^2 ≤ 8*(a^2+b^2+c^2) := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (a-c),sq_nonneg (2*a-b),
    sq_nonneg (2*c-b),sq_nonneg (a-2*b+c),sq_nonneg a,sq_nonneg c]

/-- Finite real-time path Cauchy budget for arbitrary loss coordinates. -/
theorem movement_counting (l : I→ℝ) :
    (2*∑ i,l i)^2 ≤ 4*(Fintype.card I:ℝ)*∑ i,l i^2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ l (fun _=>(1:ℝ))
  simp at h
  nlinarith

/-- No reset of unit starting norm needed at a late witness triple. -/
theorem nonzero_witness_budget (δ L : ℝ) (hδ : 0≤δ)
    (h : δ*(1-2*L)≤8*L) : δ/(8+2*δ)≤L := by
  apply (div_le_iff₀ (by linarith : 0<8+2*δ)).2
  nlinarith

theorem half_disk_geometric (n : ℕ) :
    (∑ j∈Finset.range (n+1),(2:ℕ)^j) = 2^(n+1)-1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih,pow_succ]
    have h : 0<2^(n+1) := pow_pos (by decide) _
    omega

end Soft

section Signed
variable {I : Type*} [Fintype I] [DecidableEq I]

omit [Fintype I] [DecidableEq I] in
/-- All signed incidence signatures can equivalently be read as two sign
membership bits for each row. -/
theorem signed_atom_bits {J : Type*} (row : J→I→ℤ)
    (h : ∀ j i,row j i = -1 ∨ row j i=0 ∨ row j i=1) (a b : I) :
    (∀ j,row j a=row j b) ↔
      (∀ j, (row j a=1↔row j b=1) ∧ (row j a= -1↔row j b= -1)) := by
  constructor
  · intro ha j; rw [ha j]; exact ⟨Iff.rfl,Iff.rfl⟩
  · intro ha j
    have hbit := ha j
    rcases h j a with ha'|ha'|ha' <;> rcases h j b with hb|hb|hb <;> simp_all

omit [DecidableEq I] in
/-- Weighted signed rows are invariant under simultaneous global reversal of row
and target, for an arbitrary additive commutative group of coordinates. -/
theorem signed_row_reversal {A : Type*} [AddCommGroup A] (row : I→ℤ) (x : I→A) (target : A) :
    (∑ i,row i • x i)=target ↔ (∑ i,(-row i) • x i)= -target := by
  simp_rw [neg_zsmul,Finset.sum_neg_distrib]
  exact ⟨congrArg Neg.neg,fun h=>neg_injective h⟩

omit [Fintype I] [DecidableEq I] in
/-- An added singleton signed support breaks every nontrivial
signature-preserving derangement at its endpoint. -/
theorem augmented_singleton_fixed {J : Type*} (row : J→I→ℤ) (p : Equiv.Perm I)
    (a : I) (j : J) (h : ∀ b,row j b=row j a→b=a)
    (hp : ∀ j i,row j (p i)=row j i) : p a=a :=
  h _ (hp j a)

omit [Fintype I] in
/-- Two opposite-record equalities sharing exactly one endpoint create
a singleton atom, regardless of all previous rows. -/
theorem overlapping_pair_fixed (S T : Finset I) (a : I) (p : Equiv.Perm I)
    (ha : S∩T={a}) (hS : ∀ i,i∈S↔p i∈S) (hT : ∀ i,i∈T↔p i∈T) : p a=a := by
  have hh : a∈S∩T := by rw [ha]; simp
  have hp : p a∈S∩T := Finset.mem_inter.mpr
    ⟨(hS a).mp (Finset.mem_inter.mp hh).1,(hT a).mp (Finset.mem_inter.mp hh).2⟩
  simpa [ha] using hp

/-- Exact finite affine constraint for zero records, with all coordinates
including spectators retained explicitly. -/
theorem singleton_row_eq {A : Type*} [AddCommGroup A] (x : I→A) (a : I) :
    (∑ i, (if i=a then (1:ℤ) else 0) • x i)=x a := by
  simp

theorem signed_pair_row_eq {A : Type*} [AddCommGroup A] (x : I→A) (a b : I) (η : ℤ) :
    (∑ i, ((if i=a then (1:ℤ) else 0)-η*(if i=b then 1 else 0)) • x i)=x a-η • x b := by
  calc
    _ = ∑ i, ((if i=a then (1:ℤ) else 0) • x i-η • ((if i=b then (1:ℤ) else 0) • x i)) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [sub_zsmul,mul_zsmul,sub_eq_add_neg]
    _ = _ := by
      rw [Finset.sum_sub_distrib,← Finset.smul_sum,singleton_row_eq,singleton_row_eq]

omit [DecidableEq I] in
/-- The invariant scalar soft polynomial is exactly z to the number of
nonzero-target dates, irrespective of additional duplicated rows. -/
theorem invariant_soft_monomial (bad : I→Bool) (z : ℂ) :
    (∏ i,if bad i then z else 1)=z^(Finset.univ.filter (fun i=>bad i=true)).card := by
  rw [← Finset.prod_filter]
  simp

end Signed

section Gauge
variable {R : Type*} [Ring R]

/-- Finite noncommutative telescope for two adjacent gauge steps.
No commutation between physical matrices is assumed. -/
theorem gauge_telescope_pair (A B G H H' J' : R)
    (hH : H*H'=1) :
    (J'*B*H)*(H'*A*G)=J'*(B*A)*G := by
  calc
    _ = J'*B*(H*H')*A*G := by noncomm_ring
    _ = _ := by rw [hH,mul_one]; noncomm_ring

/-- Chronological noncommuting products, with the newest factor on the left. -/
def chron (A : ℕ→R) : ℕ→R
  | 0 => 1
  | n+1 => A n*chron A n

/-- Exact full gauge telescope before closure; arbitrary initial and final
gauges, not just the zero path, and complex scalars may be included in B. -/
theorem gauge_full_telescope (A B : ℕ→R) (G H : ℕ→R)
    (hG : ∀ n,G n*H n=1) (hH : ∀ n,H n*G n=1)
    (hB : ∀ n,B n=H (n+1)*A n*G n) (n : ℕ) :
    chron B n=H n*chron A n*G 0 := by
  induction n with
  | zero => simpa [chron] using (hH 0).symm
  | succ n ih =>
    rw [chron,chron,ih,hB]
    calc
      _ = H (n+1)*A n*(G n*H n)*chron A n*G 0 := by noncomm_ring
      _ = _ := by rw [hG,mul_one]; noncomm_ring

/-- The full two-block expectation factors in its actual chronological order
under an explicitly product-weighted finite independent law. -/
theorem ordered_independent_product {I J : Type*} [Fintype I] [Fintype J]
    (A : I→R) (B : J→R) :
    (∑ j,∑ i,B j*A i)=(∑ j,B j)*(∑ i,A i) := by
  simp_rw [← Finset.mul_sum,← Finset.sum_mul]

/-- Actual modular endpoint arithmetic: with the primitive one-axis
convention and invertible four, every endpoint admits an exact two-mark solution. -/
theorem bridge_endpoint_solution {S : Type*} [CommRing S] (x y u v : S)
    (h : 4*u=x) (hv : v=y-3*u) :
    (4*u,3*u+v)=(x,y) := by
  rw [h,hv]; simp

theorem bridge_endpoint_unique {S : Type*} [CommRing S] [Invertible (4:S)]
    (u v u' v' : S) (h : (4*u,3*u+v)=(4*u',3*u'+v')) :
    u=u' ∧ v=v' := by
  have hh := congrArg Prod.fst h
  have hh' := congrArg (fun x=>⅟(4:S)*x) hh
  simp only [← mul_assoc,invOf_mul_self,one_mul] at hh'
  refine ⟨hh',?_⟩
  have he := congrArg Prod.snd h
  change 3*u+v=3*u'+v' at he
  rw [hh'] at he
  exact add_left_cancel he

/-- Two-step endpoint map is a genuine equivalence over an arbitrary
commutative modular ring in which 4 is a unit, not just a field. -/
def bridgeEndpointEquiv (S : Type*) [CommRing S] [Invertible (4:S)] : (S×S) ≃ (S×S) where
  toFun uv := (4*uv.1,3*uv.1+uv.2)
  invFun xy := (⅟(4:S)*xy.1,xy.2-3*(⅟(4:S)*xy.1))
  left_inv uv := by
    apply Prod.ext
    · simp [← mul_assoc]
    · simp [← mul_assoc]
  right_inv xy := by
    apply Prod.ext
    · simp [← mul_assoc]
    · simp

theorem bridge_uniform_fibre (S : Type*) [CommRing S] [Invertible (4:S)]
    [Fintype S] [DecidableEq S] (xy : S×S) :
    (Finset.univ.filter (fun uv : S×S => bridgeEndpointEquiv S uv=xy)).card=1 := by
  have h : (Finset.univ.filter (fun uv : S×S => bridgeEndpointEquiv S uv=xy))=
      {(bridgeEndpointEquiv S).symm xy} := by
    ext uv
    simp [← Equiv.eq_symm_apply]
  rw [h]; simp

end Gauge

section Mixed
/-- Exact correlated phase removal for the mixed actual/bare moment p≥q.
The shared phase is not presumed independent. -/
theorem mixed_phase_strip (g x y : ℂ) (q u : ℕ) (hg : g*star g=1) :
    (g*x)^(q+u)*star (g*x)^q*star (g*y)^u =
      x^(q+u)*star x^q*star y^u := by
  simp only [star_mul,mul_pow,pow_add]
  have hq : g^q*(star g)^q=1 := by rw [← mul_pow,hg,one_pow]
  have hu : g^u*(star g)^u=1 := by rw [← mul_pow,hg,one_pow]
  calc
    _ = (g^q*(star g)^q)*(g^u*(star g)^u)*(x^q*x^u*(star x)^q*(star y)^u) := by ring
    _ = _ := by rw [hq,hu]; simp

theorem mixed_phase_division (g x y : ℂ) (q u : ℕ) (hg : g*star g=1) (hy : y≠0) :
    ((g*x)^(q+u)*star (g*x)^q*star (g*y)^u)/(star y)^u =
      x^(q+u)*star x^q := by
  rw [mixed_phase_strip g x y q u hg]
  have hh : (star y)^u≠0 := pow_ne_zero _ (by simpa using hy)
  exact mul_div_cancel_right₀ _ hh

/-- Finite radial moments are exactly phase independent. -/
theorem radial_phase_invariance (g x : ℂ) (p : ℕ) (h : ‖g‖=1) :
    ‖g*x‖^(2*p)=‖x‖^(2*p) := by simp [h]

/-- The centered coefficient bound uses only unit-modulus phase and finite
Cauchy, without any independent phase hypothesis. -/
theorem phase_robust_uniform_coefficient {I : Type*} [Fintype I]
    (w : I→ℂ) (ζ : I→ℂ) (h : ∀ i,‖ζ i‖=1) :
    ‖∑ i,ζ i*w i‖^2 ≤ (Fintype.card I:ℝ)*∑ i,‖w i‖^2 := by
  have hh : ‖∑ i,ζ i*w i‖≤∑ i,‖w i‖ := (norm_sum_le _ _).trans (by simp [h])
  exact (pow_le_pow_left₀ (norm_nonneg _) hh 2).trans (by
    have hs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i=>‖w i‖) (fun _=>(1:ℝ))
    simpa [mul_comm] using hs)

/-- Exact variance cancellation when cross terms are supplied zero by
pairwise independence and common diagonal variance. -/
theorem charge_variance {I : Type*} [Fintype I] [DecidableEq I]
    (b : I→ℝ) (V : ℝ) (C : I→I→ℝ)
    (h : ∀ i j,C i j=if i=j then V else 0) :
    (∑ i,∑ j,b i*b j*C i j)=V*∑ i,(b i)^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.sum_eq_single i]
  · simp [h]; ring
  · intro j _ hj; simp [h,Ne.symm hj]
  · simp

/-- Nonzero total charge cannot have vanishing variance if common
variance is strictly positive. -/
theorem charge_variance_nonzero {I : Type*} [Fintype I] (b : I→ℝ)
    (V : ℝ) (hV : 0<V) (hb : ∑ i,b i≠0) :
    0<V*∑ i,(b i)^2 := by
  apply mul_pos hV
  by_contra! h
  have hzero : ∀ i,b i=0 := by
    intro i
    have hle : (b i)^2≤∑ i,(b i)^2 := Finset.single_le_sum
      (f:=fun i=>(b i)^2) (fun _ _=>sq_nonneg _) (Finset.mem_univ i)
    nlinarith
  exact hb (by simp [hzero])

end Mixed
end Bgs.MonitorGaugeBridgeConstituents

#print axioms Bgs.MonitorGaugeBridgeConstituents.soft_loss_identity
#print axioms Bgs.MonitorGaugeBridgeConstituents.soft_loss_lower
#print axioms Bgs.MonitorGaugeBridgeConstituents.soft_loss_upper
#print axioms Bgs.MonitorGaugeBridgeConstituents.soft_step_movement
#print axioms Bgs.MonitorGaugeBridgeConstituents.witness_triple_square
#print axioms Bgs.MonitorGaugeBridgeConstituents.movement_counting
#print axioms Bgs.MonitorGaugeBridgeConstituents.nonzero_witness_budget
#print axioms Bgs.MonitorGaugeBridgeConstituents.half_disk_geometric
#print axioms Bgs.MonitorGaugeBridgeConstituents.signed_atom_bits
#print axioms Bgs.MonitorGaugeBridgeConstituents.signed_row_reversal
#print axioms Bgs.MonitorGaugeBridgeConstituents.augmented_singleton_fixed
#print axioms Bgs.MonitorGaugeBridgeConstituents.overlapping_pair_fixed
#print axioms Bgs.MonitorGaugeBridgeConstituents.singleton_row_eq
#print axioms Bgs.MonitorGaugeBridgeConstituents.signed_pair_row_eq
#print axioms Bgs.MonitorGaugeBridgeConstituents.invariant_soft_monomial
#print axioms Bgs.MonitorGaugeBridgeConstituents.gauge_telescope_pair
#print axioms Bgs.MonitorGaugeBridgeConstituents.gauge_full_telescope
#print axioms Bgs.MonitorGaugeBridgeConstituents.ordered_independent_product
#print axioms Bgs.MonitorGaugeBridgeConstituents.bridge_endpoint_solution
#print axioms Bgs.MonitorGaugeBridgeConstituents.bridge_endpoint_unique
#print axioms Bgs.MonitorGaugeBridgeConstituents.bridge_uniform_fibre
#print axioms Bgs.MonitorGaugeBridgeConstituents.mixed_phase_strip
#print axioms Bgs.MonitorGaugeBridgeConstituents.mixed_phase_division
#print axioms Bgs.MonitorGaugeBridgeConstituents.radial_phase_invariance
#print axioms Bgs.MonitorGaugeBridgeConstituents.phase_robust_uniform_coefficient
#print axioms Bgs.MonitorGaugeBridgeConstituents.charge_variance
#print axioms Bgs.MonitorGaugeBridgeConstituents.charge_variance_nonzero
