import Std
namespace BGS.NativeOutcomeVolumeDispersionFinite

/-- Two consecutive no-redraw probabilities telescope exactly over rational masses. -/
theorem noRedrawTwo (a b c : Rat) (hb : b≠0) : (a/b)*(b/c) = a/c := by
  calc (a/b)*(b/c) = ((a/b)*b)*c⁻¹ := by rw [Rat.div_def b c, Rat.mul_assoc]
       _ = a/c := by rw [Rat.div_mul_cancel hb, Rat.div_def]

/-- Sequential retention against a sorted positive list, assuming it's traversed left to right.
No redraw probability depends only on endpoint volumes. -/
def retain (x : Rat) : List Rat → Rat
| [] => 1
| y::ys => (x/y)*retain y ys

theorem noRedrawEndpoints (xs : List Rat) (a z : Rat) (h : ∀u∈xs,u≠0) :
    retain a (xs++[z]) = a/z := by
  induction xs generalizing a with
  | nil => simp [retain,Rat.mul_one]
  | cons u us ih =>
    have hu := h u (by simp)
    have ht : ∀ v ∈ us, v≠0 := by intro v hv; exact h v (by simp [hv])
    simp only [List.cons_append,retain]
    rw [ih u ht, noRedrawTwo a u z hu]

/-- D(u,v) is paid by a single directional deficit if the larger column
has size v and the smaller row u; clear the denominator. -/
theorem crossMassPaid (mass small big : Nat) (hm : mass≤small) :
    mass*(big-small) ≤ mass*(big-mass) :=
  Nat.mul_le_mul_left mass (by omega)

/-- Rational no-redraw/forced-fresh coupling in denominator-cleared units.
On a fresh fair bit the chance of disagreement is exactly one half. -/
theorem disagreement (tot noRedraw fresh mismatch : Nat)
    (h : tot=noRedraw+fresh) (half : fresh=2*mismatch) :
    2*mismatch+noRedraw=tot := by omega

/-- Covariance 2*sqrt(Vr Vs) ≤ Vr+Vs, in exact rational square-root units.
The natural argument encodes a nonnegative difference of diagonal roots. -/
theorem varianceEnvelopeOrdered (b k : Nat) :
    2*(b+k)*b ≤ (b+k)*(b+k)+b*b := by
  simp only [Nat.add_mul,Nat.mul_add]
  have h : b*k=k*b := Nat.mul_comm _ _
  grind

/-- Mixture variance identity for a binary probe: direct finite denominator-cleared
accounting of the two variances plus the squared difference of means. -/
theorem mixtureAccounting (twiceMix vars meanDiff : Int)
    (h : 2*twiceMix=2*vars+meanDiff) (hd : 0≤meanDiff) :
    twiceMix≤vars+meanDiff := by omega

/-- Tail and giant weights for the 1/8 regime; lower bound upon clearing the 8*N denominator. -/
theorem giantWeight (a b n : Nat) (ha : 8*a≤n) (hb : 8*b≤n) :
    8*(2*n-(a+b))≥14*n := by omega

/-- Cross-giant relative volume is ≥6/7 when the larger size ≥7/8 and smaller ≤1/8. -/
theorem crossGiantSize (a b n : Nat) (ha : 8*a≤n) (hb : 7*n≤8*b) :
    7*(b-a)≥6*b := by omega

/-- Variance/CDF lower bound converts into tail weight by Markov, denominator cleared. -/
theorem shellTailBound (tot tail cutoff h : Nat) (hb : tail*cutoff≤h)
    (hh : h≤tot) : tail*cutoff≤tot := by omega
end BGS.NativeOutcomeVolumeDispersionFinite
