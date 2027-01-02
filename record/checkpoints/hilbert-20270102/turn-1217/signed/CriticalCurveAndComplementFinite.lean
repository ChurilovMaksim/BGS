import Lean

/-! Exact finite statements used in the conductor, rearranged evaluation table and
bare complementary-ideal argument. No assertion that Galois correspondence,
equidistribution or Lindemann-Weierstrass itself is formalized here. -/
namespace Bgs.CriticalCurveAndComplementFinite

theorem leadingSmithDeterminant : (82:Int)*82 - (-116)*(-58) = -4 := by decide

theorem largestClockOrder (n k : Nat) (hc : 41^n≤k) :
    ¬ 5*k < 5*41^n := by omega

theorem modPhaseLinear (N s u v : Int) :
    (N*s)*(u-v)=s*(N*u-N*v) := by grind

theorem modulusRerootCancels (x y : Int) (h : x=y) : x-y=0 := by omega

theorem adjacentWeightedSwap (n m h k : Int) (hn : n<m) (hh : k<h) :
    h*n+k*m < k*n+h*m := by
  have hn' : 0 < m-n := by omega
  have hh' : 0 < h-k := by omega
  have z:=Int.mul_pos hh' hn'
  grind

theorem fourMonomialTerms (x0 x1 y0 y1 : Int) :
    (x0*y1-x1*y0)^2=x0^2*y1^2-2*x0*x1*y0*y1+x1^2*y0^2 := by grind

theorem intervalConjugateDistinct (a b c d : Int) (ha : a≤b) (hb : b<c) (hc : c≤d) :
    a≠d := by omega

theorem complementaryNormalization (p d b r : Int) (h : r=p-d-b) :
    b+r=p-d := by omega

theorem evaluationIdeal (t₁ t₂ x y c d : Int) :
    (((t₁-t₁)*x+(x+(c-x)-c)*y)+(t₂-t₂)*d)+(y+(d-y)-d)*c=0 := by grind

theorem affineTwoSectorSubstitution (x y a b : Int) :
    (a-(a-x))*(b-(b-y))=x*y := by grind

theorem dualNonzeroWeights (r s u v : Int) (hr : 0<r) (hs : 0<s)
    (hu : 0<u) (hv : 0≤v) : 0<r*u+s*v := by
  have h1:=Int.mul_pos hr hu
  have h2:=Int.mul_nonneg (Int.le_of_lt hs) hv
  omega

end Bgs.CriticalCurveAndComplementFinite
