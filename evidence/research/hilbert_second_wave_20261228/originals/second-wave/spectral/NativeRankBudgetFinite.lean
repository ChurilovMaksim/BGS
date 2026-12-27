import Lean

/-! Exact rational kernel for the literal N=41^33 rank-budget obstruction.
The spectral interlacing, common-seam transport and DPP determinant estimates
are mathematical proofs/registered hypotheses of the companion statement. -/
namespace Bgs.NativeRankBudgetFinite

theorem badCut (r s b x x0 : Rat) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (hx : 0 ≤ x) (h0 : 0 < x0) (hdom : s ≤ r*x0)
    (hbad : r*x*x ≤ s*x+b) (hcut : s*x0+b < r*x0*x0) : x < x0 := by
  by_cases h : x < x0
  · exact h
  have hdiff : 0 ≤ x-x0 := by grind
  have hlin : 0 ≤ r*(x+x0)-s := by
    have := Rat.mul_nonneg hr hx
    grind
  have := Rat.mul_nonneg hdiff hlin
  grind

def goodLower (r b x h : Rat) : Rat := (b-2*r)*(5/41-x*x/h)
def tauSigma : Rat := 233/1000
def tauB : Rat := 807/50000

theorem rank0 : tauSigma*(3055/10000)+tauB < (936/1000)*(3055/10000)^2 ∧
    1351/10000 < goodLower (936/1000) (3667/1000) (3055/10000) 2 := by
  unfold tauSigma tauB goodLower
  grind

theorem rank1 : tauSigma*(3265/10000)+tauB < (866/1000)*(3265/10000)^2 ∧
    905/10000 < goodLower (866/1000) (3051/1000) (3265/10000) 2 := by
  unfold tauSigma tauB goodLower
  grind

theorem rank2 : tauSigma*(356/1000)+tauB < (783/1000)*(356/1000)^2 ∧
    495/10000 < goodLower (783/1000) (2412/1000) (356/1000) 2 := by
  unfold tauSigma tauB goodLower
  grind

theorem rank3 : tauSigma*(298/1000)+tauB < (964/1000)*(298/1000)^2 ∧
    1417/100000 < goodLower (964/1000) (2356/1000) (298/1000) 1 := by
  unfold tauSigma tauB goodLower
  grind

/-- Rational lower constants after the log(2)>0.69 and log(1+t)≤t estimates. -/
theorem entropyLower : (28/100:Rat) < (1351/10000)*4*(69/100)-15*(575/100000)
    ∧ (16/100:Rat) < (905/10000)*4*(69/100)-15*(593/100000)
    ∧ (6/100:Rat) < (495/10000)*3*(69/100)-7*(570/100000)
    ∧ (1/100:Rat) < (1417/100000)*2*(69/100)-3*(317/100000) := by
  grind

#print axioms badCut
#print axioms rank0
#print axioms rank1
#print axioms rank2
#print axioms rank3
#print axioms entropyLower
end Bgs.NativeRankBudgetFinite
