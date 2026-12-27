import Std
import Std.Tactic

/-! Narrow exact kernels for prime orbit extraction and mean transport Gibbs
continuity. No formalization of p-adic spectral projectors, group algebras,
complex eigenangles, metric/analytic potentials or resampling densities. -/
namespace Bgs.PrimeOrbitGibbsTransportFinite

/-- Fixed point multiplicity less than the prime clock is the least
nonnegative orbit-count residue; no assumption on collisions of spectra. -/
theorem orbitCountResidue (p a f : Nat) (hf : f < p) :
    (p*a+f)%p = f := by
  rw [Nat.add_mod]
  simp [Nat.mod_eq_of_lt hf]

/-- Coefficients in a four-entry Walsh transform recover 4 times each
original coefficient by a second transform, over an exact integer ring. -/
theorem walshFour (a b c d : Int) :
    ((a+b+c+d)+(a+b-c-d)+(a-b+c-d)+(a-b-c+d) = 4*a) ∧
    ((a+b+c+d)+(a+b-c-d)-(a-b+c-d)-(a-b-c+d) = 4*b) ∧
    ((a+b+c+d)-(a+b-c-d)+(a-b+c-d)-(a-b-c+d) = 4*c) ∧
    ((a+b+c+d)-(a+b-c-d)-(a-b+c-d)+(a-b-c+d) = 4*d) := by omega

/-- Once two nonzero slices each have lower bound 2^k, their disjoint
L1 masses imply the next level. The zero line-sum argument giving two
nonzero slices is the separate combinatorial hypothesis. -/
theorem doublingMass (k a b total : Nat) (ha : 2^k ≤ a) (hb : 2^k ≤ b)
    (htotal : a+b ≤ total) : 2^(k+1) ≤ total := by
  rw [Nat.pow_succ]
  omega

/-- Integer signed total zero makes the positive mass at least 2^k if
L1 mass is at least 2^(k+1). -/
theorem positiveMass (k pos neg : Nat) (hzero : pos=neg)
    (hl1 : 2^(k+1) ≤ pos+neg) : 2^k ≤ pos := by
  rw [Nat.pow_succ] at hl1
  omega

/-- Exact aggregation of two boundary-neighborhood swept path budgets.
Clear the common circular length denominator before using this kernel. -/
theorem sweptBudget (lengths : List Nat) (margin : Nat) :
    (lengths.map (fun x => 2*x+4*margin)).sum =
       2*lengths.sum+4*margin*lengths.length := by
  induction lengths with
  | nil => simp
  | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      rw [ih, Nat.mul_add, Nat.mul_add]
      omega

#print axioms orbitCountResidue
#print axioms walshFour
#print axioms doublingMass
#print axioms positiveMass
#print axioms sweptBudget
end Bgs.PrimeOrbitGibbsTransportFinite
