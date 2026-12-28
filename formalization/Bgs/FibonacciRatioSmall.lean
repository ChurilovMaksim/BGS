/-
  Kernel-checked finite residue for the Fibonacci/Lucas ratio almost-Sidon
  theorem in mathematics/cayley-arithmetic/cayley_resultant_structure.md.

  The general theorem uses Carmichael's primitive-divisor theorem to reduce
  any non-forced collision to a bounded index range.  This module checks that
  residual range (indices 1..12) exactly.  It is not a formalization of
  Carmichael's theorem itself.
-/

namespace Bgs.FibonacciRatioSmall

structure Value where
  idx : Nat
  num : Int
  den : Nat
deriving DecidableEq, Repr

-- x_n = L_n/F_n for n=1,...,12.  Fractions need not be reduced because all
-- comparisons below are performed by exact cross multiplication.
def positive : List Value := [
  { idx := 1,  num := 1,   den := 1 },
  { idx := 2,  num := 3,   den := 1 },
  { idx := 3,  num := 4,   den := 2 },
  { idx := 4,  num := 7,   den := 3 },
  { idx := 5,  num := 11,  den := 5 },
  { idx := 6,  num := 18,  den := 8 },
  { idx := 7,  num := 29,  den := 13 },
  { idx := 8,  num := 47,  den := 21 },
  { idx := 9,  num := 76,  den := 34 },
  { idx := 10, num := 123, den := 55 },
  { idx := 11, num := 199, den := 89 },
  { idx := 12, num := 322, den := 144 }
]

def negValue (v : Value) : Value := { v with num := -v.num }

def signed : List Value := positive.flatMap fun v => [v, negValue v]

abbrev Pair := Value × Value

def pairs : List Pair :=
  signed.flatMap fun a =>
    signed.filterMap fun b =>
      if a == b then none else some (a, b)


def diffNum (a b : Value) : Int :=
  a.num * Int.ofNat b.den - b.num * Int.ofNat a.den


def diffDen (a b : Value) : Nat := a.den * b.den


def diffEq (a b c d : Value) : Bool :=
  diffNum a b * Int.ofNat (diffDen c d) ==
    diffNum c d * Int.ofNat (diffDen a b)


def collisionCount (p : Pair) : Nat :=
  (pairs.filter fun q => diffEq p.1 p.2 q.1 q.2).length

-- Sum over every ordered pair of the representation count at its difference;
-- this equals sum_d r(d)^2 without constructing rational hash keys.
def energy : Nat :=
  pairs.foldl (fun total p => total + collisionCount p) 0


def allHighCollisionsUseFirstThree : Bool :=
  pairs.all fun p =>
    if collisionCount p > 2 then
      decide (p.1.idx ≤ 3 ∧ p.2.idx ≤ 3)
    else true


def x1 : Value := { idx := 1, num := 1, den := 1 }
def nx1 : Value := negValue x1

def x2 : Value := { idx := 2, num := 3, den := 1 }
def x3 : Value := { idx := 3, num := 4, den := 2 }

private def row (a : Value) : List Pair := signed.filterMap fun b =>
  if a == b then none else some (a,b)
private def rowEnergy (a : Value) : Nat := ((row a).map collisionCount).sum
private def highOK (p : Pair) : Bool :=
  if collisionCount p > 2 then decide (p.1.idx ≤ 3 ∧ p.2.idx ≤ 3) else true
private def rowHigh (a : Value) : Bool := (row a).all highOK
private theorem foldl_count_sum (xs : List Pair) (z : Nat) :
    xs.foldl (fun total p => total + collisionCount p) z =
      z + (xs.map collisionCount).sum := by
  induction xs generalizing z with
  | nil => simp
  | cons h t ih => simp [List.foldl_cons, ih, Nat.add_assoc]
private theorem sum_rows (xs : List Value) :
    ((xs.flatMap row).map collisionCount).sum = (xs.map rowEnergy).sum := by
  induction xs with
  | nil => rfl
  | cons h t ih => simp only [List.flatMap_cons, List.map_append, List.sum_append, List.map_cons, List.sum_cons, rowEnergy, ih]
