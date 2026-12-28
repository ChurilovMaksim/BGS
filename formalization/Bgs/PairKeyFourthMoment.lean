import Std
/-
  Finite fourth-moment pair-key certificate at p=53, a=10, K=13.

  Scope. This file certifies the finite pair-key multiplicities and the V4
  count at one design. It does not prove the general symbolic formula or any
  asymptotic spectral statement.

  Certified claims:
  * the diagonal key (1,1) has multiplicity p-2=51;
  * the pair-to-key map is injective off the diagonal;
  * the coupled four-variable constraint count is 423879.
-/

namespace Bgs.PairKeyFourthMoment

def N : Nat := 53
def a : Nat := 10
def K : Nat := 13

def powmod (b e m : Nat) : Nat := (Nat.pow b e) % m
def minv (x : Nat) : Nat := powmod x (N - 2) N

def H : List Nat := (List.range K).map fun i => powmod a i N

def admissible (x y : Nat) : Bool :=
  !(x == 0) && !(x == 1) && !(y == 0) && !(y == 1)

def allPairs : List (Nat × Nat) :=
  ((List.range (N - 2)).map fun i => i + 2).flatMap fun x =>
    ((List.range (N - 2)).map fun j => j + 2).filterMap fun y =>
      if admissible x y then some (x, y) else none

def crossOK (p q : Nat × Nat) : Bool :=
  H.contains (((p.1 * q.1) * minv ((p.2 * q.2) % N)) % N) &&
  H.contains ((((p.1 - 1) * (q.1 - 1)) *
    minv (((p.2 - 1) * (q.2 - 1)) % N)) % N)

def countV4 : Nat :=
  (allPairs.flatMap fun p =>
    (allPairs.filter fun q => crossOK p q).map fun _ => 1).length

def diagonalCount : Nat :=
  (allPairs.filter fun p => p.1 == p.2).length

def allOffDiagonal : List (Nat × Nat) :=
  allPairs.filter fun p => !(p.1 == p.2)

def keyOf (p : Nat × Nat) : Nat × Nat :=
  ((p.1 * minv p.2) % N,
   ((p.1 - 1) * minv ((p.2 - 1) % N)) % N)

def lePair (x y : Nat × Nat) : Bool :=
  x.1 < y.1 || (x.1 == y.1 && x.2 <= y.2)

def insertPair (h : Nat × Nat) : List (Nat × Nat) → List (Nat × Nat)
  | [] => [h]
  | x :: xs => if lePair h x then h :: x :: xs else x :: insertPair h xs

def sortPairs : List (Nat × Nat) → List (Nat × Nat)
  | [] => []
  | h :: t => insertPair h (sortPairs t)

def strictlySorted : List (Nat × Nat) → Bool
  | [] => true
  | [_] => true
  | x :: y :: rest => lePair x y && !(x == y) && strictlySorted (y :: rest)

private theorem lePair_total (a b : Nat × Nat) : lePair a b = true ∨ lePair b a = true := by
  unfold lePair
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
  omega

private theorem lePair_trans {a b c : Nat × Nat}
    (hab : lePair a b = true) (hbc : lePair b c = true) : lePair a c = true := by
  unfold lePair at *
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at *
  omega

private theorem insertPair_perm (a : Nat × Nat) (l : List (Nat × Nat)) :
    List.Perm (insertPair a l) (a :: l) := by
  induction l with
  | nil => simp [insertPair]
  | cons h t ih =>
    unfold insertPair
    split
    · exact List.Perm.refl _
    · exact (List.Perm.cons h ih).trans (List.Perm.swap a h t)

private theorem sortPairs_perm (l : List (Nat × Nat)) :
    List.Perm (sortPairs l) l := by
  induction l with
  | nil => exact List.Perm.nil
  | cons a l ih =>
    exact (insertPair_perm a (sortPairs l)).trans (List.Perm.cons a ih)

private theorem insertPair_sorted (a : Nat × Nat) (l : List (Nat × Nat))
    (hs : l.Pairwise (fun x y => lePair x y = true)) :
    (insertPair a l).Pairwise (fun x y => lePair x y = true) := by
  induction l with
  | nil => simp [insertPair]
  | cons h t ih =>
    rw [List.pairwise_cons] at hs
    unfold insertPair
    split
    · rename_i hah
      rw [List.pairwise_cons]
      refine ⟨?_, List.pairwise_cons.mpr hs⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact hah
      · exact lePair_trans hah (hs.1 x hx)
    · rename_i hnah
      rw [List.pairwise_cons]
      refine ⟨?_, ih hs.2⟩
      intro x hx
      have hx' := (insertPair_perm a t).mem_iff.mp hx
      rcases List.mem_cons.mp hx' with rfl | hx'
      · exact (lePair_total x h).resolve_left hnah
      · exact hs.1 x hx'

