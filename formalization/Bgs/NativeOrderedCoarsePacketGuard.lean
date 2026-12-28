import Lean

/-! BGS-TRACE-747: integer coordinate identities and finite guards only.
    No formalization of localization, oscillatory bounds or BGS. -/
namespace Bgs.NativeOrderedCoarsePacketGuard

private def L (x y : Int) : Int × Int := (3*x - 4*y, -2*x + 3*y)
private def S (x y : Int) : Int × Int := (3*x + 4*y, 2*x + 3*y)

/-- Recover the signed displacement from consecutive pre-kick shifts. -/
theorem recover (x y u v : Int) :
    let a := L (x-v) (y+u)
    let b := S a.1 a.2
    (b.1-x, b.2-y) = (-v,u) := by
  simp only [L, S, Prod.mk.injEq]
  constructor <;> omega

private def support : List (Int × Int) :=
  let horizontal : List Int := [-9,-8,-7,-6,-5,-2,-1,1,2,5,6,7,8,9]
  let vertical : List Int := [-8,-7,-6,-1,0,1,6,7,8]
  horizontal.map (fun x => (x,0)) ++ vertical.flatMap (fun x => [(x,-1),(x,1)])

private def freq (v : Int × Int) : Int × Int :=
  (3*v.1 - 2*v.2, -4*v.1 + 3*v.2)

private def dates : Nat → List (Int × Int) → List (Int × Int)
  | 0, _ => []
  | r+1, vs =>
    let next := vs.map freq
    next ++ dates r next

private def isolated : Bool :=
  let allModes := dates 80 support
  let pureModes := dates 80 [(1,0),(0,1)]
  allModes.length == 2560 && pureModes.length == 160 &&
    pureModes.all (fun v => allModes.count v == 1)

/-- Inverse of the integral frequency transport.  The proof below counts
    each pure seed on its orbit by relative dates, rather than evaluating
    the full 160-by-2560 comparison table. -/
private def inv (v : Int × Int) : Int × Int := (3*v.1 + 2*v.2, 4*v.1 + 3*v.2)
private def iter (f : Int × Int → Int × Int) : Nat → Int × Int → Int × Int
  | 0, v => v
  | n+1, v => iter f n (f v)
private theorem inv_freq (v : Int × Int) : inv (freq v) = v := by
  rcases v with ⟨x,y⟩
  apply Prod.ext <;> simp [inv,freq] <;> omega
private theorem freq_inv (v : Int × Int) : freq (inv v) = v := by
  rcases v with ⟨x,y⟩
  apply Prod.ext <;> simp [inv,freq] <;> omega
private theorem freq_injective : Function.Injective freq := by
  intro a b h
  simpa only [inv_freq] using congrArg inv h
private theorem iter_succ_right (f : Int × Int → Int × Int) (n : Nat) (v : Int × Int) :
    iter f (n+1) v = f (iter f n v) := by
  induction n generalizing v with
  | zero => rfl
  | succ n ih =>
    simp only [iter]
    exact ih (f v)
private def orbit (q : Int) (v : Int × Int) : Int × Int :=
  match q with
  | .ofNat n => iter freq n v
  | .negSucc n => iter inv (n+1) v
private theorem orbit_step (q : Int) (v : Int × Int) :
    orbit (q+1) v = freq (orbit q v) := by
  cases q with
  | ofNat n =>
    change iter freq (n+1) v = freq (iter freq n v)
    exact iter_succ_right freq n v
  | negSucc n =>
    cases n with
    | zero =>
      change v = freq (inv v)
      exact (freq_inv v).symm
    | succ n =>
      change iter inv (n+1) v = freq (iter inv (n+2) v)
      rw [iter_succ_right inv (n+1), freq_inv]
private theorem dates_map (r : Nat) (vs : List (Int × Int)) :
    dates r (vs.map freq) = (dates r vs).map freq := by
  induction r generalizing vs with
  | zero => rfl
  | succ r ih =>
    simp only [dates, List.map_append, ← ih]
private theorem dates_succ_map (r : Nat) (vs : List (Int × Int)) :
    dates (r+1) vs = (vs ++ dates r vs).map freq := by
  simp [dates, dates_map]
private theorem count_map_freq (v : Int × Int) (vs : List (Int × Int)) :
    (vs.map freq).count (freq v) = vs.count v := by
  induction vs with
  | nil => rfl
  | cons h t ih =>
    simp only [List.map_cons, List.count_cons, ih]
    by_cases hEq : h = v
    · simp [hEq]
    · have hf : freq h ≠ freq v := fun e => hEq (freq_injective e)
      simp [hEq, hf]
private theorem count_dates_step (r : Nat) (q : Int) (v : Int × Int) :
    (dates (r+1) support).count (orbit (q+1) v) =
      support.count (orbit q v) + (dates r support).count (orbit q v) := by
  rw [dates_succ_map, orbit_step, count_map_freq, List.count_append]

private theorem seed_counts : support.count (1,0) = 1 ∧ support.count (0,1) = 1 := by
  decide +kernel
private theorem forward_counts : (List.range 79).all (fun j =>
    (support.count (iter freq (j+1) (1,0)) == 0) &&
      (support.count (iter freq (j+1) (0,1)) == 0)) = true := by
  decide +kernel
private theorem backward_counts : (List.range 79).all (fun j =>
    (support.count (iter inv (j+1) (1,0)) == 0) &&
      (support.count (iter inv (j+1) (0,1)) == 0)) = true := by
  decide +kernel
