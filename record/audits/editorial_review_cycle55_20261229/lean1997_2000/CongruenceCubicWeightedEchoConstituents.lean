import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Exact finite congruence, cubic, weighted harmonics and filtered echo constituents.
The analytic character sum, spectral transfer and weighted gap remain outside scope. -/
namespace Bgs.CongruenceCubicWeightedEchoConstituents
open scoped BigOperators

section Congruence
/-- An individual residue class contains precisely these h lifted labels. -/
def congruenceLiftEquiv (K h : ℕ) (a : Fin K) :
    Fin h ≃ {x : Fin (K*h) // x.val % K = a.val} where
  toFun j := ⟨⟨a.val + K*j.val,by
    have ha:=a.isLt; have hj:=j.isLt
    nlinarith [Nat.mul_le_mul_left K (show j.val+1≤h by omega)]⟩,by
    simp [Nat.add_mod,Nat.mod_eq_of_lt a.isLt]⟩
  invFun x := ⟨x.val.val / K,by
    have hk : 0<K := Nat.zero_lt_of_lt a.isLt
    exact (Nat.div_lt_iff_lt_mul hk).2 (lt_of_lt_of_eq x.val.isLt (Nat.mul_comm K h))⟩
  left_inv j := by
    apply Fin.ext
    have hk : 0<K := Nat.zero_lt_of_lt a.isLt
    simp [Nat.add_mul_div_left _ _ hk,Nat.div_eq_of_lt a.isLt]
  right_inv x := by
    apply Subtype.ext
    apply Fin.ext
    change a.val+K*(x.val.val/K)=x.val.val
    exact (congrArg (fun v : ℕ => v+K*(x.val.val/K)) x.property).symm.trans (Nat.mod_add_div _ _)

theorem congruenceLiftCard (K h : ℕ) (a : Fin K) :
    Fintype.card {x : Fin (K*h) // x.val % K = a.val}=h := by
  rw [←Fintype.card_congr (congruenceLiftEquiv K h a),Fintype.card_fin]

theorem calendarLiftCard (K h d : ℕ) (a : Fin d → Fin K) :
    Fintype.card (∀ t : Fin d,{x : Fin (K*h) // x.val % K = (a t).val})=h^d := by
  classical
  rw [Fintype.card_pi]
  simp [congruenceLiftCard]

theorem exactSignPairRow {R : Type*} [AddCommGroup R] (x y : R) :
    x+y=0 ↔ x= -y := by exact add_eq_zero_iff_eq_neg

theorem exactDifferenceRow {R : Type*} [AddCommGroup R] (x y : R) :
    x-y=0 ↔ x=y := by exact sub_eq_zero

theorem softConflict {R : Type*} [Ring R] (F E z : R) (h : F*E=0) :
    F*(E+z*(1-E))=F*z*(1-E) := by rw [mul_add,h,zero_add,mul_assoc]

theorem witnessLossBound (a b c : ℚ) :
    (a+b)^2+(a+2*b+c)^2≤8*(a^2+b^2+c^2) := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (a-c),sq_nonneg (b-c),
    sq_nonneg a,sq_nonneg b,sq_nonneg c,sq_nonneg (a+b-2*c)]

end Congruence

section Cubic
theorem cubicTaylor (a b c d x t : ℤ) :
    a*(x+t)^3+b*(x+t)^2+c*(x+t)+d =
    (a*x^3+b*x^2+c*x+d)+(3*a*x^2+2*b*x+c)*t+(3*a*x+b)*t^2+a*t^3 := by ring

theorem cubicTaylorCongruent (a b c d x t p : ℤ) (h M : ℕ) (hm : M≤3*h) :
    p^M ∣ a*(x+p^h*t)^3+b*(x+p^h*t)^2+c*(x+p^h*t)+d -
    ((a*x^3+b*x^2+c*x+d)+(3*a*x^2+2*b*x+c)*(p^h*t)+(3*a*x+b)*(p^h*t)^2) := by
  have he : a*(x+p^h*t)^3+b*(x+p^h*t)^2+c*(x+p^h*t)+d -
    ((a*x^3+b*x^2+c*x+d)+(3*a*x^2+2*b*x+c)*(p^h*t)+(3*a*x+b)*(p^h*t)^2) =
    p^(3*h)*(a*t^3) := by rw [pow_mul]; ring
  rw [he]
  exact dvd_mul_of_dvd_left (pow_dvd_pow p hm) _

theorem gaussTranslation (a q x s : ℤ) :
    a*(x+s)^2+q*(x+s)-(a*x^2+q*x)=s*(2*a*x+a*s+q) := by ring

theorem gaussDifferenceSum (a q x y : ℤ) :
    (a*x^2+q*x)-(a*y^2+q*y)=(x-y)*(a*(x+y)+q) := by ring

theorem completeSquareUnit {R : Type*} [CommRing R] (a q x r : R)
    (h : 2*a*r=q) :
    a*x^2+q*x=a*(x+r)^2-a*r^2 := by rw [←h]; ring

theorem derivativeDiscriminant (a b c x : ℤ) :
    (2*a*x+b)^2-4*a*(a*x^2+b*x+c)=b^2-4*a*c := by ring

theorem lowDepthCubicMargin (k n r : ℚ) (hk : 4≤k) (hr : 2*r≤n) :
    -2*n*(k-1)+r*(k-4)≤ -3*n*k/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr hr)]

theorem highDepthCubicMargin (k n r : ℚ) (hk : 0≤k) (hr : n≤2*r) :
    -k*r≤ -k*n/2 := by nlinarith [mul_nonneg hk (sub_nonneg.mpr hr)]

end Cubic
section Weighted
variable {R : Type*} [Field R]

theorem primitiveNormalizedProduct {I : Type*} (s : Finset I) (f : I → R) (x : R)
    (h : ∀ i ∈ s, f i≠0) :
    ((∏ i∈s,f i)*x)/(∏ i∈s,f i)=x := by
  exact mul_div_cancel_left₀ x (Finset.prod_ne_zero_iff.mpr h)

theorem largerBlockKilled {I : Type*} [DecidableEq I] (s : Finset I) (f : I → R)
    (i : I) (hi : i∈s) (h : f i=0) : ∏ j∈s,f j=0 := by
  exact Finset.prod_eq_zero hi h

theorem weightEchoPower (a η δ : R) (j : ℕ) :
    (a*η)*(a^j*δ)=a^(j+1)*(η*δ) := by rw [pow_succ]; ring

theorem nonunitImageNecessary (K a b x y c g u v w : ℤ)
    (hK : K=g*u) (ha : a=g*v) (hb : b=g*w) (hc : ∃ q, a*x+b*y-c=K*q) :
    g ∣ c := by
  obtain ⟨q,hq⟩:=hc
  refine ⟨v*x+w*y-u*q,?_⟩
  rw [hK,ha,hb] at hq
  linear_combination -hq

theorem bezoutImageWitness (K a b g u v w c t : ℤ)
    (hg : a*u+b*v+K*w=g) (hc : c=g*t) :
    a*(u*t)+b*(v*t)-c=K*(-w*t) := by
  rw [hc]
  linear_combination t*hg

end Weighted

section Fourier
variable {R : Type*} [Field R]

theorem finiteRootOrthogonality (z : R) (K : ℕ) (h : z^K=1) (hn : z≠1) :
    ∑ l∈Finset.range K,z^l=0 := by
  have hh := geom_sum_mul z K
  rw [h,sub_self] at hh
  exact (mul_eq_zero.mp hh).resolve_right (sub_ne_zero.mpr hn)

theorem finiteTrivialRoot (K : ℕ) :
    ∑ l∈Finset.range K,(1:R)^l=(K:R) := by simp

theorem cosineFilterSplit (x y : R) (K : ℕ) :
    ∑ l∈Finset.range K,(x^l+y^l)=
      (∑ l∈Finset.range K,x^l)+(∑ l∈Finset.range K,y^l) := by
  exact Finset.sum_add_distrib

theorem cosineFilterSelect (x y : R) (K : ℕ)
    (hx : x=1) (hy : y^K=1) (hyn : y≠1) :
    ∑ l∈Finset.range K,(x^l+y^l)=(K:R) := by
  rw [cosineFilterSplit,hx,finiteTrivialRoot,finiteRootOrthogonality y K hy hyn,add_zero]

theorem cosineFilterReject (x y : R) (K : ℕ)
    (hx : x^K=1) (hxn : x≠1) (hy : y^K=1) (hyn : y≠1) :
    ∑ l∈Finset.range K,(x^l+y^l)=0 := by
  rw [cosineFilterSplit,finiteRootOrthogonality x K hx hxn,finiteRootOrthogonality y K hy hyn,add_zero]

theorem repeatedWordClosed (l : ℕ → ℕ) (h : ∀ j,l (j+1)=2*l j+2) (j : ℕ) :
    l j+2=2^j*(l 0+2) := by
  induction j with
  | zero => simp
  | succ j ih => rw [h,pow_succ]; nlinarith [congrArg (fun x : ℕ => 2*x) ih]

end Fourier
end Bgs.CongruenceCubicWeightedEchoConstituents

#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.congruenceLiftCard
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.calendarLiftCard
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.exactSignPairRow
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.exactDifferenceRow
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.softConflict
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.witnessLossBound
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.cubicTaylor
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.cubicTaylorCongruent
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.gaussTranslation
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.gaussDifferenceSum
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.completeSquareUnit
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.derivativeDiscriminant
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.lowDepthCubicMargin
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.highDepthCubicMargin
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.primitiveNormalizedProduct
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.largerBlockKilled
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.weightEchoPower
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.nonunitImageNecessary
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.bezoutImageWitness
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.finiteRootOrthogonality
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.finiteTrivialRoot
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.cosineFilterSplit
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.cosineFilterSelect
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.cosineFilterReject
#print axioms Bgs.CongruenceCubicWeightedEchoConstituents.repeatedWordClosed
