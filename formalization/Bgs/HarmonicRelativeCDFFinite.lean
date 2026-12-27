import Std
import Std.Tactic

/-! Scoped finite scalar arithmetic for the positive-polynomial CDF bracket.
No formalization of Fourier kernels, analytic approximation or the native law. -/
namespace Bgs.HarmonicRelativeCDFFinite

/-- Lower and upper bracket expectation errors after clearing a denominator. -/
theorem cdfBracket (F Delta Eplus Egap Aplus Agap P : Int)
    (hg : 0≤Delta) (he₁ : 0≤Eplus) (he₂ : 0≤Egap)
    (hlo : F-Eplus≤Aplus) (hhi : Aplus≤F+Delta+Eplus)
    (hgap : Agap≤Delta+Egap) (hp₁ : Aplus-Agap≤P) (hp₂ : P≤Aplus) :
    F-Delta-Eplus-Egap≤P ∧ P≤F+Delta+Eplus := by omega

/-- Tail polynomial degree is valid and its integration ratio is <1 if A≥100. -/
theorem tailDegreeArithmetic (K r A : Nat) (hk : 3*K≤r) (ha : 100≤A) :
    3*(K-1)≤r ∧ 12<A := by omega

#print axioms cdfBracket
#print axioms tailDegreeArithmetic
end Bgs.HarmonicRelativeCDFFinite
