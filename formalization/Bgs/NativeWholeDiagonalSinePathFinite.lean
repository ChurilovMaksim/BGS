import Lean

/-! Finite algebra of the fourth unitary matching control, stationary residual
    covariance and split-cell obstruction. The genuine-design transfer, Haar
    integration, weak convergence, distributional injection and FCLT are not
    asserted as formalized by these finite identities. -/
namespace Bgs.NativeWholeDiagonalSinePathFinite

theorem schattenFourthBound (n : Nat) :
  2*n^3+15*n^2+36*n+6 ≤ 4*((n+1)*(n+2)*(n+3)) := by
  have h : 4*((n+1)*(n+2)*(n+3))=
    (2*n^3+15*n^2+36*n+6)+(2*n^3+9*n^2+8*n+18) := by grind
  omega

theorem cubicResidual (t : Rat) : t^2+(1-(1-t)^3)/3=t+t^3/3 := by grind

theorem processCovariance (s t a b c : Rat) :
  (s^2+a+t^2+b-((t-s)^2+c))/2=s*t+(a+b-c)/2 := by grind

theorem varianceCusp : (1:Rat)+1^3/3=1^2+1/3 ∧ (1:Rat)+1^2=2*1 := by grind

theorem splitCellPairs (x y : Int) :
  2*(x*(x-1)+y*(y-1)+x+y)-(x+y)^2=(x-y)^2 := by grind

theorem sineLocalRepulsionSeparation (e r : Nat) (h : r^2<e) (hr : 0<r) :
  r^3<e*r := by
  have hm := Nat.mul_lt_mul_of_pos_right h hr
  have hp : r^3=r^2*r := by grind
  omega

theorem frobeniusScale (d s q : Rat) (h : 2*q=s+d) :
 q-s/2=d/2 := by grind

end Bgs.NativeWholeDiagonalSinePathFinite
