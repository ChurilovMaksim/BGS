import Std

/-! Native two-lag arithmetic and cleared quadratic-field variance certificates.
No Lean proof of Egorov, QE or limiting spectral/band statements is claimed. -/
namespace Bgs.NativeHolonomyParityGuard

/-- These are the only two nonzero Fourier label collisions of one cat date
whose incoming and outgoing second coordinates lie in [-1,1]. -/
theorem lag_one (a b : Int) (h1 : -1 ≤ b) (h2 : b ≤ 1) (h3 : -1 ≤ 4*a+3*b)
    (h4 : 4*a+3*b ≤ 1) :
    (a = 0 ∧ b = 0) ∨ (a = -1 ∧ b = 1) ∨ (a = 1 ∧ b = -1) := by omega

/-- At the next date the second coordinate is already separated by ≥7. -/
theorem lag_two (a b : Int) (h1 : -1 ≤ b) (h2 : b ≤ 1)
    (hn : a ≠ 0 ∨ b ≠ 0) : 7 ≤ 24*a+17*b ∨ 24*a+17*b ≤ -7 := by omega

/-- A pair represents x+y sqrt(2), with no division or approximate radicals. -/
abbrev Quad := Int × Int
private def add (u v : Quad) : Quad := (u.1+v.1,u.2+v.2)
private def neg (u : Quad) : Quad := (-u.1,-u.2)
private def mul (u v : Quad) : Quad := (u.1*v.1+2*u.2*v.2,u.1*v.2+u.2*v.1)
private def scale (n : Int) (u : Quad) : Quad := (n*u.1,n*u.2)
private def h : Quad := (3,-2)
private def den : Quad := add (1,0) (neg (mul h h))
private def D : Quad := (79914450,0) -- multiplied by 4,000,000
private def C : Quad := (-7,0)
private def cross : Quad := (-21,-14)
private def num (bm bp : Quad) : Quad :=
  add (mul (add (mul bm bm) (mul (mul bp bp) (mul h h))) (add D (scale 2 (mul h C))))
      (mul den (scale 2 (mul (mul bm bp) (mul h cross))))

/-- Even variance / (4π²), cleared by 4,000,000 (1-h²). -/
theorem even_variance : num (0,2) (0,2) = mul den (224,479486448) := by decide
/-- The numerically very different odd value in the same normalization. -/
theorem odd_variance : num (-1,1) (1,1) = mul den (0,19978602) := by decide

/-- Actual τ=10^-80 finite comparison plus the weaker λ>5 tail, cleared of fractions. -/
theorem perturbation_budget : 10^10*(5*(10^7+20000*3000*8^20)*5^20+2000*10^80)
    < (10^80*5^20 : Nat) := by decide

end Bgs.NativeHolonomyParityGuard

#print axioms Bgs.NativeHolonomyParityGuard.lag_one
#print axioms Bgs.NativeHolonomyParityGuard.lag_two
#print axioms Bgs.NativeHolonomyParityGuard.even_variance
#print axioms Bgs.NativeHolonomyParityGuard.odd_variance
#print axioms Bgs.NativeHolonomyParityGuard.perturbation_budget