private theorem pairs_rows : pairs = signed.flatMap row := rfl
private theorem energy_rows : energy = (signed.map rowEnergy).sum := by
  unfold energy
  rw [foldl_count_sum, pairs_rows, Nat.zero_add, sum_rows]

private def negPair (p : Pair) : Pair := (negValue p.1, negValue p.2)
private theorem negValue_involutive (v : Value) : negValue (negValue v) = v := by
  cases v
  simp [negValue]
private theorem negValue_injective : Function.Injective negValue := by
  intro a b h
  simpa only [negValue_involutive] using congrArg negValue h
private theorem signed_neg_perm : (signed.map negValue).Perm signed := by
  decide +kernel
private theorem row_neg_perm (a : Value) : ((row a).map negPair).Perm (row (negValue a)) := by
  have heq : (row a).map negPair =
      (signed.map negValue).filterMap (fun b => if negValue a == b then none else some (negValue a,b)) := by
    unfold row
    rw [List.map_filterMap, List.filterMap_map]
    congr 1
    funext b
    by_cases h : a = b
    · simp [h]
    · have hn : negValue a ≠ negValue b := fun e => h (negValue_injective e)
      simp [h, hn, negPair]
  rw [heq]
  exact signed_neg_perm.filterMap _
private theorem rows_neg_perm (xs : List Value) :
    ((xs.flatMap row).map negPair).Perm ((xs.map negValue).flatMap row) := by
  induction xs with
  | nil => exact List.Perm.nil
  | cons a t ih =>
    simp only [List.flatMap_cons, List.map_append, List.map_cons]
    exact (row_neg_perm a).append ih
private theorem pairs_neg_perm : (pairs.map negPair).Perm pairs := by
  change ((signed.flatMap row).map negPair).Perm (signed.flatMap row)
  exact (rows_neg_perm signed).trans (signed_neg_perm.flatMap_right row)
private theorem diffNum_neg (a b : Value) :
    diffNum (negValue a) (negValue b) = - diffNum a b := by
  simp [diffNum, negValue, Int.neg_mul]
  omega
private theorem diffDen_neg (a b : Value) :
    diffDen (negValue a) (negValue b) = diffDen a b := rfl
private theorem diffEq_neg (p q : Pair) :
    diffEq (negPair p).1 (negPair p).2 (negPair q).1 (negPair q).2 = diffEq p.1 p.2 q.1 q.2 := by
  simp only [negPair, diffEq, diffNum_neg, diffDen_neg, Int.neg_mul]
  apply Bool.eq_iff_iff.mpr
  simp
private theorem collision_neg (p : Pair) : collisionCount (negPair p) = collisionCount p := by
  unfold collisionCount
  have h := (pairs_neg_perm.filter (fun q => diffEq (negPair p).1 (negPair p).2 q.1 q.2)).length_eq
  rw [List.filter_map, List.length_map] at h
  simpa only [Function.comp_def, diffEq_neg] using h.symm
private theorem row_energy_neg (a : Value) : rowEnergy (negValue a) = rowEnergy a := by
  have h := ((row_neg_perm a).map collisionCount).sum_nat
  rw [List.map_map] at h
  simpa only [rowEnergy, Function.comp_def, collision_neg] using h.symm
private theorem highOK_neg (p : Pair) : highOK (negPair p) = highOK p := by
  unfold highOK
  rw [collision_neg]
  rfl
private theorem row_high_neg (a : Value) : rowHigh (negValue a) = rowHigh a := by
  have h := List.Perm.all_eq (f := highOK) (row_neg_perm a)
  rw [List.all_map] at h
  have hf : highOK ∘ negPair = highOK := funext highOK_neg
  rw [hf] at h
  exact h.symm

private theorem rowCertificate01 : rowEnergy ({ idx := 1, num := 1, den := 1 } : Value) = 51 ∧ rowHigh ({ idx := 1, num := 1, den := 1 } : Value) = true := by
  decide +kernel

