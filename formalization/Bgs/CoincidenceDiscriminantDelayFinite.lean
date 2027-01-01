import Std
import Std.Tactic

/-! Finite algebra of the exact native delay/discriminant factorization.
Full matrix identities, analytic continuation and the native intensity
rank are established in writing, not formalized here. -/
namespace Bgs.CoincidenceDiscriminantDelay

theorem factorPin (B D C L : Rat) (h1 : C=B*D) (h2 : L=B*D^2) (hC : C≠0) : L/C=D := by grind

theorem delayPin (B D C Y : Rat) (h1 : C=B*D) (h2 : Y*B=1) : C*Y=D := by grind

theorem positiveCommutator (c z : Rat) : (1-z*c)^2+(1-c^2)=2-2*z*c+(z^2-1)*c^2 := by grind

theorem pairProduct (a b : Rat) : (a-b)*(a-b)=(a-b)^2 := by grind

theorem gramEntryTwo (a b c d : Rat) :
  (a*a+b*b)*(c*c+d*d)-(a*c+b*d)^2=(a*d-b*c)^2 := by grind

theorem delayDifferentiationCancellation (a b c : Rat) (h : a+b=c+b) : a=c := by grind

#print axioms factorPin
#print axioms delayPin
#print axioms gramEntryTwo
end Bgs.CoincidenceDiscriminantDelay
