import Std
/-
  Finite torus level-set/orbit certificate at p=199.

  This module formalizes only finite combinatorics for
    Q(a,b)=a^2-ab-b^2 mod p
  and the cyclic action of A^T=[[2,1],[1,1]]. The analytic Weil
  intertwining relation that motivates the orbit interpretation is not proved
  here. Large finite evaluations use native_decide.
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

theorem nonzero_level_orbit_count : nonzeroOrbitCountUniform = true := by
  native_decide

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

#print axioms nonzero_level_cardinality
#print axioms zero_cone_cardinality
#print axioms nonzero_level_orbit_count
#print axioms global_count_identity
#print axioms nonzero_level_action_free

#print axioms action_generator_exact_order
end Bgs.TorusLevelSets
