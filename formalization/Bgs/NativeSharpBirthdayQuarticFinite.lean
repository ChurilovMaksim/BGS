import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Exact finite identities: chronological connected fourth cumulant, interval
   hard core, literal rational budgets and opposite pairs. Analytic trace limit
   and the full semiclassical theorem are not claimed to be formalized. -/
namespace BGS.NativeSharpBirthdayQuarticFinite
open scoped BigOperators
theorem quarticPairPartition {ι : Type} (S : Finset ι) (isDisjoint : ι→Prop)
    [DecidablePred isDisjoint] (w : ι→ℂ) (connected : ℂ) :
    (connected+(∑ i ∈ S.filter isDisjoint, w i)/2)-(∑ i ∈ S, w i)/2 =
           connected-(∑ i ∈ S.filter (fun i => ¬ isDisjoint i), w i)/2 := by
  classical
  have h:=Finset.sum_filter_add_sum_filter_not S isDisjoint w
  rw [← h]
  ring
theorem fourthLogIdentity (l₂ l₄ r₂ r₄ : ℂ) :
    (l₄+l₂^2/2+r₄)-(l₂+r₂)^2/2=l₄+r₄-l₂*r₂-r₂^2/2 := by ring
theorem halfOrderedPairs (u v : ℂ) :
    (u*v+v*u)/2=u*v := by ring
theorem trueTripleVacuumFlight (p q f x : ℤ) :
    f*(f*(f*x+p)+q) = f^3*x+f^2*p+f*q := by ring
theorem pairOverlapBudget : (1:ℚ)/2*(13258056^2 +
    2*2*13258056*1568 + 3*1568^2) = 87929605401120 := by norm_num
theorem connectedFourBudget :
    ((159057267802136:ℚ)/3+87929605401120)/4000^4 =
       52855760500687/96000000000000 := by norm_num
theorem rawFourthCap :
    (52855760500687:ℚ)/96000000000000 < 551/1000 := by norm_num
theorem sameDateOpposites (G : Type) [AddCommGroup G] (a b x : G) :
    a + x + b + (-x) = a+b := by abel
theorem oppositeListIsNotShortest (n : ℕ) : n<n+2 := by omega
theorem oppositeEventHasGap (p : ℝ) (hp : 0<p) (h : p≤1) :
    0< p^2 ∧ p^2≤1 := by
  constructor
  · positivity
  · nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0≤1+p by linarith)]
theorem twoOutputsDifferOnForbiddenMass (a b : ℝ) (ha : a=0) (hb : 0≤b) :
    |a-b|=b := by simp [ha,abs_of_nonneg hb]
theorem literalSingleOrbitIntensity :
    ((1800:ℚ)/4000)^2=2025/10000 := by norm_num
theorem nonzeroNormForNoncancellation (c s : ℝ) (hc : 0<c) (hs : s≠0) :
    0 < (c*s^2)^2 := by positivity
end BGS.NativeSharpBirthdayQuarticFinite
