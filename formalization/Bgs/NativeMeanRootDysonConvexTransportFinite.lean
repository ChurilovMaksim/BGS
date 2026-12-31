import Lean

set_option warningAsError true

namespace NativeMeanRootDysonConvexTransportFinite

-- A convex derivative and decreasing pair interaction give a nonpositive
-- product, in either of the two order cases.
theorem ordered_pair_nonpositive (a b k l : Int) (h : a ≤ b) (hk : l ≤ k) :
    (a - b) * (k - l) ≤ 0 := by
  exact Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)

theorem reversed_pair_nonpositive (a b k l : Int) (h : b ≤ a) (hk : k ≤ l) :
    (a - b) * (k - l) ≤ 0 := by
  exact Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)

-- Algebra of the total drift in a pair of opposed edges.
theorem antisymmetric_pair (a b k l : Int) :
    a * (k - l) + b * (l - k) = (a - b) * (k - l) := by
  rw [Int.sub_mul, show l - k = -(k - l) by omega, Int.mul_neg]
  omega

theorem pair_formula_dissipation (a b k l : Int) (h : a ≤ b) (hk : l ≤ k) :
    a * (k - l) + b * (l - k) ≤ 0 := by
  rw [antisymmetric_pair]
  exact ordered_pair_nonpositive a b k l h hk

-- If fewer than one half of a block are bad and at most one quarter are
-- in small target bins, one quarter are qualifying.
theorem qualifying_quarter (n good small qualifying : Nat)
    (hg : n ≤ 2 * good) (hs : 4 * small ≤ n)
    (hpart : good = small + qualifying) : n ≤ 4 * qualifying := by
  omega

theorem bad_half (n good bad : Nat) (hpart : n = good + bad)
    (hg : 2 * good < n) : n ≤ 2 * bad := by omega

-- Dyadic bad-tail counting: the p-1 cost, p+2 tail exponent differ by 3
-- for integral exponent p.
theorem dyadic_exponent (p j : Nat) (hp : 1 ≤ p) :
    (j + 1) * (p + 2) = (j + 1) * (p - 1) + 3 * (j + 1) := by
  rw [show p + 2 = (p - 1) + 3 by omega, Nat.mul_add, Nat.mul_comm (j+1) 3]

-- Casimir centering: 4 j (N-j) + (2j-N)^2 = N^2, over integers.
theorem centered_casimir (n j : Int) :
    4 * j * (n - j) + (2 * j - n) * (2 * j - n) = n * n := by
  grind

end NativeMeanRootDysonConvexTransportFinite
