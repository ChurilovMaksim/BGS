import Lean

/-! Exact finite scalar algebra, not a formalization of spectral theorem,
    Fredholm, Schur integral, determinant, or analytic/asymptotic estimates. -/
namespace Bgs.NativeGlobalSecularGramAntiReflectionFinite

theorem marginFactor (x t s : Rat) :
    (1-x*t)*(1-x*s)-x*(1-t)*(1-s)=(1-x)*(1-x*t*s) := by grind

theorem seamUpper (x b c h : Rat) :
    -x*(b+h*c)+b+h*c=(1-x)*(b+h*c) := by grind

theorem seamTelescope (dPrev dNow wNow wNext : Rat) :
    wNow*(dNow-dPrev)+wNext*dNow-wNow*dNow
      =wNext*dNow-wNow*dPrev := by grind

theorem twoRadiusBudget (A B K fA fB I logK : Rat)
    (hI : I=A-(fB-fA)) (hUpper : I≤K*B)
    (ha : -logK≤fA) (hb : fB≤logK) :
    A≤2*logK+K*B := by grind

theorem tailDegree (N a b : Nat) :
    N+a≤N+1+a+b ∧ N+b≤N+1+a+b := by grind

theorem exactReflectionFactor (u v x : Rat) :
    (x*u-1)*(x*v-1)=(1-x*u)*(1-x*v) := by grind

end Bgs.NativeGlobalSecularGramAntiReflectionFinite
