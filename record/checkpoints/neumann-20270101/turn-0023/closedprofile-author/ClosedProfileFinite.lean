import Std
/-! Exact bounded kernels for the observational equivalence, not a full formalization of the entire-function proof. -/
namespace ClosedProfile
theorem vacuumAtAnchor : (1:Rat)*(1+4)/(5*(1+4))=1/5 := by decide +kernel
theorem inputHyperbolic : (1:Rat)/(1+2^2)=1/5 := by decide +kernel
theorem clockDensityDefect : (5:Rat)/41 < 1 := by decide +kernel
theorem countFiber (n d:Nat) (u:d≤n) (v:n≤d) : d=n := by omega
theorem rationalDegree (a n:Nat) (u:a≤2*n+2*n) : a<4*n+1 := by omega
theorem intermediateRoot (j n:Nat) (h:0<j) (u:j<n) : 0<j*(n-j) :=
 Nat.mul_pos h (Nat.sub_pos_of_lt u)
theorem phaseCoeff : (3:Rat)*(1-3/7)=-(3-7)*(3/7) := by decide +kernel
theorem eulerEndpoint : (7:Int)*(7-7)=0 := by decide +kernel
theorem allQuantumSites (s:Int) (u:0≤s) (v:s≤0): s=0 := by omega
theorem affNumerator : (2:Rat)*(3/7)-(-1/7)=1 := by decide +kernel
theorem invisibleRepeats : (3:Rat)/3=1 := by decide +kernel
#print axioms vacuumAtAnchor
#print axioms inputHyperbolic
#print axioms clockDensityDefect
#print axioms countFiber
#print axioms rationalDegree
#print axioms intermediateRoot
#print axioms phaseCoeff
#print axioms eulerEndpoint
#print axioms allQuantumSites
#print axioms affNumerator
#print axioms invisibleRepeats
end ClosedProfile
