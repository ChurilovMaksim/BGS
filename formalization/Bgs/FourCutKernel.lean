import Std

/- Bounded, executable finite classification only. No assertion here proves the
   contraction reduction, word/permutation correspondence, or BGS universality. -/
namespace Bgs.FourCutKernel

def choose : Nat → List Nat → List (List Nat)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, x :: xs => (choose k xs).map (x :: ·) ++ choose (k + 1) xs

def swap (a b x : Nat) : Nat := if x == a then b else if x == b then a else x

def label (classes : List (List Nat)) (x : Nat) : Nat :=
  classes.foldl (fun out cl => if cl.contains x then cl.headD x else out) x

def cycleMap (cl : List Nat) (x : Nat) : Nat :=
  let pairs := cl.zip (cl.drop 1 ++ cl.take 1)
  (pairs.find? (fun p => p.1 == x)).map (·.2) |>.getD x

def tau (classes : List (List Nat)) (x : Nat) : Nat :=
  classes.foldl (fun out cl => cycleMap cl out) x

def tauInv (classes : List (List Nat)) (x : Nat) : Nat :=
  tau (classes.map List.reverse) x

def crossing (heads : List Nat) (x : Nat) : Nat :=
  match heads with
  | [a,b,c,d] => swap a c (swap b d x)
  | _ => x

def distinct : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && distinct xs

def sameSet (xs ys : List Nat) : Bool :=
  xs.all ys.contains && ys.all xs.contains

/-- Both cut sets and the alternating support must have the exact local form.
    All modular arithmetic uses source positions 0,...,m-1. -/
def localForm (m : Nat) (classes : List (List Nat)) (h hp : List Nat) : Bool :=
  (List.range m).any fun a =>
    let pos := fun j => (a + j) % m
    sameSet classes.flatten [pos 0, pos 1, pos 2, pos 3] &&
    label classes (pos 0) == label classes (pos 2) &&
    label classes (pos 1) == label classes (pos 3) &&
    label classes (pos 0) != label classes (pos 1) &&
    (List.range m).any fun z =>
      let h1 := [pos 0, pos 1, pos 4, z]
      let h2 := [pos 0, pos 3, pos 4, z]
      distinct h1 && distinct h2 &&
      ((sameSet h h1 && sameSet hp h2) || (sameSet h h2 && sameSet hp h1))

structure Stats where
  configurations : Nat := 0
  matchCount : Nat := 0
  valid : Bool := true
  deriving Repr, BEq, DecidableEq

def Stats.add (x y : Stats) : Stats :=
  ⟨x.configurations + y.configurations, x.matchCount + y.matchCount, x.valid && y.valid⟩

/-- Conjugate r=c∘crossing(H) by tau. Recover H' as the actual
    changed-predecessor set, not as a guessed or supplied head set. -/
def testHeads (m : Nat) (classes : List (List Nat)) (triple : Bool)
    (h : List Nat) : Stats := Id.run do
  if !distinct (h.map (label classes)) then return {}
  let pred := fun x => (x + m - 1) % m
  let rp := fun x => tau classes (pred (crossing h (tauInv classes x)))
  let hp := (List.range m).filter (fun x => rp x != pred x)
  if hp.length != 4 || !distinct (hp.map (label classes)) then return {}
  if !(List.range m).all (fun x => rp x == pred (crossing hp x)) then return {}
  return ⟨0, 1, h != hp && !triple && localForm m classes h hp⟩

def testClasses (m : Nat) (classes : List (List Nat)) (triple : Bool) : Stats :=
  (choose 4 (List.range m)).foldl
    (fun st h => st.add (testHeads m classes triple h)) ⟨1,0,true⟩

def pairClasses : List Nat → List (List (List Nat))
  | [a,b,c,d] => [[[a,b],[c,d]], [[a,c],[b,d]], [[a,d],[b,c]]]
  | _ => []

def tripleClasses : List Nat → List (List (List Nat))
  | [a,b,c] => [[[a,b,c]], [[a,c,b]]]
  | _ => []

def atSize (m : Nat) (triple : Bool) : Stats :=
  let supports := choose (if triple then 3 else 4) (List.range m)
  supports.foldl (fun st support =>
    let cases := if triple then tripleClasses support else pairClasses support
    cases.foldl (fun out cl => out.add (testClasses m cl triple)) st) {}

def through (maxSize : Nat) (triple : Bool) : Stats :=
  ((List.range (maxSize + 1)).filter (· ≥ 5)).foldl
    (fun st m => st.add (atSize m triple)) {}



/-- Exhaustive compressed two-transposition domain: 5 ≤ m ≤ 12. -/
theorem pairs_through_12 : through 12 false = ⟨3858, 560, true⟩ := by native_decide

