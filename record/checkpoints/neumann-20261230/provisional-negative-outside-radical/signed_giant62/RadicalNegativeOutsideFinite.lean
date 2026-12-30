import Lean
/-! Exact finite arithmetic and positivity kernels, not formalization of semiclassical inputs. -/
namespace Bgs.RadicalNegativeOutsideFinite
theorem projectionDefect (a b c : Rat) (h : a=b+c) : a-b=c := by grind
theorem squareDistance (p q d : Rat) : (p+d)^2+q^2-p^2=2*p*d+d^2+q^2 := by grind
theorem properUnion (a b c m h : Nat) (ha:a≤m*h) (hb:b≤m*h) (hc:c≤m*h) : a+b+c≤3*m*h := by grind
theorem outsideSubset (v f r d e t : Rat) (h:r=v-d+e) : v-f+t-r= -f+d+t-e := by grind
theorem transfer21 (u : Rat) (_hu:0≤u) (hv:u≤12/1000000) : 20≤21*(1-10*u) := by grind
theorem diamond100 : (577:Nat)^2>20000 := by decide
theorem benchmark : (21741:Rat)/1000*(21*(36/10^21)+1/10^29)<2/10^17 := by grind
theorem outside31 : (31:Rat)/100000+36/1000000+1/1000000 < 1/1000 := by grind
theorem out32lo : (21714780514765:Rat)/10^12 - 21740141044814/10^12 -4-55/10000 > -404/100 := by grind
theorem out32hi : (24844021283391:Rat)/10^12 - 21740141044813/10^12 -4+55/10000 < -88/100 := by grind
#print axioms projectionDefect
#print axioms squareDistance
#print axioms properUnion
#print axioms outsideSubset
#print axioms transfer21
#print axioms diamond100
#print axioms benchmark
#print axioms outside31
#print axioms out32lo
#print axioms out32hi
end Bgs.RadicalNegativeOutsideFinite
