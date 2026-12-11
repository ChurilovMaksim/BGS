namespace Bgs.NativeFirstMesh
/-- Pochhammer column budget times the sum over 8j sites per shell. -/
theorem hilbertSchmidtBudget : (3500:Nat)^2*48*21^4 < (2*10^7)^2 := by decide
/-- 20/21+(2*10^7)*10^(-10) < 24/25 throughout the stated small
physical-t interval; no restriction on Nt. -/
theorem literalUniformContraction :
    (20*(10:Nat)^10+2*10^7*21)*25 < 24*21*10^10 := by decide
/-- 7/8 is strictly beyond 4/5 and below the rational lower cutoff .88. -/
theorem widthStrictlyImproves : (4:Nat)*8 < 7*5 ∧ (7:Nat)*25<22*8 := by decide
/-- If H<2, an exponent margin 10^6|t| more than absorbs the 3000N|t|
contour cost when m>=N. -/
theorem marginBudget : (3000:Nat)*25*2 < 10^6 := by decide
end Bgs.NativeFirstMesh
#print axioms Bgs.NativeFirstMesh.hilbertSchmidtBudget
#print axioms Bgs.NativeFirstMesh.literalUniformContraction
#print axioms Bgs.NativeFirstMesh.widthStrictlyImproves
#print axioms Bgs.NativeFirstMesh.marginBudget
