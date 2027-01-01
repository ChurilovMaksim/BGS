import Std
/-! Bounded kernels only; no claimed formal point-process, Hardy, or limiting theorem. -/
namespace CompressionBroadband
theorem darkMultiplicity (N strict dark : Int) (h : strict+dark=N-1) :
  strict+1+dark=N := by omega
theorem positiveCorrection (total exterior correction : Int)
    (h:total=exterior+correction) (k:0≤correction) : exterior≤total := by omega
theorem intervalPhasePenalty (c : Int) : (c+1)*(c+1)≥0 := by
  by_cases h:0≤c+1
  · exact Int.mul_nonneg h h
  · have hn:c+1≤0:=by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
theorem coherenceFraction : (1:Rat)-1/16=15/16 := by decide +kernel
theorem sevenTenthsCut : ((7:Rat)/10)^2*(1-2*(7/10)/3)>1/4 := by decide +kernel
theorem halfCut : (2:Rat)/3 > 10/16 := by decide +kernel
theorem chargeJetRange (k l j : Nat) (h:l+j≤k) : l≤k-j := by omega
theorem phaseSelect (k l : Nat) (h:l<k) : 0<k-l := by omega
theorem proofProbe : 0<(1:Rat)/8 ∧ (1:Rat)/8+1<2 := by decide +kernel
theorem duplicatedColdMultiplicity : (41:Nat)>1 := by decide
#print axioms darkMultiplicity
#print axioms positiveCorrection
#print axioms intervalPhasePenalty
#print axioms coherenceFraction
#print axioms sevenTenthsCut
#print axioms halfCut
#print axioms chargeJetRange
#print axioms phaseSelect
#print axioms proofProbe
#print axioms duplicatedColdMultiplicity
end CompressionBroadband
