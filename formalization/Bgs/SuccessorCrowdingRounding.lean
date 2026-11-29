import Mathlib.Tactic.NormNum

/-! Exact rational final bounds, not the spectral or determinantal arguments. -/
namespace Bgs.SuccessorCrowdingRounding

def piLo : ℚ := 3141592 / 10^6
def piHi : ℚ := 3141593 / 10^6

def f4Lower (p : ℚ) : ℚ :=
  24*piLo^4*p^5/120 - 120*piHi^6*p^7/5040 +
  504*piLo^8*p^9/362880 - 2040*piHi^10*p^11/39916800

def rhs (d b k : ℚ) : ℚ := b/k*(d^4 + 1/10^12)

theorem successorRows :
    f4Lower ((1-101/1000)/10) > rhs (18329/10^5) 1 10 ∧
    f4Lower (2*(1-101/1000)/20) > rhs (18329/10^5) 2 20 ∧
    f4Lower ((1-402/1000)/6) > rhs (18329/10^5) 1 6 ∧
    f4Lower ((1-248/1000)/8) > rhs (18329/10^5) 1 8 := by
  norm_num [f4Lower, rhs, piLo, piHi]

theorem voidRows :
    f4Lower (1428/10^4) > rhs (18329/10^5) 1 1 ∧
    f4Lower (31471/10^5) > rhs (48099/10^5) 1 1 := by
  norm_num [f4Lower, rhs, piLo, piHi]

def haarDen (k : ℕ) : ℕ :=
  let f := (List.range k).foldl (fun a j => a*(j+1)) 1
  let d := (List.range k).foldl (fun a j => a*(2*j+3)) 1
  let c := (List.range k).foldl
    (fun a i => (List.range k).foldl (fun z j => z*(i+j+3)) a) 1
  f^2 * d * c

set_option maxRecDepth 4000 in
set_option maxHeartbeats 3000000 in
theorem haarTen :
    3141593^110 * 10^73 < (10^6)^110 * haarDen 10 := by
  decide

set_option exponentiation.threshold 500 in
set_option maxRecDepth 4000 in
set_option maxHeartbeats 3000000 in
theorem haarTwenty :
    2^440 * 3141593^420 * 10^242 < (10^6)^420 * haarDen 20 := by
  decide

end Bgs.SuccessorCrowdingRounding

#print axioms Bgs.SuccessorCrowdingRounding.successorRows
#print axioms Bgs.SuccessorCrowdingRounding.voidRows

#print axioms Bgs.SuccessorCrowdingRounding.haarTen
#print axioms Bgs.SuccessorCrowdingRounding.haarTwenty
