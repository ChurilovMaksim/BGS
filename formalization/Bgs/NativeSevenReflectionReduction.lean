import Mathlib

/-!
An exact prime-reduction obstruction to the reflected triangular quotient.

A ring homomorphism to a domain that kills a denominator but not a
numerator rules out any equality of their positive powers. For a seventh
root, the cyclotomic arithmetic is Phi_7(-2)=43. Accordingly in ZMod 43,
the image of z=-2 satisfies z^7=1, 2+z=0, 2+z^6=23, and the two-step
reflected numerator has image 35. This gives all-power contradictions, not
a finite enumeration of candidate root-of-unity powers.

The abstract specialization takes the ring reduction map as input, and
the subsequent section constructs the required map on the universal
integral cyclotomic quotient using AdjoinRoot.lift. The final section
transfers vanishing complex polynomial identities at primitive seventh
roots to that quotient using Mathlib's exact integer cyclotomic minimum
polynomial theorem. Neither the auxiliary classification nor BGS is
claimed proved here.
-/

set_option autoImplicit false

namespace Bgs.NativeSevenReflectionReduction

/-- Positive powers cannot agree when an exact reduction to an integral
domain maps one base to a nonzero element and the other to zero. -/
theorem unequal_powers_of_reduction_zero {R S : Type*}
    [CommRing R] [CommRing S] [IsDomain S]
    (f : R →+* S) (a b : R) (m : ℕ) (hm : 0 < m)
    (ha : f a ≠ 0) (hb : f b = 0) : a^m ≠ b^m := by
  intro h
  have hh : (f a)^m = (f b)^m := by
    simpa only [map_pow] using congrArg f h
  rw [hb, zero_pow (by omega : m ≠ 0)] at hh
  exact pow_ne_zero m ha hh

/-- Geometric polynomial of degree six, equal to Phi_7 at prime 7. -/
def phi7val {R : Type*} [Semiring R] (z : R) : R :=
  1+z+z^2+z^3+z^4+z^5+z^6

theorem phi7_neg_two : phi7val (-2 : ℤ) = 43 := by decide

local instance : Fact (Nat.Prime 43) := ⟨by decide⟩

/-- The exact reduction at the prime 43. -/
theorem phi7_zero_mod43 : phi7val (41 : ZMod 43) = 0 := by decide

theorem reduction_coordinates :
    (41 : ZMod 43)^7=1 ∧
    (2 : ZMod 43)+41=0 ∧
    (2 : ZMod 43)+41^6=23 ∧
    (2 : ZMod 43)+41^2=6 ∧
    (2 : ZMod 43)+41^5=13 ∧
    ((2 : ZMod 43)+41^6)^2*((2 : ZMod 43)+41^2)=35 ∧
    ((2 : ZMod 43)+41)^2*((2 : ZMod 43)+41^5)=0 := by decide

/-- One-clock reflected quotient obstruction, conditional on the exact
cyclotomic reduction map f(z)=-2 modulo 43. For a seventh root z,
z^6=z^{-1}. The conclusion holds at every positive exponent m. -/
theorem reflected_one_clock_no_equal_powers {R : Type*} [CommRing R]
    (f : R →+* ZMod 43) (z : R) (hz : f z=41)
    (m : ℕ) (hm : 0 < m) :
    (2+z^6)^m ≠ (2+z)^m := by
  have ha : f (2+z^6) = 23 := by
    calc
      f (2+z^6) = 2+(f z)^6 := by simp [map_ofNat]
      _ = 23 := by rw [hz] <;> decide
  have hb : f (2+z)=0 := by
    calc
      f (2+z) = 2+f z := by simp [map_ofNat]
      _ = 0 := by rw [hz] <;> decide
  apply unequal_powers_of_reduction_zero f _ _ m hm
  · rw [ha]
    decide
  · exact hb

