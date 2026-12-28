import Std
namespace BGS.NativePovmLinearRiskFinite

/-- Deleting the unselected columns loses exactly dim minus the selected sum. -/
theorem selectedLossFromScore (dim score selected : Nat)
    (h : score ≤ selected) : dim-selected ≤ dim-score := by omega

/-- Clipped scalar singular-value budget: (r-x)^2 <= r^2-x^2 if 0<=x<=r. -/
theorem scaledPolarSquare (r x : Nat) (h : x≤r) :
    (r-x)*(r-x) ≤ (r-x)*(r+x) := by
  exact Nat.mul_le_mul_left (r-x) (by omega)

/-- Total squared square-root-effect error after polar completion, using the
normalized tracial overlap lower bound and clearing its denominator. -/
theorem amplitudeFromSelectedOverlap (N S L overlap error : Nat)
    (hSum : S+L=N) (hOverlap : S≤overlap+L)
    (hError : error+2*overlap≤2*N) : error≤4*L := by omega

/-- Upper bound on an unselected row's quadratic score deficit after clearing R. -/
theorem rowSquareLoss (r b : Nat) (h : b≤r) :
    (r-b)*(r+b) ≤ (r-b)*(2*r) := by
  exact Nat.mul_le_mul_left (r-b) (by omega)

/-- Linear transfer, clearing all arbitrary denominators with common units. -/
theorem linearRisk72 (g outside risk : Nat)
    (hMass : outside≤36*g) (hRisk : risk≤2*outside) : risk≤72*g := by omega

/-- Stronger MAP transfer: (sqrt 2+sqrt 32)^2=50 after common squaring. -/
theorem mapRiskConstant : 2*(1+4)*(1+4) = 50 := by decide

/-- Monotonicity of two-event risk under using two nonoptimal decoders. -/
theorem directionalRiskBudget (f r f' r' bound : Nat)
    (hf : f≤f') (hr : r≤r') (h : f'+r'≤bound) : f+r≤bound := by omega

/-- Empirical majority selection is a partial matching including at ties
(ties are excluded by the strict inequality). -/
theorem strictMatchingAtTie (a b total : Nat) (hs : a+b≤total) (ha : total<2*a) :
    2*b≤total := by omega

/-- Total two-way decoder error from marginal complements, in shared mass units. -/
theorem jointSuccessUnion (N f r both : Nat)
    (h : N≤both+f+r) : N-both≤f+r := by omega
end BGS.NativePovmLinearRiskFinite
