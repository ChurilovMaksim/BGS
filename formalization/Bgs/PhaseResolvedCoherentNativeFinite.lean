import Lean
/-! Exact finite constituent proofs for the relative product expansion, optical phase
calibration, norm comparison, connected edges and explicit Riesz constants. The
infinite transfer, source chronology and asymptotic statements are proved in the
companion mathematical manuscript, not inferred from checking these identities. -/
namespace Bgs.PhaseResolvedCoherentNative
structure M where
  a : Rat
  b : Rat
  c : Rat
  d : Rat
def mul (X Y : M) : M :=
  ⟨X.a*Y.a+X.b*Y.c, X.a*Y.b+X.b*Y.d, X.c*Y.a+X.d*Y.c, X.c*Y.b+X.d*Y.d⟩
def tr (X : M) : Rat := X.a+X.d
def outer (u v w z : Rat) : M := ⟨u*w,u*z,v*w,v*z⟩
theorem rankOneTwoMarks (u v w z : Rat) (A B : M) :
    tr (mul (mul (mul (outer u v w z) A) (outer u v w z)) B)
       = tr (mul (outer u v w z) A) * tr (mul (outer u v w z) B) := by
  simp [tr, outer, mul]
  grind
theorem cyclicTrueTrace (A B : M) : tr (mul A B) = tr (mul B A) := by
  simp [tr, mul]; grind
theorem complexReference (a b c d : Rat) :
    ((a*c-b*d)*c+(a*d+b*c)*d, (a*d+b*c)*c-(a*c-b*d)*d)
     = (a*(c^2+d^2),b*(c^2+d^2)) := by apply Prod.ext <;> simp <;> grind
theorem twoShoreNorm (a b c d : Rat) :
    (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem bothDateRates (a b : Rat) : (a+b)^2-a^2-b^2=2*a*b := by grind
theorem sqrtTVKernel (a b : Rat) : (a-b)*(a+b)=a^2-b^2 := by grind
theorem rankOneSubsetCost (j : Nat) (hj : 0<j) : j+1≤2*j := by omega
theorem disjointTouchCount (edges starts : Nat) (hs : starts≤edges) :
    edges+starts≤2*edges := by omega
theorem connectedCubature (a b c d : Rat) :
    (a+b)*(c+d)-a*c=a*d+b*c+b*d := by grind
theorem connectedEdgeConstant : 2*((31:Rat)/10*8000)^2*200000<3*10^14 := by grind
theorem firstCauchyBudget : (2:Rat)*(62/10)*200^2=496000 := by grind
theorem completePhase33 (n : Nat) (h : 120≤n) : 36*3≤n := by omega
#print axioms rankOneTwoMarks
#print axioms cyclicTrueTrace
#print axioms complexReference
#print axioms twoShoreNorm
#print axioms bothDateRates
#print axioms sqrtTVKernel
#print axioms rankOneSubsetCost
#print axioms disjointTouchCount
#print axioms connectedCubature
#print axioms connectedEdgeConstant
#print axioms firstCauchyBudget
#print axioms completePhase33
end Bgs.PhaseResolvedCoherentNative
