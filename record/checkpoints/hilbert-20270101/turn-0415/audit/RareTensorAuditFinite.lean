import Std
/- Bounded integral witnesses only. No Lie-theoretic axioms are added. -/
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000
namespace Bgs.RareTensorAuditFinite
def tri (s : Nat) (h : Int) : Int := (s - h.natAbs : Nat)
def coeff (s : Nat) (h : Int) : Int := 2 * tri s h - tri s (h - s) - tri s (h + s)
def cubeSum (s : Nat) : Int :=
  ((List.range (4*s+1)).map fun (j : Nat) => (coeff s ((j : Int) - 2*s))^3).sum
def agrees (s : Nat) : Bool := cubeSum s == 2 * (s : Int)^2 * ((s : Int)^2 + 2)
theorem fourthMomentFinite : ((List.range 25).map (fun n => agrees (n+1))).all id = true := by decide
theorem fourthMomentAtThree : cubeSum 3 = 198 := by decide
theorem notDimensionAtThree : cubeSum 3 ≠ (6 : Int)*27 := by decide
end Bgs.RareTensorAuditFinite
