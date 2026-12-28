import Bgs.PrimitiveEdgeFourierVariance

/-! Exact finite mixed Green–Kubo coefficient, with denoms/pi stripped.
The analytic separation proof reduces to d=0,...,4 and |j|<=6. -/
set_option autoImplicit false
namespace Bgs.EdgeMixedVariance
open PrimitiveEdgeFourierVariance

abbrev Pair := Int × Int
def add (x y : Pair) : Pair := (x.1+y.1,x.2+y.2)
def scale (c : Int) (x : Pair) : Pair := (c*x.1,c*x.2)
def qmul (x y : Pair) : Pair := (x.1*y.1+2*x.2*y.2,x.1*y.2+x.2*y.1)
def cmul (x y : Pair) : Pair := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def Tinv (n : Mode) : Mode := (3*n.1-2*n.2,-4*n.1+3*n.2)
def invIt : Nat → Mode → Mode
  | 0,n => n
  | j+1,n => Tinv (invIt j n)
def source (n : Mode) : Pair :=
  let w := n.1-n.2
  let c := coeff n
  (-w*c.2,w*c.1)
def table : Std.HashMap Mode Pair := Id.run do
  let mut h : Std.HashMap Mode Pair := {}
  for n in support do
    for j in List.range 7 do
      let p := iterate j n
      h := h.insert p (add (h.getD p (0,0)) (source n))
      if j != 0 then
        let q := invIt j n
        h := h.insert q (add (h.getD q (0,0)) (source n))
  return h

def pell : Nat → Pair
  | 0 => (1,0)
  | j+1 => qmul (pell j) (3,-2)

def sums : List Pair := Id.run do
  let h := table
  let ns := support
  let mut out : Array Pair := #[]
  for d in List.range 5 do
    let mut res : Pair := (0,0)
    for n in ns do
      for m in ns do
        let t := iterate d m
        let target := add n t
        let v := h.getD target (0,0)
        if v != (0,0) then
          let ar := -(d:Int)*(8*n.1*m.1-4*n.2*m.2)
          let br := 6*n.1*m.1+3*n.2*m.2-4*(n.1*m.2+n.2*m.1)
                       -4*(d:Int)*(n.2*m.1-n.1*m.2)
          let q := qmul (ar,br) (pell d)
          let g := cmul (coeff n) (coeff m)
          let weight := (if d==0 then 1 else 2) * dot g v
          res := add res (scale weight q)
    out := out.push res
  return out.toList

def expected : List Pair :=
  [(0,-359309920),(-344156160,143631680),(-11941632000,8439512000),(0,0),(0,0)]

set_option maxHeartbeats 100000000
set_option maxRecDepth 1000000

private def insertAdd (h : Std.HashMap Mode Pair) (k : Mode) (w : Pair) :
    Std.HashMap Mode Pair := h.insert k (add (h.getD k (0,0)) w)
private def accStep (forward backward : Mode → Nat → Mode) (w : Mode → Pair)
    (h : Std.HashMap Mode Pair) (n : Mode) (j : Nat) : Std.HashMap Mode Pair :=
  let h' := insertAdd h (forward n j) (w n)
  if j != 0 then insertAdd h' (backward n j) (w n) else h'
private def addIf (q k : Mode) (v w : Pair) : Pair :=
  if k==q then add v w else v
private def valueStep (forward backward : Mode → Nat → Mode) (w : Mode → Pair)
    (q : Mode) (v : Pair) (n : Mode) (j : Nat) : Pair :=
  let v' := addIf q (forward n j) v (w n)
  if j != 0 then addIf q (backward n j) v' (w n) else v'

private theorem lookup_insertAdd (h : Std.HashMap Mode Pair) (k q : Mode) (w : Pair) :
    (insertAdd h k w).getD q (0,0) = addIf q k (h.getD q (0,0)) w := by
  unfold insertAdd addIf
  rw [Std.HashMap.getD_insert]
  split
  · rename_i h
    have he := beq_iff_eq.mp h
    rw [he]
  · rfl

private theorem lookup_step (f b : Mode → Nat → Mode) (w : Mode → Pair)
    (h : Std.HashMap Mode Pair) (n q : Mode) (j : Nat) :
    (accStep f b w h n j).getD q (0,0) = valueStep f b w q (h.getD q (0,0)) n j := by
  unfold accStep valueStep
  split <;> simp only [lookup_insertAdd]

private theorem lookup_inner_fold (f b : Mode → Nat → Mode) (w : Mode → Pair)
    (js : List Nat) (h : Std.HashMap Mode Pair) (n q : Mode) :
    (js.foldl (fun h j => accStep f b w h n j) h).getD q (0,0) =
      js.foldl (fun v j => valueStep f b w q v n j) (h.getD q (0,0)) := by
  induction js generalizing h with
  | nil => rfl
  | cons j js ih =>
    simp only [List.foldl_cons,ih,lookup_step]

private def outerStep (f b : Mode → Nat → Mode) (w : Mode → Pair) (js : List Nat)
    (h : Std.HashMap Mode Pair) (n : Mode) : Std.HashMap Mode Pair :=
  js.foldl (fun h j => accStep f b w h n j) h
private def outerValue (f b : Mode → Nat → Mode) (w : Mode → Pair) (js : List Nat)
    (q : Mode) (v : Pair) (n : Mode) : Pair :=
  js.foldl (fun v j => valueStep f b w q v n j) v

private theorem lookup_outer_fold (f b : Mode → Nat → Mode) (w : Mode → Pair)
    (ns : List Mode) (js : List Nat) (h : Std.HashMap Mode Pair) (q : Mode) :
    (ns.foldl (outerStep f b w js) h).getD q (0,0) =
      ns.foldl (outerValue f b w js q) (h.getD q (0,0)) := by
  induction ns generalizing h with
  | nil => rfl
  | cons n ns ih =>
    simp only [List.foldl_cons,ih,outerStep,lookup_inner_fold,outerValue]

def buildTable (f b : Mode → Nat → Mode) (w : Mode → Pair) (ns : List Mode) (js : List Nat) :
    Std.HashMap Mode Pair := Id.run do
  let mut h : Std.HashMap Mode Pair := {}
  for n in ns do
    for j in js do
      let p := f n j
      h := h.insert p (add (h.getD p (0,0)) (w n))
      if j != 0 then
        let q := b n j
        h := h.insert q (add (h.getD q (0,0)) (w n))
  return h

