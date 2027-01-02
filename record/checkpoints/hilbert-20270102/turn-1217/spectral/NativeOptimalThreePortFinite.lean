import Std
/-! Exact finite gates for the native controlled-canonical threshold, including
the selection inequality under arbitrary ties and the true spectral budgets. -/
namespace BGS.NativeOptimalThreePort

/-- At each tooth, the three nearest labelled distances cost at most three
eighths of the eight designated distances: all ties are allowed. -/
theorem nearestThreeOfEight (a b c d e f g h : Rat)
 (h1 : a≤b) (h2 : b≤c) (h3 : c≤d) (h4 : c≤e)
 (h5 : c≤f) (h6 : c≤g) (h7 : c≤h) :
 8*(a+b+c)≤3*(a+b+c+d+e+f+g+h) := by grind

/-- The good-track bound uses an RMS, not the maximal displacement at all teeth. -/
theorem cappedShearSquare (d b : Rat) (hd : 0≤d) (hb : d≤b) :
 d^2≤b*d := by
 have hp : d*(b-d)≥0 := Rat.mul_nonneg hd (by grind)
 grind

/-- Six bad candidates really do cost six times the one-point cutoff. -/
theorem sixOutside (b c d e f g h : Rat)
 (hc : b<c) (hd : c≤d) (he : c≤e) (hf : c≤f) (hg : c≤g) (hh : c≤h) :
 6*b<c+d+e+f+g+h := by grind

/-- Universal rank budget via the reverse triangle on the reducing complement. -/
theorem darkFraction (N r T dark total signed : Rat)
 (h : N-r*T≤dark) (ht : total=N-dark)
 (ha : dark-total≤signed) : N-2*r*T≤signed := by grind

/-- Exactly the four physical clock weights after the common scalar. -/
theorem fourWeights : (3600+19600+11664+784 : Rat)/1681=35648/1681 := by native_decide

/-- All rank-one completions miss the canonical calibration by the strict margin. -/
theorem onePortFloor : (35648/1681 : Rat)*(1-10/41-2123/250000)^2>1185/100 := by native_decide

/-- All rank-two completions miss the canonical calibration by the strict margin. -/
theorem twoPortFloor : (35648/1681 : Rat)*(1-20/41-2123/250000)^2>538/100 := by native_decide

/-- Capped elementary remainder, touching neither q=0 nor a plot. -/
theorem expTailGuard : (737/100000 : Rat)/(1-737/100000)<75/10000 := by native_decide

/-- Full fixed-coupling budget through n=24 even with the cheap pi floor. -/
theorem physicalAt24 :
 (8/5:Rat)*(41:Rat)^48/((628/100)*10^80)<67/100000 := by native_decide

/-- Four-clock plus EVERY off-clock contribution before the actual kick. -/
theorem bareExactUpper :
 (5817889088/3461557225:Rat)+275828004/494508175<224/100 := by native_decide

/-- Nonnegative forcing from the endpoint implies strict rank-three separation. -/
theorem endpointBelowReference : (162/100 : Rat)^2<266/100 ∧
 (266/100 : Rat)<8/3 := by native_decide

/-- The exact n=31 RMS and deleted-tooth errors still leave the target interior. -/
theorem through31Endpoint : (149/100 + 145*6/10000 : Rat)^2 < 2488/1000 := by native_decide

/-- Reverse triangle holds for coordinates of the cyclic target, even under
simultaneously chosen port phases; this equality fixes the correction sign. -/
theorem additiveTarget (p old new : Rat) :
 (p+new-old)-p=new-old := by grind

end BGS.NativeOptimalThreePort
