import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.ZMod.Basic

/-! Exact finite squeezed pair coordinate, paired residual, cyclotomic
seam and hierarchical bare-cluster constituents. -/
namespace Bgs.PairedCyclotomicClusterConstituents
open scoped BigOperators

section Pair
variable {R : Type*} [CommRing R]

/-- Integer-unimodular pair positions, no half-integer midpoint. -/
def pairPositionEquiv (R : Type*) [AddCommGroup R] : R×R ≃ R×R where
  toFun xy := (xy.1,xy.2-xy.1)
  invFun cd := (cd.1,cd.1+cd.2)
  left_inv xy := by apply Prod.ext <;> simp
  right_inv cd := by apply Prod.ext <;> simp

/-- Actual cleared ordinary Weyl transpose phase identity in the pair
position coordinates; both scalar half phases retained. -/
theorem pair_weyl_phase (c d a b a' b' : R) :
    b*(2*c+a)+b'*(2*(c+d)-a') =
      (b+b')*(2*c+a)+b'*(2*d-a-a') := by ring

/-- Exact pair shifts after the outgoing and transposed incoming shifts. -/
theorem pair_weyl_position (c d a a' : R) :
    pairPositionEquiv R (c+a,(c+d)-a')=(c+a,d-a-a') := by
  apply Prod.ext
  · rfl
  · change c+d-a'-(c+a)=d-a-a'
    ring

/-- Exact center-relative Weyl label transform for arbitrary integer
labels, not only short frequencies. -/
theorem center_relative_phase (cp cq dp dq np nq jp jq : R) :
    (np-jp)*(cp-dp)+(nq-jq)*cq+jp*(-dp)+jq*(cq+dq) =
      (np-jp)*cp+nq*cq-np*dp+jq*dq := by ring

/-- Exact determinant character transport under the approved carrier
stripe; adding a parallel carrier does not change the symplectic pairing. -/
theorem carrier_parallel_cancels (a b c d h : R) :
    (a+h*c)*d-(b+h*d)*c=a*d-b*c := by ring

end Pair

section Residual
variable {R : Type*} [Ring R]

/-- Paired sine residual split, valid even for noncommuting operators
and scalar prefactors represented by left multiplication. -/
theorem paired_residual_split (a b U V : R) :
    a*U+b*V=a*(U+V)+(b-a)*V := by noncomm_ring

/-- Exact cancellation of the pure relative cubic term from the paired
odd residual; the remaining cubic polynomial has a center factor. -/
theorem paired_cubic_factor {R : Type*} [CommRing R] (c d : R) :
    (c-d)^3+d^3=c*(c^2-3*c*d+3*d^2) := by ring

/-- Arbitrary odd power has an exact center factor; pure relative
powers cancel regardless of the size of the relative coordinate. -/
theorem odd_pair_center_factor {R : Type*} [CommRing R] (c d : R) (n : ℕ) :
    c∣(c-d)^(2*n+1)+d^(2*n+1) := by
  have h (k : ℕ) : c∣(c-d)^k-(-d)^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      obtain ⟨q,hq⟩ := ih
      refine ⟨q*(c-d)+(-d)^k,?_⟩
      rw [pow_succ,pow_succ]
      calc
        _ = ((c-d)^k-(-d)^k)*(c-d)+c*(-d)^k := by ring
        _ = _ := by rw [hq]; ring
  have hh := h (2*n+1)
  have hn : (-d)^(2*n+1)= -d^(2*n+1) := by
    have he : (-d)^(2*n)=d^(2*n) := by simp only [pow_mul,neg_sq]
    rw [pow_succ,pow_succ,he]
    ring
  rw [hn,sub_neg_eq_add] at hh
  exact hh

/-- Both relative and center short chord Fourier labels enter the
correct paired finite coefficient inequality before analytic estimates. -/
theorem residual_two_weights (a b x y : ℝ) :
    a*x+b*y=a*(x+y)+(b-a)*y := by ring

/-- Pointwise exact finite pair Weyl product phase with integer labels
and no derivative or semiclassical expansion. -/
theorem paired_scalar_phase_cancel (a b c d : ℤ) :
    ((-a)*d-b*c)= -(a*d+b*c) := by ring

/-- Exact paired sine remainder split: the pure relative residual is
canceled even when the relative frequency is not small. -/
theorem paired_sine_exact (c d : ℝ) :
    (Real.sin (c-d)-(c-d))+(Real.sin d-d)=
      Real.sin c*Real.cos d-c+Real.sin d*(1-Real.cos c) := by
  rw [Real.sin_sub]; ring

end Residual

section Cyclotomic
variable {G : Type*} [AddCommGroup G]

/-- Finite geometric sum on a fixed vector; the actual fixed subgroup
intersects the block-polynomial kernel in k-torsion. -/
def geometricAction (A : G→+G) (x : G) : ℕ→G
  | 0=>0
  | n+1=>A (geometricAction A x n)+x

theorem geometric_fixed_action (A : G→+G) (x : G) (h : A x=x) (n : ℕ) :
    geometricAction A x n=n•x := by
  induction n with
  | zero => simp [geometricAction]
  | succ n ih =>
    rw [geometricAction,ih,map_nsmul,h,add_nsmul,one_nsmul]

theorem fixed_intersection_torsion (A : G→+G) (x : G) (h : A x=x) (n : ℕ) :
    geometricAction A x n=0 ↔ n•x=0 := by rw [geometric_fixed_action A x h]

/-- Any nonempty exact affine fibre of an additive map is a translated
kernel, including composite modular groups. -/
def affineFibreEquiv {H : Type*} [AddCommGroup H] (A : G→+H) (x0 : G) :
    {x:G // A x=A x0} ≃ {v:G // A v=0} where
  toFun x := ⟨x.1-x0,by rw [map_sub,x.2,sub_self]⟩
  invFun v := ⟨v.1+x0,by rw [map_add,v.2,zero_add]⟩
  left_inv x := Subtype.ext (by simp)
  right_inv v := Subtype.ext (by simp)

theorem affine_fibre_card {H : Type*} [AddCommGroup H] [Fintype G]
    [DecidableEq H] (A : G→+H) (x0 : G) :
    Fintype.card {x:G // A x=A x0}=Fintype.card {v:G // A v=0} :=
  Fintype.card_congr (affineFibreEquiv A x0)

/-- Exact cyclic block sum ignores powers modulo the image of A−I.
The lift is constructed for every exponent, not assumed to be unique. -/
theorem power_minus_identity_range (A : G→+G) (x : G) (n : ℕ) :
    ∃ q,A q-q=(A^[n]) x-x := by
  induction n with
  | zero => exact ⟨0,by simp⟩
  | succ n ih =>
    obtain ⟨q,hq⟩ := ih
    refine ⟨q+(A^[n]) x,?_⟩
    rw [map_add,Function.iterate_succ_apply']
    calc
      _ = (A q-q)+(A ((A^[n]) x)-(A^[n]) x) := by abel
      _ = _ := by rw [hq]; abel

/-- Full k-block winding image equivalence for arbitrary per-block
powers, more general than a fixed k=2 or k=3 identity. -/
theorem cyclic_winding_range {I : Type*} [Fintype I] (A : G→+G)
    (w : I→G) (n : I→ℕ) :
    (∃ q,A q-q=∑ i,(A^[n i]) (w i)) ↔ (∃ q,A q-q=∑ i,w i) := by
  classical
  choose q hq using fun i=>power_minus_identity_range A (w i) (n i)
  have hs : A (∑ i,q i)-(∑ i,q i)=(∑ i,(A^[n i]) (w i))-(∑ i,w i) := by
    rw [map_sum,←Finset.sum_sub_distrib,←Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun i _=>hq i)
  constructor
  · rintro ⟨x,hx⟩
    refine ⟨x-∑ i,q i,?_⟩
    rw [map_sub]
    calc
      _ = (A x-x)-(A (∑ i,q i)-∑ i,q i) := by abel
      _ = _ := by rw [hx,hs]; abel
  · rintro ⟨x,hx⟩
    refine ⟨x+∑ i,q i,?_⟩
    rw [map_add]
    calc
      _ = (A x-x)+(A (∑ i,q i)-∑ i,q i) := by abel
      _ = _ := by rw [hx,hs]; abel

end Cyclotomic

section Pedestal
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Exact finite cyclic centralizer cardinality using only transitivity
of the supplied cycle. Evaluation at the base point is a bijection;
no representation-theoretic invariance or Haar span is assumed. -/
theorem cyclic_centralizer_card (σ : Equiv.Perm I) (a : I)
    (h : ∀ b,∃ n : ℕ,(σ^n) a=b) :
    Fintype.card {p:Equiv.Perm I // p*σ=σ*p}=Fintype.card I := by
  classical
  let ev : {p:Equiv.Perm I // p*σ=σ*p}→I := fun p=>p.1 a
  have hi : Function.Injective ev := by
    intro p q he
    apply Subtype.ext
    ext b
    obtain ⟨n,rfl⟩ := h b
    have hp := congrArg (fun f : Equiv.Perm I=>f a) ((show Commute p.1 σ from p.2).pow_right n).eq
    have hq := congrArg (fun f : Equiv.Perm I=>f a) ((show Commute q.1 σ from q.2).pow_right n).eq
    simp only [Equiv.Perm.mul_apply] at hp hq
    change p.1 a=q.1 a at he
    rw [hp,hq,he]
  have hs : Function.Surjective ev := by
    intro b
    obtain ⟨n,hn⟩ := h b
    refine ⟨⟨σ^n,((Commute.refl σ).pow_left n).eq⟩,hn⟩
  exact Fintype.card_congr (Equiv.ofBijective ev ⟨hi,hs⟩)

/-- Exact pedestal trace on the finite centralizer fixed-point indicator,
not k! or just one scalar. -/
theorem cyclic_pedestal_trace (σ : Equiv.Perm I) (a : I)
    (h : ∀ b,∃ n : ℕ,(σ^n) a=b) :
    (∑ p:Equiv.Perm I,if p*σ=σ*p then 1 else 0 : ℕ)=Fintype.card I := by
  classical
  rw [←Finset.sum_filter]
  simp
  rw [← Fintype.card_subtype]
  exact cyclic_centralizer_card σ a h

/-- Exceptional even-41-power witness branch: the resonant squared
integer count cannot equal the fixed block number. -/
theorem bare_power_witness_nonzero (j : ℕ) (hj : 0<j) :
    (41:ℕ)^(2*(2*j))≠41^(2*j) := by
  apply ne_of_gt
  exact Nat.pow_lt_pow_right (by decide : 1<41) (by omega)

end Pedestal

section Cluster
/-- Exact finite joint tower congruence: with the stronger divisor imposed,
the weaker shifted congruence is equivalent to compatibility of d. -/
theorem joint_tower_compatibility (p m l x d : ℕ) (hml : m≤l)
    (hx : p^l∣x) : p^m∣x+d ↔ p^m∣d := by
  have hp : p^m∣x := (pow_dvd_pow p hml).trans hx
  rw [Nat.add_comm x d]
  exact (Nat.dvd_add_iff_left hp).symm

/-- Counting all residues divisible by a positive scalar; exact
cardinality by explicit multiples, including the zero residue. -/
theorem divisible_residue_count (q K : ℕ) (hq : 0<q) :
    ((Finset.range (q*K)).filter (fun x=>q∣x)).card = K := by
  classical
  have h : (Finset.range (q*K)).filter (fun x=>q∣x) =
      (Finset.range K).image (fun x=>q*x) := by
    ext a
    constructor
    · intro ha
      obtain ⟨hl,⟨u,hu⟩⟩ := Finset.mem_filter.mp ha
      refine Finset.mem_image.mpr ⟨u,?_,hu.symm⟩
      have hh := Finset.mem_range.mp hl
      rw [hu] at hh
      exact Finset.mem_range.mpr ((Nat.mul_lt_mul_left hq).mp hh)
    · intro ha
      obtain ⟨u,hu,rfl⟩ := Finset.mem_image.mp ha
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.mul_lt_mul_of_pos_left (Finset.mem_range.mp hu) hq),dvd_mul_right q u⟩
  rw [h,Finset.card_image_of_injective,Finset.card_range]
  intro a b hab
  exact Nat.eq_of_mul_eq_mul_left hq hab

/-- Exact simultaneous divisibility count for finite p-adic truncations:
no independence between the two hierarchical tooth weights is assumed. -/
theorem joint_tower_count (p n m l d : ℕ) (hp : 0<p) (hml : m≤l) (hln : l≤n) :
    ((Finset.range (p^n)).filter (fun x=>p^l∣x ∧ p^m∣x+d)).card =
      if p^m∣d then p^(n-l) else 0 := by
  by_cases hd : p^m∣d
  · rw [if_pos hd]
    have h : (Finset.range (p^n)).filter (fun x=>p^l∣x ∧ p^m∣x+d)=
        (Finset.range (p^n)).filter (fun x=>p^l∣x) := by
      ext x
      simp only [Finset.mem_filter]
      constructor
      · rintro ⟨ha,hx,_⟩; exact ⟨ha,hx⟩
      · rintro ⟨ha,hx⟩; exact ⟨ha,hx,(joint_tower_compatibility p m l x d hml hx).2 hd⟩
    rw [h]
    have hpow : p^n=p^l*p^(n-l) := by rw [←pow_add]; congr 1; omega
    rw [hpow,divisible_residue_count _ _ (pow_pos hp _)]
  · rw [if_neg hd]
    have h : (Finset.range (p^n)).filter (fun x=>p^l∣x ∧ p^m∣x+d)=∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro x hx
      obtain ⟨_,hl,hm⟩ := Finset.mem_filter.mp hx
      exact hd ((joint_tower_compatibility p m l x d hml hl).1 hm)
    simp [h]

/-- Finite double-tail recurrence for geometric valuation second
moments, retaining both correlated copies of the same ladder. -/
theorem geometric_max_recurrence {R : Type*} [CommRing R] (q : R) (n : ℕ) :
    (∑ i∈Finset.range (n+1),∑ j∈Finset.range (n+1),q^(max i j)) =
      (∑ i∈Finset.range n,∑ j∈Finset.range n,q^(max i j))+(2*(n:R)+1)*q^n := by
  rw [Finset.sum_range_succ]
  simp_rw [Finset.sum_range_succ]
  rw [Finset.sum_add_distrib]
  have h1 : (∑ i∈Finset.range n,q^(max i n))=n*q^n := by
    rw [Finset.sum_congr rfl (g:=fun _=>q^n) (fun i hi=>by rw [max_eq_right (Nat.le_of_lt (Finset.mem_range.mp hi))])]
    simp [nsmul_eq_mul]
  have h2 : (∑ j∈Finset.range n,q^(max n j))=n*q^n := by
    rw [Finset.sum_congr rfl (g:=fun _=>q^n) (fun j hj=>by rw [max_eq_left (Nat.le_of_lt (Finset.mem_range.mp hj))])]
    simp [nsmul_eq_mul]
  rw [h1,h2,max_self]; ring

/-- Exact finite closed-form second moment, denominator cleared; this
is the geometric-tail arithmetic behind the bare joint signatures. -/
theorem geometric_max_closed {R : Type*} [CommRing R] (q : R) (n : ℕ) :
    (1-q)^2*(∑ i∈Finset.range n,∑ j∈Finset.range n,q^(max i j)) =
      1+q-q^n*((2*(n:R)+1)-(2*(n:R)-1)*q) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [geometric_max_recurrence,mul_add,ih,pow_succ,Nat.cast_succ]
    ring

/-- Exact truncated geometric tail for the bare arithmetic cluster,
after clearing denominators; no infinite limit asserted. -/
theorem geometric_cluster_tail (n : ℕ) :
    40*(∑ j∈Finset.range n,(41:ℤ)^j)=41^n-1 := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ,pow_succ,mul_add,ih]; ring

/-- Exact finite falling-factorial label contribution for multiplicities
at any lattice site, independent of the site positions. -/
theorem pair_multiplicity_split (m n : ℕ) :
    (m+n).descFactorial 2=m.descFactorial 2+n.descFactorial 2+2*m*n := by
  cases m with
  | zero => simp
  | succ m =>
    cases n with
    | zero => simp
    | succ n =>
      simp only [Nat.descFactorial_succ,Nat.descFactorial_zero,Nat.sub_zero,mul_one]
      have h : m+1+n+1-1=m+n+1 := by omega
      simp only [Nat.add_sub_cancel]
      rw [←Nat.add_assoc,h]
      ring

end Cluster
end Bgs.PairedCyclotomicClusterConstituents

#print axioms Bgs.PairedCyclotomicClusterConstituents.pair_weyl_phase
#print axioms Bgs.PairedCyclotomicClusterConstituents.pair_weyl_position
#print axioms Bgs.PairedCyclotomicClusterConstituents.center_relative_phase
#print axioms Bgs.PairedCyclotomicClusterConstituents.carrier_parallel_cancels
#print axioms Bgs.PairedCyclotomicClusterConstituents.paired_residual_split
#print axioms Bgs.PairedCyclotomicClusterConstituents.paired_cubic_factor
#print axioms Bgs.PairedCyclotomicClusterConstituents.odd_pair_center_factor
#print axioms Bgs.PairedCyclotomicClusterConstituents.residual_two_weights
#print axioms Bgs.PairedCyclotomicClusterConstituents.paired_scalar_phase_cancel
#print axioms Bgs.PairedCyclotomicClusterConstituents.paired_sine_exact
#print axioms Bgs.PairedCyclotomicClusterConstituents.geometric_fixed_action
#print axioms Bgs.PairedCyclotomicClusterConstituents.fixed_intersection_torsion
#print axioms Bgs.PairedCyclotomicClusterConstituents.affine_fibre_card
#print axioms Bgs.PairedCyclotomicClusterConstituents.power_minus_identity_range
#print axioms Bgs.PairedCyclotomicClusterConstituents.cyclic_winding_range
#print axioms Bgs.PairedCyclotomicClusterConstituents.cyclic_centralizer_card
#print axioms Bgs.PairedCyclotomicClusterConstituents.cyclic_pedestal_trace
#print axioms Bgs.PairedCyclotomicClusterConstituents.bare_power_witness_nonzero
#print axioms Bgs.PairedCyclotomicClusterConstituents.joint_tower_compatibility
#print axioms Bgs.PairedCyclotomicClusterConstituents.divisible_residue_count
#print axioms Bgs.PairedCyclotomicClusterConstituents.joint_tower_count
#print axioms Bgs.PairedCyclotomicClusterConstituents.geometric_max_recurrence
#print axioms Bgs.PairedCyclotomicClusterConstituents.geometric_max_closed
#print axioms Bgs.PairedCyclotomicClusterConstituents.geometric_cluster_tail
#print axioms Bgs.PairedCyclotomicClusterConstituents.pair_multiplicity_split
