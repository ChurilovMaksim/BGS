import Lean

/-! Core finite algebra of compressed and full calibrated one-clock pulse tomography.
The rational scalar formulas are polynomial or exact finite phase identities;
no information-theoretic asymptotic or native BGS law is formalized here. -/
namespace Bgs.NativeOneClockOperatorTomographyFinite

theorem compressedDifference (x y t:Rat) :
 (x-t*x*x)-(y-t*y*y)=(x-y)*(1-t*(x+y)) := by grind

theorem principalSquarePolynomial (t x:Rat) :
 (1-2*t*x)*(1-2*t*x)=1-4*t*(x-t*x*x) := by grind

theorem traceMultiplicityDifference (x y n a b:Rat) :
 (x*a+y*(n-a))-(x*b+y*(n-b))=(a-b)*(x-y) := by grind

theorem channelRatioCross (x y a b:Rat) (ha:a*y=x*(y-x)) (hb:b*x=y*(x-y)) :
 (a*y)*y+(b*x)*x=0 := by rw [ha,hb]; grind

theorem threeSigns (a b c:Bool): a=b ∨ b=c ∨ a=c := by cases a <;> cases b <;> cases c <;> decide

theorem oddBlocksNeverEqual (n r:Nat) : 2*n+1 ≠ r+r := by omega

theorem exactCriticalTraceFive (c:Rat) : 2*c+1+2*(3/4-c)=5/2 := by grind

theorem exactCriticalLoss (x y t:Rat) : (x-y)*(1-(1/2)*(2*t))=(x-y)*(1-t) := by grind

def mulG (x y:Int×Int):Int×Int := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def subG (x y:Int×Int):Int×Int := (x.1-y.1,x.2-y.2)

theorem exactQuarterChannelSwap :
 mulG (0,1) (subG (1,0) (0,1))=mulG (0,-1) (subG (0,1) (1,0)) := by decide

#print axioms compressedDifference
#print axioms principalSquarePolynomial
#print axioms traceMultiplicityDifference
#print axioms channelRatioCross
#print axioms threeSigns
#print axioms oddBlocksNeverEqual
#print axioms exactCriticalTraceFive
#print axioms exactCriticalLoss
#print axioms exactQuarterChannelSwap
end Bgs.NativeOneClockOperatorTomographyFinite
