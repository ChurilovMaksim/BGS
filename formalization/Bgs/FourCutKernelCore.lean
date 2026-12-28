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


-- Structural local fixed-point option certificate for the complete pair range.
private def pairChanged (m : Nat) (cls : List (List Nat)) (f : Nat → Nat) (x : Nat) : Bool :=
  tau cls (pred m (f (tauInv cls x))) != pred m x
private def pairFixed (m : Nat) (cls : List (List Nat)) (C : List Nat) (f : Nat → Nat) : Bool :=
  C.any (fun x => !pairChanged m cls f x)
private def localOptions (m : Nat) (cls : List (List Nat)) (C : List Nat) : List (Option (Nat × Nat)) :=
  (if pairFixed m cls C id then [none] else []) ++
  C.flatMap (fun a => ((List.range m).filter fun b => !C.contains b && pairFixed m cls C (replaceHead a b)).map (fun b => some (a,b)))

private theorem fixed_transport (m : Nat) (cls : List (List Nat)) (C : List Nat) (f g : Nat → Nat)
    (hf : pairFixed m cls C f = true) (hinv : ∀ x, x∈C → tauInv cls x ∈ C)
    (hfg : ∀ z, z∈C → g z=f z) : pairFixed m cls C g = true := by
  obtain ⟨x,hx,h⟩ := List.any_eq_true.mp hf
  exact List.any_eq_true.mpr ⟨x,hx,by simpa [pairChanged,hfg _ (hinv x hx)] using h⟩