/-- Two-clock reflected quotient R(z)^2/R(z^2), with
R(z)=(2+z^{-1})/(2+z), after clearing denominators and using z^7=1.
It also cannot satisfy any positive-power equality. -/
theorem reflected_two_clock_no_equal_powers {R : Type*} [CommRing R]
    (f : R →+* ZMod 43) (z : R) (hz : f z=41)
    (m : ℕ) (hm : 0 < m) :
    (((2+z^6)^2)*(2+z^2))^m ≠ (((2+z)^2)*(2+z^5))^m := by
  have ha : f (((2+z^6)^2)*(2+z^2))=35 := by
    calc
      f (((2+z^6)^2)*(2+z^2)) =
          ((2+(f z)^6)^2)*(2+(f z)^2) := by simp [map_ofNat]
      _ = 35 := by rw [hz] <;> decide
  have hb : f (((2+z)^2)*(2+z^5))=0 := by
    calc
      f (((2+z)^2)*(2+z^5)) =
          ((2+f z)^2)*(2+(f z)^5) := by simp [map_ofNat]
      _ = 0 := by rw [hz] <;> decide
  apply unequal_powers_of_reduction_zero f _ _ m hm
  · rw [ha]
    decide
  · exact hb

/-! The actual quotient ring map, with the Mathlib AdjoinRoot universal
property rather than an assumed specialization. -/

open Polynomial

noncomputable def phi7poly : Polynomial ℤ :=
  1+X+X^2+X^3+X^4+X^5+X^6

theorem phi7poly_eq_cyclotomic : phi7poly = cyclotomic 7 ℤ := by
  letI : Fact (Nat.Prime 7) := ⟨by decide⟩
  rw [cyclotomic_prime]
  simp [phi7poly, Finset.sum_range_succ]

theorem reduction_polynomial_zero :
    phi7poly.eval₂ (Int.castRingHom (ZMod 43)) (41 : ZMod 43) = 0 := by
  simp only [phi7poly, eval₂_add, eval₂_one, eval₂_X, eval₂_pow] <;> decide

/-- Exact reduction of the universal integral seventh-cyclotomic ring. -/
noncomputable def reduce43 : AdjoinRoot phi7poly →+* ZMod 43 :=
  AdjoinRoot.lift (Int.castRingHom (ZMod 43)) 41 reduction_polynomial_zero

noncomputable def z7 : AdjoinRoot phi7poly := AdjoinRoot.root phi7poly

theorem reduce43_z7 : reduce43 z7 = 41 := by
  simp [reduce43,z7]

/-- Unconditional in the universal quotient: the required ring map
has been constructed. -/
theorem quotient_one_clock_no_equal_powers (m : ℕ) (hm : 0 < m) :
    (2+z7^6)^m ≠ (2+z7)^m :=
  reflected_one_clock_no_equal_powers reduce43 z7 reduce43_z7 m hm

theorem quotient_two_clock_no_equal_powers (m : ℕ) (hm : 0 < m) :
    (((2+z7^6)^2)*(2+z7^2))^m ≠ (((2+z7)^2)*(2+z7^5))^m :=
  reflected_two_clock_no_equal_powers reduce43 z7 reduce43_z7 m hm

/-! Complex primitive-root bridge, by the existing Mathlib theorem
cyclotomic_eq_minpoly over the integers. -/

/-- A complex vanishing relation at any primitive seventh root also
vanishes in the universal integer cyclotomic quotient. -/
theorem complex_vanishing_in_quotient {z : ℂ} (hz : IsPrimitiveRoot z 7)
    (P : Polynomial ℤ) (hP : aeval z P=0) :
    AdjoinRoot.mk phi7poly P=0 := by
  have hdvd : phi7poly ∣ P := by
    rw [phi7poly_eq_cyclotomic, cyclotomic_eq_minpoly hz (by decide)]
    apply minpoly.isIntegrallyClosed_dvd (hz.isIntegral (by decide : 0 < 7))
    exact hP
  exact AdjoinRoot.mk_eq_zero.mpr hdvd

