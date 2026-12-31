import Lean
/- Finite arithmetic used in de-marking, box slicing and Fejer estimates, not an infinite-limit formalization. -/
namespace Bgs.UnheatedSpectralPinchingAndPalmFinite

def triangular : Nat → Nat
 | 0 => 0
 | k+1 => triangular k + k
theorem Fejer_diagonal_and_both_off_diagonals (k : Nat) :
    k+2*triangular k=k*k := by
 induction k with
 | zero => rfl
 | succ k ih => simp only [triangular]; grind

theorem crossing_distinct_horizontal_sheets (x y r : Int) (hr : r ≠ 0) :
 (x, (0:Int)) ≠ (y,r) := by
 intro h
 have hh := congrArg Prod.snd h
 simp only at hh
 omega
theorem equal_net_horizontal_after_pairing (a b : Int) :
 (-a+b=0) ↔ a=b := by omega
theorem nonzero_net_group_character_test (a b : Int) (h:a≠b) :
 ((-a+b, (0:Int))) ≠ (0,0) := by
 intro he
 have hh := congrArg Prod.fst he
 simp only at hh
 omega
theorem reciprocal_auxiliary_phase_slope (r s t x y : Int) :
 r*(s*x+t*y)-r*(s*y+t*x)=r*(s-t)*(x-y) := by grind
theorem oblique_specialization (a b x y u v j : Int) :
 a*(x+j*u)+b*(y+j*v)=(a*x+b*y)+j*(a*u+b*v) := by grind
theorem distinct_dot_sep_in_two_coordinates (a b c d t : Int) (h : a+b*t ≠ c+d*t) :
 (a-c)+(b-d)*t ≠ 0 := by grind
theorem bounded_auxiliary_duration (r n K L e : Nat) (hr:r≤K) (hn:n≤L) :
 r*n*e≤K*L*e := Nat.mul_le_mul_right _ (Nat.mul_le_mul hr hn)

theorem conditional_weight_decomposition (n w p M : Int) :
    n*w-M=n*(w-p)+(n*p-M) := by grind
theorem adaptive_label_TV_triangle (n w p M : Int) :
 (n*w-M).natAbs≤n.natAbs*(w-p).natAbs+(n*p-M).natAbs := by
 rw [conditional_weight_decomposition]
 simpa only [Int.natAbs_mul] using Int.natAbs_add_le (n*(w-p)) (n*p-M)
def absSum : List Int → Nat
| [] => 0
| a::l => a.natAbs+absSum l
theorem measurable_pushforward_each_event (l : List Int) : l.sum.natAbs≤absSum l := by
 induction l with
 | nil => decide
 | cons a l ih =>
   simp only [List.sum_cons,absSum]
   exact Nat.le_trans (Int.natAbs_add_le a l.sum) (Nat.add_le_add_left ih a.natAbs)
theorem adaptive_mass_floor (w p e c : Int) (hp : c≤p) (hw : p-w≤e) (he:2*e≤c) :
    c≤2*w := by omega

theorem per_state_mesh_interpolation (l u F z ll uu h e : Int)
 (h1 : l≤z) (h2 : z≤u) (h3:ll≤F) (h4:F≤uu) (h5:uu-ll≤h)
 (h6 : u-uu≤e) (h7:ll-l≤e) :
 z-F≤e+h ∧ F-z≤e+h := by omega
theorem interval_difference_two_endpoints (z w a b e : Int)
 (h1 : z-a≤e) (h2:a-z≤e) (h3:w-b≤e) (h4:b-w≤e) :
 (z-w)-(a-b)≤2*e ∧ (a-b)-(z-w)≤2*e := by omega
theorem exact_threshold_grid_outward_cap (s t d : Int) (h:s≤t) (k:t-s≤d) :
 0≤t-s ∧ t≤s+d := by omega
theorem physical_gap_not_wrapped_main_clock (k : Nat) (hk:k>1) :
 1%k≠0 ∧ (k*1)%k=0 := by simp [Nat.mod_eq_of_lt hk]

#print axioms Fejer_diagonal_and_both_off_diagonals
#print axioms crossing_distinct_horizontal_sheets
#print axioms equal_net_horizontal_after_pairing
#print axioms nonzero_net_group_character_test
#print axioms reciprocal_auxiliary_phase_slope
#print axioms oblique_specialization
#print axioms distinct_dot_sep_in_two_coordinates
#print axioms bounded_auxiliary_duration
#print axioms conditional_weight_decomposition
#print axioms adaptive_label_TV_triangle
#print axioms measurable_pushforward_each_event
#print axioms adaptive_mass_floor
#print axioms per_state_mesh_interpolation
#print axioms interval_difference_two_endpoints
#print axioms exact_threshold_grid_outward_cap
#print axioms physical_gap_not_wrapped_main_clock
end Bgs.UnheatedSpectralPinchingAndPalmFinite
