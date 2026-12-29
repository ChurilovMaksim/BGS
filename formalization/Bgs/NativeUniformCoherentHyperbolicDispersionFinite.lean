import Lean

/-! Finite algebraic kernels for the uniform coherent overlap theorem.
Scaled Egorov, Poisson summation and Gaussian integration are analytic
premises of the manuscript and not formalized by these finite statements. -/
namespace Bgs.NativeUniformCoherentHyperbolicDispersionFinite

/-- The noncentral alias deck is at least 3N/4 on the positive side. -/
theorem positiveAliasSeparation (n k l : Int) (hn : 0<n)
 (hk : -n ≤ 4*k) (hl : 1≤l) : 3*n ≤ 4*(k+l*n) := by
  have hln : n ≤ l*n := by
    exact Int.le_of_sub_nonneg (by
      have h := Int.mul_nonneg (show 0≤l-1 by omega) (show 0≤n by omega)
      grind)
  grind

/-- The corresponding negative alias deck. -/
theorem negativeAliasSeparation (n k l : Int) (hn : 0<n)
 (hk : 4*k ≤ n) (hl : l≤ -1) : 4*(k+l*n) ≤ -3*n := by
  have ht := positiveAliasSeparation n (-k) (-l) hn (by omega) (by omega)
  grind

/-- Exact ordinary midpoint cancellation in the shifted Gaussian phases. -/
theorem midpointDeckIdentity (j k l n : Int) :
  2*j+k = 2*j+(k+l*n)-l*n := by grind

/-- The completion of squares governing the packet overlap. -/
theorem gaussianCompletedSquare (j d : Int) :
 2*(j^2+(j+d)^2)=(2*j+d)^2+d^2 := by grind

/-- The selected radius exponent exactly balances the slab and cutoff. -/
theorem slabRadiusBalance (r growth : Nat) (he : growth=r^3) :
  r*r^2=growth := by rw [he]; grind

/-- Any one row budget counts the full product mask mass with the
normalization N^(k+1); p=k-1. -/
theorem oneIncidenceNormalization (n b p : Nat) :
  n^2*(b*n^p)=b*n^(p+2) := by
  rw [Nat.pow_add]
  grind

end Bgs.NativeUniformCoherentHyperbolicDispersionFinite

#print axioms Bgs.NativeUniformCoherentHyperbolicDispersionFinite.positiveAliasSeparation
#print axioms Bgs.NativeUniformCoherentHyperbolicDispersionFinite.negativeAliasSeparation
#print axioms Bgs.NativeUniformCoherentHyperbolicDispersionFinite.midpointDeckIdentity
#print axioms Bgs.NativeUniformCoherentHyperbolicDispersionFinite.gaussianCompletedSquare
#print axioms Bgs.NativeUniformCoherentHyperbolicDispersionFinite.slabRadiusBalance
#print axioms Bgs.NativeUniformCoherentHyperbolicDispersionFinite.oneIncidenceNormalization
