import Std
namespace BGS.NativePostmeasurementUncertaintyFinite
/-- Each column before stochastic postprocessing upper-bounds every guessed
row's contribution. -/
theorem stochasticDecision (guessed best prob : Nat) (h : guessed ≤ best) :
    guessed*prob ≤ best*prob := Nat.mul_le_mul_right prob h

/-- Pointwise after clearing the conditional-mass denominator: sum of each
cell's square divided by its marginal is bounded by the mass of its row. -/
theorem cellSquare (entry row : Nat) (h : entry≤row) :
    entry*entry ≤ row*entry := Nat.mul_le_mul_right entry h

/-- Near-perfect coarsened success forces a low source POVM impurity. -/
theorem coarsePurity (total inner ss ts e : Nat) (h : 2*inner ≤ ss+ts)
    (ht : ts ≤ total) (he : total ≤ inner+e) : total ≤ ss+2*e := by omega

/-- Both directional collision sums lying above the same pivot in a short
interval implies distance at most the interval length. -/
theorem twoDirectional (left right pivot width : Int)
    (h1 : pivot≤left) (h2 : left≤pivot+width)
    (h3 : pivot≤right) (h4 : right≤pivot+width) :
    left-right≤width ∧ right-left≤width := by omega

/-- Spectral tail after selecting one eigenvector per label. -/
theorem eigenTail (mass purity top excess : Nat) (h : purity≤top+excess) :
    mass-top≤(mass-purity)+excess := by omega

/-- All oversized priors above 2/N have at most twice their excess mass
(in unit-trace numerator scale with target capacity k). -/
theorem giantPrior (a k : Nat) (h : 2*k≤a) : a ≤ 2*(a-k) := by omega

/-- Both trimmed directional sums are within an interval of width k+6*eta,
including cells discarded from either marginal. -/
theorem trimmedPivot (left right pivot k eta : Int)
    (h1 : pivot-2*eta≤left) (h2 : left≤pivot+k+4*eta)
    (h3 : pivot-2*eta≤right) (h4 : right≤pivot+k+4*eta) :
    left-right≤k+6*eta ∧ right-left≤k+6*eta := by omega

/-- Whitening and one event comparison contribute three copies of the trace error. -/
theorem mixedNontracial (k ref act er eta delta : Nat)
    (h : k≤ref+er) (h1 : ref≤2*act+2*delta) (h2 : er≤eta+delta) :
    k≤2*act+eta+3*delta := by omega

/-- For K equal-weight labels the excess above a 1/N capacity is the positive part
of (N-K)/N (both common denominators cleared). -/
theorem equalWeightExcess (K N : Nat) :
    K*(N-K)=K*N-K*K := Nat.mul_sub K N K
end BGS.NativePostmeasurementUncertaintyFinite
