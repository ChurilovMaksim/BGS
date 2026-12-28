import Std
/-! Finite contents of the physical defect-island proof. The two exact lattice phase
  seams and root-centered quadratic remainder, cyclic packing/entropy prices, and one
  exact Boolean moment inversion are checked. Analytic SBP, dynamics and limiting
  statements are the independent mathematical proof, not claims about this module. -/
namespace BGS.NativeFullPinStationaryIslandsFinite
/-- Eight times the actual bare generating quadratic. -/
def q8 (x y : Int) : Int := -3*x*x+2*x*y-3*y*y
theorem comb_eta (x y : Int) :
    q8 (x+1) (y+3) = q8 x y - 16*y - 24 := by grind [q8]
theorem comb_sigma (x y : Int) :
    q8 x (y+4) = q8 x y + 8*x -24*y-48 := by grind [q8]
theorem centered_generating_action (x y u v : Int) :
    q8 (x+u) (y+v) = q8 x y + (-6*x+2*y)*u + (2*x-6*y)*v + q8 u v := by
  grind [q8]
theorem selected_open_vertices (v : Nat) : v ≤ 3*((v+2)/3) := by omega
theorem greedy_cyclic_packing (m s : Nat) (afterCover : m ≤ 5*s) :
    m/5 ≤ s := by omega
/-- The selected-center saving beats all internal dimensions and endpoint Schur loss. -/
theorem arbitrary_open_island_power (v selected p : Nat) (h : v ≤ 3*selected) :
    p*v+v ≤ (3*(p+1))*selected := by
  calc p*v+v = (p+1)*v := by grind
       _ ≤ (p+1)*(3*selected) := Nat.mul_le_mul_left _ h
       _ = (3*(p+1))*selected := by grind
/-- The smallest genuinely overlapping mark system: both adjacent moments must be paid. -/
theorem two_site_signed_partition (a b ab total : Int) :
    (total-a-b+ab)+(a-ab)+(b-ab)+ab=total := by omega
theorem two_separated_shores (x y r s : Int) :
    (x+r)*(y+s)-x*y=x*s+r*y+r*s := by grind
end BGS.NativeFullPinStationaryIslandsFinite
#print axioms BGS.NativeFullPinStationaryIslandsFinite.comb_eta
#print axioms BGS.NativeFullPinStationaryIslandsFinite.comb_sigma
#print axioms BGS.NativeFullPinStationaryIslandsFinite.centered_generating_action
#print axioms BGS.NativeFullPinStationaryIslandsFinite.selected_open_vertices
#print axioms BGS.NativeFullPinStationaryIslandsFinite.greedy_cyclic_packing
#print axioms BGS.NativeFullPinStationaryIslandsFinite.arbitrary_open_island_power
#print axioms BGS.NativeFullPinStationaryIslandsFinite.two_site_signed_partition
#print axioms BGS.NativeFullPinStationaryIslandsFinite.two_separated_shores
