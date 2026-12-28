import Std
/-! Finite signed determinant/phase arithmetic only; no native all-order
semiclassical proof, Lie approximation or log-distance theorem formalized. -/
namespace Bgs.NativeUniformMixedSignAffineCollectiveFinite

def cross (a b c d : Int) : Int := a*d-b*c

/-- The actual native mixed stripe and first additional brackets have
nonzero normalizing determinants. -/
theorem nativeStripeBrackets :
  cross (-4) 3 7 (-5) = -1 ∧ cross 7 (-5) (-4) 3 = 1 ∧
  cross 3 (-2) (-7) 5 = 1 ∧ cross (-7) 5 4 (-3) = 1 := by decide

/-- Opposite phase labels and velocities cancel the sign twice. -/
theorem chargeVelocity (s b : Int) (h : s=1 ∨ s= -1) : s*s*b=b := by
  rcases h with h | h <;> subst s <;> simp

/-- Squared projection loss identity also holds for mixed signs. -/
theorem mixedProjectionLoss (n n₁ n₂ l₁ l₂ : Nat) (h₁ : n=n₁+l₁)
    (h₂ : n₁=n₂+l₂) : n=n₂+l₁+l₂ := by omega

/-- First/last projections leave d−1 internal edges, paired by triples. -/
theorem internalPairs (d : Nat) : 2*((d-1)/2)≤d-1 ∧ d-1≤2*((d-1)/2)+1 := by omega

end Bgs.NativeUniformMixedSignAffineCollectiveFinite
#print axioms Bgs.NativeUniformMixedSignAffineCollectiveFinite.nativeStripeBrackets
#print axioms Bgs.NativeUniformMixedSignAffineCollectiveFinite.chargeVelocity
#print axioms Bgs.NativeUniformMixedSignAffineCollectiveFinite.mixedProjectionLoss
#print axioms Bgs.NativeUniformMixedSignAffineCollectiveFinite.internalPairs
