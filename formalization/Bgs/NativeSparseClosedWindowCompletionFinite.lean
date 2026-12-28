import Std
/-! Finite algebra for the sparse physical mark window. No analytic norm,
Egorov, or trace limit is formalized here. -/
namespace Bgs.NativeSparseClosedWindowCompletionFinite

/-- Abstract exact triple conjugation, used before any analytic comparison. -/
theorem chronologicalThree {G : Type} (mul : G → G → G) (one f fi p : G)
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (hf : mul f fi = one) (hleft : ∀ a, mul one a = a) :
    mul (mul p f) (mul (mul p f) (mul p f)) =
      mul (mul f f)
        (mul (mul fi (mul fi (mul p (mul f f))))
          (mul (mul fi (mul p f)) (mul p f))) := by
  simp only [assoc]
  have cancel (a : G) : mul f (mul fi a) = a := by
    rw [← assoc,hf,hleft]
  simp only [cancel]

/-- For determinant of absolute value two, oddness gives an explicit
inverse modulo K=2n+1; the action is on the reduced mark alphabet. -/
theorem twoInverseOdd (n : Nat) :
    (2*(n+1))%(2*n+1) = 1%(2*n+1) := by
  have h : 2*(n+1) = 1+(2*n+1) := by omega
  rw [h,Nat.add_mod_right]

/-- Exact cardinal factor between an ambient t-step enumeration and the
closed two-coordinate fiber. -/
theorem closureCardinality (K r : Nat) : K^(r+2) = K^r*(K*K) := by
  rw [Nat.pow_add]; simp [Nat.pow_succ]

/-- Conditioning a nonnegative sum on a subset can only lower its numerator;
normalizing by a smaller denominator is a separate K² cost. -/
theorem subsetPositiveNumerator (inside outside : Nat) : inside ≤ inside+outside := by omega

/-- Independent zero-mark path's contribution in a scalar-weighted finite sum. -/
theorem zeroBranchFloor (outside w : Nat) : w ≤ outside+w := by omega

end Bgs.NativeSparseClosedWindowCompletionFinite
#print axioms Bgs.NativeSparseClosedWindowCompletionFinite.chronologicalThree
#print axioms Bgs.NativeSparseClosedWindowCompletionFinite.twoInverseOdd
#print axioms Bgs.NativeSparseClosedWindowCompletionFinite.closureCardinality
#print axioms Bgs.NativeSparseClosedWindowCompletionFinite.subsetPositiveNumerator
#print axioms Bgs.NativeSparseClosedWindowCompletionFinite.zeroBranchFloor
