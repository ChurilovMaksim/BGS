import Std

/-! Finite algebraic and exponent controls only. Does not formalize the
native W6, Hellinger or abstract centralizer asymptotic proof. -/
namespace Bgs.BalancedCentralizerCoarseCosetFinite

/-- Determinant is preserved by a scalar eigenvalue balancing with inverse unit. -/
theorem unitBalanceProduct (a b u v : Int) (h : u*v=1) :
    (a*u)*(b*v)=a*b := by
  calc
    (a*u)*(b*v) = (a*b)*(u*v) := by ac_rfl
    _ = a*b := by rw [h,Int.mul_one]

/-- An irreducible quadratic eigenvalue product has the ordinary conjugate norm. -/
theorem conjugateNorm (a b : Int) :
    a*a + 2*b*(-b) = a*a - 2*b*b ∧ a*(-b)+b*a=0 := by
  constructor
  · simp [Int.mul_neg, Int.add_neg_eq_sub]
  · simp [Int.mul_neg, Int.mul_comm a b]
    omega

/-- A shortest representative has twice its absolute lag at most m. -/
theorem halfPeriod (m d : Nat) (hd : d≤m) : 2*min d (m-d)≤m := by omega

/-- Finite exponent arithmetic of the fused pair's gain. -/
theorem fusedMargin (H k : Int) (h : 2*k<H) : 0 < H-2*k := by omega

/-- Quotient normalization counts an exact product of fibers. -/
theorem kernelProduct (a b c : Nat) (h : c=a*b) : c=b*a := by rw [h,Nat.mul_comm]

/-- Removing zero fused pairs and q nonisolated components retains an inverse power. -/
theorem residualGain (s p q u : Int) (h : s=u+2*p) (hp : 0≤p) (hq : 1≤q) :
    p+q+(u-2*q)-s≤-1 := by omega

end Bgs.BalancedCentralizerCoarseCosetFinite
#print axioms Bgs.BalancedCentralizerCoarseCosetFinite.unitBalanceProduct
#print axioms Bgs.BalancedCentralizerCoarseCosetFinite.conjugateNorm
#print axioms Bgs.BalancedCentralizerCoarseCosetFinite.halfPeriod
#print axioms Bgs.BalancedCentralizerCoarseCosetFinite.fusedMargin
#print axioms Bgs.BalancedCentralizerCoarseCosetFinite.kernelProduct
#print axioms Bgs.BalancedCentralizerCoarseCosetFinite.residualGain
