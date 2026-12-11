import Lean

namespace Bgs.FourSheetPrincipal

/-- Integer force in the non-inverted native Weyl orientation; c=minus position difference. -/
theorem exactForce (k c K C P V v Cn : Int) (h1 : K=3*k+2*c+P)
  (h2 : C=4*k+3*c+V) (h3 : Cn=4*K+3*C+v) :
  Cn+c-6*C=4*P-3*V+v := by omega

/-- Integer difference first-step determines the quadrupled input carrier. -/
theorem quarterShooting (K A next v : Int) (h : 4*K=3*A-next-v) :
  next=3*A-v-4*K := by omega

/-- A quarter-valued phase coordinate can be tracked without dividing in the lattice. -/
theorem quarterPropagation (K4 c K4n p : Int) (h : K4n=3*K4+8*c+4*p) :
   K4n%4=(3*K4)%4 := by omega

/-- The nonzero quarter carrier returns to the opposite residue after one actual (-1,-1) move. -/
theorem alternatingNative (k N t : Int) (h : 4*k=1+N*t) :
  3*k-1 = -k+N*t ∧ 4*k-1=N*t := by omega

/-- Linear insertion-phase identity of the shifted symbol; this is the sign in the 4-CP filter. -/
theorem translatedMode (l r p v : Int): (-4*l)*p+(3*l-r)*v = -l*(4*p-3*v)-r*v := by grind

/-- The first/last Fourier tests are dual to the integer lift with a minus in the output momentum convention. -/
theorem reverseStep (k c K C p v : Int) (hk : K=3*k+2*c+p) (hc : C=4*k+3*c+v) :
    4*K=3*C-c+4*p-3*v := by omega

end Bgs.FourSheetPrincipal

#print axioms Bgs.FourSheetPrincipal.exactForce
#print axioms Bgs.FourSheetPrincipal.quarterShooting
#print axioms Bgs.FourSheetPrincipal.quarterPropagation
#print axioms Bgs.FourSheetPrincipal.alternatingNative
#print axioms Bgs.FourSheetPrincipal.translatedMode
#print axioms Bgs.FourSheetPrincipal.reverseStep