-- Structural duplicate-label certificate for the complete oriented triple range.
set_option maxHeartbeats 150000000

set_option maxRecDepth 1000000
private theorem choose_spec (k : Nat) (xs h : List Nat) (hh : h ∈ choose k xs) :
    h.length = k ∧ h.Sublist xs := by
  induction xs generalizing k h with
  | nil =>
    cases k <;> simp [choose] at hh
    subst h
    simp
  | cons x xs ih =>
    cases k with
    | zero =>
      simp [choose] at hh
      subst h
      simp
    | succ k =>
      simp only [choose,List.mem_append,List.mem_map] at hh
      rcases hh with ⟨h',hh',rfl⟩ | hh
      · obtain ⟨hl,hs⟩ := ih k h' hh'
        exact ⟨by simp [hl], hs.cons_cons x⟩
      · obtain ⟨hl,hs⟩ := ih (k+1) h hh
        exact ⟨hl,hs.cons x⟩

private theorem distinct_eq_nodup (l : List Nat) : distinct l = true ↔ l.Nodup := by
  induction l with
  | nil => simp [distinct]
  | cons a l ih => simp [distinct,ih,List.nodup_cons]

private theorem map_nodup_inj (f : Nat → Nat) (l : List Nat) (hn : (l.map f).Nodup)
    (x y : Nat) (hx : x ∈ l) (hy : y ∈ l) (he : f x = f y) : x=y := by
  induction l with
  | nil => simp at hx
  | cons a l ih =>
    simp only [List.map_cons,List.nodup_cons] at hn
    simp only [List.mem_cons] at hx hy
    rcases hx with rfl|hx
    · rcases hy with rfl|hy
      · rfl
      · exact False.elim (hn.1 (List.mem_map.mpr ⟨y,hy,he.symm⟩))
    · rcases hy with rfl|hy
      · exact False.elim (hn.1 (List.mem_map.mpr ⟨x,hx,he⟩))
      · exact ih hn.2 hx hy

private theorem label_same (C : List Nat) (x y : Nat) (hx:x∈C) (hy:y∈C) :
    label [C] x = label [C] y := by
  cases C with
  | nil => simp at hx
  | cons a C => simp [label,hx,hy]

private theorem crossing_outside (h : List Nat) (x : Nat) (hx : x ∉ h) :
    crossing h x = x := by
  unfold crossing
  split
  · rename_i a b c d
    simp [List.mem_cons] at hx
    simp [swap,hx.1,hx.2.1,hx.2.2.1,hx.2.2.2]
  · rfl

private theorem crossing_pair_info (a b c d x : Nat) (hs : a<b ∧ b<c ∧ c<d)
    (hx : x ∈ [a,b,c,d]) :
    let y := crossing [a,b,c,d] x
    y ∈ [a,b,c,d] ∧ y ≠ x ∧
    (∃ z, z∈[a,b,c,d] ∧ z≠x ∧ z≠y ∧ min x y < z ∧ z < max x y) ∧
    (∃ z, z∈[a,b,c,d] ∧ z≠x ∧ z≠y ∧ (z < min x y ∨ max x y < z)) := by
  obtain ⟨hab,hbc,hcd⟩ := hs
  have hac : a<c := by omega
  have had : a<d := by omega
  have hbd : b<d := by omega
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hx
  rcases hx with rfl|rfl|rfl|rfl
  · have hy : crossing [x,b,c,d] x = c := by simp [crossing,swap,show x≠b by omega,show x≠d by omega]
    simp only [hy,Nat.min_eq_left (by omega : x≤c),Nat.max_eq_right (by omega : x≤c)]
    exact ⟨by simp,by omega,⟨b,by simp,by omega,by omega,by omega,by omega⟩,⟨d,by simp,by omega,by omega,Or.inr (by omega)⟩⟩
  · have hy : crossing [a,x,c,d] x = d := by simp [crossing,swap,show d≠a by omega,show d≠c by omega]
    simp only [hy,Nat.min_eq_left (by omega : x≤d),Nat.max_eq_right (by omega : x≤d)]
    exact ⟨by simp,by omega,⟨c,by simp,by omega,by omega,by omega,by omega⟩,⟨a,by simp,by omega,by omega,Or.inl (by omega)⟩⟩
  · have hy : crossing [a,b,x,d] x = a := by simp [crossing,swap,show x≠b by omega,show x≠d by omega,show x≠a by omega]
    simp only [hy,Nat.min_eq_right (by omega : a≤x),Nat.max_eq_left (by omega : a≤x)]
    exact ⟨by simp,by omega,⟨b,by simp,by omega,by omega,by omega,by omega⟩,⟨d,by simp,by omega,by omega,Or.inr (by omega)⟩⟩
  · have hy : crossing [a,b,c,x] x = b := by simp [crossing,swap,show x≠b by omega,show b≠a by omega,show b≠c by omega]
    simp only [hy,Nat.min_eq_right (by omega : b≤x),Nat.max_eq_left (by omega : b≤x)]
    exact ⟨by simp,by omega,⟨c,by simp,by omega,by omega,by omega,by omega⟩,⟨a,by simp,by omega,by omega,Or.inl (by omega)⟩⟩
