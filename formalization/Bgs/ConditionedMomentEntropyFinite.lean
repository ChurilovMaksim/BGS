import Std
/-! Constituent finite arithmetic for the conditioned moment entropy envelope.
Analytic Stirling, L^p monotonicity and Schensted theorem are separate. -/
namespace Bgs.ConditionedMomentEntropyFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def fact : Nat → Nat | 0 => 1 | n+1 => (n+1)*fact n

def insertEvery (a : Nat) : List Nat → List (List Nat)
 | [] => [[a]]
 | b::bs => (a::b::bs)::(insertEvery a bs).map (fun c => b::c)
def perms : Nat → List (List Nat)
 | 0 => [[]]
 | n+1 => (perms n).flatMap (insertEvery n)
def sublists : List Nat → List (List Nat)
 | [] => [[]]
 | a::as => let x := sublists as; x ++ x.map (fun b => a::b)
def descending : List Nat → Bool
 | [] => true
 | [_] => true
 | a::b::bs => a>b && descending (b::bs)
def hasLDS (n : Nat) (xs : List Nat) : Bool :=
 (sublists xs).any (fun b => b.length ≥ n && descending b)
def haarCount (n r : Nat) : Nat := ((perms r).filter (fun xs => !(hasLDS (n+1) xs))).length

theorem perm4_count : (perms 4).length=fact 4 := by decide
theorem haar2_degree4 : haarCount 2 4=14 := by decide
theorem haar3_degree4 : haarCount 3 4=23 := by decide
theorem haar4_degree4 : haarCount 4 4=24 := by decide
-- union bound at r=4,N=2: (24-14)/24 ≤ 4/6.
theorem union_small : (24-14)*6 ≤ 4*24 := by decide

def traceCat : Nat → Nat | 0=>2 | 1=>6 | n+2=>6*traceCat (n+1)-traceCat n

theorem first_deck_sizes : (List.range 5).map (fun m => traceCat (m+1)-2)=[4,32,196,1152,6724] := by decide
-- Integral w = 32*(1/4 - 4/16 +16/(3*64))=8/3, hence centered first moment 4.
theorem integral_weight_gate : (32*(48-48+16) : Nat)=8*64 := by decide
theorem weighted_center_gate : (3*8 : Nat)=4*2*3 := by decide
end Bgs.ConditionedMomentEntropyFinite
#print axioms Bgs.ConditionedMomentEntropyFinite.haar2_degree4
#print axioms Bgs.ConditionedMomentEntropyFinite.first_deck_sizes
#print axioms Bgs.ConditionedMomentEntropyFinite.integral_weight_gate
