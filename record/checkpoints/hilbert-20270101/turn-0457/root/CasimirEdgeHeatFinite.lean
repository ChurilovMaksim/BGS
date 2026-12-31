import Std
/- Finite arithmetic controls of the edge decomposition; analytic infinite product outside. -/
namespace Bgs.CasimirEdgeHeatFinite
def edgeOk (n i : Nat) : Bool :=
  let j := min i (n-i)
  decide (i*(n-i) = j*(n-j))
def row (n : Nat) : Bool := (List.range (n+1)).all (edgeOk n)
set_option maxHeartbeats 0 in
theorem finiteSymmetricEdge : (List.range 101).all row = true := by decide
theorem edgeExample : 4*(11-4) = 7*(11-7) := by decide
theorem centerGap (n : Nat) (h : 2 ≤ n) : n-1+1=n := by omega
theorem chargeZeroGap (n : Nat) (h : 2 ≤ n) : 2*(n-1)+2=2*n := by omega
end Bgs.CasimirEdgeHeatFinite
