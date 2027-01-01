import Lean
/-! Bounded rational algebra for soft/hard cutoff, exact-count edit, and
periodic cot denominator. No formalization of canonical PV, count bound,
holomorphic convergence, DPP theory, or the actual BGS target. -/
namespace Bgs.ScalarRegularFiniteGlobalUIFinite

theorem insideHardSmoothDifference (r t x : Rat) :
  x/(r*r+x*x) - (x/(r*r+x*x)-x/(t*t+x*x)) = x/(t*t+x*x) := by grind

theorem outsideHardSmoothDifference (r t x : Rat)
    (hr : r*r+x*x ≠ 0) (ht : t*t+x*x ≠ 0) :
    -(x/(r*r+x*x)-x/(t*t+x*x)) =
      -x*(t*t-r*r)/((r*r+x*x)*(t*t+x*x)) := by grind

theorem deletionDiscrepancy (N n d L e : Rat) (hn : n ≠ 0) :
    N/n*(d+L)+e-L = N/n*d-(n-N)*L/n+e := by grind

theorem additionDiscrepancy (N n d L e : Rat) :
    (d+L)+(N-n)*L/N+e-L = d+(N-n)*L/N+e := by grind

theorem tailEnvelopeContinuity (s L : Rat) (h : s+L ≠ 0) :
    s/(s+L) = s*(s+L)/((s+L)*(s+L)) := by grind

theorem cotDenominatorDifference (a b s : Rat) (ha : a-s ≠ 0) (hb : b-s ≠ 0) :
    1/(a-s)-1/(b-s) = (b-a)/((a-s)*(b-s)) := by grind

#print axioms insideHardSmoothDifference
#print axioms outsideHardSmoothDifference
#print axioms deletionDiscrepancy
#print axioms additionDiscrepancy
#print axioms tailEnvelopeContinuity
#print axioms cotDenominatorDifference
end Bgs.ScalarRegularFiniteGlobalUIFinite
