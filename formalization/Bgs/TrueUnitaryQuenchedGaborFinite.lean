import Lean
/-! Exact finite algebra gates for true static Gabor noise, angular velocities, and
the real clustered comparator. Does not formalize spectral perturbation calculus,
Haar concentration, or the limiting statistic. -/
namespace Bgs.TrueUnitaryQuenchedGaborFinite
theorem twoShorePinching (a b c d : Int) :
   (a^2+b^2+b^2+d^2+2*c^2)-(a^2+d^2)=2*(b^2+c^2) := by grind
theorem complexMagnitudeCovariance (a b c d : Int) :
   (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem timeStaticVarianceThree (k0 k1 k2 : Rat) :
    (k0+k1+k2)+(k1+k0+k1)+(k2+k1+k0) = 3*k0+4*k1+2*k2 := by grind
-- For a q-periodic row three copies of all three cyclic phases remain;
-- pinching is not an average of independent Gaussian generators.
theorem recurrentPhaseFixt :
  ((List.range 12).map (fun i=> i%3)).count 0=4 ∧
  ((List.range 12).map (fun i=> i%3)).count 1=4 ∧
  ((List.range 12).map (fun i=> i%3)).count 2=4 := by decide
theorem clusteredTwoCellTies (p : Rat) :
    2*(p^2+(1-p)^2)-1=(2*p-1)^2 := by grind
theorem decomposeVectorVariance (a b c d : Rat) :
    (a+c)^2+(b+d)^2-(a^2+b^2)=2*(a*c+b*d)+(c^2+d^2) := by grind
-- If j≤n then the model recurrence 41^j is an exact divisor of N=41^n.
theorem exactTowerDiv (n j : Nat) (h:j≤n) : 41^j ∣ 41^n := by
  refine ⟨41^(n-j), ?_⟩
  have hp : n=j+(n-j) := by omega
  calc 41^n=41^(j+(n-j)) := congrArg (fun m:Nat => 41^m) hp
       _=41^j*41^(n-j) := Nat.pow_add _ _ _
theorem weightedCanonicalTentSubinterval : (4:Rat)*(1-4*(1/8))=2 := by grind
theorem twoGaussianCovVariance (a b : Rat) :
    3*a^2+2*a*b+3*b^2=(a+b)^2+2*(a^2+b^2) := by grind
#print axioms twoShorePinching
#print axioms complexMagnitudeCovariance
#print axioms timeStaticVarianceThree
#print axioms recurrentPhaseFixt
#print axioms clusteredTwoCellTies
#print axioms decomposeVectorVariance
#print axioms exactTowerDiv
#print axioms weightedCanonicalTentSubinterval
#print axioms twoGaussianCovVariance
end Bgs.TrueUnitaryQuenchedGaborFinite