private theorem local_option (m : Nat) (cls : List (List Nat)) (C h : List Nat)
    (hinv : ∀ x, x∈C → tauInv cls x∈C)
    (huniq : ∀ x y, x∈C → y∈C → x∈h → y∈h → x=y)
    (hhs : h∈choose 4 (List.range m))
    (hf : pairFixed m cls C (crossing h) = true) :
    ∃ o, o∈localOptions m cls C ∧
      match o with
      | none => ∀ x, x∈C → x∉h
      | some (a,b) => a∈C ∧ a∈h ∧ b∈h ∧ b∉C ∧ b=crossing h a ∧
          ∀ z, z∈C → z∈h → z=a := by
  by_cases has : ∃ a, a∈C ∧ a∈h
  · obtain ⟨a,ha,ah⟩ := has
    let b := crossing h a
    have hpair : b∈h ∧ b≠a := by
      obtain ⟨i,j,k,l,he,hs⟩ := choose4_sorted m h hhs
      subst h
      exact ⟨(crossing_pair_info _ _ _ _ _ hs ah).1,(crossing_pair_info _ _ _ _ _ hs ah).2.1⟩
    have bC : b∉C := fun hbc => hpair.2 (huniq _ _ hbc ha hpair.1 ah)
    have hfixed : pairFixed m cls C (replaceHead a b) = true := by
      apply fixed_transport _ _ _ _ _ hf hinv
      intro z hz
      by_cases hz' : z=a
      · subst z
        simp [replaceHead,b]
      · have zh : z∉h := fun zh => hz' (huniq _ _ hz ha zh ah)
        rw [crossing_outside _ _ zh]
        simp [replaceHead,hz']
    refine ⟨some (a,b),?_,ha,ah,hpair.1,bC,rfl,fun z hz zh => huniq _ _ hz ha zh ah⟩
    unfold localOptions
    apply List.mem_append.mpr
    right
    apply List.mem_flatMap.mpr
    refine ⟨a,ha,List.mem_map.mpr ⟨b,?_,rfl⟩⟩
    apply List.mem_filter.mpr
    exact ⟨(choose_spec _ _ _ hhs).2.subset hpair.1,by simp [bC,hfixed]⟩
  · have hfixed : pairFixed m cls C id = true := by
      apply fixed_transport _ _ _ _ _ hf hinv
      intro z hz
      exact (crossing_outside h z (fun zh => has ⟨z,hz,zh⟩)).symm
    exact ⟨none,by simp [localOptions,hfixed],fun x hx xh => has ⟨x,hx,xh⟩⟩

private theorem label_pair_left (C D : List Nat) (hdis : ∀ x, x∈C → x∉D)
    (x y : Nat) (hx : x∈C) (hy : y∈C) : label [C,D] x = label [C,D] y := by
  cases C with
  | nil => simp at hx
  | cons a C => simp [label,hx,hy,hdis _ hx,hdis _ hy]
private theorem label_pair_right (C D : List Nat)
    (x y : Nat) (hx:x∈D) (hy:y∈D) : label [C,D] x = label [C,D] y := by
  cases D with
  | nil => simp at hx
  | cons a D => simp [label,hx,hy]

private theorem testHeads_nonzero_valid (m : Nat) (cls : List (List Nat)) (h : List Nat) (triple : Bool)
    (hn : testHeads m cls triple h ≠ {}) :
    distinct (h.map (label cls)) = true ∧
      distinct (((List.range m).filter (pairChanged m cls (crossing h))).map (label cls)) = true := by
  constructor
  · cases hh : distinct (h.map (label cls)) with
    | true => rfl
    | false => exact False.elim (hn (by simp [testHeads,hh]))
  · cases hp : distinct (((List.range m).filter (pairChanged m cls (crossing h))).map (label cls)) with
    | true => rfl
    | false =>
      apply False.elim
      apply hn
      unfold testHeads
      split
      · rfl
      · let ps := (List.range m).filter (pairChanged m cls (crossing h))
        change (if ps.length != 4 || !distinct (ps.map (label cls)) then _ else _) = _
        simp [ps,hp]
        rfl

private theorem fixed_pair_of_valid (m : Nat) (cls : List (List Nat)) (h : List Nat)
    (a b : Nat) (ha:a<m) (hb:b<m) (hab:a≠b) (hlab:label cls a=label cls b)
    (hv : distinct (((List.range m).filter (pairChanged m cls (crossing h))).map (label cls)) = true) :
    pairFixed m cls [a,b] (crossing h) = true := by
  cases h1 : pairChanged m cls (crossing h) a <;> cases h2 : pairChanged m cls (crossing h) b
  all_goals try simp [pairFixed,h1,h2]
  let hp := (List.range m).filter (pairChanged m cls (crossing h))
  have am : a∈hp := List.mem_filter.mpr ⟨List.mem_range.mpr ha,h1⟩
  have bm : b∈hp := List.mem_filter.mpr ⟨List.mem_range.mpr hb,h2⟩
  exact False.elim (hab (map_nodup_inj _ _ (distinct_eq_nodup _ |>.mp hv) _ _ am bm hlab))
private theorem crossing_involutive4 (a b c d x : Nat) (hs : a<b ∧ b<c ∧ c<d)
    (hx : x∈[a,b,c,d]) :
    crossing [a,b,c,d] (crossing [a,b,c,d] x) = x := by
  obtain ⟨hab,hbc,hcd⟩ := hs
  have hne : a≠b ∧ a≠c ∧ a≠d ∧ b≠c ∧ b≠d ∧ c≠d := by omega
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hx
  rcases hx with rfl|rfl|rfl|rfl <;> simp [crossing,swap,hne.1,hne.2.1,hne.2.2.1,hne.2.2.2.1,hne.2.2.2.2.1,hne.2.2.2.2.2,Ne.symm]

private def orderedPairHeads (a b c d : Nat) : List (List Nat) :=
  [[min a b,min c d,max a b,max c d], [min c d,min a b,max c d,max a b]].filter
    (fun h => match h with
      | [i,j,k,l] => decide (i<j ∧ j<k ∧ k<l)
      | _ => false)

private theorem ordered_pair_heads (i j k l a c : Nat) (hs : i<j ∧ j<k ∧ k<l)
    (ha : a∈[i,j,k,l]) (hc : c∈[i,j,k,l]) (hac : a≠c)
    (hpc : crossing [i,j,k,l] a ≠ c) :
    [i,j,k,l] ∈ orderedPairHeads a (crossing [i,j,k,l] a) c (crossing [i,j,k,l] c) := by
  obtain ⟨hij,hjk,hkl⟩ := hs
  have hne : i≠j ∧ i≠k ∧ i≠l ∧ j≠k ∧ j≠l ∧ k≠l := by omega
  have hik : i≤k := by omega
  have hjl : j≤l := by omega
  simp only [List.mem_cons,List.not_mem_nil,or_false] at ha hc
  rcases ha with rfl|rfl|rfl|rfl <;> rcases hc with rfl|rfl|rfl|rfl <;>
    simp [crossing,swap,hne.1,hne.2.1,hne.2.2.1,hne.2.2.2.1,hne.2.2.2.2.1,hne.2.2.2.2.2,Ne.symm] at hpc hac ⊢ <;>
    simp [orderedPairHeads,Nat.min_eq_left hik,Nat.min_eq_right hik,Nat.max_eq_left hik,Nat.max_eq_right hik,
      Nat.min_eq_left hjl,Nat.min_eq_right hjl,Nat.max_eq_left hjl,Nat.max_eq_right hjl,hij,hjk,hkl]

private def badOption (m : Nat) (S : List Nat) : Option (Nat×Nat) → Option (Nat×Nat) → Bool
  | none,none => true
  | some (a,b),none | none,some (a,b) => !S.contains b && bothArcs m S a b
  | some (a,b),some (c,d) => b==c && d==a

private def optionCandidates (S : List Nat) : Option (Nat×Nat) → Option (Nat×Nat) → List (List Nat)
  | some (a,b),some (c,d) => if !S.contains b && !S.contains d then orderedPairHeads a b c d else []
  | _,_ => []

private def pairCandidates (m : Nat) (C D : List Nat) : List (List Nat) :=
  (localOptions m [C,D] C).flatMap (fun p =>
    (localOptions m [C,D] D).flatMap (optionCandidates (C++D) p))

private def pairOptionGood (m : Nat) (C D : List Nat) : Bool :=
  ((C++D).all fun x => decide (x<m)) &&
  (C.all fun x => !D.contains x && C.contains (tauInv [C,D] x)) &&
  (D.all fun x => D.contains (tauInv [C,D] x)) &&
  ((localOptions m [C,D] C).all fun p =>
    (localOptions m [C,D] D).all fun q => !badOption m (C++D) p q)

private theorem options_nonzero_candidates (m : Nat) (a b c d : Nat) (h : List Nat)
    (hab : a≠b) (hcd : c≠d)
    (hgood : pairOptionGood m [a,b] [c,d] = true)
    (hh : h∈choose 4 (List.range m)) (hn : testHeads m [[a,b],[c,d]] false h ≠ {}) :
    h∈pairCandidates m [a,b] [c,d] := by
  let C := [a,b]
  let D := [c,d]
  let cls := [C,D]
  change pairOptionGood m C D = true at hgood
  change testHeads m cls false h ≠ {} at hn
  change h∈pairCandidates m C D
  simp only [pairOptionGood,Bool.and_eq_true] at hgood
  have hrange : ∀ x, x∈C++D → x<m := by
    intro x hx
    simpa using List.all_eq_true.mp hgood.1.1.1 x hx
  have hleft : ∀ x, x∈C → x∉D ∧ tauInv cls x∈C := by
    intro x hx
    simpa using List.all_eq_true.mp hgood.1.1.2 x hx
  have hright : ∀ x, x∈D → tauInv cls x∈D := by
    intro x hx
    simpa using List.all_eq_true.mp hgood.1.2 x hx
  have dis : ∀ x, x∈C → x∉D := fun x hx => (hleft x hx).1
  have invL : ∀ x, x∈C → tauInv cls x∈C := fun x hx => (hleft x hx).2
  obtain ⟨vh,vhp⟩ := testHeads_nonzero_valid _ _ _ _ hn
  have uniqL : ∀ x y, x∈C → y∈C → x∈h → y∈h → x=y := by
    intro x y hx hy xh yh
    exact map_nodup_inj _ _ (distinct_eq_nodup _ |>.mp vh) _ _ xh yh (label_pair_left _ _ dis _ _ hx hy)
  have uniqR : ∀ x y, x∈D → y∈D → x∈h → y∈h → x=y := by
    intro x y hx hy xh yh
    exact map_nodup_inj _ _ (distinct_eq_nodup _ |>.mp vh) _ _ xh yh (label_pair_right _ _ _ _ hx hy)
  have fL : pairFixed m cls C (crossing h) = true :=
    fixed_pair_of_valid _ _ _ _ _ (hrange a (by simp [C,D])) (hrange b (by simp [C,D])) hab
      (label_pair_left _ _ dis _ _ (by simp [C]) (by simp [C])) vhp
  have fR : pairFixed m cls D (crossing h) = true :=
    fixed_pair_of_valid _ _ _ _ _ (hrange c (by simp [C,D])) (hrange d (by simp [C,D])) hcd
      (label_pair_right _ _ _ _ (by simp [D]) (by simp [D])) vhp
  obtain ⟨p,hp,ps⟩ := local_option _ _ _ _ invL uniqL hh fL
  obtain ⟨q,hq,qs⟩ := local_option _ _ _ _ hright uniqR hh fR
  have hbad : badOption m (C++D) p q = false := by
    have t := List.all_eq_true.mp (List.all_eq_true.mp hgood.2 p hp) q hq
    simpa using t
  have hsub := (choose_spec _ _ _ hh).2
  have crossInfo : ∀ x, x∈h →
      let y := crossing h x
      y∈h ∧ y≠x ∧ (∃ z, z∈h ∧ z≠x ∧ z≠y ∧ min x y<z ∧ z<max x y) ∧
      (∃ z, z∈h ∧ z≠x ∧ z≠y ∧ (z<min x y ∨ max x y<z)) := by
    intro x xh
    obtain ⟨i,j,k,l,he,hs⟩ := choose4_sorted m h hh
    subst h
    exact crossing_pair_info _ _ _ _ _ hs xh
  have invCross : ∀ x, x∈h → crossing h (crossing h x)=x := by
    intro x xh
    obtain ⟨i,j,k,l,he,hs⟩ := choose4_sorted m h hh
    subst h
    exact crossing_involutive4 _ _ _ _ _ hs xh
  have arcsOf : ∀ x, x∈h →
      (∀ z, z∈h → z≠x → z≠crossing h x → z∉C++D) →
      bothArcs m (C++D) x (crossing h x)=true := by
    intro x xh hz
    obtain ⟨_,_,⟨u,uh,ux,uy,ul,ur⟩,⟨v,vh,vx,vy,vor⟩⟩ := crossInfo x xh
    unfold bothArcs
    simp only [Bool.and_eq_true]
    exact ⟨List.any_eq_true.mpr ⟨u,hsub.subset uh,by simp [hz u uh ux uy,ul,ur]⟩,
      List.any_eq_true.mpr ⟨v,hsub.subset vh,by simp [hz v vh vx vy,vor]⟩⟩
  cases p with
  | none =>
    cases q with
    | none => simp [badOption] at hbad
    | some q =>
      obtain ⟨x,y⟩ := q
      change ∀ z, z∈C → z∉h at ps
      obtain ⟨xD,xh,yh,yD,ye,uniq⟩ := qs
      have yS : y∉C++D := by simp [List.mem_append,show y∉C from fun hc => ps y hc yh,yD]
      have harc : bothArcs m (C++D) x y = true := by
        rw [ye]
        apply arcsOf x xh
        intro z zh zx _
        simp only [List.mem_append,not_or]
        exact ⟨fun zc => ps z zc zh,fun zd => zx (uniq z zd zh)⟩
      simp [badOption,yS,harc] at hbad
  | some p =>
    obtain ⟨x,y⟩ := p
    obtain ⟨xC,xh,yh,yC,ye,uniqP⟩ := ps
    cases q with
    | none =>
      change ∀ z, z∈D → z∉h at qs
      have yS : y∉C++D := by simp [List.mem_append,yC,show y∉D from fun hd => qs y hd yh]
      have harc : bothArcs m (C++D) x y = true := by
        rw [ye]
        apply arcsOf x xh
        intro z zh zx _
        simp only [List.mem_append,not_or]
        exact ⟨fun zc => zx (uniqP z zc zh),fun zd => qs z zd zh⟩
      simp [badOption,yS,harc] at hbad
    | some q =>
      obtain ⟨u,v⟩ := q
      obtain ⟨uD,uh,vh,vD,ve,uniqQ⟩ := qs
      have yu : y≠u := by
        intro he
        have vx : v=x := by rw [ve,←he,ye,invCross x xh]
        simp [badOption,he,vx] at hbad
      have vx : v≠x := by
        intro he
        apply yu
        rw [ye,←he,ve,invCross u uh]
      have yS : y∉C++D := by
        simp only [List.mem_append,not_or]
        exact ⟨yC,fun yd => yu (uniqQ y yd yh)⟩
      have vS : v∉C++D := by
        simp only [List.mem_append,not_or]
        exact ⟨fun vc => vx (uniqP v vc vh),vD⟩
      have xu : x≠u := fun he => dis x xC (he ▸ uD)
      unfold pairCandidates
      apply List.mem_flatMap.mpr
      refine ⟨some (x,y),hp,List.mem_flatMap.mpr ⟨some (u,v),hq,?_⟩⟩
      simp only [optionCandidates,show (! (C++D).contains y && !(C++D).contains v) = true by simp [yS,vS],if_true]
      rw [ye,ve]
      obtain ⟨i,j,k,l,he,hs⟩ := choose4_sorted m h hh
      subst h
      exact ordered_pair_heads _ _ _ _ _ _ hs xh uh xu (ye ▸ yu)

private theorem choose_nodup (k : Nat) (xs : List Nat) (hn : xs.Nodup) : (choose k xs).Nodup := by
  induction xs generalizing k with
  | nil => cases k <;> simp [choose]
  | cons a xs ih =>
    obtain ⟨ha,hxs⟩ := List.nodup_cons.mp hn
    cases k with
    | zero => simp [choose]
    | succ k =>
      simp only [choose,List.nodup_append]
      refine ⟨?_,ih _ hxs,?_⟩
      · rw [List.nodup_iff_pairwise_ne,List.pairwise_map]
        exact (List.nodup_iff_pairwise_ne.mp (ih k hxs)).imp (fun h he => h (List.cons.inj he).2)
      · intro u hu v hv he
        obtain ⟨w,_,rfl⟩ := List.mem_map.mp hu
        subst v
        exact ha ((choose_spec _ _ _ hv).2.subset (by simp))

private theorem stats_add_emptyR (st : Stats) : st.add {} = st := by cases st; simp [Stats.add]
private theorem stats_add_emptyL (st : Stats) : Stats.add {} st = st := by cases st; simp [Stats.add]
private theorem stats_add_assoc (x y z : Stats) : (x.add y).add z = x.add (y.add z) := by
  cases x; cases y; cases z
  simp [Stats.add,Nat.add_assoc,Bool.and_assoc]
private theorem stats_add_comm (x y : Stats) : x.add y = y.add x := by
  cases x; cases y
  simp [Stats.add,Nat.add_comm,Bool.and_comm]

private theorem fold_filter_zero {α : Type} (xs : List α) (f : α → Stats) (p : α → Bool) (st : Stats)
    (hz : ∀ x, x∈xs → p x=false → f x={}) :
    xs.foldl (fun out x => out.add (f x)) st =
      (xs.filter p).foldl (fun out x => out.add (f x)) st := by
  induction xs generalizing st with
  | nil => rfl
  | cons x xs ih =>
    cases hp : p x with
    | false =>
      simp only [List.foldl_cons,List.filter_cons,hp,if_false,Bool.false_eq_true]
      rw [hz x (by simp) hp,stats_add_emptyR]
      exact ih _ (fun y hy => hz y (by simp [hy]))
    | true =>
      simp only [List.foldl_cons,List.filter_cons,hp,if_true]
      exact ih _ (fun y hy => hz y (by simp [hy]))

private theorem fold_candidate_eq {α : Type} [BEq α] [LawfulBEq α]
    (xs cs : List α) (f : α → Stats) (st : Stats) (hx : xs.Nodup) (hc : cs.Nodup)
    (hsub : ∀ x, x∈cs → x∈xs) (hnz : ∀ x, x∈xs → f x≠{} → x∈cs) :
    xs.foldl (fun out x => out.add (f x)) st =
      cs.foldl (fun out x => out.add (f x)) st := by
  rw [fold_filter_zero xs f cs.contains st (fun x hx hp => by
    by_cases hz : f x={}
    · exact hz
    · have hm := hnz x hx hz
      simp [hm] at hp)]
  have hperm : (xs.filter cs.contains).Perm cs := by
    apply (List.perm_ext_iff_of_nodup (hx.sublist List.filter_sublist) hc).mpr
    intro x
    simp only [List.mem_filter,List.contains_iff_mem]
    exact ⟨fun h => h.2,fun h => ⟨hsub x h,h⟩⟩
  apply hperm.foldl_eq'
  intro x _ y _ out
  rw [stats_add_assoc,stats_add_assoc,stats_add_comm (f x) (f y)]

private def pairClassGood (m a b c d : Nat) : Bool :=
  let C := [a,b]
  let D := [c,d]
  let cs := pairCandidates m C D
  (a != b && c != d) && pairOptionGood m C D &&
    decide cs.Nodup && cs.all (fun h => (choose 4 (List.range m)).contains h)

private def fastPair (m : Nat) (C D : List Nat) : Stats :=
  (pairCandidates m C D).foldl (fun out h => out.add (testHeads m [C,D] false h)) ⟨1,0,true⟩

private theorem pair_testClasses_fast (m a b c d : Nat) (hg : pairClassGood m a b c d = true) :
    testClasses m [[a,b],[c,d]] false = fastPair m [a,b] [c,d] := by
  simp only [pairClassGood,Bool.and_eq_true,bne_iff_ne,decide_eq_true_eq] at hg
  unfold testClasses fastPair
  apply fold_candidate_eq
  · exact choose_nodup _ _ List.nodup_range
  · exact hg.1.2
  · intro x hx
    simpa using List.all_eq_true.mp hg.2 x hx
  · intro h hh hn
    exact options_nonzero_candidates _ _ _ _ _ _ hg.1.1.1.1 hg.1.1.1.2 hg.1.1.2 hh hn

private def goodPairSupport (m : Nat) (s : List Nat) : Bool :=
  match s with
  | [a,b,c,d] => pairClassGood m a b c d && pairClassGood m a c b d && pairClassGood m a d b c
  | _ => false

private def fastSupport (m : Nat) (s : List Nat) : Stats :=
  match s with
  | [a,b,c,d] => ((fastPair m [a,b] [c,d]).add (fastPair m [a,c] [b,d])).add (fastPair m [a,d] [b,c])
  | _ => {}

private theorem pair_support_fast (m : Nat) (s : List Nat) (st : Stats)
    (hg : goodPairSupport m s = true) :
    (pairClasses s).foldl (fun out cl => out.add (testClasses m cl false)) st =
      st.add (fastSupport m s) := by
  unfold goodPairSupport at hg
  split at hg
  · rename_i a b c d
    simp only [Bool.and_eq_true] at hg
    simp only [pairClasses,fastSupport,List.foldl_cons,List.foldl_nil,pair_testClasses_fast _ _ _ _ _ hg.1.1,
      pair_testClasses_fast _ _ _ _ _ hg.1.2,pair_testClasses_fast _ _ _ _ _ hg.2]
    rw [stats_add_assoc st,stats_add_assoc st]
  · contradiction

private def allPairGood (m : Nat) := (choose 4 (List.range m)).all (goodPairSupport m)
private def fastBlock (m : Nat) (ss : List (List Nat)) : Stats :=
  ss.foldl (fun out s => out.add (fastSupport m s)) {}

private theorem fold_support_fast (m : Nat) (ss : List (List Nat)) (st : Stats)
    (hg : ∀ s, s∈ss → goodPairSupport m s = true) :
    ss.foldl (fun out s => (pairClasses s).foldl
      (fun out cl => out.add (testClasses m cl false)) out) st =
      ss.foldl (fun out s => out.add (fastSupport m s)) st := by
  induction ss generalizing st with
  | nil => rfl
  | cons s ss ih =>
    rw [List.foldl_cons,pair_support_fast _ _ _ (hg s (by simp)),List.foldl_cons]
    exact ih _ (fun s hs => hg s (by simp [hs]))

private theorem pair_atSize_fast (m : Nat) (hg : allPairGood m = true) :
    atSize m false = fastBlock m (choose 4 (List.range m)) := by
  change (choose 4 (List.range m)).foldl (fun (out : Stats) s => (pairClasses s).foldl
      (fun out cl => out.add (testClasses m cl false)) out) ({} : Stats) = _
  exact fold_support_fast _ _ _ (List.all_eq_true.mp hg)

private theorem fold_stats_acc {α : Type} (xs : List α) (f : α → Stats) (st : Stats) :
    xs.foldl (fun out x => out.add (f x)) st =
      st.add (xs.foldl (fun out x => out.add (f x)) {}) := by
  induction xs generalizing st with
  | nil => exact (stats_add_emptyR _).symm
  | cons x xs ih =>
    simp only [List.foldl_cons,stats_add_emptyL]
    rw [ih (st.add (f x)),ih (f x),stats_add_assoc]

private theorem fastBlock_append (m : Nat) (xs ys : List (List Nat)) :
    fastBlock m (xs++ys) = (fastBlock m xs).add (fastBlock m ys) := by
  unfold fastBlock
  rw [List.foldl_append,fold_stats_acc ys]

private theorem cycleMap_two (a b x : Nat) : cycleMap [a,b] x = swap a b x := by
  by_cases h1 : x=a
  · subst x
    simp [cycleMap,swap]
  · by_cases h2 : x=b
    · subst x
      simp [cycleMap,swap,h1,Ne.symm h1]
    · simp [cycleMap,swap,h1,h2,Ne.symm h1,Ne.symm h2]
private theorem swap_reverse (a b x : Nat) : swap b a x = swap a b x := by
  by_cases h1 : x=a <;> by_cases h2 : x=b <;> simp [swap,h1,h2] <;> omega
private theorem tau_two (a b c d x : Nat) : tau [[a,b],[c,d]] x = swap c d (swap a b x) := by
  simp [tau,cycleMap_two]
private theorem tauInv_two (a b c d x : Nat) : tauInv [[a,b],[c,d]] x = swap c d (swap a b x) := by
  simp [tauInv,tau,cycleMap_two,swap_reverse b a,swap_reverse d c]
private theorem swap_involution (a b x : Nat) : swap a b (swap a b x) = x := by
  by_cases h1 : x=a <;> by_cases h2 : x=b <;> simp [swap,h1,h2] <;> omega
private theorem swap_lt (a b x m : Nat) (ha:a<m) (hb:b<m) (hx:x<m) : swap a b x<m := by
  unfold swap
  split <;> try assumption
  split <;> assumption
private theorem pred_lt (m x : Nat) (hm:0<m) : pred m x<m := Nat.mod_lt _ hm
private theorem pred_inj_range (m x y : Nat) (hx:x<m) (hy:y<m) : pred m x=pred m y ↔ x=y := by
  have hx' : pred m x = if x=0 then m-1 else x-1 := by
    by_cases h:x=0
    · subst x; simp [pred,Nat.mod_eq_of_lt (by omega : m-1<m)]
    · have ha : x+m-1=m+(x-1) := by omega
      simp [pred,h,ha,Nat.add_mod_left,Nat.mod_eq_of_lt (by omega : x-1<m)]
  have hy' : pred m y = if y=0 then m-1 else y-1 := by
    by_cases h:y=0
    · subst y; simp [pred,Nat.mod_eq_of_lt (by omega : m-1<m)]
    · have ha : y+m-1=m+(y-1) := by omega
      simp [pred,h,ha,Nat.add_mod_left,Nat.mod_eq_of_lt (by omega : y-1<m)]
  rw [hx',hy']
  split <;> split <;> omega
private theorem pred_succ (m x : Nat) (hx:x<m) : pred m ((x+1)%m)=x := by
  by_cases he : x+1=m
  · rw [he,Nat.mod_self]
    have h : m-1=x := by omega
    simp [pred,h,Nat.mod_eq_of_lt hx]
  · rw [Nat.mod_eq_of_lt (by omega : x+1<m)]
    unfold pred
    have h : x+1+m-1=m+x := by omega
    rw [h,Nat.add_mod_left,Nat.mod_eq_of_lt hx]
private def preTarget (m a b c d x : Nat) : Nat :=
  (swap a b (swap c d (pred m x))+1)%m

private theorem fixed_fast_at (m a b c d x : Nat) (f : Nat → Nat)
    (ha:a<m) (hb:b<m) (hc:c<m) (hd:d<m) (hx:x<m)
    (hf : ∀ z, z<m → f z<m) :
    (!pairChanged m [[a,b],[c,d]] f x) =
      (f (swap c d (swap a b x)) == preTarget m a b c d x) := by
  simp only [pairChanged,tau_two,tauInv_two]
  have zlt : swap c d (swap a b x)<m := swap_lt _ _ _ _ hc hd (swap_lt _ _ _ _ ha hb hx)
  have targetlt : swap a b (swap c d (pred m x))<m := swap_lt _ _ _ _ ha hb (swap_lt _ _ _ _ hc hd (pred_lt _ _ (by omega)))
  apply Bool.eq_iff_iff.mpr
  simp
  constructor
  · intro he
    have ht := congrArg (fun y => swap a b (swap c d y)) he
    simp only [swap_involution] at ht
    have hp : pred m (f (swap c d (swap a b x))) = pred m (preTarget m a b c d x) := by
      unfold preTarget
      rw [pred_succ _ _ targetlt]
      exact ht
    exact (pred_inj_range m _ _ (hf _ zlt) (Nat.mod_lt _ (by omega))).mp hp
  · intro he
    rw [he,preTarget,pred_succ _ _ targetlt]
    simp [swap_involution]
private def fastFixed (m a b c d : Nat) (C : List Nat) (f : Nat → Nat) : Bool :=
  C.any (fun x => f (swap c d (swap a b x)) == preTarget m a b c d x)

private theorem fixed_fast (m a b c d : Nat) (C : List Nat) (f : Nat → Nat)
    (ha:a<m) (hb:b<m) (hc:c<m) (hd:d<m) (hC:∀ x, x∈C → x<m)
    (hf:∀ z, z<m → f z<m) :
    pairFixed m [[a,b],[c,d]] C f = fastFixed m a b c d C f := by
  unfold pairFixed fastFixed
  induction C with
  | nil => rfl
  | cons x xs ih =>
    rw [List.any_cons,List.any_cons,fixed_fast_at _ _ _ _ _ _ _ ha hb hc hd (hC x (by simp)) hf,
      ih (fun y hy => hC y (by simp [hy]))]

private theorem replace_lt (a b m : Nat) (hb:b<m) (z : Nat) (hz:z<m) : replaceHead a b z<m := by
  unfold replaceHead
  split <;> assumption

private def fastLocalOptions (m a b c d : Nat) (C : List Nat) : List (Option (Nat×Nat)) :=
  (if fastFixed m a b c d C id then [none] else []) ++
  C.flatMap (fun u => ((List.range m).filter fun v => !C.contains v && fastFixed m a b c d C (replaceHead u v)).map (fun v => some (u,v)))

private theorem filter_eq_pointwise {α : Type} (xs : List α) (p q : α → Bool)
    (hp : ∀ x, x∈xs → p x=q x) : xs.filter p=xs.filter q := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.filter_cons,List.filter_cons,hp x (by simp),ih (fun y hy => hp y (by simp [hy]))]

