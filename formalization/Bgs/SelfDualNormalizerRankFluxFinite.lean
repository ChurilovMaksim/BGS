import Std

namespace Bgs.SelfDualNormalizerRankFluxFinite

-- Only the scalar phase homomorphism and paired-turn / exceptional rank
-- arithmetic are verified here, not antiunitary representation theory.
theorem phase_commutator (a b : Int) : a+b-a-b=0 := by omega

theorem paired_angle_cancellation (angles : List Int) :
    (angles.flatMap fun a => [a,-a]).sum = 0 := by
  induction angles with
  | nil => simp
  | cons a xs ih => simp [ih]; omega

theorem exception_turn_bound (x y r b : Int)
    (_hr : 0 ≤ r) (_hb : 0 ≤ b)
    (h1 : -r ≤ x-y ∧ x-y ≤ r)
    (h2 : -(2*r+b) ≤ y ∧ y ≤ 2*r+b) :
    -(3*r+b) ≤ x ∧ x ≤ 3*r+b := by omega

theorem physical_rank_loss (m a b e : Nat) (h : m ≤ 6*(a+b)+e) :
    m ≤ 6*(a+b+e) := by omega

end Bgs.SelfDualNormalizerRankFluxFinite
