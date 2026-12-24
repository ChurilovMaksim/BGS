import Mathlib

/-!
Exact integer 2-by-2 arithmetic and full depth lifting for the native
Pell automorphism. The modular-order seeds and the matrix power expansion
are independent of any orbit counting, phase sum, or quantum asymptotics.
-/

set_option autoImplicit false

namespace Bgs.NativePellAuxiliaryLifting

@[ext] structure Mat2 where
  a : ℤ
  b : ℤ
  c : ℤ
  d : ℤ
  deriving DecidableEq

def unit : Mat2 := ⟨1,0,0,1⟩
def zero : Mat2 := ⟨0,0,0,0⟩

def add (A B : Mat2) : Mat2 :=
  ⟨A.a+B.a, A.b+B.b, A.c+B.c, A.d+B.d⟩

def scale (u : ℤ) (A : Mat2) : Mat2 :=
  ⟨u*A.a, u*A.b, u*A.c, u*A.d⟩

def mul (A B : Mat2) : Mat2 :=
  ⟨A.a*B.a+A.b*B.c, A.a*B.b+A.b*B.d,
   A.c*B.a+A.d*B.c, A.c*B.b+A.d*B.d⟩

def det (A : Mat2) : ℤ := A.a*A.d-A.b*A.c

def power (A : Mat2) : ℕ → Mat2
  | 0 => unit
  | n+1 => mul (power A n) A

def residue (p : ℤ) (A : Mat2) : Mat2 :=
  ⟨A.a % p, A.b % p, A.c % p, A.d % p⟩

def L : Mat2 := ⟨3,-4,-2,3⟩
def B : Mat2 := ⟨82,-116,-58,82⟩

theorem L_fifth : power L 5 = add unit (scale 41 B) := by decide

theorem det_B : det B = -4 := by decide

theorem mod41_order_seed :
    residue 41 (power L 5) = unit ∧
    residue 41 (power L 1) ≠ unit ∧
    residue 41 (power L 2) ≠ unit ∧
    residue 41 (power L 3) ≠ unit ∧
    residue 41 (power L 4) ≠ unit := by decide

theorem mod7_order_seed :
    residue 7 (power L 3) = unit ∧
    residue 7 (power L 1) ≠ unit ∧
    residue 7 (power L 2) ≠ unit := by decide

private theorem unit_mul (A : Mat2) : mul unit A = A := by
  apply Mat2.ext <;> simp [mul, unit]

private theorem mul_unit (A : Mat2) : mul A unit = A := by
  apply Mat2.ext <;> simp [mul, unit]

private theorem mul_assoc (A B C : Mat2) :
    mul (mul A B) C = mul A (mul B C) := by
  apply Mat2.ext <;> simp [mul] <;> ring

private theorem power_add (A : Mat2) (m n : ℕ) :
    power A (m+n) = mul (power A m) (power A n) := by
  induction n with
  | zero => simp [power, mul_unit]
  | succ n ih =>
    change mul (power A (m+n)) A = mul (power A m) (mul (power A n) A)
    exact (congrArg (fun X : Mat2 => mul X A) ih).trans
      (mul_assoc (power A m) (power A n) A)

private theorem power_mul (A : Mat2) (m n : ℕ) :
    power A (m*n) = power (power A m) n := by
  induction n with
  | zero => simp [power]
  | succ n ih =>
    simp only [Nat.mul_succ, power_add, ih, power]

/-- Binomial second coefficient, as a natural-number recurrence so that
no division or field argument is involved. -/
def tri : ℕ → ℕ
  | 0 => 0
  | n+1 => tri n+n

theorem tri_41 : tri 41 = 820 := by decide

/-- Exact second-order binomial lifting for every integer scale and every
matrix, including non-diagonal and nonsymmetric matrices. The remainder is
a genuine integral matrix. Higher terms are collected in D, not discarded. -/
theorem second_order_expansion (x : ℤ) (C : Mat2) (n : ℕ) :
    ∃ D : Mat2,
      power (add unit (scale x C)) n =
        add unit (add (scale ((n : ℤ)*x) C)
          (add (scale ((tri n : ℤ)*x^2) (mul C C)) (scale (x^3) D))) := by
  induction n with
  | zero =>
    refine ⟨zero, ?_⟩
    apply Mat2.ext <;> simp [power, tri, unit, add, scale, zero]
  | succ n ih =>
    obtain ⟨D, hD⟩ := ih
    refine ⟨add D (add (scale (tri n : ℤ) (mul (mul C C) C))
                    (scale x (mul D C))), ?_⟩
    rw [power, hD]
    apply Mat2.ext <;> simp [mul, add, scale, unit, tri, Nat.cast_succ, Nat.cast_add] <;> ring

