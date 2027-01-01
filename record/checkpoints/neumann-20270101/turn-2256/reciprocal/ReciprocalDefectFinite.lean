import Std

namespace ReciprocalDefectFinite

-- Integer cross-multiplication of the universal singular-value derivative inequality
-- 4(x+y) ≤ (1+x)^2(1+y)^2, with x=p/q, y=r/s.
def lhs (p q r s : Nat) := 4 * (p*s+r*q)*q*s
def rhs (p q r s : Nat) := (p+q)*(p+q)*(r+s)*(r+s)

theorem sharpScalarPoint : lhs 1 1 0 1 = rhs 1 1 0 1 := by decide

theorem nonzeroPairPoint : lhs 17 10 39 22 ≤ rhs 17 10 39 22 := by decide

theorem largePairPoint : lhs 10001 3 4009 2 ≤ rhs 10001 3 4009 2 := by decide

theorem bothZeroPoint : lhs 0 7 0 9 ≤ rhs 0 7 0 9 := by decide

-- Tr(FH) = rank(F)-Tr(I-H) ≤ N-Tr(I-H): finite nonnegative count kernel.
theorem defectRankBound (n r t : Nat) (hr : r ≤ n) : r-t ≤ n-t := by omega

theorem exactStationaryIntersection (n : Nat) (hn : 0 < n) : n - (n-1) = 1 := by omega

#print axioms sharpScalarPoint
#print axioms nonzeroPairPoint
#print axioms largePairPoint
#print axioms bothZeroPoint
#print axioms defectRankBound
#print axioms exactStationaryIntersection
end ReciprocalDefectFinite
