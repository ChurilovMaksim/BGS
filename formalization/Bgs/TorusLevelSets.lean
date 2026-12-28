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

theorem nonzero_level_cardinality : nonzeroLevelsUniform = true := by
  native_decide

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

#print axioms nonzero_level_cardinality
#print axioms zero_cone_cardinality
#print axioms nonzero_level_orbit_count
#print axioms global_count_identity
#print axioms nonzero_level_action_free

#print axioms action_generator_exact_order
end Bgs.TorusLevelSets
