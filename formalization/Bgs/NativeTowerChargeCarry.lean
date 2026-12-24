import Mathlib

/-!
The sharp minimum collision multiplicity of distinct integer-radix tower
levels. This is the finite algebraic input to the multi-level principal-charge
neutrality theorem. It does not assert any semiclassical estimate, cumulant
factorization, convergence of the physical trace, or BGS statement.

Zeros may be inserted at arbitrary missing exponents; no consecutiveness
assumption is imposed on the active levels.
-/

set_option autoImplicit false

namespace Bgs.NativeTowerChargeCarry

/-- The integer argument of the shared principal action, before reducing
modulo one. -/
def charge (q n : ℕ) (a : ℕ → ℤ) : ℤ :=
  ∑ j ∈ Finset.range n, a j * (q : ℤ)^j

/-- Total absolute signed multiplicity. -/
def mass (n : ℕ) (a : ℕ → ℤ) : ℕ :=
  ∑ j ∈ Finset.range n, (a j).natAbs

private theorem charge_succ (q n : ℕ) (a : ℕ → ℤ) :
    charge q (n+1) a = a 0 + (q : ℤ) * charge q n (fun j => a (j+1)) := by
  unfold charge
  rw [Finset.sum_range_succ', Finset.mul_sum]
  simp only [pow_zero, mul_one]
  rw [add_comm]
  refine congrArg (fun z : ℤ => a 0 + z) ?_
  apply Finset.sum_congr rfl
  intro j _
  rw [pow_succ]
  ring

private theorem mass_succ (n : ℕ) (a : ℕ → ℤ) :
    mass (n+1) a = (a 0).natAbs + mass n (fun j => a (j+1)) := by
  unfold mass
  rw [Finset.sum_range_succ', add_comm]

/-- Vanishing of the finite absolute multiplicity forces every retained
charge coefficient to vanish. -/
theorem coeff_zero_of_mass_zero (n : ℕ) (a : ℕ → ℤ)
    (h : mass n a = 0) {j : ℕ} (hj : j < n) : a j = 0 := by
  have hle : (a j).natAbs ≤ mass n a := by
    unfold mass
    exact Finset.single_le_sum (f := fun i => (a i).natAbs)
      (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr hj)
  by_contra hn
  have hp := Int.natAbs_pos.mpr hn
  omega

private theorem charge_zero_of_mass_zero (q n : ℕ) (a : ℕ → ℤ)
    (h : mass n a = 0) : charge q n a = 0 := by
  unfold charge
  apply Finset.sum_eq_zero
  intro j hj
  rw [coeff_zero_of_mass_zero n a h (Finset.mem_range.mp hj), zero_mul]

/-- A nonempty exact cancellation among distinct powers of any base q≥2
requires at least q+1 absolute units, regardless of the number of levels. -/
theorem neutral_mass_ge (q : ℕ) (hq : 2 ≤ q) (n : ℕ) (a : ℕ → ℤ)
    (hz : charge q n a = 0) (hm : 0 < mass n a) :
    q+1 ≤ mass n a := by
  induction n generalizing a with
  | zero =>
    simp [mass] at hm
  | succ n ih =>
    rw [charge_succ] at hz
    rw [mass_succ] at hm ⊢
    by_cases h0 : a 0 = 0
    · have hq0 : (q : ℤ) ≠ 0 := by omega
      have hmul : (q : ℤ) * charge q n (fun j => a (j+1)) = 0 := by
        simpa [h0] using hz
      have ht := (mul_eq_zero.mp hmul).resolve_left hq0
      have hm' : 0 < mass n (fun j => a (j+1)) := by
        simpa [h0] using hm
      have hb := ih (fun j => a (j+1)) ht hm'
      simpa [h0] using hb
    · have hv : charge q n (fun j => a (j+1)) ≠ 0 := by
        intro hv0
        apply h0
        simpa [hv0] using hz
      have hrel : a 0 = -((q : ℤ) * charge q n (fun j => a (j+1))) := by
        omega
      have habs : (a 0).natAbs =
          q * (charge q n (fun j => a (j+1))).natAbs := by
        rw [hrel, Int.natAbs_neg, Int.natAbs_mul, Int.natAbs_natCast]
      have hpos : 1 ≤ (charge q n (fun j => a (j+1))).natAbs :=
        Int.natAbs_pos.mpr hv
      have hhead : q ≤ (a 0).natAbs := by
        rw [habs]
        calc
          q = q * 1 := by simp
          _ ≤ q * (charge q n (fun j => a (j+1))).natAbs :=
            Nat.mul_le_mul_left q hpos
      have htail : 0 < mass n (fun j => a (j+1)) := by
        by_contra hn
        have hm0 : mass n (fun j => a (j+1)) = 0 := by omega
        exact hv (charge_zero_of_mass_zero q n _ hm0)
      omega

/-- Low multiplicity makes exact neutral charge equivalent to individual
zero coefficients on each retained level. -/
theorem no_short_neutral (q : ℕ) (hq : 2 ≤ q) (n : ℕ) (a : ℕ → ℤ)
    (hz : charge q n a = 0) (hsmall : mass n a ≤ q) :
    ∀ j < n, a j = 0 := by
  have hm0 : mass n a = 0 := by
    by_contra hn
    have hp : 0 < mass n a := by omega
    have hb := neutral_mass_ge q hq n a hz hp
    omega
  intro j hj
  exact coeff_zero_of_mass_zero n a hm0 hj

/-- Total unsigned primitive-marker multiplicity dominates the absolute
signed charge multiplicity. -/
theorem marker_mass_ge (n : ℕ) (r s : ℕ → ℕ) :
    mass n (fun j => (r j : ℤ) - (s j : ℤ)) ≤
      ∑ j ∈ Finset.range n, (r j + s j) := by
  unfold mass
  apply Finset.sum_le_sum
  intro j _
  change ((r j : ℤ) - (s j : ℤ)).natAbs ≤ r j + s j
  by_cases h : r j ≤ s j
  · have he : (r j : ℤ) - (s j : ℤ) = -((s j - r j : ℕ) : ℤ) := by omega
    rw [he, Int.natAbs_neg, Int.natAbs_natCast]
    omega
  · have he : (r j : ℤ) - (s j : ℤ) = ((r j - s j : ℕ) : ℤ) := by omega
    rw [he, Int.natAbs_natCast]
    omega

/-- At the literal base 41, a nontrivial shared-action-neutral marker carry
costs at least 42 positive plus negative marker units. This applies to the
full fixed finite set of levels by filling absent indices with zero. -/
theorem native_41_carry_bound (n : ℕ) (r s : ℕ → ℕ)
    (hz : charge 41 n (fun j => (r j : ℤ) - (s j : ℤ)) = 0)
    (hn : ∃ j < n, r j ≠ s j) :
    42 ≤ ∑ j ∈ Finset.range n, (r j + s j) := by
  have hp : 0 < mass n (fun j => (r j : ℤ) - (s j : ℤ)) := by
    by_contra hh
    have hm0 : mass n (fun j => (r j : ℤ) - (s j : ℤ)) = 0 := by omega
    obtain ⟨j, hj, hne⟩ := hn
    have hzero := coeff_zero_of_mass_zero n
      (fun j => (r j : ℤ) - (s j : ℤ)) hm0 hj
    change (r j : ℤ) - (s j : ℤ) = 0 at hzero
    exact hne (by omega)
  have hc := neutral_mass_ge 41 (by decide) n _ hz hp
  exact le_trans hc (marker_mass_ge n r s)

/-- Any marker word of total count at most 41, if neutral in the exact
integer principal charge, is individually balanced at each level. -/
theorem native_41_no_short_carry (n : ℕ) (r s : ℕ → ℕ)
    (hz : charge 41 n (fun j => (r j : ℤ) - (s j : ℤ)) = 0)
    (hsmall : (∑ j ∈ Finset.range n, (r j + s j)) ≤ 41) :
    ∀ j < n, r j = s j := by
  intro j hj
  have hm := le_trans (marker_mass_ge n r s) hsmall
  have h := no_short_neutral 41 (by decide) n
    (fun j => (r j : ℤ) - (s j : ℤ)) hz hm j hj
  change (r j : ℤ) - (s j : ℤ) = 0 at h
  omega

/-- The adjacent-level carry (-q,1) attains the sharp bound q+1
for every q. -/
def sharpCharge (q : ℕ) (j : ℕ) : ℤ :=
  if j = 0 then -(q : ℤ) else if j = 1 then 1 else 0

theorem sharp_carry (q : ℕ) :
    charge q 2 (sharpCharge q) = 0 ∧ mass 2 (sharpCharge q) = q+1 := by
  constructor
  · simp [charge, sharpCharge, Finset.sum_range_succ]
  · simp [mass, sharpCharge, Finset.sum_range_succ]

#print axioms coeff_zero_of_mass_zero
#print axioms neutral_mass_ge
#print axioms no_short_neutral
#print axioms marker_mass_ge
#print axioms native_41_carry_bound
#print axioms native_41_no_short_carry
#print axioms sharp_carry

end Bgs.NativeTowerChargeCarry
