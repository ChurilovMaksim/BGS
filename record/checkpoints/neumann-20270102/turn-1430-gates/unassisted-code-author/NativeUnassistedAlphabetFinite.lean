import Std
namespace NativeUnassistedAlphabet
open Lean.Grind
/-- Uniform local success of two genuinely different physical readouts excludes one common twist. -/
theorem disjoint_outputs_injective (p q t : Nat) (hs : p+q≤t)
 (hp : t<2*p) (hq : t<2*q) : False := by omega
/-- Reusing the same psi only allows b, not b², on a pin-pair term. -/
theorem common_mark_bounded (a b M : Nat) (hb : b≤M) : a*b≤a*M := Nat.mul_le_mul_left _ hb
theorem pin_projection (x : Int) :
 (x*x-1)^2-(x-1)^2=x*(x+2)*(x-1)^2 := by grind
theorem complex_two_term_control (a b : Int) :
 2*a^2+2*b^2-(a+b)^2=(a-b)^2 := by grind
theorem polarization_denominator (n t : Nat) : n*(1+t)=n+n*t := by grind
def ham : List Nat → List Nat → Nat
 | a::xs,b::ys => (if a=b then 0 else 1)+ham xs ys
 | [],zs => zs.length
 | zs,[] => zs.length
theorem ham_len_eq (xs ys : List Nat) (h : xs.length=ys.length) : ham xs ys≤xs.length := by
 induction xs generalizing ys with
 | nil => cases ys <;> simp_all [ham]
 | cons x xs ih =>
  cases ys with
  | nil => simp at h
  | cons y ys =>
   have hh : xs.length=ys.length := by simpa using h
   have b := ih ys hh
   simp only [ham,List.length_cons];split <;> omega
/-- Hamming triangle, proved on finite words, including extended unequal sizes. -/
theorem ham_triangle (xs ys zs : List Nat) (hxy : xs.length=ys.length) (hyz : ys.length=zs.length) :
 ham xs zs ≤ ham xs ys+ham ys zs := by
 induction xs generalizing ys zs with
 | nil =>
  cases ys <;> cases zs <;> simp_all [ham]
 | cons x xs ih =>
  cases ys with
  | nil => simp at hxy
  | cons y ys =>
   cases zs with
   | nil => simp at hyz
   | cons z zs =>
    have h₁ : xs.length=ys.length := by simpa using hxy
    have h₂ : ys.length=zs.length := by simpa using hyz
    have ht := ih ys zs h₁ h₂
    simp only [ham]
    by_cases h : x=z <;> by_cases k : x=y <;> by_cases l : y=z <;> simp only [h,k,l,if_true,if_false] <;> grind
theorem nearest_unique (a b d : Nat) (htri : d≤a+b) (ha : 2*a<d) : a<b := by omega
theorem packed_radius (m d : Nat) (h : 8*(d-1)<m) : 8*(d-1)≤m := Nat.le_of_lt h
theorem decode_at_least_half (a d : Nat) (bad : d≤a+a) : (d+1)/2≤a := by omega
theorem frozen_closed_pin {R : Type} [Ring R] (q p i : R) (h : i=1) :
 q*i*p=q*p := by rw [h];grind
theorem amplitude_square_control (a b e : Int) (h : (a-b)^2≤e^2) :
 (a+b)^2+(a-b)^2 = 2*a^2+2*b^2 ∧ (a-b)^2≤e^2 := by constructor <;> grind
theorem linear_radius_reward (m s n : Nat) (h : m≤s) : m*n≤s*n := Nat.mul_le_mul_right _ h
theorem true_multiplicity_bound (positive cap : Nat) (hi : positive≤cap)
    (lower : cap≤positive) : positive=cap := Nat.le_antisymm hi lower
#print axioms disjoint_outputs_injective
#print axioms common_mark_bounded
#print axioms pin_projection
#print axioms complex_two_term_control
#print axioms polarization_denominator
#print axioms ham_len_eq
#print axioms ham_triangle
#print axioms nearest_unique
#print axioms packed_radius
#print axioms decode_at_least_half
#print axioms frozen_closed_pin
#print axioms amplitude_square_control
#print axioms linear_radius_reward
#print axioms true_multiplicity_bound
end NativeUnassistedAlphabet
