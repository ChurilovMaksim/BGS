import Lean

/-! Exact modular uniqueness and growth arithmetic behind the angular extreme measure. -/
namespace Bgs.ExtremeMeasure
theorem twoShiftsDifference (w j t a b q : Int) (h1 : w+j=a*q) (h2 : w+t=b*q) :
    j-t=(a-b)*q := by rw [Int.sub_mul];omega
theorem smallMultiple (z q v : Int) (hq : 0<q) (hlo : -q<v) (hhi : v<q) (h : z*q=v) :
    v=0 := by
  have hn : 0≤q := by omega
  by_cases hp : z>0
  · have hh := Int.mul_le_mul_of_nonneg_right (show (1:Int)≤z by omega) hn
    rw [Int.one_mul] at hh
    omega
  · by_cases hm : z<0
    · have hh := Int.mul_le_mul_of_nonneg_right (show z≤(-1:Int) by omega) hn
      rw [Int.neg_one_mul] at hh
      omega
    · have hz : z=0 := by omega
      simp [hz] at h
      omega
theorem uniqueSpike (w j t a b q R : Int) (h1 : w+j=a*q) (h2 : w+t=b*q)
    (hj : -R≤j ∧ j≤R) (ht : -R≤t ∧ t≤R) (hw : 2*R<q) : j=t := by
  have hv := twoShiftsDifference _ _ _ _ _ _ h1 h2
  have hz := smallMultiple (a-b) q (j-t) (by omega) (by omega) (by omega) hv.symm
  omega
theorem valuationMassNumerator (z : Nat) : 41*z-z=40*z := by omega
theorem radialShift (h b : Int) : 2*(1+(h+b))-2*h=2*(1+b) := by omega
theorem exactMatveevCoefficient : (2^32:Nat)*4*8*2*2<1000000000000 := by decide
theorem powerDiscrepancyExponent : 10*(2*((1000000000000:Nat)+2))<100000000000000 := by decide
theorem ratioMeasuredCell (a b R : Nat) (h : a+b≤R) : a≤R ∧ b≤R := by omega
#print axioms twoShiftsDifference
#print axioms smallMultiple
#print axioms uniqueSpike
#print axioms valuationMassNumerator
#print axioms radialShift
#print axioms exactMatveevCoefficient
#print axioms powerDiscrepancyExponent
#print axioms ratioMeasuredCell
end Bgs.ExtremeMeasure
