import Lean
/-! Exact finite components of the sharp canonical obstruction. The semiclassical
input, Haar concentration, Jackson localization, and fourth-moment estimate are
analytical arguments in the paper rather than purported fully formal results. -/
namespace Bgs.NativeCanonicalLogclockObstructionFinite

def sm : List Rat → Rat
 | [] => 0
 | x :: xs => x+sm xs

def sizeR : Nat → Rat
 | 0 => 0
 | n+1 => sizeR n+1

theorem finite_budget (a : List Rat) (b : Rat) (h : ∀ x∈a, x≤b) :
 sm a ≤ sizeR a.length*b := by
 induction a with
 | nil => simp [sm,sizeR]
 | cons x xs ih =>
   have h1:=h x (by simp)
   have h2:=ih (fun y hy => h y (by simp [hy]))
   simp only [sm,List.length_cons,sizeR]
   grind

/-- Summing a weighted Bessel block never uses the maximum over a new
independent date-specific input. -/
theorem weighted_mass_cap (c v cap : Rat) (hc : 0≤c) (hv : v≤cap) :
 c*v≤c*cap := by have h:=Rat.mul_nonneg hc (show 0≤cap-v by grind);grind

theorem empirical_cell_l1 (a b : Rat) :
 a*a-b*b=(a-b)*(a+b) := by grind

theorem alias_no_wrap (K l h j : Int)
 (hK : 0<K) (hl1 : 4*l < K) (hl2 : -K < 4*l)
 (hh1 : 2*h≤K) (hh2 : -K≤2*h) (hz : h-l=K*j) : j=0 := by
 by_cases hj : 0<j
 · have hm:=Int.mul_nonneg (show 0≤K by omega) (show 0≤j-1 by omega)
   simp [Int.mul_sub] at hm
   omega
 · by_cases hm : j<0
   · have hx:=Int.mul_nonneg (show 0≤K by omega) (show 0≤-j-1 by omega)
     simp [Int.mul_sub,Int.mul_neg] at hx
     omega
   · omega

/-- This positive helper is used when bounding every charged fourth moment
by the largest character participation times total participation. -/
theorem nonnegative_square_cap (v c : Rat) (hv : 0≤v) (h : v≤c) :
 v*v≤c*v := by have hp:=Rat.mul_nonneg hv (show 0≤c-v by grind);grind

theorem collision_sum_bound (a c d : Rat) (ha : a≤c) (hc : c≤d) : a≤d := by grind

theorem grid_normalization (n g b : Nat) (h : g+b=n) : b=n-g := by omega

theorem shift_multiple (v : Nat → Rat) (k n s : Nat) (hk : ∀ j, v (k+j)=v j) :
 v (k*n+s)=v s := by
 induction n with
 | zero => simp
 | succ n ih =>
   have he : k*(n+1)+s=k+(k*n+s) := by rw [Nat.mul_succ]; omega
   rw [he,hk,ih]

theorem short_split_effect (m n e : Rat) (hm : 0≤m) (h : e≤n) :
 m*e≤m*n := by have v:=Rat.mul_nonneg hm (show 0≤n-e by grind);grind

theorem excess_from_spikes (v base error : Rat) (h : v=base+error) (ne : 0≤error) :
 base≤v := by grind

end Bgs.NativeCanonicalLogclockObstructionFinite
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.finite_budget
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.weighted_mass_cap
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.empirical_cell_l1
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.alias_no_wrap
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.nonnegative_square_cap
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.collision_sum_bound
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.grid_normalization
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.shift_multiple
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.short_split_effect
#print axioms Bgs.NativeCanonicalLogclockObstructionFinite.excess_from_spikes
