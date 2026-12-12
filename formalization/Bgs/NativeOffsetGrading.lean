import Std
namespace BGS.NativeOffsetGrading

theorem inverseOutput (k z p l K Z : Int)
    (hx : 3*(k+p)-2*(z+l)=K) (hy : -4*(k+p)+3*(z+l)=Z) :
    p=3*K+2*Z-k ∧ l=4*K+3*Z-z := by omega

theorem namedLeading (k p l K : Int)
    (hx : 3*(k+p)-2*(-4+l)=K) (hy : -4*(k+p)+3*(-4+l)=-4) :
    l=4*(K-2) ∧ p=3*(K-2)-2-k := by omega

theorem positiveExtreme (r : Int) (h : 0<r) :
    0<35*r-34 ∧ 35*r-2 > 29*r-2 ∧ 35*r-2 > 35*(r-1)-2 := by omega

theorem negativeExtreme (r : Int) (h : 0<r) :
    0<35*r+34 ∧ -35*r-2 < -29*r-2 ∧ -35*r-2 < -35*(r-1)-2 := by omega

theorem rowGramDet : (19626855216817316964:Int)*165016804
    - (-57716413608)*(-57716413608) = 3238757589265520927526685392 := by decide

theorem firstDefect : (9:Nat)*2^2 + 150*4^2 = 4*609 := by decide

theorem fifthLiteralCauchy :
    (3:Nat)*3000^21*10^7 + 4*10^6*3*3*3000^17*10^7 + 1 < 4*10^80 := by decide

#print axioms inverseOutput
#print axioms namedLeading
#print axioms positiveExtreme
#print axioms negativeExtreme
#print axioms rowGramDet
#print axioms firstDefect
#print axioms fifthLiteralCauchy
end BGS.NativeOffsetGrading
