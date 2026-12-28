import Std
/-! Exact finite arithmetic of the cluster and resonant clock budget.
Not a formalization of the native diffusion statement. -/
namespace Bgs.NativeSuperPlanckWeightedOverlapObstructionFinite

/-- Two cluster counts obey the cleared two-variable Cauchy bound. -/
theorem clusterCauchyGrid : ∀ a b : Fin 13,
    (a.val+b.val)^2≤2*(a.val^2+b.val^2) := by decide

/-- Summing ordered pairs across a disjoint two-cluster split. -/
theorem clusterCountIdentity : ∀ a b : Fin 11,
    a.val^2+b.val^2≤(a.val+b.val)^2 := by decide

/-- Scalar removal subtracts only a single fixed mass. -/
theorem scalarSubtraction (a b : Nat) (h : b+1≤a) : b≤a-1 := by omega

end Bgs.NativeSuperPlanckWeightedOverlapObstructionFinite
#print axioms Bgs.NativeSuperPlanckWeightedOverlapObstructionFinite.clusterCauchyGrid
#print axioms Bgs.NativeSuperPlanckWeightedOverlapObstructionFinite.clusterCountIdentity
#print axioms Bgs.NativeSuperPlanckWeightedOverlapObstructionFinite.scalarSubtraction
