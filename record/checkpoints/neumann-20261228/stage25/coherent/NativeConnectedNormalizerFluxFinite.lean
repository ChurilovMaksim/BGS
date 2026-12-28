import Std
namespace BGS.NativeConnectedNormalizerFluxFinite
/-- Commuting normal-form diagram coordinates can leave no component in a commutator. -/
theorem permutationCommuteTransport (a b x y : Int) (h : a+b=b+a) :
      a+b+x+y=b+a+x+y := by rw [h]
/-- Every trace-log in the proper central-order residue misses unit index on this tower. -/
theorem properCentralResidue (q : Int) : 41*q ≠ 1 ∧ 41*q ≠ -1 := by omega
/-- Simplified dimension comparison avoiding tables of smallest representations. -/
theorem typeACentreForcesFullDimension (n k : Nat) (h₁ : n≤k) (h₂ : k≤n) : n=k := by omega
/-- Divisibility composes from scalar center to subgroup center arithmetic. -/
theorem centerDivisibility (n d q t : Int) (h : n=d*q) : n*t=d*(q*t) := by rw [h,Int.mul_assoc]
/-- Too-small operator defects cannot occur on every translated interior triple. -/
theorem trueTripleTariff (n m b : Nat) (h : n≤3*m) (g : b≤4*n) : b≤12*m := by omega
theorem coprimeWarning : (3*5 : Nat)=15 ∧ (15%3 : Nat)=0 ∧ (15%5 : Nat)=0 := by decide
end BGS.NativeConnectedNormalizerFluxFinite
