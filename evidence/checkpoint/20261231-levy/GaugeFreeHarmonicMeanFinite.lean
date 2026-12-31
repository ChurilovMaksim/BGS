import Lean

/-! Bounded rational algebra only. The Weyl character formula, radial
integrals and probabilistic central convolution are not formalized. -/
namespace Bgs.GaugeFreeHarmonicMeanFinite
theorem denom (m n d p : Rat) (hd : d ≠ 0) (hm : m ≠ 0) (hn : n ≠ 0)
  (hs : m+n ≠ 0) (hp : p ≠ 0) :
  (p/d) / ((m+n)*p/(m*n)) = m*n/(d*(m+n)) := by grind

theorem symmetry (m n d : Rat) :
   m*n/(d*(m+n)) = n*m/(d*(n+m)) := by grind

theorem transfer (m n d : Rat) (hd : d ≠ 0) (hs : m+n ≠ 0) :
    (4*m*n/(d*d))*(d/(2*(m+n))) = 2*m*n/(d*(m+n)) := by grind

theorem shiftDerivative (m n d : Rat) (hd : d ≠ 0) (hs : m+n ≠ 0) :
    (-(2*(m+n)/d))*(-4*m*n/(d*(m+n))) = 8*m*n/(d*d) := by grind

#print axioms denom
#print axioms symmetry
#print axioms transfer
#print axioms shiftDerivative
end Bgs.GaugeFreeHarmonicMeanFinite