private def pred (m x : Nat) := (x+m-1)%m
private def changed (m : Nat) (C : List Nat) (f : Nat → Nat) (x : Nat) : Bool :=
  tau [C] (pred m (f (tauInv [C] x))) != pred m x

private def twoChanged (m : Nat) (C : List Nat) (f : Nat → Nat) : Bool :=
  C.any (fun x => C.any (fun y => x != y && changed m C f x && changed m C f y))

private def replaceHead (a b z : Nat) := if z==a then b else z

private def bothArcs (m : Nat) (C : List Nat) (a b : Nat) : Bool :=
  ((List.range m).any fun z => !C.contains z && decide (min a b < z ∧ z < max a b)) &&
  ((List.range m).any fun z => !C.contains z && decide (z < min a b ∨ max a b < z))

private def goodClass (m : Nat) (C : List Nat) : Bool :=
  (C.all fun x => decide (x<m) && C.contains (tauInv [C] x)) &&
  twoChanged m C id &&
  (C.all fun a => (List.range m).all fun b =>
    if !C.contains b && bothArcs m C a b then twoChanged m C (replaceHead a b) else true)

private theorem twoChanged_transport (m : Nat) (C : List Nat) (f g : Nat → Nat)
    (hf : twoChanged m C f = true)
    (hinv : ∀ x, x∈C → tauInv [C] x ∈ C)
    (hfg : ∀ z, z∈C → g z = f z) :
    twoChanged m C g = true := by
  unfold twoChanged at *
  obtain ⟨x,hx,h⟩ := List.any_eq_true.mp hf
  obtain ⟨y,hy,h⟩ := List.any_eq_true.mp h
  apply List.any_eq_true.mpr
  refine ⟨x,hx,List.any_eq_true.mpr ⟨y,hy,?_⟩⟩
  simpa [changed,hfg _ (hinv x hx),hfg _ (hinv y hy)] using h

private theorem reject_two (m : Nat) (C h : List Nat) (triple : Bool)
    (hrange : ∀ x, x∈C → x<m) (htwo : twoChanged m C (crossing h) = true) :
    testHeads m [C] triple h = {} := by
  unfold twoChanged at htwo
  obtain ⟨x,hx,hp1⟩ := List.any_eq_true.mp htwo
  obtain ⟨y,hy,hp2⟩ := List.any_eq_true.mp hp1
  simp only [Bool.and_eq_true, bne_iff_ne] at hp2
  let hp := (List.range m).filter (changed m C (crossing h))
  have hxhp : x ∈ hp := List.mem_filter.mpr ⟨List.mem_range.mpr (hrange x hx),hp2.1.2⟩
  have hyhp : y ∈ hp := List.mem_filter.mpr ⟨List.mem_range.mpr (hrange y hy),hp2.2⟩
  have hd : distinct (hp.map (label [C])) = false := by
    cases hd : distinct (hp.map (label [C])) with
    | false => rfl
    | true => exact False.elim (hp2.1.1 (map_nodup_inj _ _ (distinct_eq_nodup _ |>.mp hd) _ _ hxhp hyhp (label_same _ _ _ hx hy)))
  unfold testHeads
  split
  · rfl
  · change (if hp.length != 4 || !distinct (hp.map (label [C])) then _ else _) = _
    simp [hd]
    rfl

private theorem choose4_sorted (m : Nat) (h : List Nat) (hh : h∈choose 4 (List.range m)) :
    ∃ a b c d, h=[a,b,c,d] ∧ a<b ∧ b<c ∧ c<d := by
  obtain ⟨hlen,hsub⟩ := choose_spec 4 _ _ hh
  have hp := List.Pairwise.sublist hsub List.pairwise_lt_range
  match h with
  | [a,b,c,d] =>
    simp only [List.pairwise_cons,List.mem_cons,List.not_mem_nil,or_false] at hp
    exact ⟨a,b,c,d,rfl,hp.1 _ (Or.inl rfl),hp.2.1 _ (Or.inl rfl),hp.2.2.1 _ rfl⟩
  | [] => simp at hlen
  | [_] => simp at hlen
  | [_,_] => simp at hlen
  | [_,_,_] => simp at hlen
  | _::_::_::_::_::_ => simp at hlen

