import Std

/-! Denominator-cleared finite endpoint and weighted-graph constants only. Neither
    the infinitely many primes formula nor the Hilbert-space moment theorem is
    inferred by these finite numerical identities. -/
set_option autoImplicit false
namespace Bgs.NativeBlochMomentGuard

theorem literal_error_limit :
  117 * (10^24 : Nat)^2 * (10^24+1) * 10^8 < 200 * 10^80 := by decide

theorem fourth_error_limit :
  (10^8+2 : Nat)^4 * 10^7 < (10^7+1)* (10^8)^4 ∧
  (10^7-1 : Nat) * (10^8)^4 < (10^8-2)^4 * 10^7 := by decide

def native4 (v : Nat × Nat) (N : Nat) : Nat × Nat :=
  ((3*v.1+2*v.2)%N,(4*v.1+3*v.2)%N)

def stepPow (N : Nat) : Nat → Nat × Nat → Nat × Nat
  | 0,v => v
  | n+1,v => native4 (stepPow N n v) N

def bareFixed (N m : Nat) : Nat :=
  ((List.range N).flatMap (fun x => (List.range N).map (fun y => (x,y)))).countP
    (fun v => stepPow N m v == v)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 6000000 in
theorem finite_adjacent :
  bareFixed 3 3 = 1 ∧ bareFixed 3 4 = 9 ∧
  bareFixed 5 5 = 1 ∧ bareFixed 5 6 = 25 ∧
  bareFixed 7 7 = 1 ∧ bareFixed 7 6 = 49 := by decide

#print axioms literal_error_limit
#print axioms fourth_error_limit
#print axioms finite_adjacent
end Bgs.NativeBlochMomentGuard
