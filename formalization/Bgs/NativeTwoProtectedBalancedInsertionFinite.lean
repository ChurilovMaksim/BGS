import Lean

/-! Exact finite seam-index kernel for a two-insertion balanced word.
It does not formalize periodic shadowing, thermodynamics, or W6 action estimates. -/
namespace NativeTwoProtectedBalancedInsertion

theorem same_length_after_offset (i j v ell : Int)
    (h : j + ell = i + ell + v) : j = i + v := by
  omega

theorem balanced_after_offset (i j v ell : Int)
    (h : j + ell = i + (ell + 1) + v) : j = i + v + 1 := by
  omega

theorem positive_overlap_strip (t j w ell : Int)
    (_hw : 0 < w) (hwl : w < ell)
    (hj0 : t ≤ j) (hj1 : j < t + w) :
    t + w ≤ j + ell ∧ j + ell < t + w + ell := by
  omega

theorem shifted_strip_reverse (t j w ell : Int)
    (hw : 0 < w) (_hwl : w < ell)
    (hj0 : t + w ≤ j) (hj1 : j < t + ell) :
    t ≤ j - w ∧ j - w < t + ell := by
  omega

theorem large_proper_shift_nondegenerate (d e l k skipped : Int)
    (hlarge : l + k < e)
    (hproper : 2 * e ≤ d + l + k)
    (hskip0 : 0 ≤ skipped) (hskip1 : skipped ≤ l + k) :
    0 < e - skipped ∧ e - skipped < d := by
  omega

theorem two_family_clock_balance (d r s : Nat) :
    d + (r + 1) + s = d + r + (s + 1) := by
  omega

theorem odd_protected_half_residue (n : Nat) : (41 ^ n) % 2 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
      rw [Nat.pow_succ, Nat.mul_mod, ih]

end NativeTwoProtectedBalancedInsertion