private theorem good_class_reject (m : Nat) (C h : List Nat) (hg : goodClass m C = true)
    (hh : h∈choose 4 (List.range m)) : testHeads m [C] true h = {} := by
  by_cases hv : distinct (h.map (label [C])) = true
  · simp only [goodClass,Bool.and_eq_true] at hg
    have hmem : ∀ x, x∈C → x<m ∧ tauInv [C] x∈C := by
      intro x hx
      have t := List.all_eq_true.mp hg.1.1 x hx
      simpa using t
    have hrange : ∀ x, x∈C → x<m := fun x hx => (hmem x hx).1
    have hinv : ∀ x, x∈C → tauInv [C] x∈C := fun x hx => (hmem x hx).2
    have unique : ∀ x y, x∈C → y∈C → x∈h → y∈h → x=y := by
      intro x y hx hy xh yh
      exact map_nodup_inj _ _ (distinct_eq_nodup _ |>.mp hv) _ _ xh yh (label_same _ _ _ hx hy)
    by_cases has : ∃ a, a∈C ∧ a∈h
    · obtain ⟨a,ha,ah⟩ := has
      let b := crossing h a
      have hpair : b∈h ∧ b≠a ∧
          (∃ z, z∈h ∧ z≠a ∧ z≠b ∧ min a b<z ∧ z<max a b) ∧
          (∃ z, z∈h ∧ z≠a ∧ z≠b ∧ (z<min a b ∨ max a b<z)) := by
        obtain ⟨i,j,k,l,he,hs⟩ := choose4_sorted m h hh
        subst h
        exact crossing_pair_info _ _ _ _ _ hs ah
      have bh : b∈h := hpair.1
      have bC : b∉C := fun hc => hpair.2.1 (unique _ _ hc ha bh ah)
      have hsub := (choose_spec 4 _ _ hh).2
      have brange : b<m := List.mem_range.mp (hsub.subset bh)
      have arcs : bothArcs m C a b = true := by
        unfold bothArcs
        simp only [Bool.and_eq_true]
        constructor
        · obtain ⟨z,zh,za,_,zg,zl⟩ := hpair.2.2.1
          have zC : z∉C := fun hc => za (unique _ _ hc ha zh ah)
          exact List.any_eq_true.mpr ⟨z,hsub.subset zh,by simp [zC,zg,zl]⟩
        · obtain ⟨z,zh,za,_,zor⟩ := hpair.2.2.2
          have zC : z∉C := fun hc => za (unique _ _ hc ha zh ah)
          exact List.any_eq_true.mpr ⟨z,hsub.subset zh,by simp [zC,zor]⟩
      have hc := List.all_eq_true.mp (List.all_eq_true.mp hg.2 a ha) b (List.mem_range.mpr brange)
      have htwo : twoChanged m C (replaceHead a b) = true := by simpa [bC,arcs] using hc
      apply reject_two m C h true hrange
      apply twoChanged_transport _ _ _ _ htwo hinv
      intro z hz
      by_cases za : z=a
      · subst z
        simp [replaceHead,b]
      · have zh : z∉h := fun zh => za (unique _ _ hz ha zh ah)
        rw [crossing_outside h z zh]
        simp [replaceHead,za]
    · apply reject_two m C h true hrange
      apply twoChanged_transport _ _ _ _ hg.1.2 hinv
      intro z hz
      exact crossing_outside h z (fun zh => has ⟨z,hz,zh⟩)
  · have hf : distinct (h.map (label [C])) = false := by cases h' : distinct (h.map (label [C])) <;> simp_all
    simp [testHeads,hf]
private theorem stats_add_empty (st : Stats) : st.add {} = st := by
  cases st
  simp [Stats.add]

private theorem fold_heads_zero (m : Nat) (C : List Nat) (hs : List (List Nat)) (st : Stats)
    (hz : ∀ h, h∈hs → testHeads m [C] true h = {}) :
    hs.foldl (fun out h => out.add (testHeads m [C] true h)) st = st := by
  induction hs generalizing st with
  | nil => rfl
  | cons h hs ih =>
    rw [List.foldl_cons,hz h (by simp),stats_add_empty]
    exact ih st (fun h hh => hz h (by simp [hh]))

private theorem good_testClasses (m : Nat) (C : List Nat) (hg : goodClass m C = true) :
    testClasses m [C] true = ⟨1,0,true⟩ := by
  unfold testClasses
  exact fold_heads_zero m C _ _ (fun h hh => good_class_reject m C h hg hh)

private def goodSupport (m : Nat) (s : List Nat) : Bool :=
  match s with
  | [a,b,c] => goodClass m [a,b,c] && goodClass m [a,c,b]
  | _ => false

private def allGood (m : Nat) : Bool :=
  (choose 3 (List.range m)).all (goodSupport m)

