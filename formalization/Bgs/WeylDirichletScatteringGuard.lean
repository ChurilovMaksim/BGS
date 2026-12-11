import Lean

/- Integer algebra of the genuine centered Weyl flight. The analytic tail,
   Fourier HS identities and quantum asymptotics are not formalized here. -/
namespace BGS.WeylDirichletScattering

theorem outgoingSignedFlight (k z K Z p w : Int)
    (hk : K = 3*k+2*z+p) (hz : Z = 4*k+3*z+w) :
    4*K = 3*Z-z+4*p-3*w := by omega

theorem interiorForcedFlight (k z K Z p w Z' w' : Int)
    (hk : K = 3*k+2*z+p) (hz : Z = 4*k+3*z+w)
    (hn : Z' = 4*K+3*Z+w') :
    6*(-Z)-(-z)-(-Z') = 4*p-3*w+w' := by omega

theorem endpointCenteredLocators (A B dL dR k K p w w₁ : Int)
    (hi : -dL = 4*k+3*(-A)+w₁)
    (ho : 4*K = 3*(-B)-(-dR)+4*p-3*w) :
    (4*k = -dL+3*A-w₁) ∧ (4*K = dR-3*B+4*p-3*w) := by omega

theorem determinantPropagation (u v : Int) :
    (6*v-u)^2-v*(6*(6*v-u)-v) = v^2-u*(6*v-u) := by grind

theorem liftIgnoresEntranceDeck (t u q : Int) :
    (t-4*u*q)-t = u*(-4*q) := by grind

theorem rebaseExitWinding (z Z u q N t : Int)
    (h : -Z = -z+N*t) :
    -(Z+4*u*N*q) = -z+N*(t-4*u*q) := by grind

theorem exactWindingTranslation (u d₁ v A B S t N j : Int)
    (h : u*d₁-v*A-B-S=N*t) :
    u*(d₁+N*j)-v*A-B-S=N*(t+u*j) := by grind

def u : Nat → Int
  | 0 => 0
  | 1 => 1
  | n+2 => 6*u (n+1)-u n

example : (u 2,u 3,u 4,u 5,u 6) = (6,35,204,1189,6930) := by decide

#print axioms outgoingSignedFlight
#print axioms interiorForcedFlight
#print axioms endpointCenteredLocators
#print axioms determinantPropagation
#print axioms liftIgnoresEntranceDeck
#print axioms rebaseExitWinding
#print axioms exactWindingTranslation
end BGS.WeylDirichletScattering
