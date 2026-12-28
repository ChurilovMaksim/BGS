import Std

/-! Finite kernels of the matching layer cake, rank interlacing deficit, and
literal rational rank-five bounds. No analytic weak limit, DPP covariance,
spectral matching antecedent or continuous circle transport is formalized. -/
namespace Bgs.DigitMatchingEvacuationFinite

/-- Layer increment for one integer distance. -/
theorem one_layer (d r : Nat) :
    min d (r+1) = min d r + (if r<d then 1 else 0) := by
  by_cases h : r<d
  · have h' : r+1≤d := by omega
    simp [h, Nat.min_eq_right h', Nat.min_eq_right (Nat.le_of_lt h)]
  · have h' : d≤r := by omega
    simp [h, Nat.min_eq_left h', Nat.min_eq_left (show d≤r+1 by omega)]

def mass (ds : List Nat) (r : Nat) : Nat :=
  (ds.map (fun d => min d r)).sum

def tail (ds : List Nat) (r : Nat) : Nat :=
  (ds.filter (fun d => decide (r<d))).length

def layer (ds : List Nat) : Nat → Nat
 | 0 => 0
 | r+1 => layer ds r + tail ds r

theorem mass_succ (ds : List Nat) (r : Nat) :
    mass ds (r+1)=mass ds r+tail ds r := by
  induction ds with
  | nil => simp [mass,tail]
  | cons d ds ih =>
    simp only [mass,List.map_cons,List.sum_cons,tail,List.filter_cons]
    simp only [mass,tail] at ih
    rw [one_layer, ih]
    by_cases h : r<d <;> simp [h] <;> omega

/-- Exact integer layer-cake summation, retaining multiplicities. -/
theorem layer_cake (ds : List Nat) (r : Nat) : mass ds r=layer ds r := by
  induction r with
  | zero => induction ds <;> simp_all [mass,layer]
  | succ r ih =>
    rw [mass_succ, ih]
    rfl

/-- Rank p can remove at most p points from the U-count. -/
theorem rank_deficit (h p u w : Nat) (hw : u≤w+p) :
    h-p-w ≤ h-u := by omega

/-- If a partner lies outside the real halo interval, one-side displacement
is at least the distance to the closer endpoint (nonnegative geodesic version
requires the separately stated arc geometry). -/
theorem halo_exit_left (lo y hi z : Nat) (hlo : lo≤y) (hhi : y≤hi)
    (hz : z≤lo) : min (y-lo) (hi-y) ≤ y-z := by omega
theorem halo_exit_right (lo y hi z : Nat) (hlo : lo≤y) (hhi : y≤hi)
    (hz : hi≤z) : min (y-lo) (hi-y) ≤ z-y := by omega

/-- Rational comparison for the literal table after denominator clearing:
g=(10^6*a²−4*2042948)/(4*10^6*a), D=41/5, R=a/2.
Compared with threshold q=num/den, the TV lower bound
2g³/(3DR²)−1/(4m) exceeds q. -/
def tvStrict (a m num den : Nat) : Prop :=
 (40*(1000000*a*a-4*2042948)^3*(4*m*den)) >
   (4*m*num+den)*123*a*a*(4000000*a)^3

theorem literal_rank_table :
    tvStrict 8 32 191 10000 ∧ tvStrict 7 32 127 10000 ∧
    tvStrict 6 64 101 10000 ∧ tvStrict 5 128 57 10000 ∧
    tvStrict 4 256 14 10000 ∧ tvStrict 3 65536 8 1000000 := by
  unfold tvStrict
  decide

/-- The simple positive cost gap holds through rank 5, but not rank 6. -/
theorem rank_gap_boundary : (3:Nat)^2*1000000>4*2042948 ∧
    (2:Nat)^2*1000000<4*2042948 := by decide

end Bgs.DigitMatchingEvacuationFinite
#print axioms Bgs.DigitMatchingEvacuationFinite.layer_cake
#print axioms Bgs.DigitMatchingEvacuationFinite.rank_deficit
#print axioms Bgs.DigitMatchingEvacuationFinite.halo_exit_left
#print axioms Bgs.DigitMatchingEvacuationFinite.halo_exit_right
#print axioms Bgs.DigitMatchingEvacuationFinite.literal_rank_table
#print axioms Bgs.DigitMatchingEvacuationFinite.rank_gap_boundary

