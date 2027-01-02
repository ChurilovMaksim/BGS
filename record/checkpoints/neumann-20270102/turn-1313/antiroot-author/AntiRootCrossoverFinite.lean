import Std
namespace AntiRootCrossover
open Lean.Grind
section RingKernels
variable {R : Type} [Ring R]
/-- The antiperiodic sign is forced algebraically before any congruence test. -/
theorem fold_signed (T a b : R) : a+T*b-(a-b)=(1+T)*b := by grind
/-- The analogous wrap of a second winding labels a genuine sum, not a difference. -/
theorem matched_seams (T v : R) : v+T*v=(1+T)*v := by grind
/-- Exact remaining integer-lift constraint when the folded deviation vanishes. -/
theorem fold_lift (T a b x : R) (h : a+T*b=(1+T)*x) : a-b=(1+T)*(x-b) := by
  calc
    _ = a+T*b-(1+T)*b := by grind
    _ = (1+T)*x-(1+T)*b := by rw [h]
    _ = _ := by grind
/-- Adjacent zero-sum Weyl pairs leave any exterior true chronology untouched. -/
theorem cancel_one_pair (a b u v : R) (h : u*v=1) : a*u*v*b=a*b := by
  calc
    _ = a*(u*v)*b := by grind
    _ = _ := by rw [h]; grind
/-- No exchange of two crossing chords is freely allowed. -/
theorem crossing_residual (u v ui vi c : R) (h : u*v=c*v*u) (hu : u*ui=1) (hv : v*vi=1) :
  u*v*ui*vi=c := by
  calc
    _ = c*v*(u*ui)*vi := by rw [h]; grind
    _ = c*(v*vi) := by rw [hu]; grind
    _ = _ := by rw [hv]; grind
end RingKernels
/-- Numerical fixed-period lift and invertible first digit for the actual cat. -/
theorem lift_digit_det : (82:Int)*82-58*116= -4 := by decide
theorem first_fifth_power : ((3:Int)^5+10*3^3*8+5*3*8^2 -1)/41=82 := by decide
theorem det_odd : (41:Nat)%2=1 := by decide
/-- Every single final nonzero weight dominates its signed predecessors in this integer guard. -/
theorem expanding_separator (last old : Int) (h: old.natAbs < last.natAbs) : old+last≠0 := by
  intro hz
  have hh : old= -last := by omega
  rw [hh, Int.natAbs_neg] at h
  omega
/-- We distinguish a dying tail under 41-adic subdivision from an unweighted count. -/
theorem depth_mass (q d : Int) : (q*d)^2=q^2*d^2 := by grind
theorem opposite_swap_weights (z k : Int) : z^2-1+k -k = z^2-1 := by grind
theorem positivity_of_fold (q : Int) : 0 ≤ q*q := by
  by_cases h : 0 ≤ q
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
theorem gaussian_pair_factor (c s : Int) : 2*c*(s*s)=2*(c*s)*s := by grind
theorem double_trace_cut (a b : Int) : (a-b)^2=a^2-2*a*b+b^2 := by grind
#print axioms fold_signed
#print axioms fold_lift
#print axioms cancel_one_pair
#print axioms crossing_residual
#print axioms expanding_separator
end AntiRootCrossover