private theorem flatMap_eq_pointwise {α β : Type} (xs : List α) (f g : α → List β)
    (hf : ∀ x, x∈xs → f x=g x) : xs.flatMap f=xs.flatMap g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.flatMap_cons,List.flatMap_cons,hf x (by simp),ih (fun y hy => hf y (by simp [hy]))]

private theorem localOptions_fast (m a b c d : Nat) (C : List Nat)
    (ha:a<m) (hb:b<m) (hc:c<m) (hd:d<m) (hC:∀ x, x∈C → x<m) :
    localOptions m [[a,b],[c,d]] C = fastLocalOptions m a b c d C := by
  unfold localOptions fastLocalOptions
  rw [fixed_fast _ _ _ _ _ _ id ha hb hc hd hC (fun z hz => hz)]
  congr 1
  apply flatMap_eq_pointwise
  intro u _
  congr 1
  apply filter_eq_pointwise
  intro v hv
  rw [fixed_fast _ _ _ _ _ _ _ ha hb hc hd hC (replace_lt _ _ _ (List.mem_range.mp hv))]
private def compactOptions (m a b c d : Nat) (C : List Nat) : List (Option (Nat×Nat)) :=
  if a<m ∧ b<m ∧ c<m ∧ d<m ∧ (C.all fun x => decide (x<m))=true
  then fastLocalOptions m a b c d C
  else localOptions m [[a,b],[c,d]] C
