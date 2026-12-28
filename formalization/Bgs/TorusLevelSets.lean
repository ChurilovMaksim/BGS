import Std
/-
  Finite torus level-set/orbit certificate at p=199.

  This module formalizes only finite combinatorics for
    Q(a,b)=a^2-ab-b^2 mod p
  and the cyclic action of A^T=[[2,1],[1,1]]. The analytic Weil
  intertwining relation that motivates the orbit interpretation is not proved
  here. The finite certificates combine kernel-checked arithmetic
  with structural proofs of the level-set bijection and orbit partition.
-/

namespace Bgs.TorusLevelSets

def p : Nat := 199
def K : Nat := 11

def Q (a b : Nat) : Nat :=
  (a * a + (p - 1) * a * b + (p - 1) * b * b) % p

def vectors : List (Nat × Nat) :=
  ((List.range p).flatMap fun a => (List.range p).map fun b => (a, b)).filter
    fun x => !(x.1 == 0 && x.2 == 0)

def level (q : Nat) : List (Nat × Nat) :=
  vectors.filter fun x => Q x.1 x.2 == q

def step (x : Nat × Nat) : Nat × Nat :=
  ((2 * x.1 + x.2) % p, (x.1 + x.2) % p)

def iter (n : Nat) (x : Nat × Nat) : Nat × Nat :=
  match n with
  | 0 => x
  | n + 1 => iter n (step x)

def orbitMin (x : Nat × Nat) : Nat × Nat :=
  let rec go : Nat → Nat × Nat → Nat × Nat → Nat × Nat
    | 0, _, best => best
    | n + 1, cur, best =>
      let nxt := step cur
      let better :=
        if nxt.1 < best.1 || (nxt.1 == best.1 && nxt.2 < best.2)
        then nxt else best
      go n nxt better
  go K x x

def dedup (l : List (Nat × Nat)) : List (Nat × Nat) :=
  l.foldl (fun acc x => if acc.contains x then acc else x :: acc) []

def orbitsInLevel (q : Nat) : Nat :=
  (dedup ((level q).map orbitMin)).length

def orderCheck : Bool :=
  (iter K (1, 0) == (1, 0) && iter K (0, 1) == (0, 1)) &&
  ((List.range (K - 1)).all fun j => !(iter (j + 1) (1, 0) == (1, 0)))


theorem action_generator_exact_order : orderCheck = true := by
  decide +kernel

def nonzeroLevelsUniform : Bool :=
  (List.range (p - 1)).all fun i => (level (i + 1)).length == p - 1

theorem zero_cone_cardinality : (level 0).length = 2 * p - 2 := by
  decide +kernel

def nonzeroOrbitCountUniform : Bool :=
  (List.range (p - 1)).all fun i => orbitsInLevel (i + 1) == (p - 1) / K

theorem global_count_identity :
    (p - 1) * ((p - 1) / K) + (2 * p - 2) / K = (p * p - 1) / K := by
  decide

def freeAction : Bool :=
  (List.range (p - 1)).all fun i =>
    (level (i + 1)).all fun x =>
      (List.range (K - 1)).all fun j => !(iter (j + 1) x == x)

private def form (r : Nat) (x : Nat × Nat) : Nat := (x.1+r*x.2)%p

private theorem form61_step (x : Nat × Nat) :
    form 61 (step x) = (63*form 61 x)%p := by
  obtain ⟨a,b⟩ := x
  unfold form step p
  dsimp only
  omega

private theorem form137_step (x : Nat × Nat) :
    form 137 (step x) = (139*form 137 x)%p := by
  obtain ⟨a,b⟩ := x
  unfold form step p
  dsimp only
  omega

private theorem forms_zero (a b : Nat) (ha : a < p) (hb : b < p)
    (h1 : form 61 (a,b) = 0) (h2 : form 137 (a,b) = 0) :
    a = 0 ∧ b = 0 := by
  unfold form p at *
  dsimp only at *
  omega

