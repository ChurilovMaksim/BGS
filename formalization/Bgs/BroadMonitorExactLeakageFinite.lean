import Std
/-! Exact finite arithmetic guards for two-source coherent leakage.
The survivor rank transfer and all-level analytic proof are in the mathematical text. -/
namespace BroadMonitorExactLeakage
set_option maxHeartbeats 0
set_option maxRecDepth 20000

abbrev V := Int × Int

def c (v : V) : V := (3*v.1+2*v.2,4*v.1+3*v.2)
def ci (v : V) : V := (3*v.1-2*v.2,-4*v.1+3*v.2)
def iter (f : V → V) : Nat → V → V
  | 0,v => v
  | n+1,v => f (iter f n v)

def ing (R : Nat) (v : V) : Bool :=
  if v.1.natAbs ≤ R then v.2.natAbs^2 ≤ 2*(R-v.1.natAbs)^2 else false

def box32 : List V :=
  (List.range 65).flatMap (fun x =>
    (List.range 65).map (fun y => (Int.ofNat x-32,Int.ofNat y-32)))

def nonzero16 : List V := box32.filter (fun v => ing 16 v && v != (0,0))

def hasExit (f : V → V) (R H : Nat) (v : V) : Bool :=
  (List.range H).any (fun j => !(ing R (iter f (j+1) v)))

theorem exactRepresentativeExits :
    nonzero16.all (fun v => hasExit c 16 4 v && hasExit ci 16 4 v) = true := by
  decide

theorem noWrapAndExitGuard :
    (128*16^2 : Nat)<1681^2 ∧ (5^4 : Nat)>2*16^2 := by decide

theorem actualCarrierSmallBox :
    ing 16 (9,0)=true ∧ ing 16 (c (9,0))=false ∧ ing 16 (ci (9,0))=false := by
  decide

theorem exactTwoStepCarrierLargeBox :
    ing 100 (9,0)=true ∧ ing 100 (c (9,0))=true ∧ ing 100 (ci (9,0))=true ∧
    ing 100 (iter c 2 (9,0))=false ∧ ing 100 (iter ci 2 (9,0))=false := by
  decide

theorem carrierNormClass :
    (2*(9:Nat)^2)%41=39 ∧ Nat.gcd 324 41=1 := by decide

theorem intervalTiming (H b f : Nat) (hb : b≤H) (hf : f≤H) :
    H-b≤H ∧ H+f≤2*H+1 ∧ H+1-b≤H+1 ∧ H+1+f≤2*H+1 := by
  omega

theorem actualPhysicalMaskIntegerWitness :
    128*(1024*41^50 : Nat)^2 < (41^50)^2*(10^80)^2 ∧
    9*(10^80 : Nat) ≤ 1024*41^50 := by decide

#print axioms exactRepresentativeExits
#print axioms noWrapAndExitGuard
#print axioms actualCarrierSmallBox
#print axioms exactTwoStepCarrierLargeBox
#print axioms carrierNormClass
#print axioms intervalTiming
#print axioms actualPhysicalMaskIntegerWitness
end BroadMonitorExactLeakage
