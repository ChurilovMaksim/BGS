import Std

/-! Exact scalar cross-multiplied kernels for the analytic centered transfer.
The variables encode r=p/q, S=a/b, and signed b-coordinate with absolute value t.
No division or assertion about general matrices is formalized here. -/
namespace WeightedCayleyTransferFinite

def numRemoved (a p q t : Nat) : Nat := a * (1+t*t) * 4 * p * q
def denRemoved (b p q t : Nat) : Nat := 4 * b * ((q-p)*(q-p)*(1+t*t) + 4*p*q)
def numParallel (a p q t : Nat) : Nat := a * (1+t*t) * p * q
def denParallel (b p q t : Nat) : Nat := b * (4*p*q + (q-p)*(q-p)*(1+t*t))

theorem centered_num_scale (a p q t : Nat) :
  numRemoved a p q t = 4 * numParallel a p q t := by
  unfold numRemoved numParallel
  ac_rfl

theorem centered_den_scale (b p q t : Nat) :
  denRemoved b p q t = 4 * denParallel b p q t := by
  unfold denRemoved denParallel
  ac_rfl

theorem centered_parallel_cross (a b p q t : Nat) :
  numRemoved a p q t * denParallel b p q t =
  numParallel a p q t * denRemoved b p q t := by
  rw [centered_num_scale, centered_den_scale]
  ac_rfl

theorem centered_parallel_zero :
  numRemoved 1 1 2 0 * denParallel 3 1 2 0 =
  numParallel 1 1 2 0 * denRemoved 3 1 2 0 := by decide

theorem centered_parallel_large :
  numRemoved 1 99 100 99 * denParallel 10000 99 100 99 =
  numParallel 1 99 100 99 * denRemoved 10000 99 100 99 := by decide

theorem derivative_constant_example : 4*3*4 ≤ (3+4)*(3+4) := by decide

theorem derivative_sharp_example : 4*17*17 = (17+17)*(17+17) := by decide

#print axioms centered_num_scale
#print axioms centered_den_scale
#print axioms centered_parallel_cross
#print axioms centered_parallel_zero
#print axioms centered_parallel_large
#print axioms derivative_constant_example
#print axioms derivative_sharp_example
end WeightedCayleyTransferFinite