private theorem scalar_63_1 (z : Nat) (hz : z < p)
    (he : (63^1*z)%p = z) : z = 0 := by
  have hc : 63^1%p = 63 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_2 (z : Nat) (hz : z < p)
    (he : (63^2*z)%p = z) : z = 0 := by
  have hc : 63^2%p = 188 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_3 (z : Nat) (hz : z < p)
    (he : (63^3*z)%p = z) : z = 0 := by
  have hc : 63^3%p = 103 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_4 (z : Nat) (hz : z < p)
    (he : (63^4*z)%p = z) : z = 0 := by
  have hc : 63^4%p = 121 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_5 (z : Nat) (hz : z < p)
    (he : (63^5*z)%p = z) : z = 0 := by
  have hc : 63^5%p = 61 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_6 (z : Nat) (hz : z < p)
    (he : (63^6*z)%p = z) : z = 0 := by
  have hc : 63^6%p = 62 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_7 (z : Nat) (hz : z < p)
    (he : (63^7*z)%p = z) : z = 0 := by
  have hc : 63^7%p = 125 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_8 (z : Nat) (hz : z < p)
    (he : (63^8*z)%p = z) : z = 0 := by
  have hc : 63^8%p = 114 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_9 (z : Nat) (hz : z < p)
    (he : (63^9*z)%p = z) : z = 0 := by
  have hc : 63^9%p = 18 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_63_10 (z : Nat) (hz : z < p)
    (he : (63^10*z)%p = z) : z = 0 := by
  have hc : 63^10%p = 139 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_1 (z : Nat) (hz : z < p)
    (he : (139^1*z)%p = z) : z = 0 := by
  have hc : 139^1%p = 139 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_2 (z : Nat) (hz : z < p)
    (he : (139^2*z)%p = z) : z = 0 := by
  have hc : 139^2%p = 18 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_3 (z : Nat) (hz : z < p)
    (he : (139^3*z)%p = z) : z = 0 := by
  have hc : 139^3%p = 114 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_4 (z : Nat) (hz : z < p)
    (he : (139^4*z)%p = z) : z = 0 := by
  have hc : 139^4%p = 125 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_5 (z : Nat) (hz : z < p)
    (he : (139^5*z)%p = z) : z = 0 := by
  have hc : 139^5%p = 62 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_6 (z : Nat) (hz : z < p)
    (he : (139^6*z)%p = z) : z = 0 := by
  have hc : 139^6%p = 61 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_7 (z : Nat) (hz : z < p)
    (he : (139^7*z)%p = z) : z = 0 := by
  have hc : 139^7%p = 121 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_8 (z : Nat) (hz : z < p)
    (he : (139^8*z)%p = z) : z = 0 := by
  have hc : 139^8%p = 103 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_9 (z : Nat) (hz : z < p)
    (he : (139^9*z)%p = z) : z = 0 := by
  have hc : 139^9%p = 188 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega

private theorem scalar_139_10 (z : Nat) (hz : z < p)
    (he : (139^10*z)%p = z) : z = 0 := by
  have hc : 139^10%p = 63 := by decide
  rw [← Nat.mod_mul_mod, hc] at he
  unfold p at *
  omega


private theorem form61_iter (n : Nat) (x : Nat × Nat) :
    form 61 (iter n x) = (63^n*form 61 x)%p := by
  induction n generalizing x with
  | zero => simp [iter,form]
  | succ n ih =>
    rw [iter,ih,form61_step,Nat.mul_mod_mod,Nat.pow_succ]
    rw [Nat.mul_assoc]

private theorem scalar_63 (j z : Nat) (hj0 : 0 < j) (hj : j < K)
    (hz : z < p) (he : (63^j*z)%p = z) : z = 0 := by
  unfold K at hj
  have h : j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 ∨ j = 8 ∨ j = 9 ∨ j = 10 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact scalar_63_1 z hz he
  · exact scalar_63_2 z hz he
  · exact scalar_63_3 z hz he
  · exact scalar_63_4 z hz he
  · exact scalar_63_5 z hz he
  · exact scalar_63_6 z hz he
  · exact scalar_63_7 z hz he
  · exact scalar_63_8 z hz he
  · exact scalar_63_9 z hz he
  · exact scalar_63_10 z hz he

private theorem form137_iter (n : Nat) (x : Nat × Nat) :
    form 137 (iter n x) = (139^n*form 137 x)%p := by
  induction n generalizing x with
  | zero => simp [iter,form]
  | succ n ih =>
    rw [iter,ih,form137_step,Nat.mul_mod_mod,Nat.pow_succ]
    rw [Nat.mul_assoc]

private theorem scalar_139 (j z : Nat) (hj0 : 0 < j) (hj : j < K)
    (hz : z < p) (he : (139^j*z)%p = z) : z = 0 := by
  unfold K at hj
  have h : j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 ∨ j = 8 ∨ j = 9 ∨ j = 10 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact scalar_139_1 z hz he
  · exact scalar_139_2 z hz he
  · exact scalar_139_3 z hz he
  · exact scalar_139_4 z hz he
  · exact scalar_139_5 z hz he
  · exact scalar_139_6 z hz he
  · exact scalar_139_7 z hz he
  · exact scalar_139_8 z hz he
  · exact scalar_139_9 z hz he
  · exact scalar_139_10 z hz he

private theorem form_lt (r : Nat) (x : Nat × Nat) : form r x < p :=
  Nat.mod_lt _ (by decide)

