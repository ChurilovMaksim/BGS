import Lean

namespace Bgs.UnmarkedDeck

/-- At rho=2, the inequalities are scaled by 3 and the small remainder
    is kept explicit: E+8/3+err ≥ 4V and E ≤ 8-delta. -/
theorem deficit (e v scale delta err : Int)
    (lo : 12*v ≤ 3*e + 8*scale + 3*err)
    (hi : e ≤ 8*scale - delta) :
    12*v ≤ 32*scale - 3*delta + 3*err := by omega

/-- Exact real and imaginary products used in the autocorrelation.
    conj(a+ib)(c+id) times a character u+iv equals the product obtained
    by applying the character to the second factor first. -/
theorem correlation (a b c d u v : Int) :
    (a*c+b*d)*u - (a*d-b*c)*v = a*(c*u-d*v) + b*(c*v+d*u) ∧
    (a*c+b*d)*v + (a*d-b*c)*u = a*(c*v+d*u) - b*(c*u-d*v) := by
  constructor <;> grind

/-- J is orthogonal and minus J takes the rotated mark back. -/
theorem chart (x y p q : Int) :
    y*q + (-x)*(-p) = x*p+y*q ∧ -(-x)=x ∧ -(-y)=y := by
  constructor
  · grind
  · omega

/-- In exponent units 10^-5, R=N^.001, lambda^r=N^.01,
    Lambda=lambda^1.001. The square root of the mode count costs R,
    not R^2, after Cauchy. -/
theorem growing_square :
    (100 : Int) + 1001 ≤ 1200 ∧
    100 - 1000 = -900 ∧
    100 + (100 - 1000) = -800 ∧
    -100000 + 6*100 ≤ -99000 ∧
    -200000 + 5*1200 < -99000 ∧
    -99000 + 2*1200 < -90000 ∧
    -100000 + 6*1200 < -90000 := by decide

/-- Squared low-mode pairing: number of modes times packet energy.
    Exponents in quarters of kappa. -/
theorem annulus_budget (k : Int) (hk : 0 < k) :
    2*k - 4*k = -2*k ∧ -2*k < 0 := by omega

/-- Cleared power comparison for the Haar tail and Chebyshev choice:
    -u d / 2 + u^2 / 2 = -d^2/8 at d=2u. -/
theorem packet_exponent (u : Int) :
    -4*u*(2*u) + 4*u*u = -(2*u)^2 := by grind

end Bgs.UnmarkedDeck
