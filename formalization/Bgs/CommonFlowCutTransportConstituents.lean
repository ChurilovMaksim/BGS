import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Finite constituents of the paired common-flow, Cayley cut, joint
transport and mixed-sign echo results; no analytic limit theorem. -/
namespace Bgs.CommonFlowCutTransportConstituents
open scoped BigOperators
section Flow
variable {R : Type*} [CommRing R]

theorem relativeTranslationFactor (k u c d t : R) (h : k*u=0) :
    k*(c+d+t*u)-k*c=k*d := by linear_combination t*h

theorem pairedQuintic (c d : R) :
    (c-d)^5+d^5=c*(c^4-5*c^3*d+10*c^2*d^2-10*c*d^3+5*d^4) := by ring

theorem stageSquareBound (n j m : ℕ) (h : j*j≤n) (hm : n≤j*m) :
    j≤m := by nlinarith

theorem stageFactorBound (p n m : ℕ) (h : m≤n) :
    p^m*p^(n-m)=p^n := by rw [←pow_add,Nat.add_sub_of_le h]

end Flow
section Cayley
variable {R : Type*} [Ring R]

/-- Noncommuting numerator identity, central imaginary unit represented by i.
The inverse-cleared factorization is conditional only on the exact Cayley equation. -/
theorem cayleyNoncomm (i X z M U : R)
    
    (h : (1-i*X)*U=(1+i*X)*M) :
    (1-i*X)*(z-U)=(z-M)-i*X*(z+M) := by
  rw [mul_sub,h]
  noncomm_ring

theorem cayleyDiagonalProduct {S : Type*} [CommRing S]
    (i z m d : S) (h : i*d*(z+m)=z-m) :
    z-m-i*d*(z+m)=0 := by rw [h]; ring

end Cayley

