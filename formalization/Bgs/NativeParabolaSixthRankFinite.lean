import Lean

/-! BGS-TRACE-2020: finite algebraic kernels for the common caustic,
exact integer rigidity and rank energy. The all-dimensional stationary
phase/energy bounds and asymptotic spectral readout are not formalized. -/
namespace Bgs.NativeParabolaSixthRankFinite

/-- Clearing the three unit denominators yields the same offset parabola
at every cubic depth; the normalized discriminant was multiplied first. -/
theorem nativeParabolaIdentity (a b k j x y : Int) :
    (a*b-k*(y-x))^2-4*a*b*k*(j-y) =
      (a*b)^2+2*a*b*k*(x+y)+k^2*(y-x)^2-4*a*b*k*j := by grind

theorem differenceOfSquaresFiber (d₁ d₂ : Int) :
    d₁^2-d₂^2=(d₁-d₂)*(d₁+d₂) := by grind

/-- Two congruent slopes force their area determinant to be a multiple of Q. -/
theorem areaMultiple (m₁ m₂ c Q z₁ z₂ : Int) :
    m₁*(c*m₂+Q*z₂)-m₂*(c*m₁+Q*z₁)=Q*(m₁*z₂-m₂*z₁) := by grind

/-- Apply to the absolute value of the determinant. -/
theorem vanishingSmallMultiple (a q k : Nat) (he : a=q*k) (hs : a<q) :
    a = 0 := by
  by_cases hk : k=0
  · simp [he,hk]
  · have h₁ : 1 ≤ k := by omega
    have := Nat.mul_le_mul_left q h₁
    omega

/-- On a square-root congruence progression the leading coefficient is
a B² and is not diluted by the lower terms. -/
theorem progressionSecondDifference (a b c d B z : Int) :
    (a*(d+B*(z+2))^2+b*(d+B*(z+2))+c)
    -2*(a*(d+B*(z+1))^2+b*(d+B*(z+1))+c)
    +(a*(d+B*z)^2+b*(d+B*z)+c)=2*a*B^2 := by grind

theorem sixthRankCharge (r edges cap : Nat) (hr : r ≤ edges) (hc : r^4 ≤ cap) :
    r^6 ≤ cap*(edges*edges) := by
  calc r^6 = r^4*(r*r) := by grind
       _ ≤ cap*(edges*edges) := Nat.mul_le_mul hc (Nat.mul_le_mul hr hr)

theorem higherThresholdExponent (k a : Rat) :
    4*a-2+(k-6)*(9/34)*(2*a-2/3) = ((9*k+14)*a-(3*k+16))/17 := by grind

/-- A witness d=2a gives an exact edge of the abstract adverse graph. -/
theorem structuralParabolaEdge (j a : Int) :
    let x := j-4*a^2-a
    let y := j-4*a^2+a
    2*j=x+y+2*(y-x)^2 := by dsimp; grind

def roots72 : List Nat := (List.range 72).filter (fun x => x*x%72==9)

theorem compositeCongruenceWitness :
    roots72.length=12 ∧ roots72.all (fun d => d%12==3 || d%12==9)=true := by decide

def offsetValues : List Int := (List.range 9).flatMap (fun (i : Nat) =>
  (List.range 5).map (fun (j : Nat) =>
    let x := Int.ofNat i-4
    let y := Int.ofNat j-2
    (x+y+2*(y-x)^2)%251))

def pairEnergy : Nat :=
  (offsetValues.map (fun v => (offsetValues.filter (· == v)).length)).sum

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem finiteEnergy : offsetValues.length=45 ∧ pairEnergy=69 := by decide

end Bgs.NativeParabolaSixthRankFinite
#print axioms Bgs.NativeParabolaSixthRankFinite.nativeParabolaIdentity
#print axioms Bgs.NativeParabolaSixthRankFinite.differenceOfSquaresFiber
#print axioms Bgs.NativeParabolaSixthRankFinite.areaMultiple
#print axioms Bgs.NativeParabolaSixthRankFinite.vanishingSmallMultiple
#print axioms Bgs.NativeParabolaSixthRankFinite.progressionSecondDifference
#print axioms Bgs.NativeParabolaSixthRankFinite.sixthRankCharge
#print axioms Bgs.NativeParabolaSixthRankFinite.higherThresholdExponent
#print axioms Bgs.NativeParabolaSixthRankFinite.structuralParabolaEdge
#print axioms Bgs.NativeParabolaSixthRankFinite.compositeCongruenceWitness
#print axioms Bgs.NativeParabolaSixthRankFinite.finiteEnergy
