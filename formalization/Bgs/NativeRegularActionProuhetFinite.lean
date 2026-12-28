import Lean

/-! Finite signed-difference and scalar kernels for TRACE2065.
No semiclassical approximation, Poisson convergence, or signed spectral theorem is formalized. -/
namespace Bgs.NativeRegularActionProuhetFinite

/-- The order-three Prouhet signs annihilate constants, linears and quadratics. -/
def d3 (f : Rat → Rat) (x h : Rat) : Rat :=
    -f x + f (x+h) + f (x+2*h) - f (x+3*h) + f (x+4*h) - f (x+5*h) - f (x+6*h) + f (x+7*h)

theorem kills_quadratic (a b c x h : Rat) : d3 (fun t => a*t*t+b*t+c) x h = 0 := by
  unfold d3
  grind

theorem cubic (x h : Rat) : d3 (fun t => t*t*t) x h = 48*h*h*h := by
  unfold d3
  grind

/-- Summing signed differences of one sign cannot create cancellation. -/
theorem sum_lower (xs : List Rat) (a : Rat) (h : ∀ x ∈ xs, a ≤ x) :
    (xs.length : Rat)*a ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x ys ih =>
    have hx : a ≤ x := h x (by simp)
    have hy : ∀ z ∈ ys, a ≤ z := by
      intro z hz
      exact h z (by simp [hz])
    have hs := ih hy
    simp only [List.length_cons,List.sum_cons]
    grind

end Bgs.NativeRegularActionProuhetFinite
#print axioms Bgs.NativeRegularActionProuhetFinite.kills_quadratic
#print axioms Bgs.NativeRegularActionProuhetFinite.cubic
#print axioms Bgs.NativeRegularActionProuhetFinite.sum_lower
