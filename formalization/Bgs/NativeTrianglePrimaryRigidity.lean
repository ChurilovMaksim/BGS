import Mathlib

/-!
Finite algebraic inputs to auxiliary rational-rephasing rigidity.

The first part proves exact annihilation of 41-primary phases by any
coprime-order constraint (in particular orders dividing 2, 3, or 4).
The second part proves a finite triangle difference-set classification in
the two-dimensional vector space over Z/7: the complete six ordered
nonzero differences determine a three-point support up to translation
and inversion. The finite case split uses kernel reduction on six by six
direction pairs, not native_decide or an external asserted oracle.

These are algebraic inputs, not a formalization of the analytic auxiliary
all-twist formula, isolation of the period-three action class, or BGS.
-/

set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

namespace Bgs.NativeTrianglePrimaryRigidity

/-- A primary phase with an annihilating exponent coprime to its base
is the identity. The primary order need not be specified exactly. -/
theorem primary_coprime_trivial {G : Type*} [Monoid G]
    (z : G) (p R m : ℕ) (hc : Nat.Coprime p m)
    (hprimary : z^(p^R) = 1) (hk : z^m = 1) : z = 1 := by
  have h1 := orderOf_dvd_of_pow_eq_one hprimary
  have h2 := orderOf_dvd_of_pow_eq_one hk
  have hp : Nat.Coprime (p^R) m := Nat.Coprime.pow_left R hc
  have hcop : Nat.Coprime (orderOf z) m :=
    Nat.Coprime.coprime_dvd_left h1 hp
  have hd : orderOf z ∣ 1 := hcop.dvd_of_dvd_mul_left (by simpa using h2)
  obtain ⟨j, hj⟩ := hd
  calc
    z = z^1 := by simp
    _ = z^(orderOf z*j) := congrArg (fun k : ℕ => z^k) hj
    _ = 1 := by rw [pow_mul, pow_orderOf_eq_one, one_pow]

/-- A 41-primary phase whose cube is one is exactly one. -/
theorem primary_cube_trivial {G : Type*} [Monoid G] (z : G) (R : ℕ)
    (hprimary : z^(41^R) = 1) (hcube : z^3 = 1) : z = 1 :=
  primary_coprime_trivial z 41 R 3 (by decide) hprimary hcube

/-- The same exclusion for a 2-torsion constraint. -/
theorem primary_square_trivial {G : Type*} [Monoid G] (z : G) (R : ℕ)
    (hprimary : z^(41^R) = 1) (hsquare : z^2 = 1) : z = 1 :=
  primary_coprime_trivial z 41 R 2 (by decide) hprimary hsquare

/-- The fixed-root group of order dividing four cannot carry a nontrivial
41-primary phase. -/
theorem primary_fourth_trivial {G : Type*} [Monoid G] (z : G) (R : ℕ)
    (hprimary : z^(41^R) = 1) (hfourth : z^4 = 1) : z = 1 :=
  primary_coprime_trivial z 41 R 4 (by decide) hprimary hfourth

theorem primary_order_dvd_four {G : Type*} [Monoid G] (z : G) (R : ℕ)
    (hprimary : z^(41^R) = 1) (hd : orderOf z ∣ 4) : z = 1 := by
  obtain ⟨j, hj⟩ := hd
  have hfour : z^4 = 1 := by
    rw [hj, pow_mul, pow_orderOf_eq_one, one_pow]
  exact primary_fourth_trivial z R hprimary hfour

theorem primary_order_dvd_two {G : Type*} [Monoid G] (z : G) (R : ℕ)
    (hprimary : z^(41^R) = 1) (hd : orderOf z ∣ 2) : z = 1 := by
  obtain ⟨j, hj⟩ := hd
  have hsquare : z^2 = 1 := by
    rw [hj, pow_mul, pow_orderOf_eq_one, one_pow]
  exact primary_square_trivial z R hprimary hsquare

/-- The actual fixed-root determinant (L-I) for L=((3,-4),(-2,3)). -/
theorem fixed_root_determinant : (2 : ℤ)*2-(-4)*(-2)=-4 := by decide

abbrev V := ZMod 7 × ZMod 7

def e1 : V := (1,0)
def e2 : V := (0,1)

def triple (a b c : V) : Finset V := {a,b,c}
def seedTriangle : Finset V := triple 0 e1 e2

/-- The six ordered differences, retaining zero should labels coincide.
For the reference support all six are different and nonzero. -/
def sixDifferences (a b c : V) : Finset V :=
  {b-a, c-a, a-b, a-c, b-c, c-b}

def directions : Finset V :=
  {e1,e2,-e1,-e2,e1-e2,e2-e1}

theorem seed_directions : sixDifferences 0 e1 e2 = directions := by decide

theorem direction_count : directions.card = 6 ∧ (0 : V) ∉ directions := by decide

