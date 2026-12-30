import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- The sufficient-coordinate normalization, erasure, Helstrom determinants and
   affine-sign algebra are finite pieces, not a formalization of convergence. -/
namespace BGS.NativeCoherentExperimentFinite
open scoped BigOperators
theorem eraseToReference (keep discard w : ℝ) (h : keep+discard=1) (hw : w=1) :
    keep+discard*w=1 := by rw [hw,mul_one,h]
theorem positiveErase (k d r : ℝ) (hk : k≥0) (hd : d≥0) (hr : r≥0) :
    k+d*r≥0 := by positivity
theorem sizeProjectionExpansion {n : Type} [Fintype n] (a b : n → ℂ) (z : ℂ) :
    ∑ i, (z*a i)*b i = z*∑ i, a i*b i := by
  rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro i _; ring
theorem poissonCompressedInner {n : Type} [Fintype n] (p : n→ℝ) (a b : n→ℝ) (h : ∀ i, 0≤p i) :
    ∑ i, (Real.sqrt (p i)*a i)*(Real.sqrt (p i)*b i) = ∑ i, p i*(a i*b i) := by
  apply Finset.sum_congr rfl
  intro i _
  calc
    _ = (Real.sqrt (p i))^2*(a i*b i) := by ring
    _ = _ := by rw [Real.sq_sqrt (h i)]
theorem signedModeOverlap (u v : ℝ) :
    -(u^2+v^2)/2+u*v=-(u-v)^2/2 := by ring
theorem signBlindMass (u : ℝ) (k : ℕ) :
    ((-u)^2)^k=(u^2)^k := by rw [neg_sq]
theorem noFreeVacuumNormalization (w : ℝ) (h : 0≤w) (hm : w≤1) :
    w*w≤w := by nlinarith
theorem helstromDeterminant (a b : ℝ) (h : a^2+b^2=1) :
    (1-a^2)*(-(b^2))-(-a*b)^2=-(1-a^2) := by
  linear_combination -h
theorem helstromSpectrum (a b t : ℝ) (h : a^2+b^2=1) :
    (t-(1-a^2))*(t+b^2)-(-a*b)^2=t^2-(1-a^2) := by
  linear_combination (t-1)*h
theorem halfGapChoice (k m : ℕ) (h : 201*k≤m) : k≤m := by omega
theorem signExperiments (d e : ℚ) (hd : d<269/1000000) (he : e<1/2000) :
    1/2+d<50027/100000 ∧ 1-e>9995/10000 := by constructor <;> linarith
theorem fixedCalendarVacuumWeight (p : ℝ) (hp : 0≤p) (hp1 : p≤1) :
    0≤1-p ∧ 1-p≤1 := by constructor <;> linarith
end BGS.NativeCoherentExperimentFinite
