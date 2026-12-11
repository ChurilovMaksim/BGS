namespace Bgs.NativeThirdClockQuartets
/-- Integer count of the full spectrum of 66 formal third-clock sum frequencies. -/
theorem bounded_degree_counts : (66*67)/2=2211 ∧ (66*67*68)/6=50116 ∧
  2211-2201=10 ∧ 50116-49456=660 := by decide
/-- Every connected unordered quartet and its reverse each have rooted multiplicity 18². -/
theorem quartet_weight : (2*(2*3^2)^2:Nat)=648 ∧
  (10*648)*2401=405*196^2 ∧ 41725+405=42130 := by decide
/-- Three independent-walk radial moments, and the variance numerator. -/
theorem radial_counts : (64*9+4:Nat)=580 ∧
  (2*580^2-(64*81+16))*2401=41725*196^2 ∧
  (6*580^3-9*580*(64*81+16)+4*(64*729+64))*2401=364705*196^3 ∧
  41725-145^2=20700 := by decide
end Bgs.NativeThirdClockQuartets
#print axioms Bgs.NativeThirdClockQuartets.bounded_degree_counts
#print axioms Bgs.NativeThirdClockQuartets.quartet_weight
#print axioms Bgs.NativeThirdClockQuartets.radial_counts
