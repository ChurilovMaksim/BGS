import Mathlib.Tactic

/-! Exact coefficient-form Bezout certificates modulo 101 for the
two degree-16 residual critical polynomials of TRACE-1406. The
companion mathematical proof identifies these polynomials and
deduces nondegeneracy. This file certifies only the finite
modular identities. -/
namespace Bgs.LegacyCriticalSquarefree

def coefficient : List Nat → Nat → Nat
  | [], _ => 0
  | a :: _, 0 => a
  | _ :: as, k + 1 => coefficient as k

def derivative (p : List Nat) : List Nat :=
  (List.range (p.length - 1)).map (fun k => (k+1)*coefficient p (k+1))

def convolution (p q : List Nat) (k : Nat) : Nat :=
  (List.range (k+1)).foldl
    (fun a j => (a+coefficient p j * coefficient q (k-j)) % 101) 0

def bezoutCheck (p u v : List Nat) : Bool :=
  (List.range (p.length + max u.length v.length)).all
    (fun k => ((convolution p u k + convolution (derivative p) v k) % 101)
      == (if k=0 then 1 else 0))

def cMinus : List Nat :=
  [100,46,2,100,25,100,25,78,100,78,82,56,82,56,4,72,1]
def uMinus : List Nat := [12,72,67,89,20,83,54,67,52,35,97,41,8,56,46]
def vMinus : List Nat := [42,43,97,2,25,63,89,41,98,58,64,43,81,76,53,35]
def cPlus : List Nat :=
  [100,3,52,50,75,50,75,28,13,28,31,6,31,6,54,29,1]
def uPlus : List Nat := [52,65,50,76,57,55,7,23,34,85,58,15,63,65,23]
def vPlus : List Nat := [85,53,33,30,69,82,59,83,75,31,79,83,23,72,75,68]

set_option maxRecDepth 30000 in
set_option maxHeartbeats 0 in
theorem minus_bezout : bezoutCheck cMinus uMinus vMinus = true := by decide

set_option maxRecDepth 30000 in
set_option maxHeartbeats 0 in
theorem plus_bezout : bezoutCheck cPlus uPlus vPlus = true := by decide

def valueAtOne (p : List Nat) : Nat := p.foldl (fun s a => (s+a)%101) 0
def valueAtMinusOne (p : List Nat) : Nat :=
  (List.range p.length).foldl
    (fun s k => (s + (if k%2=0 then coefficient p k else 100*coefficient p k))%101) 0

theorem excluded_endpoints :
    valueAtOne cPlus = 26 ∧ valueAtMinusOne cPlus = 30 ∧
    valueAtOne cMinus = 98 ∧ valueAtMinusOne cMinus = 37 := by decide

end Bgs.LegacyCriticalSquarefree
#print axioms Bgs.LegacyCriticalSquarefree.minus_bezout
#print axioms Bgs.LegacyCriticalSquarefree.plus_bezout
#print axioms Bgs.LegacyCriticalSquarefree.excluded_endpoints