/-- The 41st power lifts a 41-divisible perturbation through one further
factor of 41, preserving its first divided residue. This is an integral
identity for arbitrary integer y and arbitrary C. -/
theorem lift_41 (y : ℤ) (C : Mat2) :
    ∃ E : Mat2,
      power (add unit (scale (41*y) C)) 41 =
        add unit (add (scale (41^2*y) C) (scale (41^3*y) E)) := by
  obtain ⟨D, hD⟩ := second_order_expansion (41*y) C 41
  refine ⟨add (scale (20*y) (mul C C)) (scale (y^2) D), ?_⟩
  rw [hD, tri_41]
  apply Mat2.ext <;> norm_num [mul, add, scale, unit] <;> ring

/-- At all depths the first divided matrix is exactly B modulo 41:
L^(5*41^n) = I + 41^(n+1) (B+41 D). -/
theorem all_depths (n : ℕ) :
    ∃ D : Mat2,
      power L (5*41^n) = add unit
        (scale ((41 : ℤ)^(n+1)) (add B (scale 41 D))) := by
  induction n with
  | zero =>
    refine ⟨zero, ?_⟩
    rw [show 5*(41 : ℕ)^0 = 5 by decide, L_fifth]
    apply Mat2.ext <;> norm_num [unit, add, scale, B, zero]
  | succ n ih =>
    obtain ⟨D, hD⟩ := ih
    obtain ⟨E, hE⟩ := lift_41 ((41 : ℤ)^n) (add B (scale 41 D))
    refine ⟨add D E, ?_⟩
    have hm : 5*(41 : ℕ)^(n+1) = (5*41^n)*41 := by
      rw [pow_succ]
      ring
    have hx : (41 : ℤ)^(n+1) = 41*(41 : ℤ)^n := by
      rw [pow_succ]
      ring
    rw [hm, power_mul, hD, hx, hE]
    have hn : (41 : ℤ)^(n+1+1) = (41 : ℤ)^n*41^2 := by
      rw [pow_succ, pow_succ]
      ring
    rw [hn]
    apply Mat2.ext <;> simp [unit, add, scale] <;> ring

/-- The determinant of B+41D is always -4 modulo 41. This is an exact
integer divisibility identity, not a finite-depth replay. -/
theorem divided_det_congruence (D : Mat2) :
    (41 : ℤ) ∣ det (add B (scale 41 D)) + 4 := by
  refine ⟨82*D.a+82*D.d+116*D.c+58*D.b+41*det D, ?_⟩
  norm_num [det, add, scale, B] <;> ring

theorem divided_det_not_dvd (D : Mat2) :
    ¬ (41 : ℤ) ∣ det (add B (scale 41 D)) := by
  intro hz
  obtain ⟨u, hu⟩ := hz
  obtain ⟨v, hv⟩ := divided_det_congruence D
  omega

/-- Divided matrix has invertible determinant modulo 41 at every depth.
Thus the congruence depth is not an artifact of a zero determinant. -/
theorem depth_with_nonzero_divided_det (n : ℕ) :
    ∃ C : Mat2,
      power L (5*41^n) = add unit (scale ((41 : ℤ)^(n+1)) C) ∧
      ¬ (41 : ℤ) ∣ det C := by
  obtain ⟨D, hD⟩ := all_depths n
  exact ⟨add B (scale 41 D), hD, divided_det_not_dvd D⟩

#print axioms L_fifth
#print axioms det_B
#print axioms mod41_order_seed
#print axioms mod7_order_seed
#print axioms second_order_expansion
#print axioms lift_41
#print axioms all_depths
#print axioms divided_det_not_dvd
#print axioms depth_with_nonzero_divided_det

end Bgs.NativePellAuxiliaryLifting