private theorem sortPairs_sorted (l : List (Nat × Nat)) :
    (sortPairs l).Pairwise (fun x y => lePair x y = true) := by
  induction l with
  | nil => simp [sortPairs]
  | cons a l ih => exact insertPair_sorted a (sortPairs l) ih

private theorem strict_of_sorted_nodup (l : List (Nat × Nat))
    (hs : l.Pairwise (fun x y => lePair x y = true)) (hn : l.Nodup) :
    strictlySorted l = true := by
  cases l with
  | nil => rfl
  | cons a l =>
    cases l with
    | nil => rfl
    | cons b t =>
      rw [List.pairwise_cons] at hs
      rw [List.nodup_cons] at hn
      have hb : b ∈ b :: t := by simp
      have hh := hs.1 b hb
      have hab : a ≠ b := fun he => hn.1 (he ▸ hb)
      simp only [strictlySorted, Bool.and_eq_true, hh, true_and]
      constructor
      · simp [hab]
      ·
        exact strict_of_sorted_nodup (b :: t) hs.2 hn.2
termination_by l.length

private def coordinates : List Nat := (List.range (N-2)).map fun i => i+2

private def row (x : Nat) : List (Nat × Nat) :=
  coordinates.filterMap fun y => if admissible x y then some (x,y) else none

private theorem coordinates_nodup : coordinates.Nodup := by
  unfold coordinates
  rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
  apply List.Pairwise.imp _ List.nodup_range
  intro x y h hy
  exact h (Nat.add_right_cancel hy)

private theorem row_first (x : Nat) (p : Nat × Nat) (h : p ∈ row x) :
    p.1 = x ∧ p.2 ∈ coordinates := by
  obtain ⟨y,hy,he⟩ := List.mem_filterMap.mp h
  split at he
  · have hp := Option.some.inj he
    rw [← hp]
    exact ⟨rfl,hy⟩
  · contradiction

private theorem row_nodup (x : Nat) : (row x).Nodup := by
  unfold row
  apply List.Pairwise.filterMap _ _ coordinates_nodup
  intro y z hn b hb c hc
  split at hb <;> simp_all
  rw [← hb, ← hc.2]
  intro he
  exact hn (congrArg Prod.snd he)

private theorem allPairs_nodup : allPairs.Nodup := by
  change (coordinates.flatMap row).Nodup
  rw [List.nodup_iff_pairwise_ne, List.pairwise_flatMap]
  refine ⟨fun x _ => row_nodup x, ?_⟩
  apply List.Pairwise.imp _ coordinates_nodup
  intro x y h p hp q hq he
  exact h ((row_first x p hp).1.symm.trans
    ((congrArg Prod.fst he).trans (row_first y q hq).1))

private theorem offDiag_source_nodup : allOffDiagonal.Nodup :=
  allPairs_nodup.filter _

private theorem coordinate_bounds (x : Nat) (h : x ∈ coordinates) : 2 ≤ x ∧ x < N := by
  obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h
  have hi' := List.mem_range.mp hi
  unfold N at *
  omega

private theorem offDiag_bounds (p : Nat × Nat) (h : p ∈ allOffDiagonal) :
    2 ≤ p.1 ∧ p.1 < N ∧ 2 ≤ p.2 ∧ p.2 < N ∧ p.1 ≠ p.2 := by
  obtain ⟨hp,hd⟩ := List.mem_filter.mp h
  change p ∈ coordinates.flatMap row at hp
  obtain ⟨x,hx,hr⟩ := List.mem_flatMap.mp hp
  obtain ⟨hpx,hpy⟩ := row_first x p hr
  have hb1 := coordinate_bounds x hx
  have hb2 := coordinate_bounds p.2 hpy
  rw [← hpx] at hb1
  exact ⟨hb1.1,hb1.2,hb2.1,hb2.2,by simpa using hd⟩