private theorem fixed_nonzero_impossible (j : Nat) (x : Nat × Nat)
    (hj0 : 0 < j) (hj : j < K)
    (h1 : x.1 < p) (h2 : x.2 < p) (hn : x ≠ (0,0)) :
    iter j x ≠ x := by
  intro he
  have h61 := form61_iter j x
  have h137 := form137_iter j x
  rw [he] at h61 h137
  have hz1 := scalar_63 j (form 61 x) hj0 hj (form_lt 61 x) h61.symm
  have hz2 := scalar_139 j (form 137 x) hj0 hj (form_lt 137 x) h137.symm
  obtain ⟨a,b⟩ := x
  obtain ⟨ha,hb⟩ := forms_zero a b h1 h2 hz1 hz2
  exact hn (Prod.ext ha hb)

private theorem vector_bounds (x : Nat × Nat) (hx : x ∈ vectors) :
    x.1 < p ∧ x.2 < p ∧ x ≠ (0,0) := by
  obtain ⟨hgrid,hnot⟩ := List.mem_filter.mp hx
  obtain ⟨a,ha,hrow⟩ := List.mem_flatMap.mp hgrid
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hrow
  refine ⟨List.mem_range.mp ha,List.mem_range.mp hb,?_⟩
  intro h
  have h1 : a=0 := congrArg Prod.fst h
  have h2 : b=0 := congrArg Prod.snd h
  simp [h1,h2] at hnot

theorem nonzero_level_action_free : freeAction = true := by
  unfold freeAction
  apply List.all_eq_true.mpr
  intro i _
  apply List.all_eq_true.mpr
  intro x hx
  have hv := (List.mem_filter.mp hx).1
  obtain ⟨ha,hb,hn⟩ := vector_bounds x hv
  apply List.all_eq_true.mpr
  intro j hj
  have hj' := List.mem_range.mp hj
  have h : j+1 < K := by unfold K at *; omega
  have he := fixed_nonzero_impossible (j+1) x (by omega) h ha hb hn
  simpa using he

private def linearMap (x : Nat × Nat) : Nat × Nat := (form 61 x, form 137 x)
private theorem linearMap_injective (x y : Nat × Nat)
    (hx1 : x.1 < p) (hx2 : x.2 < p) (hy1 : y.1 < p) (hy2 : y.2 < p)
    (h : linearMap x = linearMap y) : x=y := by
  obtain ⟨a,b⟩ := x
  obtain ⟨c,d⟩ := y
  have h1 := congrArg Prod.fst h
  have h2 := congrArg Prod.snd h
  unfold linearMap form p at *
  dsimp only at *
  apply Prod.ext <;> omega

private theorem factorQ (x : Nat × Nat) :
    Q x.1 x.2 = ((linearMap x).1*(linearMap x).2)%p := by
  obtain ⟨a,b⟩ := x
  unfold Q linearMap form p
  dsimp only
  rw [Nat.mod_mul_mod,Nat.mul_mod_mod]
  have h : (a+61*b)*(a+137*b) =
      199*(41*b*b)+(a*a+198*a*b+198*b*b) := by grind
  rw [h,Nat.mul_add_mod]

private theorem grid_nodup :
    ((List.range p).flatMap fun a => (List.range p).map fun b => (a,b)).Nodup := by
  rw [List.nodup_iff_pairwise_ne,List.pairwise_flatMap]
  refine ⟨?_,?_⟩
  · intro a _
    rw [List.pairwise_map]
    apply List.Pairwise.imp _ List.nodup_range
    intro x y h he
    exact h (congrArg Prod.snd he)
  · apply List.Pairwise.imp _ List.nodup_range
    intro a b hab x hx y hy he
    obtain ⟨c,_,rfl⟩ := List.mem_map.mp hx
    obtain ⟨d,_,rfl⟩ := List.mem_map.mp hy
    exact hab (congrArg Prod.fst he)

private theorem vectors_nodup : vectors.Nodup := grid_nodup.filter _

private theorem vectors_of_bounds (x : Nat × Nat) (h1 : x.1 < p)
    (h2 : x.2 < p) (hn : x ≠ (0,0)) : x ∈ vectors := by
  obtain ⟨a,b⟩ := x
  apply List.mem_filter.mpr
  refine ⟨List.mem_flatMap.mpr ⟨a,List.mem_range.mpr h1,
    List.mem_map.mpr ⟨b,List.mem_range.mpr h2,rfl⟩⟩,?_⟩
  by_cases ha : a=0
  · by_cases hb : b=0
    · exact False.elim (hn (Prod.ext ha hb))
    · simp [ha,hb]
  · simp [ha]

private theorem linearMap_image (x : Nat × Nat) (hx : x ∈ vectors) :
    linearMap x ∈ vectors := by
  obtain ⟨h1,h2,hn⟩ := vector_bounds x hx
  apply vectors_of_bounds _ (form_lt 61 x) (form_lt 137 x)
  intro he
  have h0 : linearMap (0,0) = (0,0) := by decide
  exact hn (linearMap_injective x (0,0) h1 h2 (by decide) (by decide) (he.trans h0.symm))

