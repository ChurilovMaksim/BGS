import Std
namespace Bgs.NativeFarPlateauGuard

theorem bounded_lag_separation (q d t t' : Int)
    (hq : 2*d+1 ≤ q) (ht : -d ≤ t) (ht' : t' ≤ d) :
    1 ≤ q+t-t' := by omega

theorem graph_exponent_upper (q qMax d t t' : Int)
    (hq : q ≤ qMax) (ht : t ≤ d) (ht' : -d ≤ t') :
    q+t-t' ≤ qMax+2*d := by omega

theorem positive_rectangle_expansion (rho x y : Rat) :
    1-((1+rho)*x-rho)*((1+rho)*y-rho) =
      (1+rho)*(x*(1-y)+(1-x)*y)+(1-rho*rho)*(1-x)*(1-y) := by grind

theorem literal_required_gap :
    8*((1 : Rat)/2-1/(10 : Rat)^50)-(8 : Rat)/3 =
      (4 : Rat)/3-8/(10 : Rat)^50 ∧
    0 < (4 : Rat)/3-8/(10 : Rat)^50 := by decide +kernel

end Bgs.NativeFarPlateauGuard

#print axioms Bgs.NativeFarPlateauGuard.literal_required_gap
