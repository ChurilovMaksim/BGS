import Lean

/-! BGS-TRACE-747: integer coordinate identities and finite guards only.
    No formalization of localization, oscillatory bounds or BGS. -/
namespace Bgs.NativeOrderedCoarsePacketGuard

private def L (x y : Int) : Int × Int := (3*x - 4*y, -2*x + 3*y)
private def S (x y : Int) : Int × Int := (3*x + 4*y, 2*x + 3*y)

/-- Recover the signed displacement from consecutive pre-kick shifts. -/
theorem recover (x y u v : Int) :
    let a := L (x-v) (y+u)
    let b := S a.1 a.2
    (b.1-x, b.2-y) = (-v,u) := by
  simp only [L, S, Prod.mk.injEq]
  constructor <;> omega

private def support : List (Int × Int) :=
  let horizontal : List Int := [-9,-8,-7,-6,-5,-2,-1,1,2,5,6,7,8,9]
  let vertical : List Int := [-8,-7,-6,-1,0,1,6,7,8]
  horizontal.map (fun x => (x,0)) ++ vertical.flatMap (fun x => [(x,-1),(x,1)])

private def freq (v : Int × Int) : Int × Int :=
  (3*v.1 - 2*v.2, -4*v.1 + 3*v.2)

private def dates : Nat → List (Int × Int) → List (Int × Int)
  | 0, _ => []
  | r+1, vs =>
    let next := vs.map freq
    next ++ dates r next

private def isolated : Bool :=
  let allModes := dates 80 support
  let pureModes := dates 80 [(1,0),(0,1)]
  allModes.length == 2560 && pureModes.length == 160 &&
    pureModes.all (fun v => allModes.count v == 1)

theorem isolatedModes : isolated = true := by native_decide

-- Denominators cleared at the literal coupling 10^(-80).
private def errorNumerator (r : Nat) : Nat := 3 * 10^7 * 7^r + 10^10 * r^2

theorem errorBudget :
    (List.range 81).all (fun r => 1000 * errorNumerator r < 10^80) = true := by
  decide

-- 60*(5/29)^10/(1-5/29) < 2/10^6, with 29/5 < 3 + sqrt 8.
example : (14:Nat)^2 < 8 * 5^2 := by decide
theorem geometricTailGuard : (60:Nat) * 5^10 * 10^6 < 2 * 24 * 29^9 := by decide

#print axioms errorBudget
#print axioms geometricTailGuard

end Bgs.NativeOrderedCoarsePacketGuard