private theorem linearMap_nodup : (vectors.map linearMap).Nodup := by
  rw [List.nodup_iff_pairwise_ne,List.pairwise_map]
  apply List.Pairwise.imp_of_mem _ vectors_nodup
  intro x y hx hy hn he
  obtain ⟨hx1,hx2,_⟩ := vector_bounds x hx
  obtain ⟨hy1,hy2,_⟩ := vector_bounds y hy
  exact hn (linearMap_injective x y hx1 hx2 hy1 hy2 he)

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

private theorem linearMap_perm : List.Perm (vectors.map linearMap) vectors := by
  apply perm_of_nodup_subset_length linearMap_nodup vectors_nodup _ (List.length_map _)
  intro x hx
  obtain ⟨y,hy,rfl⟩ := List.mem_map.mp hx
  exact linearMap_image y hy

private def prodLevel (q : Nat) : List (Nat × Nat) :=
  vectors.filter fun x => (x.1*x.2)%p == q

private theorem level_reduction (q : Nat) : (level q).length = (prodLevel q).length := by
  have h := (linearMap_perm.filter (fun x => (x.1*x.2)%p == q)).length_eq
  rw [List.filter_map,List.length_map] at h
  simp only [Function.comp_def, ← factorQ] at h
  exact h

private def inverse (a : Nat) : Nat := (a^(p-2))%p
private def checkInverse : Bool :=
  (List.range (p-1)).all fun i => (((i+1)*inverse (i+1))%p == 1)
private theorem inverse_guard : checkInverse = true := by decide +kernel
private theorem inverse_correct (a : Nat) (ha0 : 0 < a) (ha : a < p) :
    (a*inverse a)%p = 1 := by
  have hm : a-1 ∈ List.range (p-1) := List.mem_range.mpr (by omega)
  have h := List.all_eq_true.mp inverse_guard (a-1) hm
  have he : a-1+1 = a := by omega
  rw [he] at h
  exact beq_iff_eq.mp h

private theorem unique_product (a b q : Nat) (ha0 : 0 < a) (ha : a < p)
    (hb : b < p) (hq : q < p) : (a*b)%p = q ↔ b = (inverse a*q)%p := by
  have h := inverse_correct a ha0 ha
  constructor
  · intro he
    calc
      b = b%p := (Nat.mod_eq_of_lt hb).symm
      _ = (((a*inverse a)%p)*b)%p := by rw [h,Nat.one_mul]
      _ = (inverse a*((a*b)%p))%p := by
        rw [Nat.mod_mul_mod,Nat.mul_mod_mod]
        ac_rfl
      _ = _ := by rw [he]
  · intro he
    rw [he,Nat.mul_mod_mod,← Nat.mul_assoc,← Nat.mod_mul_mod,h,Nat.one_mul,Nat.mod_eq_of_lt hq]

private def productRowCount (a q : Nat) : Nat :=
  ((List.range p).filter fun b => (a*b)%p == q).length

private theorem drop_nonzero_guard (q : Nat) (hq : q ≠ 0) (x : Nat × Nat) :
    (((x.1*x.2)%p == q) && !(x.1==0 && x.2==0)) = ((x.1*x.2)%p == q) := by
  obtain ⟨a,b⟩ := x
  by_cases ha : a=0
  · by_cases hb : b=0
    · simp [ha,hb,Ne.symm hq]
    · simp [ha,hb]
  · simp [ha]

private theorem product_count_rows (q : Nat) (hq : q ≠ 0) :
    (prodLevel q).length = ((List.range p).map fun a => productRowCount a q).sum := by
  unfold prodLevel vectors
  rw [List.filter_filter]
  have h : (fun x : Nat × Nat => ((x.1*x.2)%p == q) && !(x.1==0 && x.2==0)) =
      (fun x : Nat × Nat => ((x.1*x.2)%p == q)) :=
    funext (drop_nonzero_guard q hq)
  rw [h,List.filter_flatMap,List.length_flatMap]
  simp only [List.filter_map,List.length_map,Function.comp_def,productRowCount]

private theorem product_row_count (a q : Nat) (ha : a < p) (hq0 : q ≠ 0) (hq : q < p) :
    productRowCount a q = if a=0 then 0 else 1 := by
  by_cases h : a=0
  · simp [productRowCount,h,Ne.symm hq0]
  · rw [if_neg h]
    have ha0 : 0 < a := by omega
    have hf (b : Nat) (hb : b ∈ List.range p) :
        ((a*b)%p == q) = (b == (inverse a*q)%p) := by
      rw [Bool.eq_iff_iff]
      simp only [beq_iff_eq]
      exact unique_product a b q ha0 ha (List.mem_range.mp hb) hq
    unfold productRowCount
    rw [List.filter_congr hf,List.filter_beq,List.length_replicate,List.count_range]
    simp [Nat.mod_lt _ (by decide : 0 < p)]

