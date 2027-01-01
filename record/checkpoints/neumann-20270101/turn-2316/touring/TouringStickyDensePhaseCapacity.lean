import Std

/-! Finite and elementary components only. No analytic W6, coding, or limiting theorem is formalized here. -/
namespace BGS.TouringPhaseCapacity

/-- The nonzero offset may not be ignored when lifting both tracks to one arc. -/
theorem one_cut_still_contains_two_tracks (J s left right loss : Nat)
    (hJ : 0 < J) (hs : s ≤ J) (hcut : loss ≤ 2*(J+s)+1)
    (hinterval : 12*J ≤ left+loss+right) : J+s ≤ left ∨ J+s ≤ right := by omega

/-- Common-background identity for first trace, including changed old proper repeats. -/
theorem steering_decomposition (native other oldRep newRep oldReserve : Int) :
  newRep + (native-oldRep-oldReserve) + (oldReserve+(other-native)+(oldRep-newRep)) = other := by omega

theorem reserve_has_room (N actual delta pair : Nat) (hn : 1 ≤ N) (ha : actual ≤ N)
    (hd : delta ≤ 2*N) (hi : pair ≤ 2*N) : actual+delta+pair < 10*N := by omega

theorem no_single_oversize_side (N total side : Nat) (hn : 1 ≤ N)
    (h : 10*N ≤ total) (hs : side ≤ N) : 2*side < total := by omega

theorem tail_block_exact (a b t : Nat) (h : a ≤ b) : a+(b+t-a) = b+t := by omega

theorem last_long_free_block (b t : Nat) (ht : t < b) : b+t < 2*b := by omega

theorem angular_mass_must_turn (W lo projected : Int)
    (hproj : 2 * projected ≥ W-3*lo) (hmean : 10*projected ≤ W) : 4*W ≤ 15*lo := by omega

/-- Rerooted representatives account for both budgets: 0.95 of 1/8 exceeds 0.1. -/
theorem rational_occupation_margin : 10*95 > 100*8 := by decide

/-- A fixed support cannot contain a long monochrome run if its complement is seen in every H dates. -/
theorem visit_refutes_run (hit : Nat → Bool) (R H t : Nat) (hRH : H ≤ R)
    (hv : ∃ k < H, hit (t+k) = true) : ¬ (∀ k < R, hit (t+k) = false) := by
  intro h; obtain ⟨k, hk, htrue⟩ := hv
  have hfalse := h k (by omega)
  simp [htrue] at hfalse

def chartTolToy (t : Nat) : Nat := t%7

theorem nonzero_shift_never_means_one_fixed_tooth :
    (List.range 90).all (fun t => chartTolToy t == chartTolToy (t+7)) = true ∧
    (List.range 90).all (fun t => chartTolToy t == chartTolToy (t+1)) = false := by decide

/-- Actual linear matrix S=[[3,4],[2,3]], structurally conjugate fixed-point counts. -/
def matStep : Nat × Nat × Nat × Nat → Nat × Nat × Nat × Nat
  | (a,b,c,d) => (3*a+2*b,4*a+3*b,3*c+2*d,4*c+3*d)
def matPow : Nat → Nat × Nat × Nat × Nat
  | 0 => (1,0,0,1)
  | n+1 => matStep (matPow n)
def catCount (n : Nat) : Nat :=
  let (a,_,_,d) := matPow n; a+d-2

theorem actual_full_counts_six : (List.range 7).map catCount = [0,4,32,196,1152,6724,39200] := by decide

theorem true_geometric_primitive_six : (catCount 6-(catCount 3+catCount 2-catCount 1))/6 = 6496 := by decide

#print axioms one_cut_still_contains_two_tracks
#print axioms steering_decomposition
#print axioms reserve_has_room
#print axioms no_single_oversize_side
#print axioms tail_block_exact
#print axioms last_long_free_block
#print axioms angular_mass_must_turn
#print axioms rational_occupation_margin
#print axioms visit_refutes_run
#print axioms nonzero_shift_never_means_one_fixed_tooth
#print axioms actual_full_counts_six
#print axioms true_geometric_primitive_six
end BGS.TouringPhaseCapacity
