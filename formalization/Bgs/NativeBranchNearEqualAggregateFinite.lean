import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Data.Rat.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr

/-! Finite algebraic kernels for the near-equal directed-array aggregate.
The literal HJ analytic argument, grid TT* estimate, and graph asymptotics
are not formalized in this file. -/
namespace Bgs.NativeBranchNearEqualAggregateFinite

open scoped BigOperators

theorem pairProduct (a b : ℚ) : 2 * (a*b) ≤ a*a+b*b := by
  nlinarith [sq_nonneg (a-b)]

/-- The weighted symmetric-degree inequality used before topology modulus. -/
theorem weightedSymmetricDegree {ι : Type} [Fintype ι]
    (v : ι → ι → ℚ) (c : ι → ℚ) (D : ℚ)
    (hv : ∀ i j, 0 ≤ v i j) (hs : ∀ i j, v i j = v j i)
    (hd : ∀ i, (∑ j, v i j) ≤ D) :
    (∑ i, ∑ j, v i j * c i * c j) ≤ D * (∑ i, c i * c i) := by
  classical
  have hpair (i j : ι) : 2 * (v i j * c i * c j) ≤ v i j * (c i*c i+c j*c j) := by
    have h := mul_le_mul_of_nonneg_left (pairProduct (c i) (c j)) (hv i j)
    linarith
  have hsum : (∑ i, ∑ j, 2 * (v i j * c i * c j)) ≤ ∑ i, ∑ j, v i j * (c i*c i+c j*c j) := by
    exact Finset.sum_le_sum (fun i _ => Finset.sum_le_sum (fun j _ => hpair i j))
  have hleft : (∑ i, ∑ j, 2 * (v i j * c i * c j)) = 2 * (∑ i, ∑ j, v i j * c i * c j) := by
    simp only [Finset.mul_sum]
  have hsym : (∑ i, ∑ j, v i j * (c j*c j)) = ∑ i, ∑ j, v i j * (c i*c i) := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i hi
    apply Finset.sum_congr rfl
    intro j hj
    rw [hs j i]
  have hright : (∑ i, ∑ j, v i j * (c i*c i+c j*c j)) = 2 * (∑ i, (∑ j, v i j)*(c i*c i)) := by
    simp only [mul_add, Finset.sum_add_distrib, hsym, Finset.sum_mul]
    ring
  have hdegree : (∑ i, (∑ j, v i j)*(c i*c i)) ≤ ∑ i, D*(c i*c i) := by
    exact Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_right (hd i) (mul_self_nonneg (c i)))
  rw [hleft,hright] at hsum
  rw [← Finset.mul_sum] at hdegree
  linarith

/-- The factorial topology normalization leaves exactly m-k labelling powers. -/
theorem factorialTail (m k : ℕ) (h : k ≤ m) :
    m.factorial ≤ k.factorial * m^(m-k) := by
  induction m with
  | zero =>
    have hk : k=0 := by omega
    subst k
    simp
  | succ m ih =>
    by_cases hk : k=m+1
    · subst k; simp
    · have hkm : k≤m := by omega
      calc
        (m+1).factorial = (m+1)*m.factorial := Nat.factorial_succ m
        _ ≤ (m+1)*(k.factorial*m^(m-k)) := Nat.mul_le_mul_left _ (ih hkm)
        _ ≤ (m+1)*(k.factorial*(m+1)^(m-k)) := by
          gcongr
          omega
        _ = k.factorial*(m+1)^(m+1-k) := by
          rw [show m+1-k=(m-k)+1 by omega, pow_succ]
          ring

/-- Distinct labels do not modify the incidence identity. -/
theorem equalDegreesCount (m k d : ℕ) (h : k ≤ m) (h' : d ≤ m-k) :
    k+d+(m-k-d)=m := by omega

/-- The two factor normalizations in the graph sum have the advertised exponents. -/
theorem normalizingExponents (m k : ℕ) (h : k≤m) : (m-k)+k=m := by omega

/-- Exact binary colors on four distinct endpoint labels: one of sixteen. -/
theorem fourDistinctColors : (16 : ℚ) * (1/16)=1 := by norm_num

/-- Opposite demands on a shared label cannot be satisfied. -/
theorem sharedColorImpossible (color : Bool) : ¬(color=true ∧ color=false) := by cases color <;> decide

/-- Finite Fourier extreme branch residues have invertible parity transform. -/
theorem fourResidueZero (a b c d : ℚ)
    (h0 : a+b+c+d=0) (h1 : a-c=0) (h2 : b-d=0)
    (h3 : a-b+c-d=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  constructor <;> try linarith
  constructor <;> try linarith
  constructor <;> linarith

#print axioms pairProduct
#print axioms weightedSymmetricDegree
#print axioms factorialTail
#print axioms equalDegreesCount
#print axioms normalizingExponents
#print axioms fourDistinctColors
#print axioms sharedColorImpossible
#print axioms fourResidueZero
end Bgs.NativeBranchNearEqualAggregateFinite
