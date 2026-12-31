import Lean
namespace Bgs.AffinePulseFinite
theorem splitDiagonal (a d : Rat) : (a+d)/2+(a-d)/2=a := by grind
theorem splitOffDiagonal (b c : Rat) : 2*((b+2*c)/4)-2*((2*c-b)/4)=b := by grind
theorem splitOther (b c : Rat) : (b+2*c)/4+(2*c-b)/4=c := by grind
theorem splitLast (a d : Rat) : (a+d)/2-(a-d)/2=d := by grind
theorem inactiveGap (q t : Rat) : 1+q*t-(q+t*(1+q)/2)=(1-q)*(1-t/2) := by grind
theorem noInactiveGap (q t : Rat) : 1+q*t-q*(1+t)=1-q := by grind
theorem chernoffArithmetic (d : Rat) : (d/4)*d-2*(d/4)^2=d^2/8 := by grind
#print axioms splitDiagonal
#print axioms splitOffDiagonal
#print axioms splitOther
#print axioms splitLast
#print axioms inactiveGap
#print axioms noInactiveGap
#print axioms chernoffArithmetic
end Bgs.AffinePulseFinite
