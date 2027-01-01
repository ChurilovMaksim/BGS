import Std

/-! Scoped exact rational identities for the actual tag-package proofs.
No formalization of physical geometry, analytic convergence, native spectrum,
Fredholm product or BGS is claimed here. -/

theorem two_colored_transposition_factor :
    (3:Rat)*2*2/24 = 1/2 := by grind

theorem tag_zero_clock_mass (L : Rat) (h : L ≠ 0) :
    L*(L-1)/2 + L^2*(-(L-1)/(2*L)) = 0 := by grind

theorem exact_universal_R_numerator (x T T' : Rat) :
    (1-x*T)*(1-x*T')-(1-x)*(1-x*T*T') = x*(1-T)*(1-T') := by grind

theorem negative_three_center_sum :
    (6:Rat)*(2*(-1)+2*1+2*(-1)) = -12 := by grind

theorem positive_three_center_sum :
    (6:Rat)*(2*1+2*1+2*1) = 36 := by grind

theorem high_core_reflect_impossible (m p r u v N : Rat)
    (hp : p > 5*N/4) (hm : m ≤ 7*N/4)
    (hr : m ≥ p+r) (hu : u ≤ r) (hv : v ≤ r)
    (he : m = p+r+N-u-v) : False := by grind

theorem high_core_all_direct_admitted (m p r u v N : Rat)
    (hp : p > 5*N/4) (hm : m ≤ 7*N/4)
    (hu : u ≤ r) (hv : v ≤ r) (he : m = p+r) :
    u+v < N := by grind

theorem reflected_mixed_log_moments (k0 k1 k2 : Rat)
    (h0 : k0=0) (h1 : k1=0) (h2 : k2=0) :
    (-k0)^2+k0=0 ∧ -k1=0 ∧ 2*(-k0)^2+k2=0 := by grind

theorem seam_reflect_weight (A B N d : Rat) (h : A+B=N-d) :
    (N-A)*(N-B)=A*B+N*d := by grind

theorem near_seam_impulse_telescopes (a b c : Rat) :
    (a-b)+(b-c)=a-c := by grind

#print axioms two_colored_transposition_factor
#print axioms tag_zero_clock_mass
#print axioms exact_universal_R_numerator
#print axioms negative_three_center_sum
#print axioms positive_three_center_sum
#print axioms high_core_reflect_impossible
#print axioms high_core_all_direct_admitted
#print axioms reflected_mixed_log_moments
#print axioms seam_reflect_weight
#print axioms near_seam_impulse_telescopes
