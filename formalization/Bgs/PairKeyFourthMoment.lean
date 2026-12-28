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

private theorem coordinates_mem_of_bounds (x : Nat) (h1 : 2 ≤ x) (h2 : x < N) :
    x ∈ coordinates := by
  apply List.mem_map.mpr
  refine ⟨x-2,List.mem_range.mpr ?_,?_⟩ <;> omega

private theorem offDiag_of_bounds (p : Nat × Nat)
    (h : 2 ≤ p.1 ∧ p.1 < N ∧ 2 ≤ p.2 ∧ p.2 < N ∧ p.1 ≠ p.2) :
    p ∈ allOffDiagonal := by
  obtain ⟨x,y⟩ := p
  have hx := coordinates_mem_of_bounds x h.1 h.2.1
  have hy := coordinates_mem_of_bounds y h.2.2.1 h.2.2.2.1
  apply List.mem_filter.mpr
  refine ⟨?_, by simpa using h.2.2.2.2⟩
  change (x,y) ∈ coordinates.flatMap row
  apply List.mem_flatMap.mpr
  refine ⟨x,hx,List.mem_filterMap.mpr ?_⟩
  refine ⟨y,hy,?_⟩
  have hxn0 : x ≠ 0 := by omega
  have hxn1 : x ≠ 1 := by omega
  have hyn0 : y ≠ 0 := by omega
  have hyn1 : y ≠ 1 := by omega
  simp [admissible,hxn0,hxn1,hyn0,hyn1]

private def inverseGuard : Bool :=
  (List.range (N-1)).all fun i => ((i+1)*minv (i+1))%N == 1
private theorem inverseGuard_true : inverseGuard = true := by decide +kernel

private theorem minv_correct (y : Nat) (hy0 : 0 < y) (hy : y < N) :
    (y*minv y)%N = 1 := by
  have hm : y-1 ∈ List.range (N-1) := List.mem_range.mpr (by omega)
  have h := List.all_eq_true.mp inverseGuard_true (y-1) hm
  have he : y-1+1 = y := by omega
  rw [he] at h
  exact beq_iff_eq.mp h

private theorem ratio_times_denominator (x y : Nat) (hx : x < N) (hy0 : 0 < y) (hy : y < N) :
    (((x*minv y)%N)*y)%N = x := by
  rw [Nat.mod_mul_mod,Nat.mul_assoc,Nat.mul_comm (minv y) y,← Nat.mul_mod_mod x (y*minv y),
    minv_correct y hy0 hy,Nat.mul_one,Nat.mod_eq_of_lt hx]

private theorem key_image (p : Nat × Nat) (hp : p ∈ allOffDiagonal) :
    keyOf p ∈ allOffDiagonal := by
  obtain ⟨x,y⟩ := p
  have hb := offDiag_bounds (x,y) hp
  have hx1 : 2 ≤ x := hb.1
  have hx2 : x < N := hb.2.1
  have hy1 : 2 ≤ y := hb.2.2.1
  have hy2 : y < N := hb.2.2.2.1
  have hxy : x ≠ y := hb.2.2.2.2
  let u := (x*minv y)%N
  let v := ((x-1)*minv ((y-1)%N))%N
  have hul : u < N := Nat.mod_lt _ (by decide)
  have hvl : v < N := Nat.mod_lt _ (by decide)
  have hu : (u*y)%N=x := ratio_times_denominator x y hx2 (by omega) hy2
  have hv : (v*(y-1))%N=x-1 := by
    dsimp only [v]
    rw [Nat.mod_eq_of_lt (by omega : y-1 < N)]
    exact ratio_times_denominator (x-1) (y-1) (by omega) (by omega) (by omega)
  have hu0 : u≠0 := by
    intro h
    rw [h,Nat.zero_mul,Nat.zero_mod] at hu
    omega
  have hu1 : u≠1 := by
    intro h
    rw [h,Nat.one_mul,Nat.mod_eq_of_lt hy2] at hu
    exact hxy hu.symm
  have hv0 : v≠0 := by
    intro h
    rw [h,Nat.zero_mul,Nat.zero_mod] at hv
    omega
  have hv1 : v≠1 := by
    intro h
    rw [h,Nat.one_mul,Nat.mod_eq_of_lt (by omega : y-1 < N)] at hv
    exact hxy (by omega)
  have huv : u≠v := by
    intro he
    have hw : (u*(y-1))%N = x-1 := he ▸ hv
    have hmul : u*y = u*(y-1)+u := by
      calc
        u*y = u*((y-1)+1) := congrArg (u*·) (by omega)
        _ = _ := by rw [Nat.mul_add,Nat.mul_one]
    have hm : ((x-1)+u)%N=x := by
      calc
        _ = (((u*(y-1))%N)+u)%N := by rw [hw]
        _ = (u*y)%N := by rw [Nat.mod_add_mod,←hmul]
        _ = _ := hu
    unfold N at *
    exact hu1 (by omega)
  apply offDiag_of_bounds (u,v)
  exact ⟨by omega,hul,by omega,hvl,huv⟩