private theorem forward_count (j : Nat) (hj : j < 79) (v : Int × Int)
    (hv : v ∈ [(1,0),(0,1)]) : support.count (iter freq (j+1) v) = 0 := by
  have h := List.all_eq_true.mp forward_counts j (List.mem_range.mpr hj)
  simp only [Bool.and_eq_true, beq_iff_eq] at h
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hv
  rcases hv with rfl | rfl
  · exact h.1
  · exact h.2
private theorem backward_count (j : Nat) (hj : j < 79) (v : Int × Int)
    (hv : v ∈ [(1,0),(0,1)]) : support.count (iter inv (j+1) v) = 0 := by
  have h := List.all_eq_true.mp backward_counts j (List.mem_range.mpr hj)
  simp only [Bool.and_eq_true, beq_iff_eq] at h
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hv
  rcases hv with rfl | rfl
  · exact h.1
  · exact h.2
/-- On the exact finite lag corridor, a seed has multiplicity one only at
    lag zero.  The finite forward/backward guards are kernel evaluated. -/
private theorem support_count_orbit (q : Int) (v : Int × Int)
    (hv : v ∈ [(1,0),(0,1)]) (hlo : -79 ≤ q) (hhi : q ≤ 79) :
    support.count (orbit q v) = if q = 0 then 1 else 0 := by
  cases q with
  | ofNat n =>
    cases n with
    | zero =>
      change support.count v = 1
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hv
      rcases hv with rfl | rfl
      · exact seed_counts.1
      · exact seed_counts.2
    | succ n =>
      have hnat : n+1 ≤ 79 := Int.ofNat_le.mp hhi
      have hn : n < 79 := by omega
      change support.count (iter freq (n+1) v) = if (Int.ofNat (n+1)) = 0 then 1 else 0
      rw [forward_count n hn v hv]
      simp <;> omega
  | negSucc n =>
    have hn : n < 79 := by omega
    change support.count (iter inv (n+1) v) = if Int.negSucc n = 0 then 1 else 0
    rw [backward_count n hn v hv]
    simp

/-- Induction over the number of dates: remove one simultaneous frequency
    transport using its injectivity, and add the count at the exposed lag. -/
private theorem date_count (r : Nat) (q : Int) (v : Int × Int)
    (hv : v ∈ [(1,0),(0,1)]) (hlo : (r : Int) - 79 ≤ q) (hhi : q ≤ 80) :
    (dates r support).count (orbit q v) = if 1 ≤ q ∧ q ≤ (r : Int) then 1 else 0 := by
  induction r generalizing q with
  | zero =>
    simp only [dates, List.count_nil]
    split <;> omega
  | succ r ih =>
    have hstep : (dates (r+1) support).count (orbit q v) =
        support.count (orbit (q-1) v) + (dates r support).count (orbit (q-1) v) := by
      simpa only [Int.sub_add_cancel] using count_dates_step r (q-1) v
    rw [hstep, support_count_orbit (q-1) v hv (by omega) (by omega),
      ih (q-1) (by omega) (by omega)]
    split <;> split <;> split <;> omega
private theorem date_member (r : Nat) (vs : List (Int × Int)) (w : Int × Int)
    (hw : w ∈ dates r vs) : ∃ q : Int, 1 ≤ q ∧ q ≤ (r : Int) ∧
      ∃ v ∈ vs, w = orbit q v := by
  induction r generalizing w with
  | zero => simp [dates] at hw
  | succ r ih =>
    rw [dates_succ_map] at hw
    obtain ⟨u, hu, rfl⟩ := List.mem_map.mp hw
    rcases List.mem_append.mp hu with h | h
    · refine ⟨1, by omega, by omega, u, h, ?_⟩
      rfl
    · obtain ⟨q, hq1, hq2, v, hv, rfl⟩ := ih u h
      exact ⟨q+1, by omega, by omega, v, hv, (orbit_step q v).symm⟩
private theorem dates_length (r : Nat) (vs : List (Int × Int)) :
    (dates r vs).length = r * vs.length := by
  induction r with
  | zero => simp [dates]
  | succ r ih => simp [dates_succ_map, ih, Nat.add_mul, Nat.add_comm]

theorem isolatedModes : isolated = true := by
  unfold isolated
  simp only [Bool.and_eq_true, beq_iff_eq, List.all_eq_true]
  refine ⟨?_, ?_⟩
  · constructor
    · rw [dates_length]
      decide +kernel
    · rw [dates_length]
      decide +kernel
  · intro w hw
    obtain ⟨q, hq1, hq2, v, hv, rfl⟩ := date_member 80 [(1,0),(0,1)] w hw
    rw [date_count 80 q v hv (by omega) (by omega)]
    exact if_pos ⟨hq1,hq2⟩


-- Denominators cleared at the literal coupling 10^(-80).
private def errorNumerator (r : Nat) : Nat := 3 * 10^7 * 7^r + 10^10 * r^2

theorem errorBudget :
    (List.range 81).all (fun r => 1000 * errorNumerator r < 10^80) = true := by
  decide

-- 60*(5/29)^10/(1-5/29) < 2/10^6, with 29/5 < 3 + sqrt 8.
example : (14:Nat)^2 < 8 * 5^2 := by decide
theorem geometricTailGuard : (60:Nat) * 5^10 * 10^6 < 2 * 24 * 29^9 := by decide

#print axioms seed_counts
#print axioms forward_counts
#print axioms backward_counts
#print axioms support_count_orbit
#print axioms date_count
#print axioms isolatedModes
#print axioms errorBudget
#print axioms geometricTailGuard

end Bgs.NativeOrderedCoarsePacketGuard
