import Std
namespace AllClockEchoLaurentFinite
/-- Positivity of each same-label pure term before the Dirichlet average. -/
theorem markCoefficientPositive (c x y k m ell : Nat) (hc : 0<c) (hx : 0<x) (hy : 0<y) :
  0<(c*x^k*y^(m-k))^ell := by
  have h1 : 0<x^k := Nat.pow_pos hx
  have h2 : 0<y^(m-k) := Nat.pow_pos hy
  exact Nat.pow_pos (Nat.mul_pos (Nat.mul_pos hc h1) h2)

/-- Positive and negative charges totaling at most m*l: maximal two-label transfer
consumes both budgets, leaving no unmatched spectator exponent at either selected label. -/
theorem pureEdgeNoCancellation
    (d ai aj bi bj otherA otherB : Nat)
    (ha : ai+aj+otherA = d) (hb : bi+bj+otherB=d)
    (h1 : ai=bi+d) (h2 : bj=aj+d) :
    ai=d ∧ bj=d ∧ aj=0 ∧ bi=0 ∧ otherA=0 ∧ otherB=0 := by omega

/-- Strictly ordered extremal spectral slopes separate different ml budgets. -/
theorem positiveSlopeSeparation (d e s : Nat) (h : d<e) (hs : 0<s) : d*s<e*s :=
  Nat.mul_lt_mul_of_pos_right h hs

theorem exposedSumPositive (a b : Nat) (ha : 0<a) (hb : 0<b) : 0<a*b := Nat.mul_pos ha hb
end AllClockEchoLaurentFinite