private theorem prodLevel_count (q : Nat) (hq0 : q ≠ 0) (hq : q < p) :
    (prodLevel q).length = p-1 := by
  rw [product_count_rows q hq0]
  have hm : (List.range p).map (fun a => productRowCount a q) =
      (List.range p).map (fun a => if a=0 then 0 else 1) :=
    List.map_congr_left (fun a ha => product_row_count a q (List.mem_range.mp ha) hq0 hq)
  rw [hm]
  decide +kernel

private theorem nonzero_level_length (q : Nat) (hq0 : q ≠ 0) (hq : q < p) :
    (level q).length = p-1 := by
  rw [level_reduction]
  exact prodLevel_count q hq0 hq

theorem nonzero_level_cardinality : nonzeroLevelsUniform = true := by
  unfold nonzeroLevelsUniform
  apply List.all_eq_true.mpr
  intro i hi
  have hi' := List.mem_range.mp hi
  apply beq_iff_eq.mpr
  exact nonzero_level_length (i+1) (by omega) (by omega)

private theorem iter_add (n m : Nat) (x : Nat × Nat) :
    iter (n+m) x = iter n (iter m x) := by
  induction m generalizing x with
  | zero => rfl
  | succ m ih =>
    rw [Nat.add_succ,iter,ih,iter]

private theorem step_bounds (x : Nat × Nat) : (step x).1 < p ∧ (step x).2 < p :=
  ⟨Nat.mod_lt _ (by decide),Nat.mod_lt _ (by decide)⟩

private theorem iter_bounds (n : Nat) (x : Nat × Nat) (hx : x.1 < p ∧ x.2 < p) :
    (iter n x).1 < p ∧ (iter n x).2 < p := by
  induction n generalizing x with
  | zero => exact hx
  | succ n ih => exact ih (step x) (step_bounds x)

private theorem iter_period (x : Nat × Nat) (hx : x.1 < p ∧ x.2 < p) :
    iter K x = x := by
  have hb := iter_bounds K x hx
  apply linearMap_injective _ _ hb.1 hb.2 hx.1 hx.2
  apply Prod.ext
  · change form 61 (iter K x) = form 61 x
    rw [form61_iter,←Nat.mod_mul_mod]
    have h : 63^K%p = 1 := by decide
    rw [h,Nat.one_mul,Nat.mod_eq_of_lt (form_lt 61 x)]
  · change form 137 (iter K x) = form 137 x
    rw [form137_iter,←Nat.mod_mul_mod]
    have h : 139^K%p = 1 := by decide
    rw [h,Nat.one_mul,Nat.mod_eq_of_lt (form_lt 137 x)]

private theorem step_preserves_level (x : Nat × Nat) :
    Q (step x).1 (step x).2 = Q x.1 x.2 := by
  rw [factorQ,factorQ]
  change (form 61 (step x)*form 137 (step x))%p = (form 61 x*form 137 x)%p
  rw [form61_step,form137_step,Nat.mod_mul_mod,Nat.mul_mod_mod]
  have h : (63*form 61 x)*(139*form 137 x) = (63*139)*(form 61 x*form 137 x) := by ac_rfl
  rw [h,←Nat.mod_mul_mod (63*139)]
  have hm : (63*139)%p = 1 := by decide
  rw [hm,Nat.one_mul]

private theorem iter_preserves_level (n : Nat) (x : Nat × Nat) :
    Q (iter n x).1 (iter n x).2 = Q x.1 x.2 := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih => rw [iter,ih,step_preserves_level]

private theorem dates_lt_distinct (i j : Nat) (x : Nat × Nat)
    (hx : x.1 < p ∧ x.2 < p) (hn : x ≠ (0,0)) (hij : i < j) (hj : j < K) :
    iter i x ≠ iter j x := by
  intro he
  have h := congrArg (iter (K-i)) he
  rw [←iter_add,←iter_add] at h
  have h0 : K-i+i = K := by omega
  have h1 : K-i+j = (j-i)+K := by omega
  rw [h0,h1,iter_add,iter_period x hx] at h
  exact fixed_nonzero_impossible (j-i) x (by omega) (by omega) hx.1 hx.2 hn h.symm

private theorem distinct_dates (i j : Nat) (x : Nat × Nat)
    (hx : x.1 < p ∧ x.2 < p) (hn : x ≠ (0,0)) (hi : i < K) (hj : j < K) (h : i≠j) :
    iter i x ≠ iter j x := by
  have hh : i < j ∨ j < i := by omega
  exact hh.elim (fun hlt => dates_lt_distinct i j x hx hn hlt hj)
    (fun hlt he => dates_lt_distinct j i x hx hn hlt hi he.symm)

private def orbitList (x : Nat × Nat) : List (Nat × Nat) :=
  (List.range K).map fun j => iter j x

