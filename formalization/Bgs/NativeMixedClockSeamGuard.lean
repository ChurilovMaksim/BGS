import Lean.Elab.Tactic.Omega

namespace Bgs.NativeMixedClockSeam

/-- Distinct incoming predecessors of the same regular slot are BOTH outgoing seams. -/
theorem differentPredecessorsAreSeams {α : Type u} (p q : α → α)
    (hp : ∀ {s t}, p s = p t → s = t) (hq : ∀ {s t}, q s = q t → s = t)
    {u v : α} (hu : p u = q v) (hne : u ≠ v) : p u ≠ q u ∧ p v ≠ q v := by
  constructor
  · intro eqv; apply hne; apply hq; exact eqv.symm.trans hu
  · intro eqv; apply hne; apply hp; exact hu.trans eqv.symm

/-- The directed diagonal-quadratic discrepancy vanishes termwise on frozen seams. -/
theorem noQuadraticAtSource (u v w : Int) (h : u = 0 ∨ v = w) : u*(v-w) = 0 := by
  rcases h with hu | hv
  · simp [hu]
  · simp [hv]

/-- Incoming labels need not be paired across colors even though the outgoing edge is. -/
theorem hybridPredecessor (x y xs ys xp ym : Int) :
    (-6*x + xs + xp) - (-6*y + ys + ym) = -6*(x-y) + (xs-ys) + (xp-ym) := by omega

/-- The force is invariant whenever the endpoint shifts match, including two frozen,
not necessarily equal predecessor labels. -/
theorem individualForceInvariance (x y xs ys xp ym a b c d : Int) (h : c=d) :
    -6*((x+4*a)-(y+4*a))+((xs+4*b)-(ys+4*b))+((xp+4*c)-(ym+4*d)) =
    -6*(x-y)+(xs-ys)+(xp-ym) := by omega

/-- A noncyclic component of the common partial permutation contributes one more
vertex than edge; the e missing outgoing edges thus count the path fragments. -/
theorem fragmentCounting (slots cyclicEdges pathEdges fragments retained seam : Nat)
    (hverts : slots = cyclicEdges + pathEdges + fragments)
    (hedges : retained = cyclicEdges + pathEdges) (hcut : retained + seam = slots) :
    fragments = seam := by omega

end Bgs.NativeMixedClockSeam

#print axioms Bgs.NativeMixedClockSeam.differentPredecessorsAreSeams
#print axioms Bgs.NativeMixedClockSeam.noQuadraticAtSource
#print axioms Bgs.NativeMixedClockSeam.hybridPredecessor
#print axioms Bgs.NativeMixedClockSeam.individualForceInvariance
#print axioms Bgs.NativeMixedClockSeam.fragmentCounting