section Counts
variable {I : Type*} [Fintype I]
theorem halfOpenFiniteCount (x : I → ℤ) (l r : ℤ) (h : l≤r) :
    (∑ j, (if l < x j then (1:ℤ) else 0)) -
    (∑ j, (if r < x j then (1:ℤ) else 0)) =
    ∑ j, (if l < x j ∧ x j ≤ r then (1:ℤ) else 0) := by
  rw [←Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  split_ifs <;> omega

theorem unmatchedOneTooth (a b : ℕ) : a-min a b≤(a-b)+(b-a) := by omega

theorem unmatchedDefect (a b : I → ℕ) :
    (∑ j, a j) - ∑ j, min (a j) (b j) ≤
    ∑ j, (a j-b j+(b j-a j)) := by
  have h : (∑ j, a j) ≤ (∑ j, min (a j) (b j)) +
      ∑ j, (a j-b j+(b j-a j)) := by
    rw [←Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro j _
    omega
  omega

theorem binWeightedMass (g : I → ℚ) :
    (∑ i, ∑ j, g i*g j)=(∑ i,g i)^2 := by
  simp_rw [←Finset.mul_sum,←Finset.sum_mul,pow_two]

theorem weightedBound (f w : I → ℚ) (C : ℚ)
    (hf : ∀ i,f i≤C) (hw : ∀ i,0≤w i) :
    ∑ i, f i*w i ≤ C*∑ i,w i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hf i) (hw i)

end Counts

section Joint
theorem thresholdFraction (p k s : ℚ) (hp : k<p)
    (h : (k-1)*(p-1)≤s*(p-k)) :
    (k-1)*(p-1)/(p-k)≤s := by
  exact (div_le_iff₀ (sub_pos.mpr hp)).2 h

theorem goodExponent (p k s : ℚ) (hp : k<p) (hs : 1<s) (hk : 2≤k)
    (h : (k-1)*(p-1)≤s*(p-k)) :
    1+(k-1)*s/(s-1)≤p := by
  have hpp : 0≤p-1 := by linarith
  have hkk := mul_nonneg (show 0≤k-2 by linarith) hpp
  have h' : (k-1)*s≤(p-1)*(s-1) := by nlinarith
  have hh := (div_le_iff₀ (sub_pos.mpr hs)).2 h'
  linarith

theorem interpolationExponent (p k s : ℚ) (hp : 0<p)
    (h : (k-1)*(p-1)≤s*(p-k)) :
    k-1≤s*(1-k/p)+(k-1)/p := by
  have hn : (k-1)*p≤s*(p-k)+(k-1) := by nlinarith
  have he : s*(1-k/p)+(k-1)/p=(s*(p-k)+(k-1))/p := by
    field_simp
  rw [he]
  exact (le_div_iff₀ hp).2 (by nlinarith)

theorem capExponent (k s : ℚ) (hs : 0≤s) (hk : k-1≤s) :
    k-1≤s*k/(s+1) := (le_div_iff₀ (by linarith)).2 (by nlinarith)

theorem exactMixedTuple (g b : ℚ) :
    (g+b)^3-g^3=3*g^2*b+3*g*b^2+b^3 := by ring

theorem mixedTupleBound (g b : ℚ) (hb : 0≤b) :
    (g+b)^3-g^3≤5*(b*g^2+b^3) := by
  have h := mul_nonneg hb (sq_nonneg (g-b))
  have h1 := mul_nonneg hb (sq_nonneg g)
  have h2 := mul_nonneg hb (sq_nonneg b)
  nlinarith

end Joint

section Signed
theorem oddPowerSign (e : ℤ) (h : e=1 ∨ e= -1) (j : ℕ) :
    e^(2*j+1)=e := by
  rcases h with rfl|rfl <;> simp [pow_add,pow_mul]

theorem evenPowerSign (e : ℤ) (h : e=1 ∨ e= -1) (j : ℕ) :
    e^(2*j)=1 := by
  rcases h with rfl|rfl <;> simp [pow_mul]

theorem signedEchoProduct (e : ℚ) (j : ℕ) (η Δ κ : ℚ) (h : κ=η*Δ) :
    (e*η)*(e^j*Δ)=e^(j+1)*κ := by rw [h,pow_succ]; ring

theorem commutatorScalarCancels (a s : ℚ) (h : s≠0) :
    (s*a)/s=a := by field_simp

theorem calibrationInterval (a m : ℚ) (ha1 : a≤1)
    (hl : 1≤a*m) (hu : a*(m-1)<1) :
    1≤a*m ∧ a*m≤2 := ⟨hl,by nlinarith⟩

theorem conditionalVarianceTwo (a b v w c : ℚ) (hv : 0<v) (hw : 0<w)
    (hc : c=0) (h : a^2*v+b^2*w+2*a*b*c=0) : a=0 ∧ b=0 := by
  subst c
  have h1 : 0≤a^2*v := mul_nonneg (sq_nonneg _) hv.le
  have h2 : 0≤b^2*w := mul_nonneg (sq_nonneg _) hw.le
  constructor
  · by_contra hn
    have hp := mul_pos (sq_pos_of_ne_zero hn) hv
    nlinarith
  · by_contra hn
    have hp := mul_pos (sq_pos_of_ne_zero hn) hw
    nlinarith

theorem conditionalVarianceAll {I : Type*} [Fintype I] (b v : I → ℚ)
    (hv : ∀ i,0<v i) (hz : ∑ i,b i^2*v i=0) : ∀ i,b i=0 := by
  intro i
  classical
  have hi : b i^2*v i ≤ ∑ j,b j^2*v j :=
    Finset.single_le_sum (f := fun j => b j^2*v j)
      (fun j _ => mul_nonneg (sq_nonneg _) (hv j).le) (Finset.mem_univ i)
  rw [hz] at hi
  by_contra h
  have hp := mul_pos (sq_pos_of_ne_zero h) (hv i)
  linarith

end Signed
end Bgs.CommonFlowCutTransportConstituents

#print axioms Bgs.CommonFlowCutTransportConstituents.relativeTranslationFactor
#print axioms Bgs.CommonFlowCutTransportConstituents.pairedQuintic
#print axioms Bgs.CommonFlowCutTransportConstituents.stageSquareBound
#print axioms Bgs.CommonFlowCutTransportConstituents.stageFactorBound
#print axioms Bgs.CommonFlowCutTransportConstituents.cayleyNoncomm
#print axioms Bgs.CommonFlowCutTransportConstituents.cayleyDiagonalProduct
#print axioms Bgs.CommonFlowCutTransportConstituents.halfOpenFiniteCount
#print axioms Bgs.CommonFlowCutTransportConstituents.unmatchedOneTooth
#print axioms Bgs.CommonFlowCutTransportConstituents.unmatchedDefect
#print axioms Bgs.CommonFlowCutTransportConstituents.binWeightedMass
#print axioms Bgs.CommonFlowCutTransportConstituents.weightedBound
#print axioms Bgs.CommonFlowCutTransportConstituents.thresholdFraction
#print axioms Bgs.CommonFlowCutTransportConstituents.goodExponent
#print axioms Bgs.CommonFlowCutTransportConstituents.interpolationExponent
#print axioms Bgs.CommonFlowCutTransportConstituents.capExponent
#print axioms Bgs.CommonFlowCutTransportConstituents.exactMixedTuple
#print axioms Bgs.CommonFlowCutTransportConstituents.mixedTupleBound
#print axioms Bgs.CommonFlowCutTransportConstituents.oddPowerSign
#print axioms Bgs.CommonFlowCutTransportConstituents.evenPowerSign
#print axioms Bgs.CommonFlowCutTransportConstituents.signedEchoProduct
#print axioms Bgs.CommonFlowCutTransportConstituents.commutatorScalarCancels
#print axioms Bgs.CommonFlowCutTransportConstituents.calibrationInterval
#print axioms Bgs.CommonFlowCutTransportConstituents.conditionalVarianceTwo
#print axioms Bgs.CommonFlowCutTransportConstituents.conditionalVarianceAll
