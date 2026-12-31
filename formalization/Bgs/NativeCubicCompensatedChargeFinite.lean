import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Finite proof kernels for the native cubic Hellinger and excursion bounds.
   No claim is made to formalize the analytic transfer theorem. -/
namespace BGS.NativeCubicCompensatedChargeFinite
open scoped BigOperators
theorem integerFlightInverse (x y : ℤ) :
    3*(3*x+2*y)-2*(4*x+3*y)=x ∧ -4*(3*x+2*y)+3*(4*x+3*y)=y := by
  constructor <;> ring
theorem integerFlightNorm (x y : ℤ) :
    2*(3*x+2*y)^2-(4*x+3*y)^2 = 2*x^2-y^2 := by ring
theorem underfundedExcursion (t h : ℕ) (ht : 2 ≤ t) (hh : h ≤ t) :
    18*(t+h)+1 < 81*(t-1) := by omega
theorem atLeastOneVacuum (m k h s : ℕ) (hm : 36*k < m) (hh : h≤k)
    (hs : s ≤ 18*(k+h)) : s<m := by omega
theorem threeLetterSpan (s : ℕ) (hs : s ≤ 18*(2+1)) : s+1≤55 := by omega
theorem datedSingletonMass (x y : ℂ) :
    star x*y + x*star y = (2 * ((star x*y).re : ℂ)) := by
  apply Complex.ext <;> simp [Complex.mul_re, Complex.mul_im] <;> ring
theorem cubicVanishesOutsideFirstSupport (b : ℂ) :
    star (0:ℂ)*b + (0:ℂ)*star b=0 := by simp
theorem centeredCubicFactor (u v w : ℂ) :
    u+v+w-(u+v+w)=0 := by ring
theorem positiveCompensatedRate (c s d : ℝ) (hc : 0<c) (h : |s*d|≤c/2) :
    0 < c+s*d ∧ c/2 ≤ c+s*d := by
  have ha := (abs_le.mp h).1
  constructor <;> linarith
theorem HellingerDifference (a b : ℝ) (h : a+b ≠ 0) :
    (a-b)^2=(a^2-b^2)^2/(a+b)^2 := by
  apply (eq_div_iff (pow_ne_zero 2 h)).2
  ring
theorem finiteSquaredTV {ι : Type} (S : Finset ι) (u v : ι→ℝ) :
   (∑ i ∈ S, |u i-v i| * |u i+v i|)^2 ≤
     (∑ i ∈ S, (u i-v i)^2) * ∑ i ∈ S, (u i+v i)^2 := by
  simpa only [sq_abs] using
    (Finset.sum_mul_sq_le_sq_mul_sq S (fun i => |u i-v i|) (fun i => |u i+v i|))
theorem poissonSquareDeficit (q : ℝ) (h : 0≤q) (hh : q≤1) :
    0 ≤ 1-q^2 ∧ 1-q^2≤2*(1-q) := by
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr hh) (show 0≤1+q by linarith)]
  · nlinarith [sq_nonneg (1-q)]
theorem ratesPerturbBySquaredAmplitude (c r d s : ℝ) (hc : 0<c)
    (h : d^2≤8*c*r^2) :
    s^4*d^2/c ≤ 8*s^4*r^2 := by
  apply (div_le_iff₀ hc).2
  have ht:=mul_le_mul_of_nonneg_left h (show 0≤s^4 by positivity)
  nlinarith
theorem literalRateSquareConstant : (8:ℚ)*(473/100000)/((17/10)^2)<131/10000 := by norm_num
end BGS.NativeCubicCompensatedChargeFinite
