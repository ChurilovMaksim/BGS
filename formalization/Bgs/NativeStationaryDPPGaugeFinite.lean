import Lean

/-! Exact finite algebraic kernels for cycle phase splitting, cocycles, and
quantile monotonicity. The analytic continuous-kernel theorem is not formalized. -/
namespace Bgs.NativeStationaryDPPGaugeFinite

theorem chordSplit (a b c : Int) : (a+c)+(b-c)=a+b := by omega

theorem closedPath (p q r : Int) : (p-q)+(q-r)+(r-p)=0 := by omega

theorem coboundaryAssociative (a b c ab bc abc : Rat) :
    (a+b-ab)+(ab+c-abc)=(b+c-bc)+(a+bc-abc) := by grind

theorem alternatingPair (x y u v : Rat) :
    (x*v-y*u)+(u*y-v*x)=0 := by grind

theorem quantileGap (a b u v : Rat) (h : b-a ≥ v-u) :
    v-u ≤ b-a := h

theorem gapSplit (a b u v : Rat) :
    (b-a)-(v-u)=(b-v)-(a-u) := by grind

theorem intervalDefect (p q : Rat) (h : q=1-p) :
    p+q=1 := by grind

#print axioms chordSplit
#print axioms closedPath
#print axioms coboundaryAssociative
#print axioms alternatingPair
#print axioms quantileGap
#print axioms gapSplit
#print axioms intervalDefect
end Bgs.NativeStationaryDPPGaugeFinite
