import Lean

/-! Exact finite arithmetic of the iterated physical column argument.
The analytic limits and stochastic comparison are in the source. -/
namespace Bgs.MesoscopicProjectiveHeatFinite

theorem casimirBox (n h : Rat) :
    h*(n-h)-(h-1)*(n-h+1)=n-2*h+1 := by grind

theorem removedDegree (d l s r : Rat) (h : d=l+s+r) :
    d-l-s=r := by grind

theorem cumulativeStrip (u v l : Rat) :
    l+u-v ≤ l+u+v ↔ 0 ≤ v := by grind

theorem tallColumn (n h : Rat) (_hn : 0 ≤ n) (hh : h ≤ n / 2) :
    n-h ≥ n/2 := by grind

theorem shortBox (n h d : Rat) (h1 : h ≤ d*n) :
    n-2*h+1 ≥ (1-2*d)*n := by grind

theorem branchExponent (t L S Tall R delta : Rat) :
    -t*(L/2+(1-2*delta)*(S-Tall)+(1-delta)*R)
      +t/4*(L+S)+(1-2*delta)*t*R
      = -t*L/4-t*(3/4-2*delta)*(S-Tall)-delta*t*R+t*Tall/4 := by grind

theorem firstCrossing (a b c : Rat) (h1 : a < b) (h2 : b ≤ c) :
    a < c := by grind

theorem stopMargin (a b c : Rat) (h1 : a ≤ b) (h2 : c < b) :
    a+c < 2*b := by grind

#print axioms casimirBox
#print axioms removedDegree
#print axioms cumulativeStrip
#print axioms tallColumn
#print axioms shortBox
#print axioms branchExponent
#print axioms firstCrossing
#print axioms stopMargin
end Bgs.MesoscopicProjectiveHeatFinite
