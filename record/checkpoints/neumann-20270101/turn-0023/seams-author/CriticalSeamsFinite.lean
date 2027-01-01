import Std
namespace BGS.CriticalSeams

theorem path_vertices (k : Nat) (h : 3≤k) : k≤3*(k-2) := by omega
theorem isolated_bound (m a l k : Int) (h : m≤l+k) : m-(l+k-a)≤a := by omega
theorem overbooked_three (m l : Int) (h : 3*l>m) : 0<3*l-m := by omega
theorem exact_two_negative : (2:Int) - 1 = 1 ∧ (2:Int) + 1 ≠ 1 := by decide
theorem two_thresholds (p b : Int) (h₁ : 0<p+b) (h₂ : p+b≤3) :
    0<3*p-(p-2*b) ∧ 3*p-(p-2*b)≤6 := by omega
theorem perturbative_renewal (x e k : Int) (h : x≤k+e) (hu:e≤2) : x≤k+2 := by omega
theorem cap_half_shore_rank (m l c : Int) (hc : 2*c≤2*l-m) :
    2*(m-l+c)≤m := by omega
theorem fraction_point_four_one_two :
    (1763:Nat)*88+1<380*412 := by decide
theorem physical_convolution_numerical : 4^2*11 < 10^2*2 := by decide
theorem proper_floor_budget : (88:Nat)*50>38*100 := by decide
#print axioms path_vertices
#print axioms isolated_bound
#print axioms overbooked_three
#print axioms exact_two_negative
#print axioms two_thresholds
#print axioms perturbative_renewal
#print axioms cap_half_shore_rank
#print axioms fraction_point_four_one_two
#print axioms physical_convolution_numerical
#print axioms proper_floor_budget
end BGS.CriticalSeams