private theorem rowCertificate02 : rowEnergy ({ idx := 1, num := -1, den := 1 } : Value) = 51 ∧ rowHigh ({ idx := 1, num := -1, den := 1 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 1, num := 1, den := 1 } : Value)) = 51 ∧ rowHigh (negValue ({ idx := 1, num := 1, den := 1 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate01

private theorem rowCertificate03 : rowEnergy ({ idx := 2, num := 3, den := 1 } : Value) = 49 ∧ rowHigh ({ idx := 2, num := 3, den := 1 } : Value) = true := by
  decide +kernel

private theorem rowCertificate04 : rowEnergy ({ idx := 2, num := -3, den := 1 } : Value) = 49 ∧ rowHigh ({ idx := 2, num := -3, den := 1 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 2, num := 3, den := 1 } : Value)) = 49 ∧ rowHigh (negValue ({ idx := 2, num := 3, den := 1 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate03

private theorem rowCertificate05 : rowEnergy ({ idx := 3, num := 4, den := 2 } : Value) = 51 ∧ rowHigh ({ idx := 3, num := 4, den := 2 } : Value) = true := by
  decide +kernel

private theorem rowCertificate06 : rowEnergy ({ idx := 3, num := -4, den := 2 } : Value) = 51 ∧ rowHigh ({ idx := 3, num := -4, den := 2 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 3, num := 4, den := 2 } : Value)) = 51 ∧ rowHigh (negValue ({ idx := 3, num := 4, den := 2 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate05

private theorem rowCertificate07 : rowEnergy ({ idx := 4, num := 7, den := 3 } : Value) = 45 ∧ rowHigh ({ idx := 4, num := 7, den := 3 } : Value) = true := by
  decide +kernel

private theorem rowCertificate08 : rowEnergy ({ idx := 4, num := -7, den := 3 } : Value) = 45 ∧ rowHigh ({ idx := 4, num := -7, den := 3 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 4, num := 7, den := 3 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 4, num := 7, den := 3 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate07

private theorem rowCertificate09 : rowEnergy ({ idx := 5, num := 11, den := 5 } : Value) = 45 ∧ rowHigh ({ idx := 5, num := 11, den := 5 } : Value) = true := by
  decide +kernel

private theorem rowCertificate10 : rowEnergy ({ idx := 5, num := -11, den := 5 } : Value) = 45 ∧ rowHigh ({ idx := 5, num := -11, den := 5 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 5, num := 11, den := 5 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 5, num := 11, den := 5 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate09

private theorem rowCertificate11 : rowEnergy ({ idx := 6, num := 18, den := 8 } : Value) = 45 ∧ rowHigh ({ idx := 6, num := 18, den := 8 } : Value) = true := by
  decide +kernel

private theorem rowCertificate12 : rowEnergy ({ idx := 6, num := -18, den := 8 } : Value) = 45 ∧ rowHigh ({ idx := 6, num := -18, den := 8 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 6, num := 18, den := 8 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 6, num := 18, den := 8 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate11

private theorem rowCertificate13 : rowEnergy ({ idx := 7, num := 29, den := 13 } : Value) = 45 ∧ rowHigh ({ idx := 7, num := 29, den := 13 } : Value) = true := by
  decide +kernel

private theorem rowCertificate14 : rowEnergy ({ idx := 7, num := -29, den := 13 } : Value) = 45 ∧ rowHigh ({ idx := 7, num := -29, den := 13 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 7, num := 29, den := 13 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 7, num := 29, den := 13 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate13

private theorem rowCertificate15 : rowEnergy ({ idx := 8, num := 47, den := 21 } : Value) = 45 ∧ rowHigh ({ idx := 8, num := 47, den := 21 } : Value) = true := by
  decide +kernel

private theorem rowCertificate16 : rowEnergy ({ idx := 8, num := -47, den := 21 } : Value) = 45 ∧ rowHigh ({ idx := 8, num := -47, den := 21 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 8, num := 47, den := 21 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 8, num := 47, den := 21 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate15

private theorem rowCertificate17 : rowEnergy ({ idx := 9, num := 76, den := 34 } : Value) = 45 ∧ rowHigh ({ idx := 9, num := 76, den := 34 } : Value) = true := by
  decide +kernel

private theorem rowCertificate18 : rowEnergy ({ idx := 9, num := -76, den := 34 } : Value) = 45 ∧ rowHigh ({ idx := 9, num := -76, den := 34 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 9, num := 76, den := 34 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 9, num := 76, den := 34 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate17

private theorem rowCertificate19 : rowEnergy ({ idx := 10, num := 123, den := 55 } : Value) = 45 ∧ rowHigh ({ idx := 10, num := 123, den := 55 } : Value) = true := by
  decide +kernel

private theorem rowCertificate20 : rowEnergy ({ idx := 10, num := -123, den := 55 } : Value) = 45 ∧ rowHigh ({ idx := 10, num := -123, den := 55 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 10, num := 123, den := 55 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 10, num := 123, den := 55 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate19

private theorem rowCertificate21 : rowEnergy ({ idx := 11, num := 199, den := 89 } : Value) = 45 ∧ rowHigh ({ idx := 11, num := 199, den := 89 } : Value) = true := by
  decide +kernel

private theorem rowCertificate22 : rowEnergy ({ idx := 11, num := -199, den := 89 } : Value) = 45 ∧ rowHigh ({ idx := 11, num := -199, den := 89 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 11, num := 199, den := 89 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 11, num := 199, den := 89 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate21

private theorem rowCertificate23 : rowEnergy ({ idx := 12, num := 322, den := 144 } : Value) = 45 ∧ rowHigh ({ idx := 12, num := 322, den := 144 } : Value) = true := by
  decide +kernel

private theorem rowCertificate24 : rowEnergy ({ idx := 12, num := -322, den := 144 } : Value) = 45 ∧ rowHigh ({ idx := 12, num := -322, den := 144 } : Value) = true := by
  change rowEnergy (negValue ({ idx := 12, num := 322, den := 144 } : Value)) = 45 ∧ rowHigh (negValue ({ idx := 12, num := 322, den := 144 } : Value)) = true
  rw [row_energy_neg, row_high_neg]
  exact rowCertificate23

private theorem row_energy_profile : signed.map rowEnergy = [51, 51, 49, 49, 51, 51, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45] := by
  change [rowEnergy ({ idx := 1, num := 1, den := 1 } : Value), rowEnergy ({ idx := 1, num := -1, den := 1 } : Value), rowEnergy ({ idx := 2, num := 3, den := 1 } : Value), rowEnergy ({ idx := 2, num := -3, den := 1 } : Value), rowEnergy ({ idx := 3, num := 4, den := 2 } : Value), rowEnergy ({ idx := 3, num := -4, den := 2 } : Value), rowEnergy ({ idx := 4, num := 7, den := 3 } : Value), rowEnergy ({ idx := 4, num := -7, den := 3 } : Value), rowEnergy ({ idx := 5, num := 11, den := 5 } : Value), rowEnergy ({ idx := 5, num := -11, den := 5 } : Value), rowEnergy ({ idx := 6, num := 18, den := 8 } : Value), rowEnergy ({ idx := 6, num := -18, den := 8 } : Value), rowEnergy ({ idx := 7, num := 29, den := 13 } : Value), rowEnergy ({ idx := 7, num := -29, den := 13 } : Value), rowEnergy ({ idx := 8, num := 47, den := 21 } : Value), rowEnergy ({ idx := 8, num := -47, den := 21 } : Value), rowEnergy ({ idx := 9, num := 76, den := 34 } : Value), rowEnergy ({ idx := 9, num := -76, den := 34 } : Value), rowEnergy ({ idx := 10, num := 123, den := 55 } : Value), rowEnergy ({ idx := 10, num := -123, den := 55 } : Value), rowEnergy ({ idx := 11, num := 199, den := 89 } : Value), rowEnergy ({ idx := 11, num := -199, den := 89 } : Value), rowEnergy ({ idx := 12, num := 322, den := 144 } : Value), rowEnergy ({ idx := 12, num := -322, den := 144 } : Value)] = [51, 51, 49, 49, 51, 51, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45]
  simp only [rowCertificate01.1, rowCertificate02.1, rowCertificate03.1, rowCertificate04.1, rowCertificate05.1, rowCertificate06.1, rowCertificate07.1, rowCertificate08.1, rowCertificate09.1, rowCertificate10.1, rowCertificate11.1, rowCertificate12.1, rowCertificate13.1, rowCertificate14.1, rowCertificate15.1, rowCertificate16.1, rowCertificate17.1, rowCertificate18.1, rowCertificate19.1, rowCertificate20.1, rowCertificate21.1, rowCertificate22.1, rowCertificate23.1, rowCertificate24.1]
private theorem row_high_profile : signed.all rowHigh = true := by
  change ([({ idx := 1, num := 1, den := 1 } : Value), ({ idx := 1, num := -1, den := 1 } : Value), ({ idx := 2, num := 3, den := 1 } : Value), ({ idx := 2, num := -3, den := 1 } : Value), ({ idx := 3, num := 4, den := 2 } : Value), ({ idx := 3, num := -4, den := 2 } : Value), ({ idx := 4, num := 7, den := 3 } : Value), ({ idx := 4, num := -7, den := 3 } : Value), ({ idx := 5, num := 11, den := 5 } : Value), ({ idx := 5, num := -11, den := 5 } : Value), ({ idx := 6, num := 18, den := 8 } : Value), ({ idx := 6, num := -18, den := 8 } : Value), ({ idx := 7, num := 29, den := 13 } : Value), ({ idx := 7, num := -29, den := 13 } : Value), ({ idx := 8, num := 47, den := 21 } : Value), ({ idx := 8, num := -47, den := 21 } : Value), ({ idx := 9, num := 76, den := 34 } : Value), ({ idx := 9, num := -76, den := 34 } : Value), ({ idx := 10, num := 123, den := 55 } : Value), ({ idx := 10, num := -123, den := 55 } : Value), ({ idx := 11, num := 199, den := 89 } : Value), ({ idx := 11, num := -199, den := 89 } : Value), ({ idx := 12, num := 322, den := 144 } : Value), ({ idx := 12, num := -322, den := 144 } : Value)] : List Value).all rowHigh = true
  simp only [List.all_cons, List.all_nil, rowCertificate01.2, rowCertificate02.2, rowCertificate03.2, rowCertificate04.2, rowCertificate05.2, rowCertificate06.2, rowCertificate07.2, rowCertificate08.2, rowCertificate09.2, rowCertificate10.2, rowCertificate11.2, rowCertificate12.2, rowCertificate13.2, rowCertificate14.2, rowCertificate15.2, rowCertificate16.2, rowCertificate17.2, rowCertificate18.2, rowCertificate19.2, rowCertificate20.2, rowCertificate21.2, rowCertificate22.2, rowCertificate23.2, rowCertificate24.2, Bool.true_and]

-- N=12 gives |S_N|=24 and the exact formula
-- 2N(4N-3)+32 = 1112.
theorem bounded_energy : energy = 1112 := by
  rw [energy_rows, row_energy_profile]
  decide +kernel

-- Every non-forced collision in the bounded residue necessarily touches only
-- x_1,x_2,x_3.  Combined with the primitive-divisor argument, this isolates
-- the complete exceptional relation set in the general proof.
theorem bounded_high_collisions_are_local :
    allHighCollisionsUseFirstThree = true := by
  unfold allHighCollisionsUseFirstThree
  rw [pairs_rows, List.all_flatMap]
  exact row_high_profile

-- Representative high-multiplicity bins: +1, +2, +4.
theorem difference_one_multiplicity : collisionCount (x3, x1) = 4 := by
  decide +kernel

theorem difference_two_multiplicity : collisionCount (x2, x1) = 3 := by
  decide +kernel

theorem difference_four_multiplicity : collisionCount (x2, nx1) = 3 := by
  decide +kernel

#print axioms bounded_energy
#print axioms bounded_high_collisions_are_local
#print axioms difference_one_multiplicity
#print axioms difference_two_multiplicity
#print axioms difference_four_multiplicity

end Bgs.FibonacciRatioSmall