private theorem orbitList_nodup (x : Nat × Nat) (hx : x.1 < p ∧ x.2 < p) (hn : x≠(0,0)) :
    (orbitList x).Nodup := by
  unfold orbitList
  rw [List.nodup_iff_pairwise_ne,List.pairwise_map]
  apply List.Pairwise.imp_of_mem _ List.nodup_range
  intro i j hi hj hne
  exact distinct_dates i j x hx hn (List.mem_range.mp hi) (List.mem_range.mp hj) hne

private theorem orbitList_subset (x y : Nat × Nat) (hx : x.1 < p ∧ x.2 < p)
    (hy : y ∈ orbitList x) :
    orbitList y ⊆ orbitList x := by
  obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hy
  intro z hz
  obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hz
  have hi' := List.mem_range.mp hi
  have hj' := List.mem_range.mp hj
  rw [←iter_add]
  by_cases h : j+i < K
  · exact List.mem_map.mpr ⟨j+i,List.mem_range.mpr h,rfl⟩
  · have h0 : j+i = (j+i-K)+K := by omega
    rw [h0,iter_add,iter_period x hx]
    exact List.mem_map.mpr ⟨j+i-K,List.mem_range.mpr (by omega),rfl⟩

private def lexLE (x y : Nat × Nat) : Prop :=
  x.1 < y.1 ∨ (x.1 = y.1 ∧ x.2 ≤ y.2)

private theorem lex_refl (x : Nat × Nat) : lexLE x x := by simp [lexLE]
private theorem lex_trans {x y z : Nat × Nat} (h1 : lexLE x y) (h2 : lexLE y z) : lexLE x z := by
  unfold lexLE at *
  omega
private theorem lex_antisymm {x y : Nat × Nat} (h1 : lexLE x y) (h2 : lexLE y x) : x=y := by
  unfold lexLE at *
  apply Prod.ext <;> omega

private def better (x y : Nat × Nat) : Nat × Nat :=
  if x.1 < y.1 || (x.1==y.1 && x.2<y.2) then x else y

