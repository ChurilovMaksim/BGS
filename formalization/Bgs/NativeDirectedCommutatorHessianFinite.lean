import Lean

/-! Finite real-matrix jet algebra and discrete localization underlying the
implementable spectral commutator response. No FIO trace asymptotic or
Anosov closing statement is asserted here. -/
namespace Bgs.NativeDirectedCommutatorHessianFinite

structure M where
  a : Rat
  b : Rat
  c : Rat
  d : Rat

def mul (A B:M) : M := ⟨A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d⟩
def sub (A B:M) : M := ⟨A.a-B.a,A.b-B.b,A.c-B.c,A.d-B.d⟩
def tr (A:M) := A.a+A.d
def comm (A B:M) := sub (mul A B) (mul B A)

def det (a b c d : Rat) := a*d-b*c

theorem pulseMixedCoefficient (AB BA : Rat) :
  AB-BA-AB+AB=AB-BA := by grind

theorem imaginaryGeneratorSign (ab ba : Rat) : -ab+ba=-(ab-ba) := by grind

theorem cyclicTrace (A B : M) : tr (mul A B) = tr (mul B A) := by simp [tr,mul]; grind

theorem traceInsertion (A B V : M) :
 tr (mul (comm A B) V)=tr (mul (mul A B) V)-tr (mul (mul B A) V) := by simp [comm,mul,sub,tr]; grind

theorem fixedPointIndependentJets (a b c d:Rat) (h:a*d-b*c=1) :
 det a c b d=1 := by simp [det]; grind

theorem orientedNativeGradient : det 1 0 3 4=(4:Rat) := by simp [det]; grind

theorem singleSupport (z x y v:Nat) (k:Rat) :
 (if z=x then (if v=y then k else 0) else 0)=(if z=x ∧ v=y then k else 0) := by
 by_cases hx:z=x <;> by_cases hy:v=y <;> simp [hx,hy]

theorem onePhaseNoCancellation (a b r s : Rat) (h:r*r+s*s=1) :
 (a*r)*(b*r)+(a*s)*(b*s)=a*b := by
 have he:a*b*(r*r+s*s)=a*b := by simp [h]
 grind

#print axioms pulseMixedCoefficient
#print axioms imaginaryGeneratorSign
#print axioms cyclicTrace
#print axioms traceInsertion
#print axioms fixedPointIndependentJets
#print axioms orientedNativeGradient
#print axioms singleSupport
#print axioms onePhaseNoCancellation
end Bgs.NativeDirectedCommutatorHessianFinite
