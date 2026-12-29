import Lean
/-! Finite algebraic identities and exact gluing margins; does not formalize the prior local analytic matrix theorems. -/
namespace Bgs.MixedDepthCurvature

theorem compose (x y eta : Int) : x+(1+eta*x)*y = x+y+eta*x*y := by grind

theorem rectangleQuotient (x y eta A B C D : Int) (h : A-B=x*C+x*(1+eta*y)*D) :
  y*(1+eta*x)*A-y*B=x*y*(C+(1+eta*y)*D+eta*A) := by grind

theorem quadraticUnit (x y e : Int) :
 (x+y+e*x*y)^2-x^2-y^2=x*y*(2+2*e*x+2*e*y+e^2*x*y) := by grind

theorem earlierTateMargin (A B Q s : Int) (ha : 41≤A) (hq : A≤Q) (hs : 0≤s) :
 A+B-2-s<(B-1)+(2*Q-31) := by omega

theorem laterPointwiseMargin (A B Q s : Int) (ha : 41≤A) (hb : A≤B) (hq : B≤Q) (hs : 0≤s) :
 A+B-2-s<3*Q-32 := by omega

theorem pointwiseAloneFails (A B s : Int) (ha : 41≤A) (hb : 41*A≤B) (hs : s≤7) :
 3*A-32<A+B-2-s := by omega

theorem twoSiblingLinesSurvive : 2%41 ≠ 0 := by decide

theorem disjointResidues (m s : Int) (hm : 8≤m) (hm' : m≤15) (hs : 1≤s) (hs' : s≤7) :
 m+1 < 41-s := by omega

#print axioms compose
#print axioms rectangleQuotient
#print axioms quadraticUnit
#print axioms earlierTateMargin
#print axioms laterPointwiseMargin
#print axioms pointwiseAloneFails
#print axioms twoSiblingLinesSurvive
#print axioms disjointResidues
end Bgs.MixedDepthCurvature
