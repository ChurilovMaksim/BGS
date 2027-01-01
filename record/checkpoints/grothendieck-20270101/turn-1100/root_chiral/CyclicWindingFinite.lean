import Lean

namespace Bgs.CyclicWindingFinite

/-- Finite cyclic character-sum fibre count in one dimension.
    Tensoring two independent residue-coordinate counts gives the squared count.
    This file certifies finite checks only, not the analytic determinant theorem. -/
def fiberCount (n : Nat) : List Nat → Nat → Nat
  | [], y => if y % n = 0 then 1 else 0
  | l :: ls, y =>
      ((List.range n).map (fun a =>
        fiberCount n ls ((y+n*n - (l*a)%n) % n))).foldl (· + ·) 0

def counts (n : Nat) (ls : List Nat) : List Nat :=
  (List.range n).map (fiberCount n ls)

theorem odd_single_cycle_three : counts 3 [2] = [1,1,1] := by decide
theorem odd_two_cycles_five : counts 5 [2,3] = [5,5,5,5,5] := by decide
theorem noncoprime_single_even : counts 6 [2] = [2,0,2,0,2,0] := by decide
theorem noncoprime_joint_even : counts 6 [2,4] = [12,0,12,0,12,0] := by decide
theorem mixed_cycles_six : counts 6 [2,3] = [6,6,6,6,6,6] := by decide
theorem full_resonant_five : counts 5 [5,10] = [25,0,0,0,0] := by decide

/-- Finite two-coordinate characters are products; this is a bounded numerical witness. -/
theorem signed_cyclic_kernel_odd : fiberCount 5 [2] 0 * fiberCount 5 [2] 0 = 1 := by decide
theorem unsigned_two_copy_kernel_odd : fiberCount 5 [1,1] 0 * fiberCount 5 [1,1] 0 = 25 := by decide
theorem noncoprime_adverse_kernel : fiberCount 6 [2] 0 * fiberCount 6 [2] 0 = 4 := by decide

#print axioms odd_single_cycle_three
#print axioms odd_two_cycles_five
#print axioms noncoprime_single_even
#print axioms noncoprime_joint_even
#print axioms mixed_cycles_six
#print axioms full_resonant_five
#print axioms signed_cyclic_kernel_odd
#print axioms unsigned_two_copy_kernel_odd
#print axioms noncoprime_adverse_kernel
end Bgs.CyclicWindingFinite