/-- The one-clock numerator and denominator at an actual primitive
complex seventh root never have equal positive powers. -/
theorem complex_one_clock_no_equal_powers {z : ℂ}
    (hz : IsPrimitiveRoot z 7) (m : ℕ) (hm : 0 < m) :
    (2+z^6)^m ≠ (2+z)^m := by
  intro h
  let P : Polynomial ℤ := (2+X^6)^m-(2+X)^m
  have hP : aeval z P=0 := by simp [P,h,map_ofNat]
  have hQ := complex_vanishing_in_quotient hz P hP
  have hQ' : (2+z7^6)^m-(2+z7)^m=0 := by
    simpa [P,z7,map_ofNat] using hQ
  exact quotient_one_clock_no_equal_powers m hm (sub_eq_zero.mp hQ')

theorem complex_two_clock_no_equal_powers {z : ℂ}
    (hz : IsPrimitiveRoot z 7) (m : ℕ) (hm : 0 < m) :
    (((2+z^6)^2)*(2+z^2))^m ≠ (((2+z)^2)*(2+z^5))^m := by
  intro h
  let P : Polynomial ℤ := (((2+X^6)^2)*(2+X^2))^m-(((2+X)^2)*(2+X^5))^m
  have hP : aeval z P=0 := by simp [P,h,map_ofNat]
  have hQ := complex_vanishing_in_quotient hz P hP
  have hQ' : (((2+z7^6)^2)*(2+z7^2))^m-(((2+z7)^2)*(2+z7^5))^m=0 := by
    simpa [P,z7,map_ofNat] using hQ
  exact quotient_two_clock_no_equal_powers m hm (sub_eq_zero.mp hQ')

/-- Actual reflected complex quotient, using z^6=z^(-1).
The statement excludes every positive root-of-unity power, not merely
the fourteen roots in the cyclotomic field. -/
theorem complex_one_clock_ratio_no_power_one {z : ℂ}
    (hz : IsPrimitiveRoot z 7) (m : ℕ) (hm : 0 < m) :
    ((2+z^6)/(2+z))^m ≠ 1 := by
  intro h
  rw [div_pow] at h
  have hb : (2+z)^m ≠ 0 := by
    intro hb
    rw [hb, div_zero] at h
    exact zero_ne_one h
  have he := (div_eq_iff hb).mp h
  exact complex_one_clock_no_equal_powers hz m hm (by simpa using he)

theorem complex_two_clock_ratio_no_power_one {z : ℂ}
    (hz : IsPrimitiveRoot z 7) (m : ℕ) (hm : 0 < m) :
    ((((2+z^6)^2)*(2+z^2))/(((2+z)^2)*(2+z^5)))^m ≠ 1 := by
  intro h
  rw [div_pow] at h
  have hb : (((2+z)^2)*(2+z^5))^m ≠ 0 := by
    intro hb
    rw [hb, div_zero] at h
    exact zero_ne_one h
  have he := (div_eq_iff hb).mp h
  exact complex_two_clock_no_equal_powers hz m hm (by simpa using he)

#print axioms unequal_powers_of_reduction_zero
#print axioms phi7_neg_two
#print axioms phi7_zero_mod43
#print axioms reduction_coordinates
#print axioms reflected_one_clock_no_equal_powers
#print axioms reflected_two_clock_no_equal_powers
#print axioms phi7poly_eq_cyclotomic
#print axioms reduction_polynomial_zero
#print axioms reduce43_z7
#print axioms quotient_one_clock_no_equal_powers
#print axioms quotient_two_clock_no_equal_powers
#print axioms complex_vanishing_in_quotient
#print axioms complex_one_clock_no_equal_powers
#print axioms complex_two_clock_no_equal_powers
#print axioms complex_one_clock_ratio_no_power_one
#print axioms complex_two_clock_ratio_no_power_one

end Bgs.NativeSevenReflectionReduction
