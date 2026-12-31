import Lean

/-! Finite algebra of the actual native 41-tower Hermite-eight escape guard.
We check the exact eighth Gaussian polynomial, four positive-root brackets,
physical endpoint integer scales, and dimension/count implication. No Lean
claim for analytic Rouché, infinite sums, the unitary barrier, or BGS. -/
namespace Bgs.NativeInverseHermiteEightEscapeFinite

def hermite8 (x : Rat) : Rat := x^8-28*x^6+210*x^4-420*x^2+105

def gaussianMoment (x : Rat) : Nat → Rat
 | 0 => 1
 | 1 => x
 | n+2 => x*gaussianMoment x (n+1)+((n+1 : Nat):Rat)*gaussianMoment x n

theorem eighthMoment (x : Rat) : gaussianMoment x 8=x^8+28*x^6+210*x^4+420*x^2+105 := by
 simp only [gaussianMoment]; grind

theorem signedEighth (x : Rat) : hermite8 (-x)=hermite8 x := by unfold hermite8; grind

theorem fourBrackets :
 (hermite8 (52/100)*hermite8 (56/100)<0) ∧
 (hermite8 (162/100)*hermite8 (166/100)<0) ∧
 (hermite8 (278/100)*hermite8 (282/100)<0) ∧
 (hermite8 (413/100)*hermite8 (417/100)<0) := by decide +kernel

theorem factorComparison (x y : Rat) : (1-x)^2+y^2=1+(-2*x+x^2+y^2) := by grind

theorem centeredTail (k : Rat) (h : 14 ≤ k) : 1+1/(k+8) ≤ 23/22 := by
 have hk : 0 < k+8 := by grind
 have hp : 0 ≤ (k-14)/(k+8) := by
  have hn : 0 ≤ k-14 := by grind
  have hi' : 0 < (k+8)⁻¹ := Rat.inv_pos.mpr hk
  have hi : 0 ≤ (k+8)⁻¹ := by grind
  have h' := Lean.Grind.OrderedRing.mul_nonneg hn hi
  grind
 have eq : 23/22-(1+1/(k+8))=(k-14)/(22*(k+8)) := by grind
 have eq' : (k-14)/(22*(k+8))=((k-14)/(k+8))/22 := by grind
 grind

theorem trueTowerGuards :
 (41:Nat)^93*100000000000000 < 9750*10^160 ∧
 (41:Nat)^90*10^18 < 1420*10^160 ∧
 (41:Nat)^46*1151*10000000 < 3*6283*10^80 := by decide +kernel

theorem coarseLoss (mass : Rat) (good : Rat) (hg : 40/41-4/1000-56/1000-61/1000 < good)
 (hm : (20/41)*good ≤ mass) : 415/1000 < mass := by grind

theorem throughThirty (mass : Rat) (good : Rat) (hg : 40/41-4/1000-56/1000-1/1000 < good)
 (hm : (20/41)*good ≤ mass) : 443/1000 < mass := by grind

theorem earlyToothMass : (4:Rat)*(5/41)*(40/41)=800/1681 := by decide +kernel

theorem disjointAfterGauge : 2*(100001:Rat)/40000+2/2000 < 41/5 := by decide +kernel

theorem projectedFluxGuards :
 (2*(314159:Rat)/100000*(16/41))^2*(1-1/40000)>(245/100)^2 ∧
 (2*(314159:Rat)/100000*(800/1681))^2*(1-1/40000)>(299/100)^2 ∧
 (2*(314159:Rat)/100000*(443/1000))^2*(1-1/40000)>(278/100)^2 ∧
 (2*(314159:Rat)/100000*(415/1000))^2*(1-1/40000)>(260/100)^2 := by decide +kernel

end Bgs.NativeInverseHermiteEightEscapeFinite
