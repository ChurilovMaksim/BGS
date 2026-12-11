import Mathlib.Data.Rat.Defs
import Mathlib.Tactic
namespace Bgs.NativeCoordinateRigidity
open scoped BigOperators

theorem distinct_signed_support (N k l : ℤ)
    (hN : 100 < N) (hk₁ : -8 ≤ k) (hk₂ : k ≤ 8)
    (hl₁ : -8 ≤ l) (hl₂ : l ≤ 8) :
    (4*(k+l)-6) % N ≠ 0 := by
  intro hh
  have h := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (Int.dvd_of_emod_eq_zero hh)
    (show (4*(k+l)-6).natAbs < N.natAbs by omega)
  omega

theorem nonzero_midpoint_phase (N k : ℤ)
    (hN : 100 < N) (hk₁ : -8 ≤ k) (hk₂ : k ≤ 8) :
    (4*k-3) % N ≠ 0 := by
  intro hh
  have h := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (Int.dvd_of_emod_eq_zero hh)
    (show (4*k-3).natAbs < N.natAbs by omega)
  omega

theorem extreme_difference (k l : ℤ)
    (hk : k ≤ 8) (hl : -8 ≤ l) (h : k-l=16) : k=8 ∧ l = -8 := by omega

theorem chiral_square :
    ((-3 : ℚ)^2-(-4)^2)/25 = -7/25 ∧
      2*(-3 : ℚ)*(-4)/25 = 24/25 := by norm_num

theorem integral_chiral_trace_impossible (z : ℤ) : 25*z ≠ -14 := by omega

theorem intersection_has_spare (N t : ℤ)
    (hN : 7 ≤ N) (ht : N-1 ≤ 4*t) : 1 < t := by omega

theorem unit_pair_equal (x y u v : ℝ)
    (hx : x^2+u^2=1) (hy : y^2+v^2=1) (h : x+y=2) :
    x=1 ∧ y=1 ∧ u=0 ∧ v=0 := by
  have H : (x-1)^2+(y-1)^2+u^2+v^2=0 := by nlinarith
  have ax : (x-1)^2=0 := by
    nlinarith [sq_nonneg (y-1),sq_nonneg u,sq_nonneg v]
  have ay : (y-1)^2=0 := by
    nlinarith [sq_nonneg (x-1),sq_nonneg u,sq_nonneg v]
  have au : u^2=0 := by
    nlinarith [sq_nonneg (x-1),sq_nonneg (y-1),sq_nonneg v]
  have av : v^2=0 := by
    nlinarith [sq_nonneg (x-1),sq_nonneg (y-1),sq_nonneg u]
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp ax),sub_eq_zero.mp (sq_eq_zero_iff.mp ay),
    sq_eq_zero_iff.mp au,sq_eq_zero_iff.mp av⟩

theorem terminal_reduction {K : Type*} [Field K] {n : ℕ}
    (f g w : Fin (n+1) → K)
    (hg : ∀ i, i ≠ Fin.last n → g i=0) :
    (∑ i, f i*g i*w i) = f (Fin.last n)*g (Fin.last n)*w (Fin.last n) := by
  classical
  apply Finset.sum_eq_single
  · intro i _ hi
    simp [hg i hi]
  · simp

theorem anti_diagonal_unit_injective {K I : Type*} [Field K]
    (p : I ≃ I) (d w : I → K)
    (hw : ∀ i, w i ≠ 0) (h : ∀ i, w i*d (p i)=0) :
    d = 0 := by
  funext j
  have hh := (mul_eq_zero.mp (h (p.symm j))).resolve_left (hw (p.symm j))
  simpa using hh

#print axioms distinct_signed_support
#print axioms nonzero_midpoint_phase
#print axioms extreme_difference
#print axioms chiral_square
#print axioms integral_chiral_trace_impossible
#print axioms intersection_has_spare
#print axioms unit_pair_equal
#print axioms terminal_reduction
#print axioms anti_diagonal_unit_injective
end Bgs.NativeCoordinateRigidity
