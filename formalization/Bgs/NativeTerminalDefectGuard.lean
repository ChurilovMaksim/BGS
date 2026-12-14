import Lean

namespace Bgs.TerminalDefect

/-- A row has excess at least n/4 and tests see at most 3n/8.
    Clear denominators before comparing with the constant 3/5. -/
theorem incidence_response (n c row : Int) (h : 4 * (row - c) ≥ n)
    (ht : 8 * c ≤ 3 * n) : 3 * row ≥ 5 * c := by omega

/-- Maximum-coordinate estimate, independent of how many roots coincide. -/
theorem separated_gradient (d z : Int)
    (lo : -3 * d ≤ 5 * z) (hi : 5 * z ≤ 3 * d) :
    2 * d ≤ 5 * (d - z) ∧ 5 * (d - z) ≤ 8 * d := by omega

/-- Twice the exponents: the TT* input norm is with counting measure;
    the unused output sites are summed before dividing by N. -/
theorem terminal_hs_exponent (j a : Int) :
    -(j-a+1) - 2*a + a + (2-a) - 1 = -j-a := by omega

/-- In the squared HS estimate, fibre size gives +1, rank three
    gives -3 and two-dimensional Parseval gives -2. -/
theorem tied_normalization (b : Int) : 1 - 3 - 2 + b = b - 4 := by omega

/-- Two terminal tests at rank two plus a normalized average
    of fibre multiplicity N. These are squared norm exponents. -/
theorem distinct_normalization (b : Int) : -2 - 2 - 1 + 1 + b = b - 4 := by omega

/-- Rotation factor squared and sampling loss in the squared band norm. -/
theorem list_exponent (b : Int) : -4 + 2 + 1 + b = b - 1 := by omega

/-- The affine shift produced by the Fourier character of a defect
    column, including a separately inserted site character. -/
theorem affine_shift (a x y b c u v h : Int) :
    a*(x-y) + b*(a*u) + c*(a*v) + a*h =
      a*((x-y) + (b*u+c*v) + h) := by grind

/-- Coefficients in the literal M W = W' M identity after clearing eights.
    X=3x+4y and Y=2x+3y; the date order uses the positive shift. -/
theorem modular_egorov (x y i j : Int) :
    -(3*i^2 - 2*i*(j-x) + 3*(j-x)^2) + 4*y*(2*j-x) =
    -(3*(i+(3*x+4*y))^2 - 2*(i+(3*x+4*y))*j + 3*j^2)
      + 4*(2*x+3*y)*(2*i+3*x+4*y) := by grind

/-- The cocycle in the shifted position chart, after clearing halves. -/
theorem weyl_cocycle (x y u v i : Int) :
    y*(2*i+x) + v*(2*(i+x)+u) =
      (x*v-y*u) + (y+v)*(2*i+x+u) := by grind

/-- The two columns of a star rooted at b have different date sums. -/
theorem star_sums (a b c : Nat) (h : a ≠ c) : a+b ≠ c+b := by omega

/-- Integer mirror columns of the five-step example, in the physical chart. -/
theorem mirror_example :
    (4756 : Int) - 0 = 41*116 ∧ (3363 : Int) - 1 = 41*82 ∧
    (816 : Int) - 4 = 7*116 ∧ (577 : Int) - 3 = 7*82 ∧
    (140 : Int) - 24 = 116 ∧ (99 : Int) - 17 = 82 ∧
    (41 : Int) - 5*7 - 6 = 0 := by decide

end Bgs.TerminalDefect