private theorem perm_of_nodup_subset_length {l r : List (Nat × Nat)}
    (hl : l.Nodup) (hr : r.Nodup) (hs : l ⊆ r) (he : l.length = r.length) :
    List.Perm l r := by
  apply (List.perm_ext_iff_of_nodup hl hr).mpr
  intro x
  refine ⟨fun h => hs h, ?_⟩
  intro hx
  apply Decidable.byContradiction
  intro hnx
  have hn : (x::l).Nodup := List.nodup_cons.mpr ⟨hnx,hl⟩
  have hsub : x::l ⊆ r := by
    intro a ha
    exact (List.mem_cons.mp ha).elim (fun h => h ▸ hx) (fun h => hs h)
  have hh := hn.length_le_of_subset hsub
  simp at hh
  omega

private theorem offDiag_keys_perm : List.Perm (allOffDiagonal.map keyOf) allOffDiagonal := by
  apply perm_of_nodup_subset_length offDiag_keys_nodup offDiag_source_nodup _ (List.length_map _)
  intro p hp
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hp
  exact key_image q hq

private theorem diagonal_key (p : Nat × Nat)
    (h : p ∈ allPairs.filter (fun p => p.1==p.2)) :
    keyOf p = (1,1) := by
  obtain ⟨hp,hd⟩ := List.mem_filter.mp h
  change p ∈ coordinates.flatMap row at hp
  obtain ⟨x,_,hr⟩ := List.mem_flatMap.mp hp
  obtain ⟨_,hpy⟩ := row_first x p hr
  obtain ⟨a,b⟩ := p
  have hb := coordinate_bounds b hpy
  have hab : a=b := beq_iff_eq.mp hd
  subst a
  unfold keyOf
  dsimp only
  rw [minv_correct b (by omega) hb.2,Nat.mod_eq_of_lt (by omega : b-1<N),
    minv_correct (b-1) (by omega) (by omega)]