private theorem fold_goodSupport (m : Nat) (s : List Nat) (st : Stats)
    (hg : goodSupport m s = true) :
    (tripleClasses s).foldl (fun out cl => out.add (testClasses m cl true)) st =
      ⟨st.configurations+2,st.matchCount,st.valid⟩ := by
  unfold goodSupport at hg
  split at hg
  · rename_i a b c
    simp only [Bool.and_eq_true] at hg
    simp only [tripleClasses,List.foldl_cons,List.foldl_nil,good_testClasses _ _ hg.1,good_testClasses _ _ hg.2]
    cases st
    simp [Stats.add,Nat.add_assoc]
  · contradiction

private theorem fold_goodSupports (m : Nat) (ss : List (List Nat)) (st : Stats)
    (hg : ∀ s, s∈ss → goodSupport m s = true) :
    ss.foldl (fun out s => (tripleClasses s).foldl
      (fun out cl => out.add (testClasses m cl true)) out) st =
      ⟨st.configurations+2*ss.length,st.matchCount,st.valid⟩ := by
  induction ss generalizing st with
  | nil => cases st; simp
  | cons s ss ih =>
    rw [List.foldl_cons,fold_goodSupport _ _ _ (hg s (by simp)),ih _ (fun s hs => hg s (by simp [hs]))]
    cases st
    simp [Nat.mul_succ,Nat.add_assoc,Nat.add_comm]

private theorem triple_atSize_good (m : Nat) (hg : allGood m = true) :
    atSize m true = ⟨2*(choose 3 (List.range m)).length,0,true⟩ := by
  change (choose 3 (List.range m)).foldl (fun (out : Stats) s => (tripleClasses s).foldl
      (fun out cl => out.add (testClasses m cl true)) out) ({} : Stats) = _
  rw [fold_goodSupports _ _ _ (List.all_eq_true.mp hg)]
  simp

private theorem good5_0 : ([[0,1,2],[0,1,3],[0,1,4],[0,2,3],[0,2,4],[0,3,4],[1,2,3],[1,2,4]] : List (List Nat)).all (goodSupport 5) = true := by decide +kernel
private theorem good5_1 : ([[1,3,4],[2,3,4]] : List (List Nat)).all (goodSupport 5) = true := by decide +kernel
private theorem choose5_split : choose 3 (List.range 5) =
 [[0,1,2],[0,1,3],[0,1,4],[0,2,3],[0,2,4],[0,3,4],[1,2,3],[1,2,4]] ++
 [[1,3,4],[2,3,4]] := by decide
private theorem allGood5 : allGood 5 = true := by
  unfold allGood
  rw [choose5_split]
  simp only [Bool.and_true,List.all_append,good5_0,good5_1]
private theorem atSize5_triple : atSize 5 true = ⟨20,0,true⟩ := by
  rw [triple_atSize_good 5 allGood5]
  decide
private theorem good6_0 : ([[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,2,3],[0,2,4],[0,2,5],[0,3,4]] : List (List Nat)).all (goodSupport 6) = true := by decide +kernel
private theorem good6_1 : ([[0,3,5],[0,4,5],[1,2,3],[1,2,4],[1,2,5],[1,3,4],[1,3,5],[1,4,5]] : List (List Nat)).all (goodSupport 6) = true := by decide +kernel
private theorem good6_2 : ([[2,3,4],[2,3,5],[2,4,5],[3,4,5]] : List (List Nat)).all (goodSupport 6) = true := by decide +kernel
private theorem choose6_split : choose 3 (List.range 6) =
 [[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,2,3],[0,2,4],[0,2,5],[0,3,4]] ++
 [[0,3,5],[0,4,5],[1,2,3],[1,2,4],[1,2,5],[1,3,4],[1,3,5],[1,4,5]] ++
 [[2,3,4],[2,3,5],[2,4,5],[3,4,5]] := by decide
private theorem allGood6 : allGood 6 = true := by
  unfold allGood
  rw [choose6_split]
  simp only [Bool.and_true,List.all_append,good6_0,good6_1,good6_2]
private theorem atSize6_triple : atSize 6 true = ⟨40,0,true⟩ := by
  rw [triple_atSize_good 6 allGood6]
  decide
