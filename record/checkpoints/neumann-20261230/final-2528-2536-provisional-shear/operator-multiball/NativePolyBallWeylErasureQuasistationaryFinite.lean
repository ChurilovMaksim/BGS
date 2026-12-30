import Std
/- Finite arithmetic controls only; no entropy, FUP or asymptotic claim. -/
namespace BGS.NativePolyBallWeylErasureQuasistationaryFinite
theorem convexSplit (p a b : Int) : p*a+(1-p)*b=b+p*(a-b) := by grind
theorem positiveTailProduct (e : Int) : (4-e)*(4-2*e)=16-12*e+2*e^2 := by grind
theorem convolutionAssociates (a b c : Int) : (a*b)*c=a*(b*c) := by grind
theorem commonShiftNoWords (n m q : Nat) : (n+m)*q=n*q+m*q := by grind
theorem entropyRest (a b c : Nat) (h : a+b≤c) : b≤c := by omega
theorem coverCapacity (j m cap : Nat) (h : j*m≤cap) : m*j≤cap := by simpa [Nat.mul_comm] using h
theorem growingDateSlack (q e b : Nat) (h : 8*e≤b*q) : 2*e≤b*q := by omega
theorem fullProbabilityFrame : (41:Nat)*41=1681 := by decide
theorem poissonSmallLabels : (4:Nat)*4≤5*5 := by decide
theorem cumulativeDefect (a b c d : Int) : (a-b)+(b-c)+(c-d)=a-d := by grind
theorem entropyGridBudget : (2:Nat)*23=46 ∧ (2:Nat)^6=64 := by decide
theorem finiteFanoSquare (x y : Int) : (x+y)^2=x^2+2*x*y+y^2 := by grind
end BGS.NativePolyBallWeylErasureQuasistationaryFinite
