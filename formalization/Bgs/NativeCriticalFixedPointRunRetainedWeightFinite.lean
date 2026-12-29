import Lean

/-! Finite algebraic controls for the run-start geometry and factorial
moment scaling; symbolic Gibbs, periodic mixing and Poisson void limit
remain analytic inputs. -/
namespace Bgs.NativeCriticalFixedPointRunRetainedWeightFinite

theorem entryStableOutside (lambda s b : Rat) (h : b ≤ lambda*s) :
    ¬ lambda*s < b := by grind

theorem distinctRunStarts (a b r : Nat) (hab : a < b) (h : b ≤ a+r) :
    a ≤ b-1 ∧ b-1 < a+r := by omega

theorem twoFactorial (n : Int) : n*(n-1)=n*n-n := by grind

theorem boxIntensity (a c lambda inv : Rat) (h : lambda*inv=1) :
    2*a*(lambda*(2*c-2*c*inv))=4*a*c*(lambda-1) := by grind

theorem boundedPositiveRestriction (all removed : Rat) (h : 0 ≤ removed) :
    all-removed ≤ all := by grind

end Bgs.NativeCriticalFixedPointRunRetainedWeightFinite