private theorem good7_0 : ([[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,2,3],[0,2,4],[0,2,5]] : List (List Nat)).all (goodSupport 7) = true := by decide +kernel
private theorem good7_1 : ([[0,2,6],[0,3,4],[0,3,5],[0,3,6],[0,4,5],[0,4,6],[0,5,6],[1,2,3]] : List (List Nat)).all (goodSupport 7) = true := by decide +kernel
private theorem good7_2 : ([[1,2,4],[1,2,5],[1,2,6],[1,3,4],[1,3,5],[1,3,6],[1,4,5],[1,4,6]] : List (List Nat)).all (goodSupport 7) = true := by decide +kernel
private theorem good7_3 : ([[1,5,6],[2,3,4],[2,3,5],[2,3,6],[2,4,5],[2,4,6],[2,5,6],[3,4,5]] : List (List Nat)).all (goodSupport 7) = true := by decide +kernel
private theorem good7_4 : ([[3,4,6],[3,5,6],[4,5,6]] : List (List Nat)).all (goodSupport 7) = true := by decide +kernel
private theorem choose7_split : choose 3 (List.range 7) =
 [[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,2,3],[0,2,4],[0,2,5]] ++
 [[0,2,6],[0,3,4],[0,3,5],[0,3,6],[0,4,5],[0,4,6],[0,5,6],[1,2,3]] ++
 [[1,2,4],[1,2,5],[1,2,6],[1,3,4],[1,3,5],[1,3,6],[1,4,5],[1,4,6]] ++
 [[1,5,6],[2,3,4],[2,3,5],[2,3,6],[2,4,5],[2,4,6],[2,5,6],[3,4,5]] ++
 [[3,4,6],[3,5,6],[4,5,6]] := by decide
private theorem allGood7 : allGood 7 = true := by
  unfold allGood
  rw [choose7_split]
  simp only [Bool.and_true,List.all_append,good7_0,good7_1,good7_2,good7_3,good7_4]
private theorem atSize7_triple : atSize 7 true = ⟨70,0,true⟩ := by
  rw [triple_atSize_good 7 allGood7]
  decide