private theorem better_bounds (x y : Nat × Nat) : lexLE (better x y) x ∧ lexLE (better x y) y := by
  unfold better
  split
  · rename_i h
    simp only [Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at h
    exact ⟨lex_refl _, by unfold lexLE; omega⟩
  · rename_i h
    simp only [Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq,not_or] at h
    exact ⟨by unfold lexLE; omega,lex_refl _⟩

private theorem better_choice (x y : Nat × Nat) : better x y = x ∨ better x y = y := by
  unfold better
  split <;> simp

private theorem go_min (n : Nat) (cur best : Nat × Nat) (hb : lexLE best cur) :
    lexLE (orbitMin.go n cur best) best ∧
    ∀ j, j ≤ n → lexLE (orbitMin.go n cur best) (iter j cur) := by
  induction n generalizing cur best with
  | zero =>
    rw [orbitMin.go]
    refine ⟨lex_refl _,?_⟩
    intro j hj
    have h : j=0 := by omega
    rw [h,iter]
    exact hb
  | succ n ih =>
    rw [orbitMin.go]
    change lexLE (orbitMin.go n (step cur) (better (step cur) best)) best ∧
      ∀ j, j ≤ n+1 → lexLE (orbitMin.go n (step cur) (better (step cur) best)) (iter j cur)
    have hbetter := better_bounds (step cur) best
    have h := ih (step cur) (better (step cur) best) hbetter.1
    have hbest := lex_trans h.1 hbetter.2
    refine ⟨hbest,?_⟩
    intro j hj
    cases j with
    | zero => exact lex_trans hbest hb
    | succ j => exact h.2 j (by omega)

private theorem go_member (n : Nat) (cur best : Nat × Nat) :
    orbitMin.go n cur best = best ∨
      ∃ j, j ≤ n ∧ orbitMin.go n cur best = iter j cur := by
  induction n generalizing cur best with
  | zero => left; rfl
  | succ n ih =>
    rw [orbitMin.go]
    change orbitMin.go n (step cur) (better (step cur) best) = best ∨
      ∃ j, j ≤ n+1 ∧ orbitMin.go n (step cur) (better (step cur) best) = iter j cur
    rcases ih (step cur) (better (step cur) best) with h | ⟨j,hj,he⟩
    · rcases better_choice (step cur) best with hs | hs
      · right
        exact ⟨1,by omega,h.trans hs⟩
      · exact Or.inl (h.trans hs)
    · exact Or.inr ⟨j+1,by omega,he⟩

private def dedupStep (acc : List (Nat × Nat)) (x : Nat × Nat) : List (Nat × Nat) :=
  if acc.contains x then acc else x :: acc
private theorem dedupStep_mem (acc : List (Nat × Nat)) (x y : Nat × Nat) :
    y ∈ dedupStep acc x ↔ y ∈ acc ∨ y=x := by
  unfold dedupStep
  split
  · rename_i h
    have hx : x ∈ acc := List.contains_iff_mem.mp h
    exact ⟨Or.inl,fun hy => hy.elim id (fun he => he ▸ hx)⟩
  · simp [List.mem_cons,or_comm]

private theorem dedup_fold_mem (l acc : List (Nat × Nat)) (y : Nat × Nat) :
    y ∈ l.foldl dedupStep acc ↔ y ∈ acc ∨ y ∈ l := by
  induction l generalizing acc with
  | nil => simp
  | cons x l ih => simp only [List.foldl_cons,ih,dedupStep_mem,List.mem_cons,or_assoc]

private theorem dedup_mem (l : List (Nat × Nat)) (y : Nat × Nat) :
    y ∈ dedup l ↔ y ∈ l := by
  change y ∈ l.foldl dedupStep [] ↔ y ∈ l
  rw [dedup_fold_mem]
  simp

private theorem dedupStep_nodup (acc : List (Nat × Nat)) (x : Nat × Nat) (h : acc.Nodup) :
    (dedupStep acc x).Nodup := by
  unfold dedupStep
  split
  · exact h
  · rename_i hx
    exact List.nodup_cons.mpr ⟨fun hm => hx (List.contains_iff_mem.mpr hm),h⟩

private theorem dedup_fold_nodup (l acc : List (Nat × Nat)) (h : acc.Nodup) :
    (l.foldl dedupStep acc).Nodup := by
  induction l generalizing acc with
  | nil => exact h
  | cons x l ih => exact ih _ (dedupStep_nodup acc x h)

private theorem dedup_nodup (l : List (Nat × Nat)) : (dedup l).Nodup :=
  dedup_fold_nodup l [] List.Pairwise.nil

private theorem orbitList_length (x : Nat × Nat) : (orbitList x).length = K := by
  simp [orbitList]

private theorem orbit_self (x : Nat × Nat) : x ∈ orbitList x :=
  List.mem_map.mpr ⟨0,List.mem_range.mpr (by decide),rfl⟩

private theorem level_vector (q : Nat) (x : Nat × Nat) (hx : x ∈ level q) :
    x ∈ vectors := (List.mem_filter.mp hx).1

private theorem orbit_mem_level (q : Nat) (hq : q ≠ 0) (x y : Nat × Nat)
    (hx : x ∈ level q) (hy : y ∈ orbitList x) : y ∈ level q := by
  obtain ⟨j,_,rfl⟩ := List.mem_map.mp hy
  have hQ : Q x.1 x.2 = q := beq_iff_eq.mp (List.mem_filter.mp hx).2
  have hb := vector_bounds x (level_vector q x hx)
  have hb' := iter_bounds j x ⟨hb.1,hb.2.1⟩
  have hQ' : Q (iter j x).1 (iter j x).2 = q := (iter_preserves_level j x).trans hQ
  have hn : iter j x ≠ (0,0) := by
    intro he
    rw [he] at hQ'
    have h0 : Q 0 0 = 0 := by decide
    exact hq (hQ'.symm.trans h0)
  exact List.mem_filter.mpr ⟨vectors_of_bounds _ hb'.1 hb'.2 hn,beq_iff_eq.mpr hQ'⟩

private theorem orbitList_perm_of_mem (q : Nat) (hq : q ≠ 0) (x y : Nat × Nat)
    (hx : x ∈ level q) (hy : y ∈ orbitList x) :
    List.Perm (orbitList y) (orbitList x) := by
  have hb := vector_bounds x (level_vector q x hx)
  have hby := vector_bounds y (level_vector q y (orbit_mem_level q hq x y hx hy))
  apply perm_of_nodup_subset_length
    (orbitList_nodup y ⟨hby.1,hby.2.1⟩ hby.2.2)
    (orbitList_nodup x ⟨hb.1,hb.2.1⟩ hb.2.2)
    (orbitList_subset x y ⟨hb.1,hb.2.1⟩ hy)
  rw [orbitList_length,orbitList_length]

private theorem orbitMin_member (x : Nat × Nat) (hx : x.1 < p ∧ x.2 < p) :
    orbitMin x ∈ orbitList x := by
  have h : orbitMin x = x ∨ ∃ j, j ≤ K ∧ orbitMin x = iter j x :=
    go_member K x x
  rcases h with h | ⟨j,hj,he⟩
  · rw [h]
    exact orbit_self x
  · by_cases hj' : j=K
    · rw [hj',iter_period x hx] at he
      rw [he]
      exact orbit_self x
    · rw [he]
      exact List.mem_map.mpr ⟨j,List.mem_range.mpr (by omega),rfl⟩

private theorem orbitMin_le (x y : Nat × Nat) (hy : y ∈ orbitList x) :
    lexLE (orbitMin x) y := by
  obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hy
  have hj' := List.mem_range.mp hj
  exact (go_min K x x (lex_refl x)).2 j (by omega)

private theorem orbitMin_eq_of_mem (q : Nat) (hq : q ≠ 0) (x y : Nat × Nat)
    (hx : x ∈ level q) (hy : y ∈ orbitList x) :
    orbitMin x = orbitMin y := by
  have hb := vector_bounds x (level_vector q x hx)
  have hby := vector_bounds y (level_vector q y (orbit_mem_level q hq x y hx hy))
  have hp := orbitList_perm_of_mem q hq x y hx hy
  have hmx := orbitMin_member x ⟨hb.1,hb.2.1⟩
  have hmy := orbitMin_member y ⟨hby.1,hby.2.1⟩
  exact lex_antisymm (orbitMin_le x _ (hp.mem_iff.mp hmy))
    (orbitMin_le y _ (hp.mem_iff.mpr hmx))

private def reps (q : Nat) : List (Nat × Nat) := dedup ((level q).map orbitMin)

private theorem reps_nodup (q : Nat) : (reps q).Nodup := dedup_nodup _

private theorem reps_level (q : Nat) (hq : q ≠ 0) (r : Nat × Nat)
    (hr : r ∈ reps q) : r ∈ level q := by
  have hm := (dedup_mem _ r).mp hr
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hm
  have hb := vector_bounds x (level_vector q x hx)
  exact orbit_mem_level q hq x _ hx (orbitMin_member x ⟨hb.1,hb.2.1⟩)

private theorem reps_fixed (q : Nat) (hq : q ≠ 0) (r : Nat × Nat)
    (hr : r ∈ reps q) : orbitMin r = r := by
  have hm := (dedup_mem _ r).mp hr
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hm
  have hb := vector_bounds x (level_vector q x hx)
  exact (orbitMin_eq_of_mem q hq x _ hx (orbitMin_member x ⟨hb.1,hb.2.1⟩)).symm

private theorem reps_cover (q : Nat) (hq : q ≠ 0) (x : Nat × Nat)
    (hx : x ∈ level q) : ∃ r ∈ reps q, x ∈ orbitList r := by
  have hb := vector_bounds x (level_vector q x hx)
  have hmin := orbitMin_member x ⟨hb.1,hb.2.1⟩
  have hp := orbitList_perm_of_mem q hq x (orbitMin x) hx hmin
  exact ⟨orbitMin x,(dedup_mem _ _).mpr (List.mem_map.mpr ⟨x,hx,rfl⟩),
    hp.mem_iff.mpr (orbit_self x)⟩

private theorem rep_orbits_nodup (q : Nat) (hq : q ≠ 0) :
    ((reps q).flatMap orbitList).Nodup := by
  rw [List.nodup_iff_pairwise_ne,List.pairwise_flatMap]
  refine ⟨?_,?_⟩
  · intro r hr
    have hb := vector_bounds r (level_vector q r (reps_level q hq r hr))
    exact orbitList_nodup r ⟨hb.1,hb.2.1⟩ hb.2.2
  · apply List.Pairwise.imp_of_mem _ (reps_nodup q)
    intro r s hr hs hrs x hx y hy he
    have h1 := orbitMin_eq_of_mem q hq r x (reps_level q hq r hr) hx
    have h2 := orbitMin_eq_of_mem q hq s y (reps_level q hq s hs) hy
    rw [reps_fixed q hq r hr,he] at h1
    rw [reps_fixed q hq s hs] at h2
    exact hrs (h1.trans h2.symm)

private theorem reps_partition_perm (q : Nat) (hq : q ≠ 0) :
    List.Perm ((reps q).flatMap orbitList) (level q) := by
  have hn : (level q).Nodup := vectors_nodup.filter _
  apply (List.perm_ext_iff_of_nodup (rep_orbits_nodup q hq) hn).mpr
  intro x
  rw [List.mem_flatMap]
  exact ⟨fun ⟨r,hr,hx⟩ => orbit_mem_level q hq r x (reps_level q hq r hr) hx,
    reps_cover q hq x⟩

private theorem level_orbit_length (q : Nat) (hq0 : q ≠ 0) (hq : q < p) :
    orbitsInLevel q = (p-1)/K := by
  have hh := (reps_partition_perm q hq0).length_eq
  rw [List.length_flatMap] at hh
  simp only [orbitList_length,List.map_const',List.sum_replicate_nat] at hh
  rw [nonzero_level_length q hq0 hq] at hh
  change (reps q).length = (p-1)/K
  unfold p K at *
  omega

theorem nonzero_level_orbit_count : nonzeroOrbitCountUniform = true := by
  unfold nonzeroOrbitCountUniform
  apply List.all_eq_true.mpr
  intro i hi
  have hi' := List.mem_range.mp hi
  apply beq_iff_eq.mpr
  exact level_orbit_length (i+1) (by omega) (by omega)

#print axioms nonzero_level_cardinality
#print axioms zero_cone_cardinality
#print axioms nonzero_level_orbit_count
#print axioms global_count_identity
#print axioms nonzero_level_action_free

#print axioms action_generator_exact_order
end Bgs.TorusLevelSets
