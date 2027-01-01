import Std
/-! bb7a85f5: exact finite normalization and exponent gates; not a formalization of the packet trace theorem. -/
namespace BGS.AnnularAnchor
theorem endpointExcess (a b d : Int) : (d-2*a)+(d-2*b)= -2*(a+b-d) := by omega
theorem trueChronology (t j a : Int) :
 (t-j-a)+(j-a)+a+a=t := by omega
theorem twoOverhangsBound (a b x d : Int) (h₁ : a≥155) (h₂ : b≥155)
 (hx : x=a+b-d) : x+d≥310 := by omega
theorem fitsOnePeriod (a b x d : Int) (h₁ : a≥155) (h₂ : b≥155)
 (hx : x=a+b-d) (hl : x≤101) : a≤d ∧ b≤d := by omega
/-- Rates are in units of 1/10000; x and d use 1/100 units. -/
theorem normRatePair (x d : Int) (he : x+d≥310) (hx : x≥0) :
 100*x+98*d-20000≥10380 := by omega
theorem approxRatePair (x d : Int) (he : x+d≥310) (hx : x≥0) :
 100*x+33*d≥10230 := by omega
theorem areaRatePair (x : Int) (hx : x≥0) : 100*x+10980≥10980 := by omega
theorem prefactorMargin (q : Int) (h:q≥10230) : q-40>10100 := by omega
theorem truePositiveLargeExcess (e : Int) (h:e≥10100): e-20≥10080 := by omega
theorem stableAxisOrientation (s t j a : Int) : (s+j-a)+(t-j-a)+2*a=s+t := by omega
theorem oddKernelCoversAllDates (a b k : Int) :
 (a+k)-(b+k)=a-b := by omega
#print axioms endpointExcess
#print axioms trueChronology
#print axioms twoOverhangsBound
#print axioms fitsOnePeriod
#print axioms normRatePair
#print axioms approxRatePair
#print axioms areaRatePair
#print axioms prefactorMargin
#print axioms truePositiveLargeExcess
#print axioms stableAxisOrientation
#print axioms oddKernelCoversAllDates
end BGS.AnnularAnchor
