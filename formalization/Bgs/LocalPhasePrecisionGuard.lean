import Std
namespace Bgs.LocalPhasePrecisionGuard
abbrev Z2 := Int × Int
def tangentAxes (a : Z2) : List Z2 := [(a.1,0),(0,a.2),(a.1,0),(0,a.2)]
def add (a b : Z2) := (a.1+b.1,a.2+b.2)
def square (a : Z2) := a.1*a.1+a.2*a.2
/-- Quarter-phase guard for the real tangent reconstruction. -/
example : (tangentAxes (3,-7)).foldl add (0,0) = (6,-14) := by decide
example : ((tangentAxes (3,-7)).map square).sum = 2*square (3,-7) := by decide
example : (tangentAxes (-17,23)).foldl add (0,0) = (-34,46) := by decide
end Bgs.LocalPhasePrecisionGuard

namespace Bgs.SignedPacketQuadratureGuard
-- Arithmetic only: the continuous eigenvalue transfer is unformalized.
example : (3:Int)^2*(-5)^2-(3*(-5))^2 = 0 := by decide
example : (8:Int)-6=2 := by decide
example : (-6:Int)+2 = -4 := by decide
end Bgs.SignedPacketQuadratureGuard