private theorem localOptions_compact (m a b c d : Nat) (C : List Nat) :
    localOptions m [[a,b],[c,d]] C = compactOptions m a b c d C := by
  unfold compactOptions
  split
  · rename_i h
    exact localOptions_fast _ _ _ _ _ _ h.1 h.2.1 h.2.2.1 h.2.2.2.1
      (fun x hx => by simpa using List.all_eq_true.mp h.2.2.2.2 x hx)
  · rfl
private def compactCandidates (m a b c d : Nat) : List (List Nat) :=
  (compactOptions m a b c d [a,b]).flatMap (fun p =>
    (compactOptions m a b c d [c,d]).flatMap (optionCandidates [a,b,c,d] p))
private theorem pairCandidates_compact (m a b c d : Nat) :
    pairCandidates m [a,b] [c,d] = compactCandidates m a b c d := by
  simp only [pairCandidates,compactCandidates,localOptions_compact]
  rfl
private def compactOptionGood (m a b c d : Nat) : Bool :=
  ([a,b,c,d].all fun x => decide (x<m)) &&
  ([a,b].all fun x => ![c,d].contains x && [a,b].contains (tauInv [[a,b],[c,d]] x)) &&
  ([c,d].all fun x => [c,d].contains (tauInv [[a,b],[c,d]] x)) &&
  ((compactOptions m a b c d [a,b]).all fun p =>
    (compactOptions m a b c d [c,d]).all fun q => !badOption m [a,b,c,d] p q)
