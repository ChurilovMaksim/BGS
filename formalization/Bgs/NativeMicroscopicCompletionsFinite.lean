import Lean

/-! Finite scalar kernels for TRACE-2061 exact-prefix completion:
generic-fitting scale, zero empirical sum and bounded derivative distance.
No nonlinear implicit-function or asymptotic spectral theorem is formalized. -/
namespace Bgs.NativeMicroscopicCompletionsFinite

/-- The longer additive prefix exponents are both strictly negative. -/
theorem prefix_exponents (alpha beta : Rat) (h : beta < alpha-1/2) :
    1+2*beta-2*alpha < 0 ∧ 1/2+beta-alpha < 0 := by grind

/-- A common mean subtraction fixes the real angle sum exactly. -/
def centered (xs : List Rat) (m : Rat) := xs.map (fun x => x-m)

theorem centered_sum (xs : List Rat) (m : Rat) :
    (centered xs m).sum=xs.sum-(xs.length:Rat)*m := by
  induction xs with
  | nil => simp [centered]; grind
  | cons a r ih => simp only [centered,List.map_cons,List.sum_cons,List.length_cons]
                   have hh : (List.map (fun x => x-m) r).sum=r.sum-(r.length:Rat)*m := ih
                   grind

theorem mean_zero (xs : List Rat) (m : Rat) (h : xs.sum=(xs.length:Rat)*m) :
    (centered xs m).sum=0 := by rw [centered_sum,h]; grind

/-- Pairwise relative metric motion times the decaying derivative costs
only a uniform displacement factor, regardless of occupancy. -/
theorem derivative_budget (d : Rat) (_h : 0 ≤ d) : 2*d ≤ 1+d*d := by
  by_cases hd : d ≤ 1
  · have q : 0 ≤ 1-d := by grind
    have p := Rat.mul_nonneg q q
    grind
  · have q : 0 ≤ d-1 := by grind
    have p := Rat.mul_nonneg q q
    grind

/-- Strictly inside the nonzero fitting ball: residual and target sum
bounded by the radius. The analytic Lipschitz estimate is separate. -/
theorem fitting_budget (r y e : Rat) (hy : 2*y ≤ r) (he : 2*e ≤ r) :
    y+e ≤ r := by grind

end Bgs.NativeMicroscopicCompletionsFinite
#print axioms Bgs.NativeMicroscopicCompletionsFinite.prefix_exponents
#print axioms Bgs.NativeMicroscopicCompletionsFinite.centered_sum
#print axioms Bgs.NativeMicroscopicCompletionsFinite.mean_zero
#print axioms Bgs.NativeMicroscopicCompletionsFinite.derivative_budget
#print axioms Bgs.NativeMicroscopicCompletionsFinite.fitting_budget
