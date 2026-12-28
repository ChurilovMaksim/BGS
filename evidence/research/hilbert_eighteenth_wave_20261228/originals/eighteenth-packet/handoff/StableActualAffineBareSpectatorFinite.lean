import Std
/-! Scoped finite shifted spectator spectral and calendar budgets.
Not a formalization of native semiclassical gap or log-distance drift. -/
namespace Bgs.StableActualAffineBareSpectatorFinite

/-- The selected spectator lift is congruent to its original discrete label,
and produces exactly the compensated centered actual twist. -/
theorem recenteredLift (c b a N k : Int) (h : c-b=a+N*k) :
    c-a=b+N*k ∧ c-(c-a)=a := by omega

/-- Grid exponents for the two congruent lifts differ by an exact multiple
of the modular period, independently of the size of the original lift. -/
theorem liftGrid (b N k m : Int) : (b+N*k)*m-b*m=N*(k*m) := by grind

/-- Orthogonal spectral blocks pay their squared budgets additively. -/
theorem blockBudget (xs : List (Nat × Nat)) (h : ∀ a∈xs,a.1≤a.2) :
    (xs.map Prod.fst).sum≤(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as,x.1≤x.2 := by intro x hx; exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.map_cons,List.sum_cons]
    omega

/-- The projective comparison spends two copies of one movement error. -/
theorem phaseDifference (a b move : Nat) (h1 : a≤move) (h2 : b≤move) :
    a+b≤2*move := by omega

/-- Exact idempotent affine boundary dates leave d−1 internal edges. -/
theorem tripleBudget (d : Nat) : 2*((d-1)/2)≤d-1 ∧ d-1≤2*((d-1)/2)+1 := by omega

end Bgs.StableActualAffineBareSpectatorFinite
#print axioms Bgs.StableActualAffineBareSpectatorFinite.recenteredLift
#print axioms Bgs.StableActualAffineBareSpectatorFinite.liftGrid
#print axioms Bgs.StableActualAffineBareSpectatorFinite.blockBudget
#print axioms Bgs.StableActualAffineBareSpectatorFinite.phaseDifference
#print axioms Bgs.StableActualAffineBareSpectatorFinite.tripleBudget
