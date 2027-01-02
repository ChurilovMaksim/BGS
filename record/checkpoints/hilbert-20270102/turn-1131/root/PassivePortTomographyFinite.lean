import Lean
/-! Exact finite arithmetic of the passive-port recovery budget. -/
namespace Bgs.PassivePortTomographyFinite

theorem normalizedWeights (n w e b : Rat) (_hn : 0<n)
    (h : e=n*w) (hc : e≤b) : n*w≤b := by grind

theorem nearestTriangle (a b c : Rat) (h1 : a≤b) (h2 : c≤a+b) :
    c≤2*b := by grind

theorem roucheDominance (r w a : Rat) (hr : 0<r)
    (hw : w≤r/16) (ha : r/4≤a) : w<a := by grind

theorem markRadius (n d r e : Rat)
    (h1 : 16*n*r=d) (h2 : e≤d/256) :
    e≤n*r/16 := by grind

theorem angularCost (n r d : Rat) (h : 16*n*r=d) :
    2*n*r=d/8 := by grind

theorem componentSeparation (e s d : Rat)
    (he : 0<e) (hs : 10*e≤s) (hd : s-2*e≤d) : 2*e<d := by grind

theorem sameComponent (a b e : Rat) (ha : a≤e) (hb : b≤e) :
    a+b≤2*e := by grind

#print axioms normalizedWeights
#print axioms nearestTriangle
#print axioms roucheDominance
#print axioms markRadius
#print axioms angularCost
#print axioms componentSeparation
#print axioms sameComponent
end Bgs.PassivePortTomographyFinite
