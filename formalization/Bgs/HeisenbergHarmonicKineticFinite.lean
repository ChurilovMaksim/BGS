import Std
import Std.Tactic

/-! Narrow exact exponent and recursive maximum arithmetic for the harmonic
kinetic corridor. Does not formalize the Bell, group, cover or genus proofs. -/
namespace Bgs.HeisenbergHarmonicKineticFinite

/-- Integer numerator version of γ<u, u+4γ<1/2 implies γ<1/10. -/
theorem degreeMargin (g u scale : Nat) (hgu : g < u)
    (hu : 2*(u+4*g)<scale) : 10*g<scale := by omega

/-- The extra cubic logarithmic term is lower power than the quartic one. -/
theorem cubicMargin (g u scale : Nat) (hu : 2*(u+4*g)<scale) :
    2*(u+3*g)<scale := by omega

/-- The concrete γ=1/11, u=1/10 example with common denominator 110. -/
theorem exampleMargin : 0<10 ∧ 10<11 ∧ 2*(11+4*10)<110 ∧ 2*(11+3*10)<110 := by decide

/-- Orthogonal block max bound introduces no count or multiplicity factor.
Here the analytic norm recursion supplies the two block scalar bounds. -/
theorem maxRecursion (h low bound : Nat) (hh : h≤bound) (hl : low≤bound) :
    max h low≤bound := by omega

#print axioms degreeMargin
#print axioms cubicMargin
#print axioms exampleMargin
#print axioms maxRecursion
end Bgs.HeisenbergHarmonicKineticFinite
