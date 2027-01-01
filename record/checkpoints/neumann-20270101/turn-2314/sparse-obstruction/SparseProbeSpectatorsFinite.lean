import Std
/-! Scalar arithmetic kernels of 7db94152; no formalization of physical LW, conic cubature or weak convergence. -/
namespace SparseProbeSpectatorsFinite

theorem deletionAlongConicKernel (a b c u v w x y z t : Int)
    (h : a*x+b*y+c*z=0) :
    (u-t*a)*x+(v-t*b)*y+(w-t*c)*z=u*x+v*y+w*z := by grind

theorem oneVanishingWeight (s w t : Int) (h : w=t*s) : w-t*s=0 := by omega

theorem noMultipleInMiddleBand (d j k : Nat) (lo : d<j) (hi : j<2*d) :
       k*d≠j := by
   intro he
   by_cases hk : k<2
   · have hk' : k=0 ∨ k=1 := by omega
     rcases hk' with ht|ht <;> simp [ht] at he <;> omega
   · have h2 : 2≤k := by omega
     have hh := Nat.mul_le_mul_right d h2
     omega

theorem complementBandMargin (n s j : Int) (h : 8*s<n)
    (lo : 5*n≤4*j) (hi : 4*j≤7*n) (hs : 0≤s) :
    n-s<j ∧ j<2*(n-s) := by omega

theorem highBoundNearMaximum (n s : Int) :
   n^2-(n-2*s)^2=4*s*(n-s) := by grind

theorem moveDetPhase (k n m : Int) (hp : n=k+m) : n-m=k := by omega

#print axioms deletionAlongConicKernel
#print axioms oneVanishingWeight
#print axioms noMultipleInMiddleBand
#print axioms complementBandMargin
#print axioms highBoundNearMaximum
#print axioms moveDetPhase
end SparseProbeSpectatorsFinite
