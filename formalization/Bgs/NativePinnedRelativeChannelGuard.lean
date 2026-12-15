import Lean

/-!
Finite integer identities for the exact raw-index relative channel.
No analytic Weyl calculus, Fourier limit, norm, or physical asymptotic
is formalized here.
-/
namespace Bgs.NativePinnedRelativeChannelGuard

/-- Equality of the two environment labels cancels the raw modular half
in the input-dependent scalar phase. This is the q-coordinate; the same
lemma gives the p-coordinate. -/
theorem cancelsHalf (a b a' b' : Int) (h : a+b = a'+b') :
    a + a' - b - b' = 2 * (a' - b) := by
  omega

/-- Integer symplectic exponent, with the native sign. -/
def omega2 (aq ap bq bp : Int) : Int := ap*bq-aq*bp

theorem doublesPhase (aq ap bq bp aq' ap' bq' bp' vq vp : Int)
    (hq : aq+bq = aq'+bq') (hp : ap+bp = ap'+bp') :
    omega2 (aq+aq'-bq-bq') (ap+ap'-bp-bp') vq vp =
      2 * omega2 (aq'-bq) (ap'-bp) vq vp := by
  rw [cancelsHalf aq bq aq' bq' hq, cancelsHalf ap bp ap' bp' hp]
  unfold omega2
  grind

/-- A fixed ordered pair of kick words has at most one possible
nonwrapping source, since the reflection forces (4p,8q). -/
theorem reflectedSourceUnique (q p q' p' fq fp : Int)
    (hq : 8*q = fp) (hp : 4*p = fq)
    (hq' : 8*q' = fp) (hp' : 4*p' = fq) :
    q = q' ∧ p = p' := by
  omega

/-- Integer force floor after the two words' shifts are matched. -/
theorem reflectedForce (q p L fq fp : Int)
    (hq : 8*q = fp) (hp : 4*p = fq)
    (hL : 0 ≤ L)
    (hlq : -9*L ≤ fq) (huq : fq ≤ 9*L)
    (hlp : -9*L ≤ fp) (hup : fp ≤ 9*L) :
    -9*L ≤ 4*q ∧ 4*q ≤ 9*L ∧ -9*L ≤ 4*p ∧ 4*p ≤ 9*L := by
  omega

/-- The nonzero degree-one horizontal terms at frequency ±8
force exactly two inputs. -/
theorem firstHorizontal (q p f : Int) (hq : 8*q = 0)
    (hp : 4*p = f) (hf : f = -8 ∨ f = 8) :
    q = 0 ∧ (p = -2 ∨ p = 2) := by
  omega

end Bgs.NativePinnedRelativeChannelGuard
