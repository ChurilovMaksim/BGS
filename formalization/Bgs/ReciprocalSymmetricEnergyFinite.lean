import Lean

/-! Scoped rational algebra behind the reciprocal-edge tail, energy and
transport bounds. The Fourier/Hardy/Genocchi–Hermite identities, probability,
and exact native asymptotics are not formalized by these finite kernels. -/
namespace Bgs.ReciprocalSymmetricEnergyFinite

/-- The nonnegative adjacent-product budget places the diagonal edge-square
sum between one quarter and one half of the total derivative square sum. -/
theorem edgeSquareBudget (S T Z : Rat) (h0 : 0 ≤ T) (h1 : T ≤ S)
    (hZ : Z=2*(S+T)) : 2*S ≤ Z ∧ Z ≤ 4*S := by grind

/-- The exact diagonal remainder in the b^2 reversible coupling. -/
theorem squareCouplingRow (l r : Rat) :
    l*l+r*r+2*l*r=(l+r)*(l+r) := by grind

/-- Cross-multiplied frequency tail: the shift average bound implies
R times the desired high-frequency energy is at most twice Z. -/
theorem highFrequencyTail (R E S Z : Rat) (h : R*E ≤ 4*S)
    (hs : 2*S ≤ Z) : R*E ≤ 2*Z := by grind

/-- The high-pass threshold R=N/2 makes the complete unfolded edge energy
at most four times the normalized derivative-square budget. -/
theorem fullUnfoldedEnergy (N E Z : Rat) (h : (N/2)*E ≤ 2*Z) :
    N*E ≤ 4*Z := by grind

/-- The two-orientation jump mass of the square-edge coupling. -/
theorem halfJump (S Z : Rat) (hN : Z=1) (h : Z ≤ 4*S) :
    (1:Rat)/2 ≤ 2*S := by grind

/-- Doubling the one-sided unfolded edge budget. -/
theorem meanDisplacement (G : Rat) (h : G ≤ 4) : 2*G ≤ 8 := by grind

/-- Cross-multiplying the rational Hardy diagonal denominator gap. This is
only the coefficient identity used in the sharpness check. -/
theorem coefficientCancellation (p u : Rat) (h : p-u*p=0) :
    (1-u)*p=0 := by grind

/-- The two-orientation square-root displacement budget follows from the
nonnegative Cauchy bound once the two squared budgets are bounded. -/
theorem squareRootDisplacement (T : Rat) (_h0 : 0 ≤ T) (h1 : T*T ≤ 4) :
    2*T ≤ 4 := by
  by_cases h : T ≤ 2
  · grind
  · have h2 : (2:Rat) < T := by grind
    have h3 : 0 < (T-2)*(T+2) := Rat.mul_pos (by grind) (by grind)
    grind

end Bgs.ReciprocalSymmetricEnergyFinite