private theorem pairOptionGood_compact (m a b c d : Nat) :
    pairOptionGood m [a,b] [c,d] = compactOptionGood m a b c d := by
  simp only [pairOptionGood,compactOptionGood,localOptions_compact]
  rfl
private def compactClassGood (m a b c d : Nat) : Bool :=
  let cs := compactCandidates m a b c d
  (a != b && c != d) && compactOptionGood m a b c d &&
    decide cs.Nodup && cs.all (fun h => (choose 4 (List.range m)).contains h)
private theorem pairClassGood_compact (m a b c d : Nat) :
    pairClassGood m a b c d = compactClassGood m a b c d := by
  simp only [pairClassGood,compactClassGood,pairCandidates_compact,pairOptionGood_compact]
private def compactFastPair (m a b c d : Nat) : Stats :=
  (compactCandidates m a b c d).foldl (fun out h => out.add (testHeads m [[a,b],[c,d]] false h)) ⟨1,0,true⟩
private theorem fastPair_compact (m a b c d : Nat) :
    fastPair m [a,b] [c,d] = compactFastPair m a b c d := by
  simp only [fastPair,compactFastPair,pairCandidates_compact]
private def compactGoodSupport (m : Nat) (s : List Nat) : Bool :=
  match s with
  | [a,b,c,d] => compactClassGood m a b c d && compactClassGood m a c b d && compactClassGood m a d b c
  | _ => false