private theorem good8_0 : ([[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,1,7],[0,2,3],[0,2,4]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem good8_1 : ([[0,2,5],[0,2,6],[0,2,7],[0,3,4],[0,3,5],[0,3,6],[0,3,7],[0,4,5]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem good8_2 : ([[0,4,6],[0,4,7],[0,5,6],[0,5,7],[0,6,7],[1,2,3],[1,2,4],[1,2,5]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem good8_3 : ([[1,2,6],[1,2,7],[1,3,4],[1,3,5],[1,3,6],[1,3,7],[1,4,5],[1,4,6]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem good8_4 : ([[1,4,7],[1,5,6],[1,5,7],[1,6,7],[2,3,4],[2,3,5],[2,3,6],[2,3,7]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem good8_5 : ([[2,4,5],[2,4,6],[2,4,7],[2,5,6],[2,5,7],[2,6,7],[3,4,5],[3,4,6]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem good8_6 : ([[3,4,7],[3,5,6],[3,5,7],[3,6,7],[4,5,6],[4,5,7],[4,6,7],[5,6,7]] : List (List Nat)).all (goodSupport 8) = true := by decide +kernel
private theorem choose8_split : choose 3 (List.range 8) =
 [[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,1,7],[0,2,3],[0,2,4]] ++
 [[0,2,5],[0,2,6],[0,2,7],[0,3,4],[0,3,5],[0,3,6],[0,3,7],[0,4,5]] ++
 [[0,4,6],[0,4,7],[0,5,6],[0,5,7],[0,6,7],[1,2,3],[1,2,4],[1,2,5]] ++
 [[1,2,6],[1,2,7],[1,3,4],[1,3,5],[1,3,6],[1,3,7],[1,4,5],[1,4,6]] ++
 [[1,4,7],[1,5,6],[1,5,7],[1,6,7],[2,3,4],[2,3,5],[2,3,6],[2,3,7]] ++
 [[2,4,5],[2,4,6],[2,4,7],[2,5,6],[2,5,7],[2,6,7],[3,4,5],[3,4,6]] ++
 [[3,4,7],[3,5,6],[3,5,7],[3,6,7],[4,5,6],[4,5,7],[4,6,7],[5,6,7]] := by decide
private theorem allGood8 : allGood 8 = true := by
  unfold allGood
  rw [choose8_split]
  simp only [Bool.and_true,List.all_append,good8_0,good8_1,good8_2,good8_3,good8_4,good8_5,good8_6]
private theorem atSize8_triple : atSize 8 true = ⟨112,0,true⟩ := by
  rw [triple_atSize_good 8 allGood8]
  decide
private theorem good9_0 : ([[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,1,7],[0,1,8],[0,2,3]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_1 : ([[0,2,4],[0,2,5],[0,2,6],[0,2,7],[0,2,8],[0,3,4],[0,3,5],[0,3,6]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_2 : ([[0,3,7],[0,3,8],[0,4,5],[0,4,6],[0,4,7],[0,4,8],[0,5,6],[0,5,7]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_3 : ([[0,5,8],[0,6,7],[0,6,8],[0,7,8],[1,2,3],[1,2,4],[1,2,5],[1,2,6]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_4 : ([[1,2,7],[1,2,8],[1,3,4],[1,3,5],[1,3,6],[1,3,7],[1,3,8],[1,4,5]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_5 : ([[1,4,6],[1,4,7],[1,4,8],[1,5,6],[1,5,7],[1,5,8],[1,6,7],[1,6,8]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_6 : ([[1,7,8],[2,3,4],[2,3,5],[2,3,6],[2,3,7],[2,3,8],[2,4,5],[2,4,6]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_7 : ([[2,4,7],[2,4,8],[2,5,6],[2,5,7],[2,5,8],[2,6,7],[2,6,8],[2,7,8]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_8 : ([[3,4,5],[3,4,6],[3,4,7],[3,4,8],[3,5,6],[3,5,7],[3,5,8],[3,6,7]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_9 : ([[3,6,8],[3,7,8],[4,5,6],[4,5,7],[4,5,8],[4,6,7],[4,6,8],[4,7,8]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem good9_10 : ([[5,6,7],[5,6,8],[5,7,8],[6,7,8]] : List (List Nat)).all (goodSupport 9) = true := by decide +kernel
private theorem choose9_split : choose 3 (List.range 9) =
 [[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,1,7],[0,1,8],[0,2,3]] ++
 [[0,2,4],[0,2,5],[0,2,6],[0,2,7],[0,2,8],[0,3,4],[0,3,5],[0,3,6]] ++
 [[0,3,7],[0,3,8],[0,4,5],[0,4,6],[0,4,7],[0,4,8],[0,5,6],[0,5,7]] ++
 [[0,5,8],[0,6,7],[0,6,8],[0,7,8],[1,2,3],[1,2,4],[1,2,5],[1,2,6]] ++
 [[1,2,7],[1,2,8],[1,3,4],[1,3,5],[1,3,6],[1,3,7],[1,3,8],[1,4,5]] ++
 [[1,4,6],[1,4,7],[1,4,8],[1,5,6],[1,5,7],[1,5,8],[1,6,7],[1,6,8]] ++
 [[1,7,8],[2,3,4],[2,3,5],[2,3,6],[2,3,7],[2,3,8],[2,4,5],[2,4,6]] ++
 [[2,4,7],[2,4,8],[2,5,6],[2,5,7],[2,5,8],[2,6,7],[2,6,8],[2,7,8]] ++
 [[3,4,5],[3,4,6],[3,4,7],[3,4,8],[3,5,6],[3,5,7],[3,5,8],[3,6,7]] ++
 [[3,6,8],[3,7,8],[4,5,6],[4,5,7],[4,5,8],[4,6,7],[4,6,8],[4,7,8]] ++
 [[5,6,7],[5,6,8],[5,7,8],[6,7,8]] := by decide
private theorem allGood9 : allGood 9 = true := by
  unfold allGood
  rw [choose9_split]
  simp only [Bool.and_true,List.all_append,good9_0,good9_1,good9_2,good9_3,good9_4,good9_5,good9_6,good9_7,good9_8,good9_9,good9_10]
private theorem atSize9_triple : atSize 9 true = ⟨168,0,true⟩ := by
  rw [triple_atSize_good 9 allGood9]
  decide
private theorem good10_0 : ([[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,1,7],[0,1,8],[0,1,9]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_1 : ([[0,2,3],[0,2,4],[0,2,5],[0,2,6],[0,2,7],[0,2,8],[0,2,9],[0,3,4]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_2 : ([[0,3,5],[0,3,6],[0,3,7],[0,3,8],[0,3,9],[0,4,5],[0,4,6],[0,4,7]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_3 : ([[0,4,8],[0,4,9],[0,5,6],[0,5,7],[0,5,8],[0,5,9],[0,6,7],[0,6,8]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_4 : ([[0,6,9],[0,7,8],[0,7,9],[0,8,9],[1,2,3],[1,2,4],[1,2,5],[1,2,6]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_5 : ([[1,2,7],[1,2,8],[1,2,9],[1,3,4],[1,3,5],[1,3,6],[1,3,7],[1,3,8]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_6 : ([[1,3,9],[1,4,5],[1,4,6],[1,4,7],[1,4,8],[1,4,9],[1,5,6],[1,5,7]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_7 : ([[1,5,8],[1,5,9],[1,6,7],[1,6,8],[1,6,9],[1,7,8],[1,7,9],[1,8,9]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_8 : ([[2,3,4],[2,3,5],[2,3,6],[2,3,7],[2,3,8],[2,3,9],[2,4,5],[2,4,6]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_9 : ([[2,4,7],[2,4,8],[2,4,9],[2,5,6],[2,5,7],[2,5,8],[2,5,9],[2,6,7]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_10 : ([[2,6,8],[2,6,9],[2,7,8],[2,7,9],[2,8,9],[3,4,5],[3,4,6],[3,4,7]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_11 : ([[3,4,8],[3,4,9],[3,5,6],[3,5,7],[3,5,8],[3,5,9],[3,6,7],[3,6,8]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_12 : ([[3,6,9],[3,7,8],[3,7,9],[3,8,9],[4,5,6],[4,5,7],[4,5,8],[4,5,9]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_13 : ([[4,6,7],[4,6,8],[4,6,9],[4,7,8],[4,7,9],[4,8,9],[5,6,7],[5,6,8]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem good10_14 : ([[5,6,9],[5,7,8],[5,7,9],[5,8,9],[6,7,8],[6,7,9],[6,8,9],[7,8,9]] : List (List Nat)).all (goodSupport 10) = true := by decide +kernel
private theorem choose10_split : choose 3 (List.range 10) =
 [[0,1,2],[0,1,3],[0,1,4],[0,1,5],[0,1,6],[0,1,7],[0,1,8],[0,1,9]] ++
 [[0,2,3],[0,2,4],[0,2,5],[0,2,6],[0,2,7],[0,2,8],[0,2,9],[0,3,4]] ++
 [[0,3,5],[0,3,6],[0,3,7],[0,3,8],[0,3,9],[0,4,5],[0,4,6],[0,4,7]] ++
 [[0,4,8],[0,4,9],[0,5,6],[0,5,7],[0,5,8],[0,5,9],[0,6,7],[0,6,8]] ++
 [[0,6,9],[0,7,8],[0,7,9],[0,8,9],[1,2,3],[1,2,4],[1,2,5],[1,2,6]] ++
 [[1,2,7],[1,2,8],[1,2,9],[1,3,4],[1,3,5],[1,3,6],[1,3,7],[1,3,8]] ++
 [[1,3,9],[1,4,5],[1,4,6],[1,4,7],[1,4,8],[1,4,9],[1,5,6],[1,5,7]] ++
 [[1,5,8],[1,5,9],[1,6,7],[1,6,8],[1,6,9],[1,7,8],[1,7,9],[1,8,9]] ++
 [[2,3,4],[2,3,5],[2,3,6],[2,3,7],[2,3,8],[2,3,9],[2,4,5],[2,4,6]] ++
 [[2,4,7],[2,4,8],[2,4,9],[2,5,6],[2,5,7],[2,5,8],[2,5,9],[2,6,7]] ++
 [[2,6,8],[2,6,9],[2,7,8],[2,7,9],[2,8,9],[3,4,5],[3,4,6],[3,4,7]] ++
 [[3,4,8],[3,4,9],[3,5,6],[3,5,7],[3,5,8],[3,5,9],[3,6,7],[3,6,8]] ++
 [[3,6,9],[3,7,8],[3,7,9],[3,8,9],[4,5,6],[4,5,7],[4,5,8],[4,5,9]] ++
 [[4,6,7],[4,6,8],[4,6,9],[4,7,8],[4,7,9],[4,8,9],[5,6,7],[5,6,8]] ++
 [[5,6,9],[5,7,8],[5,7,9],[5,8,9],[6,7,8],[6,7,9],[6,8,9],[7,8,9]] := by decide
private theorem allGood10 : allGood 10 = true := by
  unfold allGood
  rw [choose10_split]
  simp only [Bool.and_true,List.all_append,good10_0,good10_1,good10_2,good10_3,good10_4,good10_5,good10_6,good10_7,good10_8,good10_9,good10_10,good10_11,good10_12,good10_13,good10_14]
private theorem atSize10_triple : atSize 10 true = ⟨240,0,true⟩ := by
  rw [triple_atSize_good 10 allGood10]
  decide
private theorem through10_range : (List.range (10+1)).filter (· ≥ 5) = [5,6,7,8,9,10] := by decide
/-- Exhaustive compressed oriented 3-cycle domain: 5 ≤ m ≤ 10. -/
theorem triples_through_10 : through 10 true = ⟨650, 0, true⟩ := by
  unfold through
  rw [through10_range]
  simp only [List.foldl_cons,List.foldl_nil,atSize5_triple,atSize6_triple,atSize7_triple,atSize8_triple,atSize9_triple,atSize10_triple]
  rfl


#print axioms pairs_through_12
#print axioms triples_through_10
#print pairs_through_12
#print triples_through_10

/-- Rank-two forced equalities on four positions prevent four distinct ports. -/
theorem pair_m4_excluded : atSize 4 false = ⟨3, 0, true⟩ := by decide
theorem triple_m4_excluded : atSize 4 true = ⟨8, 0, true⟩ := by decide
#print axioms pair_m4_excluded
#print axioms triple_m4_excluded

end Bgs.FourCutKernel