private theorem diagonal_keys_exact :
    (allPairs.filter fun p => p.1 == p.2).map keyOf = List.replicate 51 (1,1) := by
  let l := allPairs.filter fun p => p.1 == p.2
  change l.map keyOf = _
  have hm : l.map keyOf = l.map (fun _ => (1,1)) :=
    List.map_congr_left (fun p hp => diagonal_key p hp)
  rw [hm,List.map_const']
  have hl : l.length = 51 := diagonal_multiplicity
  rw [hl]

private def keyDistribution : List (Nat × Nat) := List.replicate 51 (1,1) ++ allOffDiagonal

private theorem keys_distribution : List.Perm (allPairs.map keyOf) keyDistribution := by
  have h := (List.filter_append_perm (fun p : Nat × Nat => p.1 == p.2) allPairs).map keyOf
  change List.Perm (((allPairs.filter fun p => p.1 == p.2) ++ allOffDiagonal).map keyOf) _ at h
  rw [List.map_append,diagonal_keys_exact] at h
  exact h.symm.trans ((List.Perm.refl _).append offDiag_keys_perm)

private theorem minv_mod (y : Nat) : minv (y%N) = minv y :=
  (Nat.pow_mod y (N-2) N).symm

-- No field assumption is needed for this multiplicative rewrite: it follows
-- directly from the modular-power definition of minv.
private theorem crossFactor (x y a b : Nat) :
    ((x*a)*minv ((y*b)%N))%N =
      (((x*minv y)%N)*((a*minv b)%N))%N := by
  rw [minv_mod]
  change (x*a*((y*b)^(N-2)%N))%N =
    (((x*(y^(N-2)%N))%N)*((a*(b^(N-2)%N))%N))%N
  rw [Nat.mul_pow]
  simp only [Nat.mul_mod_mod, Nat.mod_mul_mod]
  ac_rfl

private def keyCross (p q : Nat × Nat) : Bool :=
  H.contains ((p.1*q.1)%N) && H.contains ((p.2*q.2)%N)

private theorem crossOK_eq_keyCross (p q : Nat × Nat) :
    crossOK p q = keyCross (keyOf p) (keyOf q) := by
  unfold crossOK keyCross keyOf
  dsimp only
  rw [crossFactor, crossFactor, minv_mod, minv_mod]

private def pairCount (l : List (Nat × Nat)) : Nat :=
  (l.flatMap fun p => (l.filter fun q => keyCross p q).map fun _ => 1).length

private theorem count_transform (l : List (Nat × Nat)) :
  (l.flatMap fun p => (l.filter fun q => crossOK p q).map fun _ => 1).length =
    pairCount (l.map keyOf) := by
  unfold pairCount
  simp only [List.flatMap_map, List.filter_map, List.map_map, Function.comp_def, ← crossOK_eq_keyCross]

private theorem countV4_key : countV4 = pairCount (allPairs.map keyOf) :=
  count_transform allPairs

private theorem flatMap_perm_pointwise {α β : Type} (l : List α) (f g : α → List β)
    (h : ∀ p, List.Perm (f p) (g p)) : List.Perm (l.flatMap f) (l.flatMap g) := by
  induction l with
  | nil => exact List.Perm.nil
  | cons p l ih =>
    simp only [List.flatMap_cons]
    exact (h p).append ih

private theorem pairCount_perm {l r : List (Nat × Nat)}
    (h : List.Perm l r) : pairCount l = pairCount r := by
  unfold pairCount
  apply List.Perm.length_eq
  refine (h.flatMap_right _).trans ?_
  apply flatMap_perm_pointwise
  intro p
  exact (h.filter _).map _

private def grid (xs ys : List Nat) : List (Nat × Nat) :=
  xs.flatMap fun x => ys.map fun y => (x,y)

private theorem grid_count (xs ys : List Nat) (P Q : Nat → Bool) :
    ((grid xs ys).filter fun p => P p.1 && Q p.2).length =
      (xs.filter P).length * (ys.filter Q).length := by
  induction xs with
  | nil => simp [grid]
  | cons x xs ih =>
    have h : grid (x::xs) ys = (ys.map fun y => (x,y)) ++ grid xs ys := rfl
    rw [h,List.filter_append,List.length_append,ih,List.filter_map]
    simp only [Function.comp_def]
    by_cases hp : P x
    · simp [hp,Nat.succ_mul,Nat.add_comm]
    · simp [hp]

private theorem allPairs_grid : allPairs = grid coordinates coordinates := by
  decide +kernel

private theorem diagonal_grid :
    allPairs.filter (fun p => p.1 == p.2) = coordinates.map (fun x => (x,x)) := by
  decide +kernel

private theorem offDiag_count (P Q : Nat → Bool) :
    (allOffDiagonal.filter fun q => P q.1 && Q q.2).length =
      (coordinates.filter P).length * (coordinates.filter Q).length -
      (coordinates.filter fun z => P z && Q z).length := by
  have h := (List.filter_append_perm (fun p : Nat × Nat => p.1 == p.2) allPairs).filter
    (fun q => P q.1 && Q q.2)
  have hh := h.length_eq
  change (((allPairs.filter fun p => p.1 == p.2) ++ allOffDiagonal).filter _).length = _ at hh
  rw [List.filter_append,List.length_append,diagonal_grid,List.filter_map,List.length_map,
    allPairs_grid,grid_count] at hh
  simp only [Function.comp_def] at hh
  omega

private def good (x y : Nat) : Bool := H.contains ((x*y)%N)
private def sCount (x : Nat) : Nat := (coordinates.filter fun y => good x y).length
private def tCount (x y : Nat) : Nat := (coordinates.filter fun z => good x z && good y z).length
private def rowCount (p : Nat × Nat) : Nat :=
  (if keyCross p (1,1) then 51 else 0) + (sCount p.1*sCount p.2 - tCount p.1 p.2)


private theorem rowCount_eq (p : Nat × Nat) :
    (keyDistribution.filter (keyCross p)).length = rowCount p := by
  unfold keyDistribution rowCount
  rw [List.filter_append,List.length_append,List.filter_replicate]
  change (if keyCross p (1,1) then List.replicate 51 (1,1) else []).length +
    (allOffDiagonal.filter (fun q => good p.1 q.1 && good p.2 q.2)).length = _
  rw [offDiag_count]
  unfold sCount tCount
  split <;> simp

private theorem pairCount_sum (l : List (Nat × Nat)) :
    pairCount l = (l.map fun p => (l.filter (keyCross p)).length).sum := by
  unfold pairCount
  rw [List.length_flatMap]
  simp only [List.length_map]

private theorem sum_repl_append (n : Nat) (p : Nat × Nat)
    (l : List (Nat × Nat)) (f : (Nat × Nat) → Nat) :
    ((List.replicate n p ++ l).map f).sum = n*f p + (l.map f).sum := by
  rw [List.map_append,List.sum_append_nat,List.map_replicate,List.sum_replicate_nat]

private theorem distribution_count :
    pairCount keyDistribution = 51*rowCount (1,1) + (allOffDiagonal.map rowCount).sum := by
  calc
    _ = (keyDistribution.map fun p => (keyDistribution.filter (keyCross p)).length).sum :=
      pairCount_sum _
    _ = (keyDistribution.map rowCount).sum :=
      congrArg List.sum (List.map_congr_left (fun p _ => rowCount_eq p))
    _ = _ := sum_repl_append 51 (1,1) allOffDiagonal rowCount

private def logOf (x : Nat) : Nat := ([53,0,1,17,2,47,18,14,3,34,48,6,19,24,15,12,4,10,35,37,49,31,7,39,20,42,25,51,16,46,13,33,5,23,11,9,36,30,38,41,50,45,32,22,8,29,40,44,21,28,43,27,26] : List Nat).getD x 53
private def classOf (x : Nat) : Nat := logOf x % 4
private def positiveResidues : List Nat := (List.range (N-1)).map fun i=>i+1

private theorem positive_mem (x : Nat) (hx : 0 < x) (hN : x < N) :
    x ∈ positiveResidues := by
  apply List.mem_map.mpr
  refine ⟨x-1,List.mem_range.mpr ?_,?_⟩ <;> omega

private def checkLog : Bool := positiveResidues.all fun x =>
  decide (logOf x < 52) && ((2^logOf x)%N == x)

private theorem checkLog_true : checkLog = true := by decide +kernel

private theorem logFacts (x : Nat) (hx : 0 < x) (hN : x < N) :
    logOf x < 52 ∧ (2^logOf x)%N = x := by
  have h := List.all_eq_true.mp checkLog_true x (positive_mem x hx hN)
  simpa only [Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] using h

private theorem H_exact : H = [1,10,47,46,36,42,49,13,24,28,15,44,16] := by decide +kernel

private def expGuard : Bool := (List.range 104).all fun e =>
  H.contains ((2^e)%N) == (e%4 == 0)

private theorem expGuard_true : expGuard = true := by
  unfold expGuard
  rw [H_exact]
  decide +kernel

private theorem expFact (e : Nat) (he : e < 104) :
    H.contains ((2^e)%N) = (e%4 == 0) :=
  beq_iff_eq.mp (List.all_eq_true.mp expGuard_true e (List.mem_range.mpr he))

private def goodClass (x y : Nat) : Bool := (classOf x+classOf y)%4 == 0

private theorem good_eq_class (x y : Nat) (hx : 0 < x) (hxN : x < N)
    (hy : 0 < y) (hyN : y < N) : good x y = goodClass x y := by
  have h1 := logFacts x hx hxN
  have h2 := logFacts y hy hyN
  have hm : (x*y)%N = (2^(logOf x+logOf y))%N := by
    calc
      _ = (((2^logOf x)%N)*((2^logOf y)%N))%N := by rw [h1.2,h2.2]
      _ = _ := by rw [Nat.mod_mul_mod,Nat.mul_mod_mod,Nat.pow_add]
  unfold good goodClass classOf
  rw [hm,expFact _ (by omega),Nat.add_mod (logOf x) (logOf y) 4]

private def classSize (c : Nat) : Nat := (coordinates.filter fun y => classOf y == c).length
private def smallS (x : Nat) : Nat := if classOf x == 0 then 12 else 13
private theorem csize0 : classSize 0 = 12 := by decide +kernel
private theorem csize1 : classSize 1 = 13 := by decide +kernel
private theorem csize2 : classSize 2 = 13 := by decide +kernel
private theorem csize3 : classSize 3 = 13 := by decide +kernel
private theorem class_bound (x : Nat) : classOf x < 4 := Nat.mod_lt _ (by decide)

private theorem sCount_class (x : Nat) (hx : 0 < x) (hxN : x < N) :
    sCount x = smallS x := by
  have h : sCount x = classSize ((4-classOf x)%4) := by
    unfold sCount classSize
    apply congrArg List.length
    apply List.filter_congr
    intro y hy
    have hy' := coordinate_bounds y hy
    rw [good_eq_class x y hx hxN (by omega) hy'.2]
    unfold goodClass
    rw [Bool.eq_iff_iff]
    simp only [beq_iff_eq]
    have hcx := class_bound x
    have hcy := class_bound y
    omega
  rw [h]
  have hc := class_bound x
  have hcase : classOf x = 0 ∨ classOf x = 1 ∨ classOf x = 2 ∨ classOf x = 3 := by omega
  unfold smallS
  rcases hcase with h0|h1|h2|h3
  · rw [h0]; exact csize0
  · rw [h1]; exact csize3
  · rw [h2]; exact csize2
  · rw [h3]; exact csize1

private theorem tCount_class (x y : Nat) (hx : 0 < x) (hxN : x < N)
    (hy : 0 < y) (hyN : y < N) :
    tCount x y = if classOf x = classOf y then sCount x else 0 := by
  by_cases h : classOf x = classOf y
  · rw [if_pos h]
    unfold tCount sCount
    apply congrArg List.length
    apply List.filter_congr
    intro z hz
    have hb := coordinate_bounds z hz
    rw [good_eq_class x z hx hxN (by omega) hb.2,good_eq_class y z hy hyN (by omega) hb.2]
    simp [goodClass,h]
  · rw [if_neg h]
    unfold tCount
    have hz : (coordinates.filter fun z => good x z && good y z) = [] := by
      apply List.filter_eq_nil_iff.mpr
      intro z hz hp
      have hb := coordinate_bounds z hz
      rw [good_eq_class x z hx hxN (by omega) hb.2,good_eq_class y z hy hyN (by omega) hb.2] at hp
      simp only [goodClass,Bool.and_eq_true,beq_iff_eq] at hp
      have hx' := class_bound x
      have hy' := class_bound y
      omega
    rw [hz]
    rfl

-- The exact four-class arithmetic sum replaces the old repeated scan of all
-- original pair combinations.
private def classScale (c : Nat) : Nat := if c == 0 then 12 else 13

private def classCost (i j : Nat) : Nat :=
  (if i==0 && j==0 then 51 else 0) +
    (classScale i * classScale j - (if i=j then classScale i else 0))

private def rowF (p : Nat × Nat) : Nat := classCost (classOf p.1) (classOf p.2)

private theorem rowCount_class (p : Nat × Nat) (hx : 0 < p.1) (hxN : p.1 < N)
    (hy : 0 < p.2) (hyN : p.2 < N) : rowCount p = rowF p := by
  unfold rowCount rowF classCost
  rw [tCount_class _ _ hx hxN hy hyN,sCount_class p.1 hx hxN,sCount_class p.2 hy hyN]
  change (if good p.1 1 && good p.2 1 then 51 else 0) + _ = _
  rw [good_eq_class _ _ hx hxN (by decide) (by decide),
    good_eq_class _ _ hy hyN (by decide) (by decide)]
  have hc1 : classOf 1 = 0 := by decide
  have hhx : classOf p.1 % 4 = classOf p.1 := Nat.mod_eq_of_lt (class_bound _)
  have hhy : classOf p.2 % 4 = classOf p.2 := Nat.mod_eq_of_lt (class_bound _)
  simp [goodClass,hc1,hhx,hhy,smallS,classScale]

private theorem offDiag_row_class :
    allOffDiagonal.map rowCount = allOffDiagonal.map rowF := by
  apply List.map_congr_left
  intro p hp
  have hb := offDiag_bounds p hp
  exact rowCount_class p (by omega) hb.2.1 (by omega) hb.2.2.2.1

private theorem perm_sum_nat {l r : List Nat} (h : List.Perm l r) : l.sum = r.sum := by
  induction h with
  | nil => rfl
  | cons a _ ih => simp [ih]
  | swap a b l => simp [Nat.add_left_comm]
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

private def classGridCost (l : List Nat) : Nat :=
  (l.flatMap fun i => l.map fun j => classCost i j).sum

private def classDiagCost (l : List Nat) : Nat :=
  (l.map fun i => classCost i i).sum

private theorem class_grid_perm {l r : List Nat} (h : List.Perm l r) :
    classGridCost l = classGridCost r := by
  unfold classGridCost
  apply perm_sum_nat
  refine (h.flatMap_right _).trans ?_
  apply flatMap_perm_pointwise
  intro i
  exact h.map _

private theorem class_diag_perm {l r : List Nat} (h : List.Perm l r) :
    classDiagCost l = classDiagCost r := perm_sum_nat (h.map _)

private theorem grid_class_sum (l : List Nat) :
    ((grid l l).map rowF).sum = classGridCost (l.map classOf) := by
  simp only [grid,classGridCost,rowF,List.map_flatMap,List.flatMap_map,List.map_map,Function.comp_def]

private theorem diag_class_sum (l : List Nat) :
    ((l.map fun x => (x,x)).map rowF).sum = classDiagCost (l.map classOf) := by
  simp only [classDiagCost,rowF,List.map_map,Function.comp_def]

private def classDistribution : List Nat :=
  List.replicate 12 0 ++ List.replicate 13 1 ++ List.replicate 13 2 ++ List.replicate 13 3

private theorem class_distribution : List.Perm (coordinates.map classOf) classDistribution := by
  decide +kernel

private theorem sum_distribution (f : Nat → Nat) :
    (classDistribution.map f).sum = 12*f 0+13*f 1+13*f 2+13*f 3 := by
  unfold classDistribution
  simp only [List.map_append,List.sum_append_nat,List.map_replicate,List.sum_replicate_nat]

private theorem sum_flatMap_nat {α : Type} (l : List α) (f : α → List Nat) :
    (l.flatMap f).sum = (l.map fun x => (f x).sum).sum := by
  induction l with
  | nil => rfl
  | cons h t ih => simp [List.flatMap_cons,ih]

private theorem grid_count_classes : classGridCost classDistribution = 422826 := by
  unfold classGridCost
  rw [sum_flatMap_nat,sum_distribution]
  simp only [sum_distribution]
  decide +kernel

private theorem diag_count_classes : classDiagCost classDistribution = 8280 := by
  unfold classDiagCost
  rw [sum_distribution]
  decide +kernel

private theorem offDiag_class_sum : (allOffDiagonal.map rowF).sum = 414546 := by
  have h := perm_sum_nat ((List.filter_append_perm (fun p : Nat × Nat => p.1 == p.2) allPairs).map rowF)
  change (((allPairs.filter fun p => p.1 == p.2) ++ allOffDiagonal).map rowF).sum =
    (allPairs.map rowF).sum at h
  rw [List.map_append,List.sum_append_nat,diagonal_grid,allPairs_grid,grid_class_sum,diag_class_sum,
    class_grid_perm class_distribution,class_diag_perm class_distribution,grid_count_classes,diag_count_classes] at h
  omega

private theorem full_pair_distribution_count : pairCount keyDistribution = 423879 := by
  rw [distribution_count,rowCount_class (1,1) (by decide) (by decide) (by decide) (by decide),
    offDiag_row_class,offDiag_class_sum]
  decide +kernel

theorem coupled_constraint_count : countV4 = 423879 := by
  calc
    countV4 = pairCount (allPairs.map keyOf) := countV4_key
    _ = pairCount keyDistribution := pairCount_perm keys_distribution
    _ = 423879 := full_pair_distribution_count

#print axioms diagonal_multiplicity
#print axioms off_diagonal_keys_injective
#print axioms coupled_constraint_count

end Bgs.PairKeyFourthMoment