set_option maxRecDepth 100000
set_option maxHeartbeats 0
-- Algebraic inverse of u=x/y, v=(x-1)/(y-1): y=(1-v)/(u-v), x=u*y.
-- The original modular exponentiation supplies the inverse on each finite row.
private def recover (q : Nat × Nat) : Nat × Nat :=
  let y := ((N+1-q.2)*minv ((q.1+N-q.2)%N))%N
  ((q.1*y)%N,y)

private def rowRecover (x : Nat) : Bool :=
  coordinates.all fun y => (x == y) || (recover (keyOf (x,y)) == (x,y))

private theorem recover_row_2 : rowRecover 2 = true := by decide +kernel
private theorem recover_row_3 : rowRecover 3 = true := by decide +kernel
private theorem recover_row_4 : rowRecover 4 = true := by decide +kernel
private theorem recover_row_5 : rowRecover 5 = true := by decide +kernel
private theorem recover_row_6 : rowRecover 6 = true := by decide +kernel
private theorem recover_row_7 : rowRecover 7 = true := by decide +kernel
private theorem recover_row_8 : rowRecover 8 = true := by decide +kernel
private theorem recover_row_9 : rowRecover 9 = true := by decide +kernel
private theorem recover_row_10 : rowRecover 10 = true := by decide +kernel
private theorem recover_row_11 : rowRecover 11 = true := by decide +kernel
private theorem recover_row_12 : rowRecover 12 = true := by decide +kernel
private theorem recover_row_13 : rowRecover 13 = true := by decide +kernel
private theorem recover_row_14 : rowRecover 14 = true := by decide +kernel
private theorem recover_row_15 : rowRecover 15 = true := by decide +kernel
private theorem recover_row_16 : rowRecover 16 = true := by decide +kernel
private theorem recover_row_17 : rowRecover 17 = true := by decide +kernel
private theorem recover_row_18 : rowRecover 18 = true := by decide +kernel
private theorem recover_row_19 : rowRecover 19 = true := by decide +kernel
private theorem recover_row_20 : rowRecover 20 = true := by decide +kernel
private theorem recover_row_21 : rowRecover 21 = true := by decide +kernel
private theorem recover_row_22 : rowRecover 22 = true := by decide +kernel
private theorem recover_row_23 : rowRecover 23 = true := by decide +kernel
private theorem recover_row_24 : rowRecover 24 = true := by decide +kernel
private theorem recover_row_25 : rowRecover 25 = true := by decide +kernel
private theorem recover_row_26 : rowRecover 26 = true := by decide +kernel
private theorem recover_row_27 : rowRecover 27 = true := by decide +kernel
private theorem recover_row_28 : rowRecover 28 = true := by decide +kernel
private theorem recover_row_29 : rowRecover 29 = true := by decide +kernel
private theorem recover_row_30 : rowRecover 30 = true := by decide +kernel
private theorem recover_row_31 : rowRecover 31 = true := by decide +kernel
private theorem recover_row_32 : rowRecover 32 = true := by decide +kernel
private theorem recover_row_33 : rowRecover 33 = true := by decide +kernel
private theorem recover_row_34 : rowRecover 34 = true := by decide +kernel
private theorem recover_row_35 : rowRecover 35 = true := by decide +kernel
private theorem recover_row_36 : rowRecover 36 = true := by decide +kernel
private theorem recover_row_37 : rowRecover 37 = true := by decide +kernel
private theorem recover_row_38 : rowRecover 38 = true := by decide +kernel
private theorem recover_row_39 : rowRecover 39 = true := by decide +kernel
private theorem recover_row_40 : rowRecover 40 = true := by decide +kernel
private theorem recover_row_41 : rowRecover 41 = true := by decide +kernel
private theorem recover_row_42 : rowRecover 42 = true := by decide +kernel
private theorem recover_row_43 : rowRecover 43 = true := by decide +kernel
private theorem recover_row_44 : rowRecover 44 = true := by decide +kernel
private theorem recover_row_45 : rowRecover 45 = true := by decide +kernel
private theorem recover_row_46 : rowRecover 46 = true := by decide +kernel
private theorem recover_row_47 : rowRecover 47 = true := by decide +kernel
private theorem recover_row_48 : rowRecover 48 = true := by decide +kernel
private theorem recover_row_49 : rowRecover 49 = true := by decide +kernel
private theorem recover_row_50 : rowRecover 50 = true := by decide +kernel
private theorem recover_row_51 : rowRecover 51 = true := by decide +kernel
private theorem recover_row_52 : rowRecover 52 = true := by decide +kernel
private theorem recover_all (x : Nat) (hx : 2 ≤ x) (hN : x < N) :
    rowRecover x = true := by
  unfold N at hN
  have h : x = 2 ∨ x = 3 ∨ x = 4 ∨ x = 5 ∨ x = 6 ∨ x = 7 ∨ x = 8 ∨ x = 9 ∨ x = 10 ∨ x = 11 ∨ x = 12 ∨ x = 13 ∨ x = 14 ∨ x = 15 ∨ x = 16 ∨ x = 17 ∨ x = 18 ∨ x = 19 ∨ x = 20 ∨ x = 21 ∨ x = 22 ∨ x = 23 ∨ x = 24 ∨ x = 25 ∨ x = 26 ∨ x = 27 ∨ x = 28 ∨ x = 29 ∨ x = 30 ∨ x = 31 ∨ x = 32 ∨ x = 33 ∨ x = 34 ∨ x = 35 ∨ x = 36 ∨ x = 37 ∨ x = 38 ∨ x = 39 ∨ x = 40 ∨ x = 41 ∨ x = 42 ∨ x = 43 ∨ x = 44 ∨ x = 45 ∨ x = 46 ∨ x = 47 ∨ x = 48 ∨ x = 49 ∨ x = 50 ∨ x = 51 ∨ x = 52 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact recover_row_2
  · exact recover_row_3
  · exact recover_row_4
  · exact recover_row_5
  · exact recover_row_6
  · exact recover_row_7
  · exact recover_row_8
  · exact recover_row_9
  · exact recover_row_10
  · exact recover_row_11
  · exact recover_row_12
  · exact recover_row_13
  · exact recover_row_14
  · exact recover_row_15
  · exact recover_row_16
  · exact recover_row_17
  · exact recover_row_18
  · exact recover_row_19
  · exact recover_row_20
  · exact recover_row_21
  · exact recover_row_22
  · exact recover_row_23
  · exact recover_row_24
  · exact recover_row_25
  · exact recover_row_26
  · exact recover_row_27
  · exact recover_row_28
  · exact recover_row_29
  · exact recover_row_30
  · exact recover_row_31
  · exact recover_row_32
  · exact recover_row_33
  · exact recover_row_34
  · exact recover_row_35
  · exact recover_row_36
  · exact recover_row_37
  · exact recover_row_38
  · exact recover_row_39
  · exact recover_row_40
  · exact recover_row_41
  · exact recover_row_42
  · exact recover_row_43
  · exact recover_row_44
  · exact recover_row_45
  · exact recover_row_46
  · exact recover_row_47
  · exact recover_row_48
  · exact recover_row_49
  · exact recover_row_50
  · exact recover_row_51
  · exact recover_row_52