/-- Explicit enumeration of the only possible two nonzero normalized
vertices. The finite classification therefore needs only 36 ordered
pairs, not a search over all arbitrary translated supports. -/
def direction (j : Fin 6) : V :=
  if j.val = 0 then e1
  else if j.val = 1 then e2
  else if j.val = 2 then -e1
  else if j.val = 3 then -e2
  else if j.val = 4 then e1-e2
  else e2-e1

theorem direction_enumeration :
    directions = (Finset.univ : Finset (Fin 6)).image direction := by decide

def translate (t : V) (S : Finset V) : Finset V :=
  S.image (fun v => t+v)

def invertTranslate (t : V) (S : Finset V) : Finset V :=
  S.image (fun v => t-v)

/-- Six possible normalizations: choose one of the three vertices of the
seed, translate it to zero, and optionally invert. -/
abbrev normalizedOrbit (S : Finset V) : Prop :=
  S = translate 0 seedTriangle ∨
  S = translate (-e1) seedTriangle ∨
  S = translate (-e2) seedTriangle ∨
  S = invertTranslate 0 seedTriangle ∨
  S = invertTranslate e1 seedTriangle ∨
  S = invertTranslate e2 seedTriangle

/-- Kernel-computable 6×6 classification. Each pair must itself be made of
allowed directions; requiring its difference also to be allowed leaves
only the reference triangle, its translates containing 0, and inversions
of those translates. -/
theorem finite_normalized_classification :
    ∀ i j : Fin 6, direction i-direction j ∈ directions →
      normalizedOrbit (triple 0 (direction i) (direction j)) := by
  decide

theorem normalized_triangle_classification (a b : V)
    (ha : a ∈ directions) (hb : b ∈ directions) (hab : a-b ∈ directions) :
    ∃ t : V, triple 0 a b = translate t seedTriangle ∨
        triple 0 a b = invertTranslate t seedTriangle := by
  rw [direction_enumeration] at ha hb
  obtain ⟨i, _, hi⟩ := Finset.mem_image.mp ha
  obtain ⟨j, _, hj⟩ := Finset.mem_image.mp hb
  subst a
  subst b
  rcases finite_normalized_classification i j hab with h|h|h|h|h|h
  · exact ⟨0, Or.inl h⟩
  · exact ⟨-e1, Or.inl h⟩
  · exact ⟨-e2, Or.inl h⟩
  · exact ⟨0, Or.inr h⟩
  · exact ⟨e1, Or.inr h⟩
  · exact ⟨e2, Or.inr h⟩

private theorem unnormalize (a b c : V) :
    translate a (triple 0 (b-a) (c-a)) = triple a b c := by
  have hb : a+(b-a)=b := by abel
  have hc : a+(c-a)=c := by abel
  simp [translate, triple, hb, hc]

private theorem translate_translate (s t : V) (S : Finset V) :
    translate s (translate t S) = translate (s+t) S := by
  simp only [translate, Finset.image_image, Function.comp_def, add_assoc]

private theorem translate_invertTranslate (s t : V) (S : Finset V) :
    translate s (invertTranslate t S) = invertTranslate (s+t) S := by
  simp [translate, invertTranslate, Finset.image_image, Function.comp_def,
    sub_eq_add_neg, add_assoc]

/-- Three ordered labels with the reference set of six ordered differences
determine exactly a translate of the reference support or its inversion.

Equality of difference sets already rules out any label repetition:
the reference does not contain zero. The assumption is only an exact
finite difference-set identity, not a conclusion from unproved autocorrelation. -/
theorem triangle_difference_rigidity (a b c : V)
    (h : sixDifferences a b c = sixDifferences 0 e1 e2) :
    ∃ t : V, triple a b c = translate t seedTriangle ∨
        triple a b c = invertTranslate t seedTriangle := by
  rw [seed_directions] at h
  have hb : b-a ∈ directions := by
    rw [← h]
    simp [sixDifferences]
  have hc : c-a ∈ directions := by
    rw [← h]
    simp [sixDifferences]
  have hd : (b-a)-(c-a) ∈ directions := by
    rw [show (b-a)-(c-a)=b-c by abel, ← h]
    simp [sixDifferences]
  obtain ⟨t, ht⟩ := normalized_triangle_classification (b-a) (c-a) hb hc hd
  refine ⟨a+t, ?_⟩
  rcases ht with ht|ht
  · left
    rw [← unnormalize a b c, ht, translate_translate]
  · right
    rw [← unnormalize a b c, ht, translate_invertTranslate]

#print axioms primary_coprime_trivial
#print axioms primary_cube_trivial
#print axioms primary_order_dvd_two
#print axioms primary_order_dvd_four
#print axioms fixed_root_determinant
#print axioms direction_count
#print axioms finite_normalized_classification
#print axioms triangle_difference_rigidity

end Bgs.NativeTrianglePrimaryRigidity
