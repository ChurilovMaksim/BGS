import Lean

/-! Exact finite identities used by the power-time cutoff and planted score.
This is not a formalization of a stochastic asymptotic or a Haar-Gaussian theorem. -/
namespace Bgs.TiltedFockPowerHeatFinite

theorem casimirShift (N m a b kp kq : Int) :
 N*m*m+N*(a+b)+kp+kq+2*m*(a-b) =
 N*(m*m+a+b)+(kp+kq+2*m*(a-b)) := by grind

theorem chargedMiddleUnique (N m h : Int) (hN:0<N) (hm: m*N+h=0)
 (hh1: -N<h) (hh2:h<N) : m=0 ∧ h=0 := by
 by_cases hp : m>0
 · have hm1 : 0≤m-1 := by omega
   have hmul:=Int.mul_nonneg hm1 (show 0≤N by omega)
   have hge : m*N≥N := by grind
   omega
 · by_cases hn:m<0
   · have hm1 : 0≤(-m)-1 := by omega
     have hmul:=Int.mul_nonneg hm1 (show 0≤N by omega)
     have hle : m*N≤ -N := by grind
     omega
   · have hz:m=0:=by omega
     subst m
     simp_all

theorem twoShoreWickCharge (p q dp dq mixed j : Rat) :
 j*((p*dp-mixed)-(q*dq-mixed))=j*(p*dp-q*dq) := by grind

theorem tiltedDerivativeScore (m z u s d P : Rat) (hz:z=m+s*u)
 :
 s^2*(z*P)-s*u*P+s*d = s^2*m*P+s*(d-(1-s^2)*u*P) := by grind

theorem tiltedCreationScore (z u s db P : Rat)
 :
 s^2*z*P-(s^2*z*P-s*u*P+s*db)=s*(u*P-db) := by grind

theorem gaussianPhaseDerivative (F G p q : Rat) :
 (F-G)*(p+q)=F*p+F*q-G*p-G*q := by grind

theorem highDegreeTailBudget (e : Rat) (h:e<1/16) :
 3/4+3*e < 1-e ∧ 1/2+3*e < 1-e ∧ 4*e < 1 ∧ 2*e<1/4 ∧ 10*e<1 := by grind

theorem optimizedCutBudget (e κ : Rat) (he:e<1/8) (hk:2*κ+4*e<1/2) :
 1/2+2*κ+3*e<1-e ∧ 1/2+3*e<1-e ∧ 2*e<1/4 ∧ 8*e<1 := by grind

theorem tiltGainAfterSurgery (l s z D : Rat) :
 -(l/2+(1-2*z)*s+(1-z)*D)+(l+s)/4+(1-2*z)*D
 = -l/4-(3/4-2*z)*s-z*D := by grind

theorem heatMomentWeight (D m C h : Rat) :
 (m^2+D)+(C+2*m*h) = m^2+D+C+2*m*h := by grind

def sumR : Nat → (Nat → Rat) → Rat
| 0, _ => 0
| n+1,f => sumR n f+f n

theorem summedExactEqualities (n:Nat) (l r:Nat→Rat) (hyp:∀i,i<n→l i=r i) :
 sumR n l=sumR n r := by
 induction n with
 | zero=>rfl
 | succ n ih =>
   have h1:=ih (fun i hi=>hyp i (by omega))
   have h2:=hyp n (by omega)
   simp only [sumR,h1,h2]

#print axioms casimirShift
#print axioms chargedMiddleUnique
#print axioms twoShoreWickCharge
#print axioms tiltedDerivativeScore
#print axioms tiltedCreationScore
#print axioms gaussianPhaseDerivative
#print axioms highDegreeTailBudget
#print axioms optimizedCutBudget
#print axioms tiltGainAfterSurgery
#print axioms heatMomentWeight
#print axioms summedExactEqualities
end Bgs.TiltedFockPowerHeatFinite
