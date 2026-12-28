import Std

/-! Finite algebra of the quotient-fused pair estimate. Toral intersection
bounds, character inversion and analytic W6 inputs are mathematical. The
ordinary primitive fibre Cauchy and quotient index kernels are shared. -/
namespace Bgs.PrimitiveDistinctCoarseCosetFinite

/-- Quotient kernel counts one equally sized ordinary kernel fibre per
intersection label; arithmetic product identity after finite counting. -/
theorem quotient_kernel_product (n k inter : Nat) (h : n=k*inter) : n=inter*k := by
  simpa [Nat.mul_comm] using h

/-- Clearing a factor eight in the quotient pair exponent: the shortest-lag
pair cost and hidden intersection cost leave a strict positive margin. -/
theorem pair_margin (mH mK aH aK hidden : Int)
    (hm : aH-2*aK≤mH-2*mK) (hh : 4*hidden≤aH-aK) (hp : 3*aK<aH) :
    -2*mH+4*mK+4*hidden≤ -(aH-3*aK) ∧ - (aH-3*aK)<0 := by omega

/-- Original isolated clocks cannot agree with another slot's period. The
clock graph edge threshold is smaller than every period in the band. -/
theorem isolated_singleton (m n delta : Nat) (hm : delta≤m) (hne : Nat.gcd m n<delta) : m≠n := by
  intro h
  subst n
  rw [Nat.gcd_self] at hne
  omega

end Bgs.PrimitiveDistinctCoarseCosetFinite
#print axioms Bgs.PrimitiveDistinctCoarseCosetFinite.quotient_kernel_product
#print axioms Bgs.PrimitiveDistinctCoarseCosetFinite.pair_margin
#print axioms Bgs.PrimitiveDistinctCoarseCosetFinite.isolated_singleton
