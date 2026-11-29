import Mathlib.Tactic.NormNum

/-! Rational comparisons used in the folded-return rearrangement.
The spectral identity, rearrangement and sine bounds are separate. -/
namespace Bgs.ReturnVoidRounding

def pLo : ℚ := 3141592 / 10^6
def pHi : ℚ := 3141593 / 10^6
def remainder : ℚ := 1 / 10^8

def occLower (p : ℚ) : ℚ :=
  p * ((pLo*p)^2/6 - (pHi*p)^4/120 +
       (pLo*p)^6/5040 - (pHi*p)^8/362880)

theorem chordRows :
    occLower (1-5235/10000) > (564/1000)^2/2 + remainder ∧
    occLower (1-7120/10000) > (2746/10000)^2/2 + remainder ∧
    occLower (1-79969/100000) > (161/1000)^2/2 + remainder ∧
    occLower (1-5994/10000) > (442/1000)^2/2 + remainder := by
  norm_num [occLower, pLo, pHi, remainder]

end Bgs.ReturnVoidRounding

#print axioms Bgs.ReturnVoidRounding.chordRows