private def innerFn (f b : Mode → Nat → Mode) (w : Mode → Pair) (n : Mode)
    (j : Nat) (h : Std.HashMap Mode Pair) : Id (ForInStep (Std.HashMap Mode Pair)) :=
  let h' := insertAdd h (f n j) (w n)
  if j != 0 then pure (.yield (insertAdd h' (b n j) (w n))) else pure (.yield h')

private theorem innerFn_eq (f b : Mode → Nat → Mode) (w : Mode → Pair) (n : Mode) :
    innerFn f b w n = fun j h => pure (.yield (accStep f b w h n j)) := by
  funext j h
  unfold innerFn accStep
  split <;> rfl

private theorem inner_for_fold (f b : Mode → Nat → Mode) (w : Mode → Pair)
    (js : List Nat) (n : Mode) (h : Std.HashMap Mode Pair) :
    (forIn js h (innerFn f b w n)).run = outerStep f b w js h n := by
  unfold outerStep
  rw [innerFn_eq,List.forIn_pure_yield_eq_foldl]
  rfl

private theorem buildTable_fold (f b : Mode → Nat → Mode) (w : Mode → Pair)
    (ns : List Mode) (js : List Nat) :
    buildTable f b w ns js = ns.foldl (outerStep f b w js) {} := by
  change (forIn (m := Id) ns {} (fun n h =>
    pure (.yield (forIn js h (innerFn f b w n)).run))).run = _
  simp only [inner_for_fold,List.forIn_pure_yield_eq_foldl]
  rfl

private theorem table_lookup (f b : Mode → Nat → Mode) (w : Mode → Pair)
    (ns : List Mode) (js : List Nat) (q : Mode) :
    (buildTable f b w ns js).getD q (0,0) = ns.foldl (outerValue f b w js q) (0,0) := by
  rw [buildTable_fold,lookup_outer_fold,Std.HashMap.getD_empty]

private theorem original_table_lookup (q : Mode) :
    table.getD q (0,0) =
      support.foldl (outerValue (fun n j => iterate j n) (fun n j => invIt j n)
        source (List.range 7) q) (0,0) := by
  change (buildTable (fun n j => iterate j n) (fun n j => invIt j n)
    source support (List.range 7)).getD q (0,0) = _
  exact table_lookup _ _ _ _ _ _

private def innerSumStep (lookup : Mode → Pair) (d : Nat) (n : Mode)
    (res : Pair) (m : Mode) : Pair :=
  let t := iterate d m
  let target := add n t
  let v := lookup target
  if v != (0,0) then
    let ar := -(d:Int)*(8*n.1*m.1-4*n.2*m.2)
    let br := 6*n.1*m.1+3*n.2*m.2-4*(n.1*m.2+n.2*m.1)
                 -4*(d:Int)*(n.2*m.1-n.1*m.2)
    let q := qmul (ar,br) (pell d)
    let g := cmul (coeff n) (coeff m)
    let weight := (if d==0 then 1 else 2) * dot g v
    add res (scale weight q)
  else res

private def innerSumFn (lookup : Mode → Pair) (d : Nat) (n m : Mode) (res : Pair) :
    Id (ForInStep Pair) :=
  let t := iterate d m
  let target := add n t
  let v := lookup target
  if v != (0,0) then
    let ar := -(d:Int)*(8*n.1*m.1-4*n.2*m.2)
    let br := 6*n.1*m.1+3*n.2*m.2-4*(n.1*m.2+n.2*m.1)
                 -4*(d:Int)*(n.2*m.1-n.1*m.2)
    let q := qmul (ar,br) (pell d)
    let g := cmul (coeff n) (coeff m)
    let weight := (if d==0 then 1 else 2) * dot g v
    pure (.yield (add res (scale weight q)))
  else pure (.yield res)

private theorem innerSumFn_eq (lookup : Mode → Pair) (d : Nat) (n : Mode) :
    innerSumFn lookup d n = fun m res => pure (.yield (innerSumStep lookup d n res m)) := by
  funext m res
  by_cases h : (lookup (add n (iterate d m)) != (0,0)) = true
  · simp only [innerSumFn,innerSumStep,h,if_true]
  · simp [innerSumFn,innerSumStep,h]

private theorem innerSum_fold (lookup : Mode → Pair) (d : Nat) (n : Mode)
    (ns : List Mode) (res : Pair) :
    (forIn ns res (innerSumFn lookup d n)).run =
      ns.foldl (innerSumStep lookup d n) res := by
  rw [innerSumFn_eq,List.forIn_pure_yield_eq_foldl]
  rfl

private def pureRowSum (lookup : Mode → Pair) (ns : List Mode) (d : Nat) : Pair :=
  ns.foldl (fun res n => ns.foldl (innerSumStep lookup d n) res) (0,0)

private theorem outerSum_fold (lookup : Mode → Pair) (d : Nat) (ns : List Mode) :
    (forIn (m := Id) ns ((0,0) : Pair) (fun n res =>
      pure (.yield (forIn ns res (innerSumFn lookup d n)).run))).run =
      pureRowSum lookup ns d := by
  unfold pureRowSum
  simp only [innerSum_fold,List.forIn_pure_yield_eq_foldl]
  rfl

private theorem fold_push_toList (ds : List Nat) (f : Nat → Pair) (a : Array Pair) :
    (ds.foldl (fun out d => out.push (f d)) a).toList = a.toList ++ ds.map f := by
  induction ds generalizing a with
  | nil => simp
  | cons d ds ih =>
    rw [List.foldl_cons,ih,Array.toList_push,List.map_cons,List.append_assoc]
    rfl

private def pureSums (lookup : Mode → Pair) : List Pair :=
  (List.range 5).map (pureRowSum lookup support)

private theorem original_sums_lookup :
    sums = pureSums (fun q => table.getD q (0,0)) := by
  change ((forIn (m := Id) (List.range 5) (#[] : Array Pair) (fun d out =>
    pure (.yield (out.push ((forIn (m := Id) support ((0,0) : Pair) (fun n res =>
      pure (.yield (forIn support res (innerSumFn (fun q => table.getD q (0,0)) d n)).run))).run))))).run).toList = _
  simp only [outerSum_fold]
  rw [List.forIn_pure_yield_eq_foldl]
  change ((List.range 5).foldl (fun out d => out.push (pureRowSum (fun q => table.getD q (0,0)) support d)) #[]).toList = _
  rw [fold_push_toList]
  rfl

private def directLookup (q : Mode) : Pair :=
  support.foldl (outerValue (fun n j => iterate j n) (fun n j => invIt j n)
        source (List.range 7) q) (0,0)

private theorem original_sums_direct : sums = pureSums directLookup := by
  rw [original_sums_lookup]
  have h : (fun q => table.getD q (0,0)) = directLookup := funext original_table_lookup
  rw [h]

private theorem add_zero (a : Pair) : add a (0,0) = a := by
  obtain ⟨x,y⟩ := a
  simp [add]
private theorem zero_add (a : Pair) : add (0,0) a = a := by
  obtain ⟨x,y⟩ := a
  simp [add]
private theorem add_assoc (a b c : Pair) : add (add a b) c = add a (add b c) := by
  apply Prod.ext <;> simp [add,Int.add_assoc]
private theorem add_comm (a b : Pair) : add a b = add b a := by
  apply Prod.ext <;> simp [add,Int.add_comm]
private theorem add_shuffle (a b c d : Pair) :
    add (add a b) (add c d) = add (add a c) (add b d) := by
  apply Prod.ext <;> simp [add] <;> omega

private def psum : List Pair → Pair
  | [] => (0,0)
  | a::as => add a (psum as)

private theorem foldl_psum {α : Type} (l : List α) (f : α → Pair) (v : Pair) :
    l.foldl (fun acc x => add acc (f x)) v = add v (psum (l.map f)) := by
  induction l generalizing v with
  | nil => simp [psum,add_zero]
  | cons a l ih => simp [List.foldl_cons,ih,psum,add_assoc]

private theorem psum_append (l r : List Pair) : psum (l++r) = add (psum l) (psum r) := by
  induction l with
  | nil => simp [psum,zero_add]
  | cons a l ih => simp [psum,ih,add_assoc]

private theorem psum_flatMap {α : Type} (l : List α) (f : α → List Pair) :
    psum (l.flatMap f) = psum (l.map fun x => psum (f x)) := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [List.flatMap_cons,psum_append,psum,ih]

private theorem psum_map_add {α : Type} (l : List α) (f g : α → Pair) :
    psum (l.map fun x => add (f x) (g x)) = add (psum (l.map f)) (psum (l.map g)) := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [psum,ih,add_shuffle]

private theorem psum_map_zero {α : Type} (l : List α) :
    psum (l.map fun _ => (0,0)) = (0,0) := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [psum,ih,zero_add]

private theorem psum_swap {α β : Type} (l : List α) (r : List β) (f : α → β → Pair) :
    psum (l.map fun a => psum (r.map (f a))) =
      psum (r.map fun b => psum (l.map fun a => f a b)) := by
  induction l with
  | nil => simp [psum,psum_map_zero]
  | cons a l ih =>
    simp only [List.map_cons,psum]
    rw [ih,psum_map_add]

private def linearKernel (c : Int) (g q v : Pair) : Pair := scale (c*dot g v) q

private theorem linearKernel_add (c : Int) (g q v w : Pair) :
    linearKernel c g q (add v w) = add (linearKernel c g q v) (linearKernel c g q w) := by
  obtain ⟨g1,g2⟩ := g
  obtain ⟨q1,q2⟩ := q
  obtain ⟨v1,v2⟩ := v
  obtain ⟨w1,w2⟩ := w
  apply Prod.ext <;> simp [linearKernel,scale,dot,add] <;> grind

private theorem linearKernel_zero (c : Int) (g q : Pair) :
    linearKernel c g q (0,0) = (0,0) := by
  obtain ⟨g1,g2⟩ := g
  obtain ⟨q1,q2⟩ := q
  simp [linearKernel,scale,dot]

private def linearTerm (d : Nat) (n m : Mode) (v : Pair) : Pair :=
  let ar := -(d:Int)*(8*n.1*m.1-4*n.2*m.2)
  let br := 6*n.1*m.1+3*n.2*m.2-4*(n.1*m.2+n.2*m.1)
               -4*(d:Int)*(n.2*m.1-n.1*m.2)
  let q := qmul (ar,br) (pell d)
  let g := cmul (coeff n) (coeff m)
  linearKernel (if d==0 then 1 else 2) g q v

private theorem linearTerm_add (d : Nat) (n m : Mode) (v w : Pair) :
    linearTerm d n m (add v w) = add (linearTerm d n m v) (linearTerm d n m w) :=
  linearKernel_add _ _ _ _ _

private theorem linearTerm_zero (d : Nat) (n m : Mode) :
    linearTerm d n m (0,0) = (0,0) := linearKernel_zero _ _ _

private theorem linearTerm_psum (d : Nat) (n m : Mode) (l : List Pair) :
    linearTerm d n m (psum l) = psum (l.map (linearTerm d n m)) := by
  induction l with
  | nil => exact linearTerm_zero _ _ _
  | cons a l ih => simp [psum,linearTerm_add,ih]

private theorem innerSumStep_linear (lookup : Mode → Pair) (d : Nat) (n m : Mode) (res : Pair) :
    innerSumStep lookup d n res m =
      add res (linearTerm d n m (lookup (add n (iterate d m)))) := by
  by_cases h : lookup (add n (iterate d m)) = (0,0)
  · simp [innerSumStep,h,linearTerm_zero,add_zero]
  · simp [innerSumStep,h,linearTerm,linearKernel]

private def entriesFor (n : Mode) (j : Nat) : List (Mode × Pair) :=
  [(iterate j n,source n)] ++ if j != 0 then [(invIt j n,source n)] else []

private def entriesForMode (n : Mode) : List (Mode × Pair) :=
  (List.range 7).flatMap (entriesFor n)

private def entries : List (Mode × Pair) := support.flatMap entriesForMode

private def entryValue (q : Mode) (e : Mode × Pair) : Pair :=
  if e.1==q then e.2 else (0,0)

private theorem addIf_eq (q k : Mode) (v w : Pair) :
    addIf q k v w = add v (entryValue q (k,w)) := by
  unfold addIf entryValue
  split <;> simp [add_zero]

private theorem valueStep_entries (q : Mode) (v : Pair) (n : Mode) (j : Nat) :
    valueStep (fun n j => iterate j n) (fun n j => invIt j n) source q v n j =
      add v (psum ((entriesFor n j).map (entryValue q))) := by
  unfold valueStep entriesFor
  by_cases h : j != 0
  · simp [h,addIf_eq,psum,add_assoc,add_zero]
  · simp [h,addIf_eq,psum,add_zero]

private theorem outerValue_entries (q : Mode) (v : Pair) (n : Mode) :
    outerValue (fun n j => iterate j n) (fun n j => invIt j n) source (List.range 7) q v n =
      add v (psum ((entriesForMode n).map (entryValue q))) := by
  unfold outerValue entriesForMode
  have hf : (fun v j => valueStep (fun n j => iterate j n) (fun n j => invIt j n) source q v n j) =
      (fun v j => add v (psum ((entriesFor n j).map (entryValue q)))) := by
    funext v j
    exact valueStep_entries q v n j
  rw [hf,foldl_psum,List.map_flatMap,psum_flatMap]

private theorem directLookup_entries (q : Mode) :
    directLookup q = psum (entries.map (entryValue q)) := by
  unfold directLookup entries
  have hf : outerValue (fun n j => iterate j n) (fun n j => invIt j n) source (List.range 7) q =
      (fun v n => add v (psum ((entriesForMode n).map (entryValue q)))) := by
    funext v n
    exact outerValue_entries q v n
  rw [hf,foldl_psum,List.map_flatMap,psum_flatMap,zero_add]

private theorem linearTerm_entries (d : Nat) (n m : Mode) :
    linearTerm d n m (directLookup (add n (iterate d m))) =
      psum (entries.map fun e => linearTerm d n m (entryValue (add n (iterate d m)) e)) := by
  rw [directLookup_entries,linearTerm_psum,List.map_map]
  rfl

private theorem pureRowSum_entries (d : Nat) :
    pureRowSum directLookup support d =
      psum (support.map fun n =>
        psum (entries.map fun e =>
          psum (support.map fun m => linearTerm d n m (entryValue (add n (iterate d m)) e)))) := by
  unfold pureRowSum
  have hf (n : Mode) : (fun res m => innerSumStep directLookup d n res m) =
      (fun res m => add res (linearTerm d n m (directLookup (add n (iterate d m))))) := by
    funext res m
    exact innerSumStep_linear _ d n m res
  have hrow (n : Mode) (res : Pair) : support.foldl (fun res m => innerSumStep directLookup d n res m) res =
      add res (psum (entries.map fun e =>
        psum (support.map fun m => linearTerm d n m (entryValue (add n (iterate d m)) e)))) := by
    rw [hf,foldl_psum]
    congr 1
    have hm : support.map (fun m => linearTerm d n m (directLookup (add n (iterate d m)))) =
      support.map (fun m => psum (entries.map fun e => linearTerm d n m (entryValue (add n (iterate d m)) e))) :=
        List.map_congr_left (fun m _ => linearTerm_entries d n m)
    rw [hm,psum_swap]
  have ho : (fun res n => support.foldl (fun res m => innerSumStep directLookup d n res m) res) =
    (fun res n => add res (psum (entries.map fun e =>
        psum (support.map fun m => linearTerm d n m (entryValue (add n (iterate d m)) e))))) := by
    funext res n
    exact hrow n res
  rw [ho,foldl_psum,zero_add]

private def sub (a b : Pair) : Pair := (a.1-b.1,a.2-b.2)

private theorem Tinv_T (n : Mode) : Tinv (T n) = n := by
  apply Prod.ext <;> simp [Tinv,T] <;> omega
private theorem T_Tinv (n : Mode) : T (Tinv n) = n := by
  apply Prod.ext <;> simp [Tinv,T] <;> omega

private theorem iterate_Tinv (d : Nat) (n : Mode) : iterate d (Tinv n) = Tinv (iterate d n) := by
  induction d with
  | zero => rfl
  | succ d ih => rw [iterate,ih,T_Tinv,iterate,Tinv_T]

private theorem invIt_T (d : Nat) (n : Mode) : invIt d (T n) = T (invIt d n) := by
  induction d with
  | zero => rfl
  | succ d ih => rw [invIt,ih,Tinv_T,invIt,T_Tinv]

private theorem iterate_invIt (d : Nat) (n : Mode) : iterate d (invIt d n) = n := by
  induction d with
  | zero => rfl
  | succ d ih => rw [invIt,iterate,iterate_Tinv,T_Tinv,ih]

private theorem invIt_iterate (d : Nat) (n : Mode) : invIt d (iterate d n) = n := by
  induction d with
  | zero => rfl
  | succ d ih => rw [iterate,invIt,invIt_T,Tinv_T,ih]

private def candidateMode (d : Nat) (n k : Mode) : Mode := invIt d (sub k n)

private theorem target_iff_candidate (d : Nat) (n m k : Mode) :
    add n (iterate d m) = k ↔ m = candidateMode d n k := by
  constructor
  · intro h
    have hm : iterate d m = sub k n := by
      rw [←h]
      apply Prod.ext <;> simp [add,sub] <;> omega
    unfold candidateMode
    rw [←hm,invIt_iterate]
  · intro h
    rw [h,candidateMode,iterate_invIt]
    apply Prod.ext <;> simp [add,sub] <;> omega

private theorem psum_single {α : Type} [DecidableEq α] (l : List α) (a : α)
    (f : α → Pair) (hn : l.Nodup) :
    psum (l.map fun x => if x=a then f x else (0,0)) =
      if a∈l then f a else (0,0) := by
  induction l with
  | nil => simp [psum]
  | cons x l ih =>
    rw [List.nodup_cons] at hn
    by_cases hx : x=a
    · subst x
      simp [psum,hn.1,ih hn.2,add_zero]
    · simp [psum,hx,Ne.symm hx,ih hn.2,zero_add]

private def matchedTerm (d : Nat) (n : Mode) (e : Mode × Pair) : Pair :=
  let m := candidateMode d n e.1
  if coeff m != (0,0) then linearTerm d n m e.2 else (0,0)

private theorem entry_term_eq (d : Nat) (n m : Mode) (e : Mode × Pair) :
    linearTerm d n m (entryValue (add n (iterate d m)) e) =
      if m = candidateMode d n e.1 then linearTerm d n m e.2 else (0,0) := by
  have h : (e.1 == add n (iterate d m)) = true ↔ m = candidateMode d n e.1 := by
    rw [beq_iff_eq,eq_comm]
    exact target_iff_candidate d n m e.1
  by_cases hm : m=candidateMode d n e.1
  · have he := h.mpr hm
    rw [entryValue,if_pos he,if_pos hm]
  · have he : ¬(e.1 == add n (iterate d m)) = true := fun he => hm (h.mp he)
    rw [entryValue,if_neg he,if_neg hm]
    exact linearTerm_zero _ _ _

private theorem entry_sum (d : Nat) (n : Mode) (e : Mode × Pair) :
    psum (support.map fun m => linearTerm d n m (entryValue (add n (iterate d m)) e)) =
      matchedTerm d n e := by
  have h : support.map (fun m => linearTerm d n m (entryValue (add n (iterate d m)) e)) =
    support.map (fun m => if m=candidateMode d n e.1 then linearTerm d n m e.2 else (0,0)) :=
    List.map_congr_left (fun m _ => entry_term_eq d n m e)
  rw [h,psum_single support _ _ finite_support.1]
  unfold matchedTerm
  by_cases h : coeff (candidateMode d n e.1) = (0,0)
  · have hn : candidateMode d n e.1 ∉ support := fun hm => (support_complete _).mp hm h
    simp [hn,h]
  · have hm := (support_complete _).mpr h
    simp [hm,h]

private def compactRow (d : Nat) (n : Mode) : Pair :=
  psum (entries.map (matchedTerm d n))

private theorem pureRowSum_compact (d : Nat) :
    pureRowSum directLookup support d = psum (support.map (compactRow d)) := by
  rw [pureRowSum_entries]
  apply congrArg psum
  apply List.map_congr_left
  intro n _
  unfold compactRow
  apply congrArg psum
  apply List.map_congr_left
  intro e _
  exact entry_sum d n e

private theorem sums_compact :
    sums = (List.range 5).map fun d => psum (support.map (compactRow d)) := by
  rw [original_sums_direct]
  unfold pureSums
  apply List.map_congr_left
  intro d _
  exact pureRowSum_compact d

private theorem invIt_sub (d : Nat) (a b : Mode) :
    invIt d (sub a b) = sub (invIt d a) (invIt d b) := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [invIt,ih,invIt,invIt]
    apply Prod.ext <;> simp [Tinv,sub] <;> omega

private def transformed (d : Nat) : List (Mode × Pair) :=
  entries.map fun e => (invIt d e.1,e.2)

private def transformedTerm (d : Nat) (n : Mode) (e : Mode × Pair) : Pair :=
  let m := sub e.1 (invIt d n)
  if coeff m != (0,0) then linearTerm d n m e.2 else (0,0)

private theorem compactRow_transformed (d : Nat) (n : Mode) :
    compactRow d n = psum ((transformed d).map (transformedTerm d n)) := by
  unfold compactRow transformed
  rw [List.map_map]
  apply congrArg psum
  apply List.map_congr_left
  intro e _
  simp [matchedTerm,candidateMode,transformedTerm,invIt_sub]

private theorem psum_map_filter_zero {α : Type} (l : List α) (f : α → Pair) (test : α → Bool)
    (hf : ∀ e, e ∈ l → test e = false → f e = (0,0)) :
    psum (l.map f) = psum ((l.filter test).map f) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    have hi := ih (fun e he ht => hf e (List.mem_cons_of_mem _ he) ht)
    by_cases ht : test a = true
    · simp [psum,ht,hi]
    · have htf : test a = false := Bool.eq_false_iff.mpr ht
      have ha := hf a (List.mem_cons_self ..) htf
      simp [psum,htf,ha,hi,zero_add]

private def maxX (d : Nat) : Nat := ([9,27,153,891,5193] : List Nat).getD d 0
private def maxY (d : Nat) : Nat := ([1,36,216,1260,7344] : List Nat).getD d 0
private def supportBoundGuard : Bool := (List.range 5).all fun d =>
  support.all fun n => decide ((invIt d n).1.natAbs ≤ maxX d ∧ (invIt d n).2.natAbs ≤ maxY d)

private theorem supportBoundGuard_true : supportBoundGuard = true := by decide +kernel

private theorem support_bounds (d : Nat) (hd : d < 5) (n : Mode) (hn : n ∈ support) :
    (invIt d n).1.natAbs ≤ maxX d ∧ (invIt d n).2.natAbs ≤ maxY d := by
  have h := List.all_eq_true.mp supportBoundGuard_true d (List.mem_range.mpr hd)
  exact decide_eq_true_eq.mp (List.all_eq_true.mp h n hn)

private def boundedEntry (d : Nat) (e : Mode × Pair) : Bool :=
  decide (e.1.1.natAbs ≤ maxX d + 9 ∧ e.1.2.natAbs ≤ maxY d + 1)

private def eligible (d : Nat) : List (Mode × Pair) := (transformed d).filter (boundedEntry d)

private theorem boundedEntry_zero (d : Nat) (hd : d < 5) (n : Mode) (hn : n ∈ support)
    (e : Mode × Pair) (he : boundedEntry d e = false) :
    transformedTerm d n e = (0,0) := by
  have hb := support_bounds d hd n hn
  have hnot : ¬(e.1.1.natAbs ≤ maxX d+9 ∧ e.1.2.natAbs ≤ maxY d+1) := by
    simpa [boundedEntry] using he
  have hOut : 9 < (sub e.1 (invIt d n)).1.natAbs ∨
      1 < (sub e.1 (invIt d n)).2.natAbs := by
    unfold sub
    dsimp only
    omega
  have hz := coeff_outside (sub e.1 (invIt d n)).1 (sub e.1 (invIt d n)).2 hOut
  have h : coeff (sub e.1 (invIt d n)) = (0,0) := hz
  simp [transformedTerm,h]

private def rowWindow (d : Nat) (n : Mode) (e : Mode × Pair) : Bool :=
  decide ((e.1.2-(invIt d n).2).natAbs ≤ 1)

private theorem rowWindow_zero (d : Nat) (n : Mode) (e : Mode × Pair)
    (he : rowWindow d n e = false) : transformedTerm d n e = (0,0) := by
  have hx : 1 < (sub e.1 (invIt d n)).2.natAbs := by
    have h : ¬(e.1.2-(invIt d n).2).natAbs ≤ 1 := by simpa [rowWindow] using he
    exact Nat.lt_of_not_ge h
  have hz := coeff_outside (sub e.1 (invIt d n)).1 (sub e.1 (invIt d n)).2 (.inr hx)
  have h : coeff (sub e.1 (invIt d n)) = (0,0) := hz
  simp [transformedTerm,h]

private def fastRow (d : Nat) (n : Mode) (es : List (Mode × Pair)) : Pair :=
  psum ((es.filter (rowWindow d n)).map (transformedTerm d n))

private theorem compactRow_fast (d : Nat) (hd : d < 5) (n : Mode) (hn : n ∈ support) :
    compactRow d n = fastRow d n (eligible d) := by
  rw [compactRow_transformed]
  calc
    _ = psum ((eligible d).map (transformedTerm d n)) :=
      psum_map_filter_zero _ _ _ (fun e _ he => boundedEntry_zero d hd n hn e he)
    _ = _ := psum_map_filter_zero _ _ _ (fun e _ he => rowWindow_zero d n e he)

private theorem sums_fast :
    sums = (List.range 5).map fun d => psum (support.map fun n => fastRow d n (eligible d)) := by
  rw [sums_compact]
  apply List.map_congr_left
  intro d hd
  apply congrArg psum
  apply List.map_congr_left
  intro n hn
  exact compactRow_fast d (List.mem_range.mp hd) n hn


private def entriesExact : List (Mode × Pair) := [
  ((-9,0),(-45,0)),((-27,-36),(-45,0)),((-27,36),(-45,0)),((-153,-216),(-45,0)),((-153,216),(-45,0)),((-891,-1260),(-45,0)),
  ((-891,1260),(-45,0)),((-5193,-7344),(-45,0)),((-5193,7344),(-45,0)),((-30267,-42804),(-45,0)),((-30267,42804),(-45,0)),((-176409,-249480),(-45,0)),
  ((-176409,249480),(-45,0)),((-8,-1),(-28,-21)),((-26,-35),(-28,-21)),((-22,29),(-28,-21)),((-148,-209),(-28,-21)),((-124,175),(-28,-21)),
  ((-862,-1219),(-28,-21)),((-722,1021),(-28,-21)),((-5024,-7105),(-28,-21)),((-4208,5951),(-28,-21)),((-29282,-41411),(-28,-21)),((-24526,34685),(-28,-21)),
  ((-170668,-241361),(-28,-21)),((-142948,202159),(-28,-21)),((-8,0),(-80,800)),((-24,-32),(-80,800)),((-24,32),(-80,800)),((-136,-192),(-80,800)),
  ((-136,192),(-80,800)),((-792,-1120),(-80,800)),((-792,1120),(-80,800)),((-4616,-6528),(-80,800)),((-4616,6528),(-80,800)),((-26904,-38048),(-80,800)),
  ((-26904,38048),(-80,800)),((-156808,-221760),(-80,800)),((-156808,221760),(-80,800)),((-8,1),(36,-27)),((-22,-29),(36,-27)),((-26,35),(36,-27)),
  ((-124,-175),(36,-27)),((-148,209),(36,-27)),((-722,-1021),(36,-27)),((-862,1219),(36,-27)),((-4208,-5951),(36,-27)),((-5024,7105),(36,-27)),
  ((-24526,-34685),(36,-27)),((-29282,41411),(36,-27)),((-142948,-202159),(36,-27)),((-170668,241361),(36,-27)),((-7,-1),(48,36)),((-23,-31),(48,36)),
  ((-19,25),(48,36)),((-131,-185),(48,36)),((-107,151),(48,36)),((-763,-1079),(48,36)),((-623,881),(48,36)),((-4447,-6289),(48,36)),
  ((-3631,5135),(48,36)),((-25919,-36655),(48,36)),((-21163,29929),(48,36)),((-151067,-213641),(48,36)),((-123347,174439),(48,36)),((-7,0),(0,-12600)),
  ((-21,-28),(0,-12600)),((-21,28),(0,-12600)),((-119,-168),(0,-12600)),((-119,168),(0,-12600)),((-693,-980),(0,-12600)),((-693,980),(0,-12600)),
  ((-4039,-5712),(0,-12600)),((-4039,5712),(0,-12600)),((-23541,-33292),(0,-12600)),((-23541,33292),(0,-12600)),((-137207,-194040),(0,-12600)),((-137207,194040),(0,-12600)),
  ((-7,1),(-64,48)),((-19,-25),(-64,48)),((-23,31),(-64,48)),((-107,-151),(-64,48)),((-131,185),(-64,48)),((-623,-881),(-64,48)),
  ((-763,1079),(-64,48)),((-3631,-5135),(-64,48)),((-4447,6289),(-64,48)),((-21163,-29929),(-64,48)),((-25919,36655),(-64,48)),((-123347,-174439),(-64,48)),
  ((-151067,213641),(-64,48)),((-6,-1),(-20,-15)),((-20,-27),(-20,-15)),((-16,21),(-20,-15)),((-114,-161),(-20,-15)),((-90,127),(-20,-15)),
  ((-664,-939),(-20,-15)),((-524,741),(-20,-15)),((-3870,-5473),(-20,-15)),((-3054,4319),(-20,-15)),((-22556,-31899),(-20,-15)),((-17800,25173),(-20,-15)),
  ((-131466,-185921),(-20,-15)),((-103746,146719),(-20,-15)),((-6,0),(60,600)),((-18,-24),(60,600)),((-18,24),(60,600)),((-102,-144),(60,600)),
  ((-102,144),(60,600)),((-594,-840),(60,600)),((-594,840),(60,600)),((-3462,-4896),(60,600)),((-3462,4896),(60,600)),((-20178,-28536),(60,600)),
  ((-20178,28536),(60,600)),((-117606,-166320),(60,600)),((-117606,166320),(60,600)),((-6,1),(28,-21)),((-16,-21),(28,-21)),((-20,27),(28,-21)),
  ((-90,-127),(28,-21)),((-114,161),(28,-21)),((-524,-741),(28,-21)),((-664,939),(28,-21)),((-3054,-4319),(28,-21)),((-3870,5473),(28,-21)),
  ((-17800,-25173),(28,-21)),((-22556,31899),(28,-21)),((-103746,-146719),(28,-21)),((-131466,185921),(28,-21)),((-5,0),(25,0)),((-15,-20),(25,0)),
  ((-15,20),(25,0)),((-85,-120),(25,0)),((-85,120),(25,0)),((-495,-700),(25,0)),((-495,700),(25,0)),((-2885,-4080),(25,0)),
  ((-2885,4080),(25,0)),((-16815,-23780),(25,0)),((-16815,23780),(25,0)),((-98005,-138600),(25,0)),((-98005,138600),(25,0)),((-2,0),(20,0)),
  ((-6,-8),(20,0)),((-6,8),(20,0)),((-34,-48),(20,0)),((-34,48),(20,0)),((-198,-280),(20,0)),((-198,280),(20,0)),
  ((-1154,-1632),(20,0)),((-1154,1632),(20,0)),((-6726,-9512),(20,0)),((-6726,9512),(20,0)),((-39202,-55440),(20,0)),((-39202,55440),(20,0)),
  ((-1,-1),(0,0)),((-5,-7),(0,0)),((-1,1),(0,0)),((-29,-41),(0,0)),((-5,7),(0,0)),((-169,-239),(0,0)),
  ((-29,41),(0,0)),((-985,-1393),(0,0)),((-169,239),(0,0)),((-5741,-8119),(0,0)),((-985,1393),(0,0)),((-33461,-47321),(0,0)),
  ((-5741,8119),(0,0)),((-1,0),(20,-200)),((-3,-4),(20,-200)),((-3,4),(20,-200)),((-17,-24),(20,-200)),((-17,24),(20,-200)),
  ((-99,-140),(20,-200)),((-99,140),(20,-200)),((-577,-816),(20,-200)),((-577,816),(20,-200)),((-3363,-4756),(20,-200)),((-3363,4756),(20,-200)),
  ((-19601,-27720),(20,-200)),((-19601,27720),(20,-200)),((-1,1),(16,-12)),((-1,-1),(16,-12)),((-5,7),(16,-12)),((-5,-7),(16,-12)),
  ((-29,41),(16,-12)),((-29,-41),(16,-12)),((-169,239),(16,-12)),((-169,-239),(16,-12)),((-985,1393),(16,-12)),((-985,-1393),(16,-12)),
  ((-5741,8119),(16,-12)),((-5741,-8119),(16,-12)),((-33461,47321),(16,-12)),((0,-1),(-16,-12)),((-2,-3),(-16,-12)),((2,-3),(-16,-12)),
  ((-12,-17),(-16,-12)),((12,-17),(-16,-12)),((-70,-99),(-16,-12)),((70,-99),(-16,-12)),((-408,-577),(-16,-12)),((408,-577),(-16,-12)),
  ((-2378,-3363),(-16,-12)),((2378,-3363),(-16,-12)),((-13860,-19601),(-16,-12)),((13860,-19601),(-16,-12)),((0,1),(-16,12)),((2,3),(-16,12)),
  ((-2,3),(-16,12)),((12,17),(-16,12)),((-12,17),(-16,12)),((70,99),(-16,12)),((-70,99),(-16,12)),((408,577),(-16,12)),
  ((-408,577),(-16,12)),((2378,3363),(-16,12)),((-2378,3363),(-16,12)),((13860,19601),(-16,12)),((-13860,19601),(-16,12)),((1,-1),(16,12)),
  ((1,1),(16,12)),((5,-7),(16,12)),((5,7),(16,12)),((29,-41),(16,12)),((29,41),(16,12)),((169,-239),(16,12)),
  ((169,239),(16,12)),((985,-1393),(16,12)),((985,1393),(16,12)),((5741,-8119),(16,12)),((5741,8119),(16,12)),((33461,-47321),(16,12)),
  ((1,0),(20,200)),((3,4),(20,200)),((3,-4),(20,200)),((17,24),(20,200)),((17,-24),(20,200)),((99,140),(20,200)),
  ((99,-140),(20,200)),((577,816),(20,200)),((577,-816),(20,200)),((3363,4756),(20,200)),((3363,-4756),(20,200)),((19601,27720),(20,200)),
  ((19601,-27720),(20,200)),((1,1),(0,0)),((5,7),(0,0)),((1,-1),(0,0)),((29,41),(0,0)),((5,-7),(0,0)),
  ((169,239),(0,0)),((29,-41),(0,0)),((985,1393),(0,0)),((169,-239),(0,0)),((5741,8119),(0,0)),((985,-1393),(0,0)),
  ((33461,47321),(0,0)),((5741,-8119),(0,0)),((2,0),(20,0)),((6,8),(20,0)),((6,-8),(20,0)),((34,48),(20,0)),
  ((34,-48),(20,0)),((198,280),(20,0)),((198,-280),(20,0)),((1154,1632),(20,0)),((1154,-1632),(20,0)),((6726,9512),(20,0)),
  ((6726,-9512),(20,0)),((39202,55440),(20,0)),((39202,-55440),(20,0)),((5,0),(25,0)),((15,20),(25,0)),((15,-20),(25,0)),
  ((85,120),(25,0)),((85,-120),(25,0)),((495,700),(25,0)),((495,-700),(25,0)),((2885,4080),(25,0)),((2885,-4080),(25,0)),
  ((16815,23780),(25,0)),((16815,-23780),(25,0)),((98005,138600),(25,0)),((98005,-138600),(25,0)),((6,-1),(28,21)),((16,21),(28,21)),
  ((20,-27),(28,21)),((90,127),(28,21)),((114,-161),(28,21)),((524,741),(28,21)),((664,-939),(28,21)),((3054,4319),(28,21)),
  ((3870,-5473),(28,21)),((17800,25173),(28,21)),((22556,-31899),(28,21)),((103746,146719),(28,21)),((131466,-185921),(28,21)),((6,0),(60,-600)),
  ((18,24),(60,-600)),((18,-24),(60,-600)),((102,144),(60,-600)),((102,-144),(60,-600)),((594,840),(60,-600)),((594,-840),(60,-600)),
  ((3462,4896),(60,-600)),((3462,-4896),(60,-600)),((20178,28536),(60,-600)),((20178,-28536),(60,-600)),((117606,166320),(60,-600)),((117606,-166320),(60,-600)),
  ((6,1),(-20,15)),((20,27),(-20,15)),((16,-21),(-20,15)),((114,161),(-20,15)),((90,-127),(-20,15)),((664,939),(-20,15)),
  ((524,-741),(-20,15)),((3870,5473),(-20,15)),((3054,-4319),(-20,15)),((22556,31899),(-20,15)),((17800,-25173),(-20,15)),((131466,185921),(-20,15)),
  ((103746,-146719),(-20,15)),((7,-1),(-64,-48)),((19,25),(-64,-48)),((23,-31),(-64,-48)),((107,151),(-64,-48)),((131,-185),(-64,-48)),
  ((623,881),(-64,-48)),((763,-1079),(-64,-48)),((3631,5135),(-64,-48)),((4447,-6289),(-64,-48)),((21163,29929),(-64,-48)),((25919,-36655),(-64,-48)),
  ((123347,174439),(-64,-48)),((151067,-213641),(-64,-48)),((7,0),(0,12600)),((21,28),(0,12600)),((21,-28),(0,12600)),((119,168),(0,12600)),
  ((119,-168),(0,12600)),((693,980),(0,12600)),((693,-980),(0,12600)),((4039,5712),(0,12600)),((4039,-5712),(0,12600)),((23541,33292),(0,12600)),
  ((23541,-33292),(0,12600)),((137207,194040),(0,12600)),((137207,-194040),(0,12600)),((7,1),(48,-36)),((23,31),(48,-36)),((19,-25),(48,-36)),
  ((131,185),(48,-36)),((107,-151),(48,-36)),((763,1079),(48,-36)),((623,-881),(48,-36)),((4447,6289),(48,-36)),((3631,-5135),(48,-36)),
  ((25919,36655),(48,-36)),((21163,-29929),(48,-36)),((151067,213641),(48,-36)),((123347,-174439),(48,-36)),((8,-1),(36,27)),((22,29),(36,27)),
  ((26,-35),(36,27)),((124,175),(36,27)),((148,-209),(36,27)),((722,1021),(36,27)),((862,-1219),(36,27)),((4208,5951),(36,27)),
  ((5024,-7105),(36,27)),((24526,34685),(36,27)),((29282,-41411),(36,27)),((142948,202159),(36,27)),((170668,-241361),(36,27)),((8,0),(-80,-800)),
  ((24,32),(-80,-800)),((24,-32),(-80,-800)),((136,192),(-80,-800)),((136,-192),(-80,-800)),((792,1120),(-80,-800)),((792,-1120),(-80,-800)),
  ((4616,6528),(-80,-800)),((4616,-6528),(-80,-800)),((26904,38048),(-80,-800)),((26904,-38048),(-80,-800)),((156808,221760),(-80,-800)),((156808,-221760),(-80,-800)),
  ((8,1),(-28,21)),((26,35),(-28,21)),((22,-29),(-28,21)),((148,209),(-28,21)),((124,-175),(-28,21)),((862,1219),(-28,21)),
  ((722,-1021),(-28,21)),((5024,7105),(-28,21)),((4208,-5951),(-28,21)),((29282,41411),(-28,21)),((24526,-34685),(-28,21)),((170668,241361),(-28,21)),
  ((142948,-202159),(-28,21)),((9,0),(-45,0)),((27,36),(-45,0)),((27,-36),(-45,0)),((153,216),(-45,0)),((153,-216),(-45,0)),
  ((891,1260),(-45,0)),((891,-1260),(-45,0)),((5193,7344),(-45,0)),((5193,-7344),(-45,0)),((30267,42804),(-45,0)),((30267,-42804),(-45,0)),
  ((176409,249480),(-45,0)),((176409,-249480),(-45,0))
]
private theorem entries_exact : entries = entriesExact := by decide +kernel
private def supportExact : List Mode := [
  (-9,0),(-8,-1),(-8,0),(-8,1),(-7,-1),(-7,0),
  (-7,1),(-6,-1),(-6,0),(-6,1),(-5,0),(-2,0),
  (-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),
  (1,0),(1,1),(2,0),(5,0),(6,-1),(6,0),
  (6,1),(7,-1),(7,0),(7,1),(8,-1),(8,0),
  (8,1),(9,0)
]
private theorem support_exact : support = supportExact := by decide +kernel
private def block_0 : List Mode := [
  (-9,0),(-8,-1),(-8,0),(-8,1)
]
private def block_1 : List Mode := [
  (-7,-1),(-7,0),(-7,1),(-6,-1)
]
private def block_2 : List Mode := [
  (-6,0),(-6,1),(-5,0),(-2,0)
]
private def block_3 : List Mode := [
  (-1,-1),(-1,0),(-1,1),(0,-1)
]
private def block_4 : List Mode := [
  (0,1),(1,-1),(1,0),(1,1)
]
private def block_5 : List Mode := [
  (2,0),(5,0),(6,-1),(6,0)
]
private def block_6 : List Mode := [
  (6,1),(7,-1),(7,0),(7,1)
]
private def block_7 : List Mode := [
  (8,-1),(8,0),(8,1),(9,0)
]
private theorem support_blocks : support = block_0 ++ block_1 ++ block_2 ++ block_3 ++ block_4 ++ block_5 ++ block_6 ++ block_7 := by
  rw [support_exact]
  decide +kernel
private def eligible_0 : List (Mode × Pair) := [
  ((-9,0),(-45,0)),((-8,-1),(-28,-21)),((-8,0),(-80,800)),((-8,1),(36,-27)),((-7,-1),(48,36)),((-7,0),(0,-12600)),
  ((-7,1),(-64,48)),((-6,-1),(-20,-15)),((-6,0),(60,600)),((-6,1),(28,-21)),((-5,0),(25,0)),((-2,0),(20,0)),
  ((-1,-1),(0,0)),((-1,1),(0,0)),((-1,0),(20,-200)),((-1,1),(16,-12)),((-1,-1),(16,-12)),((0,-1),(-16,-12)),
  ((0,1),(-16,12)),((1,-1),(16,12)),((1,1),(16,12)),((1,0),(20,200)),((1,1),(0,0)),((1,-1),(0,0)),
  ((2,0),(20,0)),((5,0),(25,0)),((6,-1),(28,21)),((6,0),(60,-600)),((6,1),(-20,15)),((7,-1),(-64,-48)),
  ((7,0),(0,12600)),((7,1),(48,-36)),((8,-1),(36,27)),((8,0),(-80,-800)),((8,1),(-28,21)),((9,0),(-45,0))
]
private theorem eligible_exact_0 : eligible 0 = eligible_0 := by
  unfold eligible transformed
  rw [entries_exact]
  decide +kernel
private theorem block_sum_0_0 : psum (block_0.map fun n => fastRow 0 n eligible_0) = (0,-2384540) := by decide +kernel
private theorem block_sum_0_1 : psum (block_1.map fun n => fastRow 0 n eligible_0) = (0,-108823210) := by decide +kernel
private theorem block_sum_0_2 : psum (block_2.map fun n => fastRow 0 n eligible_0) = (0,-204026330) := by decide +kernel
private theorem block_sum_0_3 : psum (block_3.map fun n => fastRow 0 n eligible_0) = (0,135579120) := by decide +kernel
private theorem block_sum_0_4 : psum (block_4.map fun n => fastRow 0 n eligible_0) = (0,135579120) := by decide +kernel
private theorem block_sum_0_5 : psum (block_5.map fun n => fastRow 0 n eligible_0) = (0,-204026330) := by decide +kernel
private theorem block_sum_0_6 : psum (block_6.map fun n => fastRow 0 n eligible_0) = (0,-108823210) := by decide +kernel
private theorem block_sum_0_7 : psum (block_7.map fun n => fastRow 0 n eligible_0) = (0,-2384540) := by decide +kernel
private theorem total_0 : psum (support.map fun n => fastRow 0 n (eligible 0)) = (0,-359309920) := by
  rw [support_blocks,eligible_exact_0]
  simp only [List.map_append,psum_append,block_sum_0_0,block_sum_0_1,block_sum_0_2,block_sum_0_3,block_sum_0_4,block_sum_0_5,block_sum_0_6,block_sum_0_7]
  decide +kernel
private def eligible_1 : List (Mode × Pair) := [
  ((-27,36),(-45,0)),((-9,0),(-45,0)),((-27,-36),(-45,0)),((-22,29),(-28,-21)),((-8,-1),(-28,-21)),((-26,-35),(-28,-21)),
  ((-24,32),(-80,800)),((-8,0),(-80,800)),((-24,-32),(-80,800)),((-26,35),(36,-27)),((-8,1),(36,-27)),((-22,-29),(36,-27)),
  ((-19,25),(48,36)),((-7,-1),(48,36)),((-23,-31),(48,36)),((-21,28),(0,-12600)),((-7,0),(0,-12600)),((-21,-28),(0,-12600)),
  ((-23,31),(-64,48)),((-7,1),(-64,48)),((-19,-25),(-64,48)),((-16,21),(-20,-15)),((-6,-1),(-20,-15)),((-20,-27),(-20,-15)),
  ((-18,24),(60,600)),((-6,0),(60,600)),((-18,-24),(60,600)),((-20,27),(28,-21)),((-6,1),(28,-21)),((-16,-21),(28,-21)),
  ((-15,20),(25,0)),((-5,0),(25,0)),((-15,-20),(25,0)),((-6,8),(20,0)),((-2,0),(20,0)),((-6,-8),(20,0)),
  ((-1,1),(0,0)),((-1,-1),(0,0)),((-5,7),(0,0)),((-5,-7),(0,0)),((-3,4),(20,-200)),((-1,0),(20,-200)),
  ((-17,24),(20,-200)),((-3,-4),(20,-200)),((-17,-24),(20,-200)),((-5,7),(16,-12)),((-1,1),(16,-12)),((-1,-1),(16,-12)),
  ((-5,-7),(16,-12)),((2,-3),(-16,-12)),((0,-1),(-16,-12)),((12,-17),(-16,-12)),((-2,-3),(-16,-12)),((-12,-17),(-16,-12)),
  ((-2,3),(-16,12)),((0,1),(-16,12)),((-12,17),(-16,12)),((2,3),(-16,12)),((12,17),(-16,12)),((5,-7),(16,12)),
  ((1,-1),(16,12)),((1,1),(16,12)),((5,7),(16,12)),((3,-4),(20,200)),((1,0),(20,200)),((17,-24),(20,200)),
  ((3,4),(20,200)),((17,24),(20,200)),((1,-1),(0,0)),((1,1),(0,0)),((5,-7),(0,0)),((5,7),(0,0)),
  ((6,-8),(20,0)),((2,0),(20,0)),((6,8),(20,0)),((15,-20),(25,0)),((5,0),(25,0)),((15,20),(25,0)),
  ((20,-27),(28,21)),((6,-1),(28,21)),((16,21),(28,21)),((18,-24),(60,-600)),((6,0),(60,-600)),((18,24),(60,-600)),
  ((16,-21),(-20,15)),((6,1),(-20,15)),((20,27),(-20,15)),((23,-31),(-64,-48)),((7,-1),(-64,-48)),((19,25),(-64,-48)),
  ((21,-28),(0,12600)),((7,0),(0,12600)),((21,28),(0,12600)),((19,-25),(48,-36)),((7,1),(48,-36)),((23,31),(48,-36)),
  ((26,-35),(36,27)),((8,-1),(36,27)),((22,29),(36,27)),((24,-32),(-80,-800)),((8,0),(-80,-800)),((24,32),(-80,-800)),
  ((22,-29),(-28,21)),((8,1),(-28,21)),((26,35),(-28,21)),((27,-36),(-45,0)),((9,0),(-45,0)),((27,36),(-45,0))
]
private theorem eligible_exact_1 : eligible 1 = eligible_1 := by
  unfold eligible transformed
  rw [entries_exact]
  decide +kernel
private theorem block_sum_1_0 : psum (block_0.map fun n => fastRow 1 n eligible_1) = (485413440,-341009180) := by decide +kernel
private theorem block_sum_1_1 : psum (block_1.map fun n => fastRow 1 n eligible_1) = (906887680,-642472620) := by decide +kernel
private theorem block_sum_1_2 : psum (block_2.map fun n => fastRow 1 n eligible_1) = (-267739200,186826200) := by decide +kernel
private theorem block_sum_1_3 : psum (block_3.map fun n => fastRow 1 n eligible_1) = (-1296640000,868471440) := by decide +kernel
private theorem block_sum_1_4 : psum (block_4.map fun n => fastRow 1 n eligible_1) = (-1296640000,868471440) := by decide +kernel
private theorem block_sum_1_5 : psum (block_5.map fun n => fastRow 1 n eligible_1) = (-267739200,186826200) := by decide +kernel
private theorem block_sum_1_6 : psum (block_6.map fun n => fastRow 1 n eligible_1) = (906887680,-642472620) := by decide +kernel
private theorem block_sum_1_7 : psum (block_7.map fun n => fastRow 1 n eligible_1) = (485413440,-341009180) := by decide +kernel
private theorem total_1 : psum (support.map fun n => fastRow 1 n (eligible 1)) = (-344156160,143631680) := by
  rw [support_blocks,eligible_exact_1]
  simp only [List.map_append,psum_append,block_sum_1_0,block_sum_1_1,block_sum_1_2,block_sum_1_3,block_sum_1_4,block_sum_1_5,block_sum_1_6,block_sum_1_7]
  decide +kernel
private def eligible_2 : List (Mode × Pair) := [
  ((-153,216),(-45,0)),((-27,36),(-45,0)),((-9,0),(-45,0)),((-27,-36),(-45,0)),((-153,-216),(-45,0)),((-124,175),(-28,-21)),
  ((-22,29),(-28,-21)),((-8,-1),(-28,-21)),((-26,-35),(-28,-21)),((-148,-209),(-28,-21)),((-136,192),(-80,800)),((-24,32),(-80,800)),
  ((-8,0),(-80,800)),((-24,-32),(-80,800)),((-136,-192),(-80,800)),((-148,209),(36,-27)),((-26,35),(36,-27)),((-8,1),(36,-27)),
  ((-22,-29),(36,-27)),((-124,-175),(36,-27)),((-107,151),(48,36)),((-19,25),(48,36)),((-7,-1),(48,36)),((-23,-31),(48,36)),
  ((-131,-185),(48,36)),((-119,168),(0,-12600)),((-21,28),(0,-12600)),((-7,0),(0,-12600)),((-21,-28),(0,-12600)),((-119,-168),(0,-12600)),
  ((-131,185),(-64,48)),((-23,31),(-64,48)),((-7,1),(-64,48)),((-19,-25),(-64,48)),((-107,-151),(-64,48)),((-90,127),(-20,-15)),
  ((-16,21),(-20,-15)),((-6,-1),(-20,-15)),((-20,-27),(-20,-15)),((-114,-161),(-20,-15)),((-102,144),(60,600)),((-18,24),(60,600)),
  ((-6,0),(60,600)),((-18,-24),(60,600)),((-102,-144),(60,600)),((-114,161),(28,-21)),((-20,27),(28,-21)),((-6,1),(28,-21)),
  ((-16,-21),(28,-21)),((-90,-127),(28,-21)),((-85,120),(25,0)),((-15,20),(25,0)),((-5,0),(25,0)),((-15,-20),(25,0)),
  ((-85,-120),(25,0)),((-34,48),(20,0)),((-6,8),(20,0)),((-2,0),(20,0)),((-6,-8),(20,0)),((-34,-48),(20,0)),
  ((-5,7),(0,0)),((-1,1),(0,0)),((-29,41),(0,0)),((-1,-1),(0,0)),((-5,-7),(0,0)),((-29,-41),(0,0)),
  ((-17,24),(20,-200)),((-3,4),(20,-200)),((-99,140),(20,-200)),((-1,0),(20,-200)),((-3,-4),(20,-200)),((-17,-24),(20,-200)),
  ((-99,-140),(20,-200)),((-29,41),(16,-12)),((-5,7),(16,-12)),((-1,1),(16,-12)),((-1,-1),(16,-12)),((-5,-7),(16,-12)),
  ((-29,-41),(16,-12)),((12,-17),(-16,-12)),((2,-3),(-16,-12)),((70,-99),(-16,-12)),((0,-1),(-16,-12)),((-2,-3),(-16,-12)),
  ((-12,-17),(-16,-12)),((-70,-99),(-16,-12)),((-12,17),(-16,12)),((-2,3),(-16,12)),((-70,99),(-16,12)),((0,1),(-16,12)),
  ((2,3),(-16,12)),((12,17),(-16,12)),((70,99),(-16,12)),((29,-41),(16,12)),((5,-7),(16,12)),((1,-1),(16,12)),
  ((1,1),(16,12)),((5,7),(16,12)),((29,41),(16,12)),((17,-24),(20,200)),((3,-4),(20,200)),((99,-140),(20,200)),
  ((1,0),(20,200)),((3,4),(20,200)),((17,24),(20,200)),((99,140),(20,200)),((5,-7),(0,0)),((1,-1),(0,0)),
  ((29,-41),(0,0)),((1,1),(0,0)),((5,7),(0,0)),((29,41),(0,0)),((34,-48),(20,0)),((6,-8),(20,0)),
  ((2,0),(20,0)),((6,8),(20,0)),((34,48),(20,0)),((85,-120),(25,0)),((15,-20),(25,0)),((5,0),(25,0)),
  ((15,20),(25,0)),((85,120),(25,0)),((114,-161),(28,21)),((20,-27),(28,21)),((6,-1),(28,21)),((16,21),(28,21)),
  ((90,127),(28,21)),((102,-144),(60,-600)),((18,-24),(60,-600)),((6,0),(60,-600)),((18,24),(60,-600)),((102,144),(60,-600)),
  ((90,-127),(-20,15)),((16,-21),(-20,15)),((6,1),(-20,15)),((20,27),(-20,15)),((114,161),(-20,15)),((131,-185),(-64,-48)),
  ((23,-31),(-64,-48)),((7,-1),(-64,-48)),((19,25),(-64,-48)),((107,151),(-64,-48)),((119,-168),(0,12600)),((21,-28),(0,12600)),
  ((7,0),(0,12600)),((21,28),(0,12600)),((119,168),(0,12600)),((107,-151),(48,-36)),((19,-25),(48,-36)),((7,1),(48,-36)),
  ((23,31),(48,-36)),((131,185),(48,-36)),((148,-209),(36,27)),((26,-35),(36,27)),((8,-1),(36,27)),((22,29),(36,27)),
  ((124,175),(36,27)),((136,-192),(-80,-800)),((24,-32),(-80,-800)),((8,0),(-80,-800)),((24,32),(-80,-800)),((136,192),(-80,-800)),
  ((124,-175),(-28,21)),((22,-29),(-28,21)),((8,1),(-28,21)),((26,35),(-28,21)),((148,209),(-28,21)),((153,-216),(-45,0)),
  ((27,-36),(-45,0)),((9,0),(-45,0)),((27,36),(-45,0)),((153,216),(-45,0))
]
private theorem eligible_exact_2 : eligible 2 = eligible_2 := by
  unfold eligible transformed
  rw [entries_exact]
  decide +kernel
private theorem block_sum_2_0 : psum (block_0.map fun n => fastRow 2 n eligible_2) = (0,0) := by decide +kernel
private theorem block_sum_2_1 : psum (block_1.map fun n => fastRow 2 n eligible_2) = (0,0) := by decide +kernel
private theorem block_sum_2_2 : psum (block_2.map fun n => fastRow 2 n eligible_2) = (0,0) := by decide +kernel
private theorem block_sum_2_3 : psum (block_3.map fun n => fastRow 2 n eligible_2) = (-5970816000,4219756000) := by decide +kernel
private theorem block_sum_2_4 : psum (block_4.map fun n => fastRow 2 n eligible_2) = (-5970816000,4219756000) := by decide +kernel
private theorem block_sum_2_5 : psum (block_5.map fun n => fastRow 2 n eligible_2) = (0,0) := by decide +kernel
private theorem block_sum_2_6 : psum (block_6.map fun n => fastRow 2 n eligible_2) = (0,0) := by decide +kernel
private theorem block_sum_2_7 : psum (block_7.map fun n => fastRow 2 n eligible_2) = (0,0) := by decide +kernel
private theorem total_2 : psum (support.map fun n => fastRow 2 n (eligible 2)) = (-11941632000,8439512000) := by
  rw [support_blocks,eligible_exact_2]
  simp only [List.map_append,psum_append,block_sum_2_0,block_sum_2_1,block_sum_2_2,block_sum_2_3,block_sum_2_4,block_sum_2_5,block_sum_2_6,block_sum_2_7]
  decide +kernel
private def eligible_3 : List (Mode × Pair) := [
  ((-891,1260),(-45,0)),((-153,216),(-45,0)),((-27,36),(-45,0)),((-9,0),(-45,0)),((-27,-36),(-45,0)),((-153,-216),(-45,0)),
  ((-891,-1260),(-45,0)),((-722,1021),(-28,-21)),((-124,175),(-28,-21)),((-22,29),(-28,-21)),((-8,-1),(-28,-21)),((-26,-35),(-28,-21)),
  ((-148,-209),(-28,-21)),((-862,-1219),(-28,-21)),((-792,1120),(-80,800)),((-136,192),(-80,800)),((-24,32),(-80,800)),((-8,0),(-80,800)),
  ((-24,-32),(-80,800)),((-136,-192),(-80,800)),((-792,-1120),(-80,800)),((-862,1219),(36,-27)),((-148,209),(36,-27)),((-26,35),(36,-27)),
  ((-8,1),(36,-27)),((-22,-29),(36,-27)),((-124,-175),(36,-27)),((-722,-1021),(36,-27)),((-623,881),(48,36)),((-107,151),(48,36)),
  ((-19,25),(48,36)),((-7,-1),(48,36)),((-23,-31),(48,36)),((-131,-185),(48,36)),((-763,-1079),(48,36)),((-693,980),(0,-12600)),
  ((-119,168),(0,-12600)),((-21,28),(0,-12600)),((-7,0),(0,-12600)),((-21,-28),(0,-12600)),((-119,-168),(0,-12600)),((-693,-980),(0,-12600)),
  ((-763,1079),(-64,48)),((-131,185),(-64,48)),((-23,31),(-64,48)),((-7,1),(-64,48)),((-19,-25),(-64,48)),((-107,-151),(-64,48)),
  ((-623,-881),(-64,48)),((-524,741),(-20,-15)),((-90,127),(-20,-15)),((-16,21),(-20,-15)),((-6,-1),(-20,-15)),((-20,-27),(-20,-15)),
  ((-114,-161),(-20,-15)),((-664,-939),(-20,-15)),((-594,840),(60,600)),((-102,144),(60,600)),((-18,24),(60,600)),((-6,0),(60,600)),
  ((-18,-24),(60,600)),((-102,-144),(60,600)),((-594,-840),(60,600)),((-664,939),(28,-21)),((-114,161),(28,-21)),((-20,27),(28,-21)),
  ((-6,1),(28,-21)),((-16,-21),(28,-21)),((-90,-127),(28,-21)),((-524,-741),(28,-21)),((-495,700),(25,0)),((-85,120),(25,0)),
  ((-15,20),(25,0)),((-5,0),(25,0)),((-15,-20),(25,0)),((-85,-120),(25,0)),((-495,-700),(25,0)),((-198,280),(20,0)),
  ((-34,48),(20,0)),((-6,8),(20,0)),((-2,0),(20,0)),((-6,-8),(20,0)),((-34,-48),(20,0)),((-198,-280),(20,0)),
  ((-29,41),(0,0)),((-5,7),(0,0)),((-169,239),(0,0)),((-1,1),(0,0)),((-1,-1),(0,0)),((-5,-7),(0,0)),
  ((-29,-41),(0,0)),((-169,-239),(0,0)),((-99,140),(20,-200)),((-17,24),(20,-200)),((-577,816),(20,-200)),((-3,4),(20,-200)),
  ((-1,0),(20,-200)),((-3,-4),(20,-200)),((-17,-24),(20,-200)),((-99,-140),(20,-200)),((-169,239),(16,-12)),((-29,41),(16,-12)),
  ((-5,7),(16,-12)),((-1,1),(16,-12)),((-1,-1),(16,-12)),((-5,-7),(16,-12)),((-29,-41),(16,-12)),((70,-99),(-16,-12)),
  ((12,-17),(-16,-12)),((408,-577),(-16,-12)),((2,-3),(-16,-12)),((0,-1),(-16,-12)),((-2,-3),(-16,-12)),((-12,-17),(-16,-12)),
  ((-70,-99),(-16,-12)),((-70,99),(-16,12)),((-12,17),(-16,12)),((-408,577),(-16,12)),((-2,3),(-16,12)),((0,1),(-16,12)),
  ((2,3),(-16,12)),((12,17),(-16,12)),((70,99),(-16,12)),((169,-239),(16,12)),((29,-41),(16,12)),((5,-7),(16,12)),
  ((1,-1),(16,12)),((1,1),(16,12)),((5,7),(16,12)),((29,41),(16,12)),((99,-140),(20,200)),((17,-24),(20,200)),
  ((577,-816),(20,200)),((3,-4),(20,200)),((1,0),(20,200)),((3,4),(20,200)),((17,24),(20,200)),((99,140),(20,200)),
  ((29,-41),(0,0)),((5,-7),(0,0)),((169,-239),(0,0)),((1,-1),(0,0)),((1,1),(0,0)),((5,7),(0,0)),
  ((29,41),(0,0)),((169,239),(0,0)),((198,-280),(20,0)),((34,-48),(20,0)),((6,-8),(20,0)),((2,0),(20,0)),
  ((6,8),(20,0)),((34,48),(20,0)),((198,280),(20,0)),((495,-700),(25,0)),((85,-120),(25,0)),((15,-20),(25,0)),
  ((5,0),(25,0)),((15,20),(25,0)),((85,120),(25,0)),((495,700),(25,0)),((664,-939),(28,21)),((114,-161),(28,21)),
  ((20,-27),(28,21)),((6,-1),(28,21)),((16,21),(28,21)),((90,127),(28,21)),((524,741),(28,21)),((594,-840),(60,-600)),
  ((102,-144),(60,-600)),((18,-24),(60,-600)),((6,0),(60,-600)),((18,24),(60,-600)),((102,144),(60,-600)),((594,840),(60,-600)),
  ((524,-741),(-20,15)),((90,-127),(-20,15)),((16,-21),(-20,15)),((6,1),(-20,15)),((20,27),(-20,15)),((114,161),(-20,15)),
  ((664,939),(-20,15)),((763,-1079),(-64,-48)),((131,-185),(-64,-48)),((23,-31),(-64,-48)),((7,-1),(-64,-48)),((19,25),(-64,-48)),
  ((107,151),(-64,-48)),((623,881),(-64,-48)),((693,-980),(0,12600)),((119,-168),(0,12600)),((21,-28),(0,12600)),((7,0),(0,12600)),
  ((21,28),(0,12600)),((119,168),(0,12600)),((693,980),(0,12600)),((623,-881),(48,-36)),((107,-151),(48,-36)),((19,-25),(48,-36)),
  ((7,1),(48,-36)),((23,31),(48,-36)),((131,185),(48,-36)),((763,1079),(48,-36)),((862,-1219),(36,27)),((148,-209),(36,27)),
  ((26,-35),(36,27)),((8,-1),(36,27)),((22,29),(36,27)),((124,175),(36,27)),((722,1021),(36,27)),((792,-1120),(-80,-800)),
  ((136,-192),(-80,-800)),((24,-32),(-80,-800)),((8,0),(-80,-800)),((24,32),(-80,-800)),((136,192),(-80,-800)),((792,1120),(-80,-800)),
  ((722,-1021),(-28,21)),((124,-175),(-28,21)),((22,-29),(-28,21)),((8,1),(-28,21)),((26,35),(-28,21)),((148,209),(-28,21)),
  ((862,1219),(-28,21)),((891,-1260),(-45,0)),((153,-216),(-45,0)),((27,-36),(-45,0)),((9,0),(-45,0)),((27,36),(-45,0)),
  ((153,216),(-45,0)),((891,1260),(-45,0))
]
private theorem eligible_exact_3 : eligible 3 = eligible_3 := by
  unfold eligible transformed
  rw [entries_exact]
  decide +kernel
private theorem block_sum_3_0 : psum (block_0.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_1 : psum (block_1.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_2 : psum (block_2.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_3 : psum (block_3.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_4 : psum (block_4.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_5 : psum (block_5.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_6 : psum (block_6.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem block_sum_3_7 : psum (block_7.map fun n => fastRow 3 n eligible_3) = (0,0) := by decide +kernel
private theorem total_3 : psum (support.map fun n => fastRow 3 n (eligible 3)) = (0,0) := by
  rw [support_blocks,eligible_exact_3]
  simp only [List.map_append,psum_append,block_sum_3_0,block_sum_3_1,block_sum_3_2,block_sum_3_3,block_sum_3_4,block_sum_3_5,block_sum_3_6,block_sum_3_7]
  decide +kernel
private def eligible_4 : List (Mode × Pair) := [
  ((-5193,7344),(-45,0)),((-891,1260),(-45,0)),((-153,216),(-45,0)),((-27,36),(-45,0)),((-9,0),(-45,0)),((-27,-36),(-45,0)),
  ((-153,-216),(-45,0)),((-4208,5951),(-28,-21)),((-722,1021),(-28,-21)),((-124,175),(-28,-21)),((-22,29),(-28,-21)),((-8,-1),(-28,-21)),
  ((-26,-35),(-28,-21)),((-148,-209),(-28,-21)),((-4616,6528),(-80,800)),((-792,1120),(-80,800)),((-136,192),(-80,800)),((-24,32),(-80,800)),
  ((-8,0),(-80,800)),((-24,-32),(-80,800)),((-136,-192),(-80,800)),((-5024,7105),(36,-27)),((-862,1219),(36,-27)),((-148,209),(36,-27)),
  ((-26,35),(36,-27)),((-8,1),(36,-27)),((-22,-29),(36,-27)),((-124,-175),(36,-27)),((-3631,5135),(48,36)),((-623,881),(48,36)),
  ((-107,151),(48,36)),((-19,25),(48,36)),((-7,-1),(48,36)),((-23,-31),(48,36)),((-131,-185),(48,36)),((-4039,5712),(0,-12600)),
  ((-693,980),(0,-12600)),((-119,168),(0,-12600)),((-21,28),(0,-12600)),((-7,0),(0,-12600)),((-21,-28),(0,-12600)),((-119,-168),(0,-12600)),
  ((-4447,6289),(-64,48)),((-763,1079),(-64,48)),((-131,185),(-64,48)),((-23,31),(-64,48)),((-7,1),(-64,48)),((-19,-25),(-64,48)),
  ((-107,-151),(-64,48)),((-3054,4319),(-20,-15)),((-524,741),(-20,-15)),((-90,127),(-20,-15)),((-16,21),(-20,-15)),((-6,-1),(-20,-15)),
  ((-20,-27),(-20,-15)),((-114,-161),(-20,-15)),((-3462,4896),(60,600)),((-594,840),(60,600)),((-102,144),(60,600)),((-18,24),(60,600)),
  ((-6,0),(60,600)),((-18,-24),(60,600)),((-102,-144),(60,600)),((-3870,5473),(28,-21)),((-664,939),(28,-21)),((-114,161),(28,-21)),
  ((-20,27),(28,-21)),((-6,1),(28,-21)),((-16,-21),(28,-21)),((-90,-127),(28,-21)),((-2885,4080),(25,0)),((-495,700),(25,0)),
  ((-85,120),(25,0)),((-15,20),(25,0)),((-5,0),(25,0)),((-15,-20),(25,0)),((-85,-120),(25,0)),((-1154,1632),(20,0)),
  ((-198,280),(20,0)),((-34,48),(20,0)),((-6,8),(20,0)),((-2,0),(20,0)),((-6,-8),(20,0)),((-34,-48),(20,0)),
  ((-169,239),(0,0)),((-29,41),(0,0)),((-985,1393),(0,0)),((-5,7),(0,0)),((-1,1),(0,0)),((-1,-1),(0,0)),
  ((-5,-7),(0,0)),((-29,-41),(0,0)),((-577,816),(20,-200)),((-99,140),(20,-200)),((-3363,4756),(20,-200)),((-17,24),(20,-200)),
  ((-3,4),(20,-200)),((-1,0),(20,-200)),((-3,-4),(20,-200)),((-17,-24),(20,-200)),((-985,1393),(16,-12)),((-169,239),(16,-12)),
  ((-29,41),(16,-12)),((-5,7),(16,-12)),((-1,1),(16,-12)),((-1,-1),(16,-12)),((-5,-7),(16,-12)),((408,-577),(-16,-12)),
  ((70,-99),(-16,-12)),((2378,-3363),(-16,-12)),((12,-17),(-16,-12)),((2,-3),(-16,-12)),((0,-1),(-16,-12)),((-2,-3),(-16,-12)),
  ((-12,-17),(-16,-12)),((-408,577),(-16,12)),((-70,99),(-16,12)),((-2378,3363),(-16,12)),((-12,17),(-16,12)),((-2,3),(-16,12)),
  ((0,1),(-16,12)),((2,3),(-16,12)),((12,17),(-16,12)),((985,-1393),(16,12)),((169,-239),(16,12)),((29,-41),(16,12)),
  ((5,-7),(16,12)),((1,-1),(16,12)),((1,1),(16,12)),((5,7),(16,12)),((577,-816),(20,200)),((99,-140),(20,200)),
  ((3363,-4756),(20,200)),((17,-24),(20,200)),((3,-4),(20,200)),((1,0),(20,200)),((3,4),(20,200)),((17,24),(20,200)),
  ((169,-239),(0,0)),((29,-41),(0,0)),((985,-1393),(0,0)),((5,-7),(0,0)),((1,-1),(0,0)),((1,1),(0,0)),
  ((5,7),(0,0)),((29,41),(0,0)),((1154,-1632),(20,0)),((198,-280),(20,0)),((34,-48),(20,0)),((6,-8),(20,0)),
  ((2,0),(20,0)),((6,8),(20,0)),((34,48),(20,0)),((2885,-4080),(25,0)),((495,-700),(25,0)),((85,-120),(25,0)),
  ((15,-20),(25,0)),((5,0),(25,0)),((15,20),(25,0)),((85,120),(25,0)),((3870,-5473),(28,21)),((664,-939),(28,21)),
  ((114,-161),(28,21)),((20,-27),(28,21)),((6,-1),(28,21)),((16,21),(28,21)),((90,127),(28,21)),((3462,-4896),(60,-600)),
  ((594,-840),(60,-600)),((102,-144),(60,-600)),((18,-24),(60,-600)),((6,0),(60,-600)),((18,24),(60,-600)),((102,144),(60,-600)),
  ((3054,-4319),(-20,15)),((524,-741),(-20,15)),((90,-127),(-20,15)),((16,-21),(-20,15)),((6,1),(-20,15)),((20,27),(-20,15)),
  ((114,161),(-20,15)),((4447,-6289),(-64,-48)),((763,-1079),(-64,-48)),((131,-185),(-64,-48)),((23,-31),(-64,-48)),((7,-1),(-64,-48)),
  ((19,25),(-64,-48)),((107,151),(-64,-48)),((4039,-5712),(0,12600)),((693,-980),(0,12600)),((119,-168),(0,12600)),((21,-28),(0,12600)),
  ((7,0),(0,12600)),((21,28),(0,12600)),((119,168),(0,12600)),((3631,-5135),(48,-36)),((623,-881),(48,-36)),((107,-151),(48,-36)),
  ((19,-25),(48,-36)),((7,1),(48,-36)),((23,31),(48,-36)),((131,185),(48,-36)),((5024,-7105),(36,27)),((862,-1219),(36,27)),
  ((148,-209),(36,27)),((26,-35),(36,27)),((8,-1),(36,27)),((22,29),(36,27)),((124,175),(36,27)),((4616,-6528),(-80,-800)),
  ((792,-1120),(-80,-800)),((136,-192),(-80,-800)),((24,-32),(-80,-800)),((8,0),(-80,-800)),((24,32),(-80,-800)),((136,192),(-80,-800)),
  ((4208,-5951),(-28,21)),((722,-1021),(-28,21)),((124,-175),(-28,21)),((22,-29),(-28,21)),((8,1),(-28,21)),((26,35),(-28,21)),
  ((148,209),(-28,21)),((5193,-7344),(-45,0)),((891,-1260),(-45,0)),((153,-216),(-45,0)),((27,-36),(-45,0)),((9,0),(-45,0)),
  ((27,36),(-45,0)),((153,216),(-45,0))
]
private theorem eligible_exact_4 : eligible 4 = eligible_4 := by
  unfold eligible transformed
  rw [entries_exact]
  decide +kernel
private theorem block_sum_4_0 : psum (block_0.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_1 : psum (block_1.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_2 : psum (block_2.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_3 : psum (block_3.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_4 : psum (block_4.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_5 : psum (block_5.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_6 : psum (block_6.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem block_sum_4_7 : psum (block_7.map fun n => fastRow 4 n eligible_4) = (0,0) := by decide +kernel
private theorem total_4 : psum (support.map fun n => fastRow 4 n (eligible 4)) = (0,0) := by
  rw [support_blocks,eligible_exact_4]
  simp only [List.map_append,psum_append,block_sum_4_0,block_sum_4_1,block_sum_4_2,block_sum_4_3,block_sum_4_4,block_sum_4_5,block_sum_4_6,block_sum_4_7]
  decide +kernel

private theorem sums_fast_exact :
    (List.range 5).map (fun d => psum (support.map fun n => fastRow d n (eligible d))) = expected := by
  have h : List.range 5 = [0,1,2,3,4] := by decide
  rw [h]
  simp only [List.map_cons,List.map_nil,total_0,total_1,total_2,total_3,total_4]
  rfl

theorem finite_native_sum : sums = expected := by
  exact sums_fast.trans sums_fast_exact

theorem final_integer_sign :
    (expected.foldl add (0,0)) = (-12285788160,8223833760)
    ∧ (2:Nat)*51398961^2 < (512*149973)^2 := by decide

#print axioms finite_native_sum
#print axioms final_integer_sign
end Bgs.EdgeMixedVariance
