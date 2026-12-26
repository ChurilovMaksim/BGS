import Mathlib

/-! Finite cyclic Young inequality: the absolute convolution mass
needed after periodizing the conjugacy Green coefficients. This
does not formalize digit construction or packet-operator estimates. -/
set_option autoImplicit false
open Finset
open scoped BigOperators
namespace Bgs.NativePeriodicConvolutionL1

theorem finite_convolution_l1 {G : Type*} [AddCommGroup G] [Fintype G]
    (c d : G → ℝ) :
    (∑ s : G, |∑ t : G, c (s - t) * d t|) ≤
      (∑ s : G, |c s|) * (∑ t : G, |d t|) := by
  classical
  calc
    _ ≤ ∑ s : G, ∑ t : G, |c (s - t) * d t| :=
      Finset.sum_le_sum fun s _ => Finset.abs_sum_le_sum_abs _ _
    _ = ∑ t : G, ∑ s : G, |c (s - t)| * |d t| := by
      simp_rw [abs_mul]
      rw [Finset.sum_comm]
    _ = ∑ t : G, (∑ s : G, |c s|) * |d t| := by
      apply Finset.sum_congr rfl
      intro t ht
      rw [← Finset.sum_mul]
      have h := Equiv.sum_comp (Equiv.addRight (-t)) (fun s : G => |c s|)
      have h' : (∑ s : G, |c (s - t)|) = ∑ s : G, |c s| := by
        simpa [sub_eq_add_neg] using h
      rw [h']
    _ = _ := by rw [Finset.mul_sum]

#print axioms finite_convolution_l1
end Bgs.NativePeriodicConvolutionL1