private theorem goodPairSupport_compact (m : Nat) (s : List Nat) :
    goodPairSupport m s = compactGoodSupport m s := by
  unfold goodPairSupport compactGoodSupport
  split <;> simp [pairClassGood_compact]
private def compactFastSupport (m : Nat) (s : List Nat) : Stats :=
  match s with
  | [a,b,c,d] => ((compactFastPair m a b c d).add (compactFastPair m a c b d)).add (compactFastPair m a d b c)
  | _ => {}
private theorem fastSupport_compact (m : Nat) (s : List Nat) :
    fastSupport m s = compactFastSupport m s := by
  unfold fastSupport compactFastSupport
  split <;> simp [fastPair_compact]
private theorem allGood_compact (m : Nat) (ss : List (List Nat)) :
    ss.all (goodPairSupport m) = ss.all (compactGoodSupport m) := by
  induction ss with
  | nil => rfl
  | cons s ss ih => simp only [List.all_cons,goodPairSupport_compact,ih]
private def compactFastBlock (m : Nat) (ss : List (List Nat)) : Stats :=
  ss.foldl (fun out s => out.add (compactFastSupport m s)) {}
private theorem fastBlock_compact (m : Nat) (ss : List (List Nat)) :
    fastBlock m ss = compactFastBlock m ss := by
  unfold fastBlock compactFastBlock
  simp only [fastSupport_compact]
