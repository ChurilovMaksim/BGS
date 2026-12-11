import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.NativeRadialParity

/-- The exact 1/3 supersolution at a four-incident pure vertex. -/
theorem pure_row_barrier (a b : ℝ) (ha : 0≤a) (hdegree : a+b≤4) :
    b/4≤1-a/12 := by linarith

/-- Opposite signed PSD corrections obey a max, rather than sum, bound
on each quadratic form of squared length t. -/
theorem signed_psd_difference (a b t : ℝ) (ha : 0≤a) (hb : 0≤b)
    (ht : 0≤t) (ha' : a≤t/12) (hb' : b≤t/6) : |a-b|≤t/6 := by
  rw [abs_le]
  constructor <;> linarith

/-- For the radial shift with H y = s0 t, the imaginary quadratic
term is precisely s0 times the squared Euclidean radius in any dimension. -/
theorem radial_pairing {ι : Type*} (s : Finset ι) (H : ι→ι→ℝ)
    (x y : ι→ℝ) (c : ℝ) (he : ∀ i∈s,(∑ j∈s,H i j*y j)=c*x i) :
    (∑ i∈s,x i*(∑ j∈s,H i j*y j))=c*(∑ i∈s,(x i)^2) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [he i hi]
  ring

/-- The overlapping pure and opposite-sign factors are counted by their
union, not by adding their separate incidence counts. -/
theorem affected_union_power (n h wp nu a s c m M wm W t : ℤ)
    (hN : n=2*h-wp+2*nu) (hA : a+s+2*c=2*m)
    (hM : M=m-2*h) (hW : W=wp+wm) :
    n-a-s+2*(M-2*nu-c)-2*wm+2*(W-t)=-2*h-2*t+wp-2*nu := by omega

/-- The improved coarsening/internal-pair entropy costs only 12 times
the unavoidable rank, not 26. -/
theorem enhanced_entropy (h t : ℕ) : 6*h+6*t≤12*max h t := by
  rcases le_total h t with H|H
  · rw [max_eq_right H];omega
  · rw [max_eq_left H];omega

end Bgs.NativeRadialParity
#print axioms Bgs.NativeRadialParity.pure_row_barrier
#print axioms Bgs.NativeRadialParity.signed_psd_difference
#print axioms Bgs.NativeRadialParity.radial_pairing
#print axioms Bgs.NativeRadialParity.affected_union_power
#print axioms Bgs.NativeRadialParity.enhanced_entropy
