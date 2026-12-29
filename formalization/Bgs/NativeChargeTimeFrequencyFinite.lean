import Mathlib.Tactic
import Mathlib.Analysis.InnerProductSpace.Basic

namespace BGS.NativeChargeTimeFrequencyFinite
open Finset
open scoped InnerProductSpace

/-- The factor 2q in the repaired Gram and T/4 positive-filter bandwidth
both fit BEFORE multiplication by any sampled frequency. -/
theorem aperture (T k q h n : ℤ) (hk : 0 ≤ k) (hq : 8*(k*q)≤T)
    (hh : -2*q ≤ h ∧ h ≤ 2*q) (hn : -T≤4*n ∧ 4*n≤T) :
    -T ≤ k*h+n ∧ k*h+n≤T := by
  have h1 := mul_le_mul_of_nonneg_left hh.1 hk
  have h2 := mul_le_mul_of_nonneg_left hh.2 hk
  constructor <;> nlinarith [hh.1,hh.2,hn.1,hn.2]

/-- Exact Hermitian real-part alignment implies uniform vector error. -/
theorem alignment {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (x y : E) (η : ℝ) (hx : ‖x‖=1) (hy : ‖y‖=1)
    (h : 1-η≤(inner ℂ x y).re) : ‖x-y‖^2≤2*η := by
  rw [norm_sub_sq (𝕜 := ℂ),hx,hy]; simpa using (by nlinarith : (1:ℝ)^2-2*(inner ℂ x y).re+1^2≤2*η)

/-- General finite reassembly bound from orthogonality of band ranges:
weighted squared norm estimates add with no number-of-bands tariff. -/
theorem reassembly {ι : Type*} [Fintype ι] (m e : ι → ℝ) (c : ℝ)
    (h : ∀j,e j≤c*m j) (hm : ∑j,m j=1) : ∑j,e j≤c := by
  calc _ ≤ ∑ j,c*m j := sum_le_sum fun i _ => h i
       _ = c := by rw [←mul_sum,hm,mul_one]

/-- Restricting to an actual reducing band preserves exact orthogonality
of all time translates from different bands. -/
theorem separatedLabels {R : Type*} [Semiring R] (P Q V : R)
    (h : P*Q=0) (hc : V*Q=Q*V) : P*V*Q=0 := by
  rw [mul_assoc,hc,← mul_assoc,h,zero_mul]

/-- Concrete power counting in the dyadic tail: after setting u=z⁴,
(Tg)^(1-12)=u^(-33/4); the squared clock order still leaves z^-25. -/
theorem shellExponent (z : ℝ) : (z^4)^2 * z^25 = (z^3)^11 := by ring

end BGS.NativeChargeTimeFrequencyFinite
#print axioms BGS.NativeChargeTimeFrequencyFinite.aperture
#print axioms BGS.NativeChargeTimeFrequencyFinite.alignment
#print axioms BGS.NativeChargeTimeFrequencyFinite.reassembly
#print axioms BGS.NativeChargeTimeFrequencyFinite.separatedLabels
#print axioms BGS.NativeChargeTimeFrequencyFinite.shellExponent