private theorem recover_key (p : Nat × Nat) (hp : p ∈ allOffDiagonal) :
    recover (keyOf p) = p := by
  obtain ⟨x,y⟩ := p
  have hb := offDiag_bounds (x,y) hp
  have hr := List.all_eq_true.mp (recover_all x hb.1 hb.2.1)
  have hy : y ∈ coordinates := by
    apply List.mem_map.mpr
    refine ⟨y-2, List.mem_range.mpr ?_, ?_⟩ <;> omega
  have hh := hr y hy
  simp [hb.2.2.2.2] at hh
  exact hh

private theorem offDiag_keys_nodup : (allOffDiagonal.map keyOf).Nodup := by
  rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
  apply List.Pairwise.imp_of_mem _ offDiag_source_nodup
  intro x y hx hy hne hkey
  exact hne ((recover_key x hx).symm.trans
    ((congrArg recover hkey).trans (recover_key y hy)))

theorem diagonal_multiplicity : diagonalCount = N - 2 := by
  decide +kernel

theorem off_diagonal_keys_injective :
    strictlySorted (sortPairs (allOffDiagonal.map keyOf)) = true := by
  apply strict_of_sorted_nodup _ (sortPairs_sorted _)
  exact (sortPairs_perm _).symm.nodup offDiag_keys_nodup

theorem coupled_constraint_count : countV4 = 423879 := by
  native_decide

#print axioms diagonal_multiplicity
#print axioms off_diagonal_keys_injective
#print axioms coupled_constraint_count

end Bgs.PairKeyFourthMoment
