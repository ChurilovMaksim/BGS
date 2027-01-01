import Std
/-! Full integer verification of the **printed** directed final decimal bounds for the 26-mode product. -/
namespace DarkChannelDirected
def p (j:Nat) : Rat := (3*j+7 : Nat)/(4:Rat)^(j+2)
def tailMass : Rat := (3*26+8:Nat)/(12*(4:Rat)^26)
def prod : Rat := (List.range 26).foldl (fun x j => x*(1-p j)) 1
set_option maxHeartbeats 12000000 in
theorem directedLower : (5594140483807905:Rat)/10000000000000000 ≤ 1-prod := by decide +kernel
set_option maxHeartbeats 12000000 in
theorem directedUpper : 1-prod*(1-tailMass) ≤ (5594140483807913:Rat)/10000000000000000 := by decide +kernel
set_option maxHeartbeats 12000000 in
theorem nearestUpperWasNotOutward :
  (5594140483807912:Rat)/10000000000000000 < 1-prod*(1-tailMass) := by decide +kernel
#print axioms directedLower
#print axioms directedUpper
#print axioms nearestUpperWasNotOutward
end DarkChannelDirected