/-! Public finite-certificate interface. The original predicates and structural
proof above are unchanged; the staged certificate modules use only these
wrappers, so no generated proof or external evaluator is trusted. -/
def pairBlockGood (m : Nat) (ss : List (List Nat)) : Bool :=
  ss.all (goodPairSupport m)
def pairBlockStats (m : Nat) (ss : List (List Nat)) : Stats :=
  fastBlock m ss
def pairBlockGoodCompact (m : Nat) (ss : List (List Nat)) : Bool :=
  ss.all (compactGoodSupport m)
def pairBlockStatsCompact (m : Nat) (ss : List (List Nat)) : Stats :=
  compactFastBlock m ss

theorem pairBlockGood_compact (m : Nat) (ss : List (List Nat)) :
    pairBlockGood m ss = pairBlockGoodCompact m ss := allGood_compact m ss

theorem pairBlockStats_compact (m : Nat) (ss : List (List Nat)) :
    pairBlockStats m ss = pairBlockStatsCompact m ss := fastBlock_compact m ss

theorem pairBlockGood_append (m : Nat) (xs ys : List (List Nat)) :
    pairBlockGood m (xs++ys) = (pairBlockGood m xs && pairBlockGood m ys) := by
  exact List.all_append

theorem pairBlockStats_append (m : Nat) (xs ys : List (List Nat)) :
    pairBlockStats m (xs++ys) = (pairBlockStats m xs).add (pairBlockStats m ys) :=
  fastBlock_append m xs ys

theorem pairAtSize_from_block (m : Nat)
    (hg : pairBlockGood m (choose 4 (List.range m)) = true) :
    atSize m false = pairBlockStats m (choose 4 (List.range m)) :=
  pair_atSize_fast m hg

#print axioms triples_through_10
#print axioms pairBlockGood_compact
#print axioms pairBlockStats_compact
#print axioms pairBlockGood_append
#print axioms pairBlockStats_append
#print axioms pairAtSize_from_block

end Bgs.FourCutKernel
