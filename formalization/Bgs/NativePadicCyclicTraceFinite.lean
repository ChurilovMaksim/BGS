import Lean

/-! Exact finite arithmetic of the TRACE-2062 cyclic divided-power
companion. Valuation additivity is given as a finite arithmetic input;
no local exponential or complex trace limit is formalized. -/
namespace Bgs.NativePadicCyclicTraceFinite

/-- A period-L composition with q repeats has total weight q*s. -/
theorem repeatedWeight (s q : Nat) :
    (List.replicate q s).sum = q*s := by
  induction q with
  | zero => simp
  | succ q ih => simp [List.replicate_succ, ih, Nat.succ_mul, Nat.add_comm]

/-- Additive valuation arithmetic when M=L*q and j=q*s. -/
theorem orbitValuation (h l q j t : Nat)
    (hm : h=l+q) (hj : j=q+t) :
    h-j≤l := by omega

/-- Lower bound using the conservative two factorial depth costs. -/
theorem cyclicLinearBudget (h j n v w : Int)
    (hn : 1≤n) (hj : 1≤j) (hv : 40*v≤j-1) (hw : 40*w≤j-1) :
    h+n≤h+j*n-v-w := by
  have hh : 0≤(j-1)*(n-1) := Int.mul_nonneg (by omega) (by omega)
  grind

/-- Same budget with vanishing first coefficient and j>=3.
The j=2 case has both valuation costs zero for p=41. -/
theorem cyclicQuadraticBudget (h j n v w : Int)
    (hn : 1≤n) (hj : 3≤j) (hv : 40*v≤j-1) (hw : 40*w≤j-1) :
    h+2*n≤h+j*n-v-w := by
  have hh : 0≤(j-2)*(n-1) := Int.mul_nonneg (by omega) (by omega)
  grind

end Bgs.NativePadicCyclicTraceFinite
