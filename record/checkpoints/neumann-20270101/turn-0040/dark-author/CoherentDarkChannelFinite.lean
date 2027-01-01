import Std
/-! Exact bounded two-output dark-event and projection-dimension kernel obligations, not a proof of the reference theorem. -/
namespace CoherentDarkChannel
def prob (j : Nat) : Rat := (3*j+7 : Nat)/(4:Rat)^(j+2)
def tailMass (j : Nat) : Rat := (3*j+8 : Nat)/(12*(4:Rat)^j)
def prod (k : Nat) : Rat := (List.range k).foldl (fun x j => x*(1-prob j)) 1
theorem modeZero : prob 0=7/16 := by decide +kernel
theorem modeOne : prob 1=5/32 := by decide +kernel
theorem tailMean : tailMass 0=2/3 := by decide +kernel
theorem telescopingAt26 : tailMass 26-tailMass 27=prob 26 := by decide +kernel
set_option maxHeartbeats 12000000 in
theorem rigorousDecimalLower : (5594140483807:Rat)/10000000000000 < 1-prod 26 := by decide +kernel
set_option maxHeartbeats 12000000 in
theorem rigorousDecimalUpper : 1-prod 26*(1-tailMass 26)<(5594140483809:Rat)/10000000000000 := by decide +kernel
theorem rankEliminate (n p : Nat) : n+p-n=p := by omega
theorem extraMonitored (m p : Nat) (h:p<m) : 0<2*(m-p) := by omega
theorem netExponent (m p:Nat) (h:p≤m) : 2*(m-p+1)-2=2*(m-p) := by omega
theorem referenceDarkNotHole : (5594:Rat)/10000>1/2 ∧ (4406:Rat)/10000<1/2 := by decide +kernel
#print axioms modeZero
#print axioms modeOne
#print axioms tailMean
#print axioms telescopingAt26
#print axioms rigorousDecimalLower
#print axioms rigorousDecimalUpper
#print axioms rankEliminate
#print axioms extraMonitored
#print axioms netExponent
#print axioms referenceDarkNotHole
end CoherentDarkChannel
