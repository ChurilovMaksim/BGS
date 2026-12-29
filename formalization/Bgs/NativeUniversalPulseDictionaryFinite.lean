import Std
/-! Exact finite coordinatization and physical terminal high-column interpolation only. -/
namespace Bgs.NativeUniversalPulseDictionaryFinite
theorem terminalLastTwo (a b : Int) :
   (4*a, 3*a+b-3*a)=(4*a,b) := by congr 1 <;> omega
theorem terminalHighRelative (a b x y : Int) (h : x=4*a) (h' : y=3*a+b) :
   4*y-3*x=4*b := by omega
theorem averageRelativeLower (e c a T S : Int) (ht : c*a≤T)
   (hs : T-e*a≤S) : (c-e)*a≤S := by grind
theorem signTriangle (a b : Int) : (a-b).natAbs=(b-a).natAbs := by omega
theorem supportSource (s d t : Nat) (h : s<d) (ht : t≤s) : t<d := by omega
theorem sameScalarEveryClock (s m n w : Int) (h : s*w=m) : n*s*w=n*m := by grind
end Bgs.NativeUniversalPulseDictionaryFinite
#print axioms Bgs.NativeUniversalPulseDictionaryFinite.terminalLastTwo
#print axioms Bgs.NativeUniversalPulseDictionaryFinite.terminalHighRelative
#print axioms Bgs.NativeUniversalPulseDictionaryFinite.averageRelativeLower
#print axioms Bgs.NativeUniversalPulseDictionaryFinite.signTriangle
#print axioms Bgs.NativeUniversalPulseDictionaryFinite.supportSource
#print axioms Bgs.NativeUniversalPulseDictionaryFinite.sameScalarEveryClock
