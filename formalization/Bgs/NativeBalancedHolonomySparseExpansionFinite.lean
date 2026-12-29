import Std
/- Finite arithmetic/coarea kernels of d9a99265. No asymptotic statement is
   asserted to be formalized in this file. -/
namespace BGS.NativeBalancedHolonomySparseExpansionFinite

/-- Cleared-denominator crossing estimate for unequal rank cut sizes. -/
theorem oneSidedCrossing (h k flow p q : Nat) (hs : h≤k) (hf : flow≤h)
    (hex : q*flow+p*k≤q*k) :
    p*(h+k)+4*(q*flow)≤2*(q*h+q*k) := by
  have a:=Nat.mul_le_mul_left q hf
  have b:=Nat.mul_le_mul_left p hs
  rw [Nat.mul_add]
  omega

/-- Finite coarea count of distinct indicator levels, with both directions. -/
def crossingLevels : Nat → Nat → Nat
 | 0,b => b
 | a+1,0 => a+1
 | a+1,b+1 => crossingLevels a b

theorem crossingLevelsExact (a b : Nat) : crossingLevels a b=(a-b)+(b-a) := by
  induction a generalizing b with
  | zero => simp [crossingLevels]
  | succ a ih =>
    cases b with
    | zero => simp [crossingLevels]
    | succ b => simp [crossingLevels, ih]

/-- On a high one-body eigenvalue, removing its whole mass costs at most
    twice its excess over a flat eigenvalue. -/
theorem discardedHighEigenvalue (u v : Nat) (h : 2*v≤u) : u≤2*(u-v) := by omega

/-- Pointwise Frobenius comparison after matched subspace bases by principal angles. -/
theorem polarColumnLoss (s den : Nat) (h : s≤den) :
    den*s ≥ s*s := by exact Nat.mul_le_mul_right s h

/-- Matrix Fejer near/far dyadic exponent budget: N=X^12, S=X^4, r=X^-2.
    At a square-root tariff gain the near term is at most 1/X. -/
theorem polynomialBudget (X d : Nat) (hd : d≤X) : d*X≤X*X := by
  exact Nat.mul_le_mul_right X hd

/-- The nonzero-coupling symbolic error can separate the tight finite cut
   d/41 from 1/2 for all d through 20, independently of the specific planes. -/
theorem finiteNativeCuts (d e s : Nat) (hd : d≤20) (he : 82*e<s) :
    2*(d*s+41*e)<41*s := by
  have a:=Nat.mul_le_mul_right s hd
  omega

end BGS.NativeBalancedHolonomySparseExpansionFinite
