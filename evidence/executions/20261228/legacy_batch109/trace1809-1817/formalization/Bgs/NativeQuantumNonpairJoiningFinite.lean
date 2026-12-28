import Std
/-! Narrow exact finite arithmetic for actual quantum nonpair joining realization.
No claim to formalize the entropy, compact tower, semiclassical or weak limit proof. -/
namespace NativeQuantumNonpairJoining
set_option maxHeartbeats 0
set_option maxRecDepth 20000

abbrev Mat := Int × Int × Int × Int

def idM : Mat := (1,0,0,1)
def L : Mat := (3,-4,-2,3)
def Li : Mat := (3,4,2,3)
def mm (A B : Mat) : Mat :=
  (A.1*B.1+A.2.1*B.2.2.1,
   A.1*B.2.1+A.2.1*B.2.2.2,
   A.2.2.1*B.1+A.2.2.2*B.2.2.1,
   A.2.2.1*B.2.1+A.2.2.2*B.2.2.2)
def md (A B : Mat) : Mat :=
  (A.1-B.1,A.2.1-B.2.1,A.2.2.1-B.2.2.1,A.2.2.2-B.2.2.2)
def det (A : Mat) : Int := A.1*A.2.2.2-A.2.1*A.2.2.1
def it (A : Mat) : Nat → Mat
  | 0 => idM
  | n+1 => mm A (it A n)
def lp (j : Int) : Mat := if 0 ≤ j then it L j.toNat else it Li (-j).toNat

def dates : List Int := (List.range 15).map (fun n => Int.ofNat n-7)

theorem literalInverse : mm L Li = idM ∧ mm Li L = idM ∧ det L=1 := by decide

theorem signedPowerDetFinite : dates.all (fun a => det (lp a) == 1) = true := by decide

theorem distinctClockDifferenceFinite :
  dates.all (fun a => dates.all (fun b => ((det (md (lp a) (lp b)) == 0) == (a == b)))) = true := by decide

theorem signedTotalIdentity (A B C D x y t : Int) :
  A*x+B*(t-x)-C*y-D*(t-y) = (A-B)*x-(C-D)*y+(B-D)*t := by
  simp only [Int.mul_sub, Int.sub_mul]
  omega

theorem angleAnnihilator (a b c d : Int) :
  (a-d=0 ∧ b-d=0 ∧ c-d=0) ↔ (a=b ∧ b=c ∧ c=d) := by omega

theorem nonEqualDateWitness (a b c d : Int) :
  (a≠b ∨ c≠d ∨ b≠d) ↔ ¬ (a=b ∧ b=c ∧ c=d) := by omega

#print axioms literalInverse
#print axioms signedPowerDetFinite
#print axioms distinctClockDifferenceFinite
#print axioms signedTotalIdentity
#print axioms angleAnnihilator
#print axioms nonEqualDateWitness
end NativeQuantumNonpairJoining
