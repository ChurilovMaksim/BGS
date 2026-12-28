import Lean

/-! Exact scalar and matrix-form kernels for the native oriented Cayley
resolvent companion. No full free-word asymptotics, measure convergence
or eigenvector-variance theorem is formalized here. -/
namespace Bgs.NativeCayleyMarkedResolventFinite

/-- Cleared Ward dissipation identity for the scalar Schur ratio. -/
theorem wardDifference (v e eta : Rat) :
    ((v-e)^2+(eta+1)^2) - ((v-e)^2+(eta-1)^2) = 4*eta := by grind

/-- The factor 4 in the opposite-leg ladder cannot be omitted. -/
theorem wardLadder (h eta t : Rat)
    (ht : 1-t=4*eta*h) :
    (1-t)*(eta*h) + 4*eta*h*h = (1-t)*((eta+1)*h) := by
  rw [ht]
  grind

/-- Finite geometric resummation, without a division by 1-t. -/
def geometric (t : Rat) : Nat → Rat
  | 0 => 0
  | k+1 => 1+t*geometric t k

def powRec (t : Rat) : Nat → Rat
  | 0 => 1
  | k+1 => t*powRec t k

theorem geometricCleared (t : Rat) (k : Nat) :
    (1-t)*geometric t k=1-powRec t k := by
  induction k with
  | zero => simp [geometric, powRec]; grind
  | succ k ih =>
    rw [geometric, powRec]
    grind

/-- Clearing the centering inequality leaves a square; used only when
the energy E ranges inside eta of the eigenvalue being measured. -/
theorem movingCenterSquare (v p q : Rat) :
    2*(v-p)^2+2*(p-q)^2-(v-q)^2 = (v-2*p+q)^2 := by grind

/-- Threshold inertia congruence: the det of diag(s,t)Zdiag(s,t)
in a two-coordinate real symmetric test scales by the square of st. -/
theorem congruenceDet (a b d s t : Rat) :
    (s^2*a)*(t^2*d)-(s*t*b)^2=(s*t)^2*(a*d-b^2) := by grind

/-- The dyadic symmetries account for one quarter per signed tail. -/
theorem symmetricThreshold (pos neg same absGT : Rat)
    (hs : pos=neg) (hp : pos+neg=absGT) (hc : 2*absGT+same=1)
    (ht : same=0) : pos=1/4 ∧ neg=1/4 := by grind

/-- The super-inverse-dimension bridge: sorted lamp heights on the two
oriented legs force exact reverse matching, including repeated positions. -/
theorem orientedHeightRecovery (up down : List Int)
    (hu : up.Pairwise (· ≤ ·)) (hd : down.reverse.Pairwise (· ≤ ·))
    (hcount : ∀ k, up.count k = down.count k) : up = down.reverse := by
  apply List.Perm.eq_of_pairwise (le := (· ≤ ·)) (fun a b _ _ h₁ h₂ => Int.le_antisymm h₁ h₂) hu hd
  apply List.perm_iff_count.mpr
  intro k
  simpa using hcount k

end Bgs.NativeCayleyMarkedResolventFinite
