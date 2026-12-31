import Lean
/- Exact finite graph coordinates and projector scalar algebra; no semiclassical estimates assumed to have been formalized. -/
namespace Bgs.NativeFourNonlinearSpectralBlocksFinite
abbrev Z4 := Int × Int × Int × Int
abbrev Z3 := Int × Int × Int
def div4 (a b k : Int) : Z4 := (a,b,k-a,-k-b)
def recover (x : Z4) : Z3 := (x.1,x.2.1,x.1+x.2.2.1)
theorem free_endpoints_inverse (a b k : Int) : recover (div4 a b k) = (a,b,k) := by
 simp [div4,recover]; omega
theorem full_lattice (a b c d : Int) (h : a+b+c+d=0) :
 div4 a b (a+c)=(a,b,c,d) := by
 simp [div4]; omega
theorem oriented_path_tree (a b c : Int) : a+(b-a)+(c-b)+(-c)=0 := by omega
theorem connected_phase_net_invariant (a u k : Int) :
 (a+u)+(k-(a+u))=a+(k-a) := by omega
theorem minimum_pair_no_internal_repeat (i j k l : Nat) (hik : i<k) (hkl : k<l)
 (hlj : l<j) : l-k<j-i := by omega
theorem adjacent_coordinate_external (i j k : Nat) (hik : i<k) (hkj : k<j)
 (a b : Int) : (k-i<j-i ∧ j-k<j-i) ∧ (a+b)-a=b := by omega
theorem centered_four_reference (p q : Rat) :
 p^2*q^2+q^2*(p-p^2)+p^2*(q-q^2)=p*q*(p+q-p*q) := by grind
theorem centered_commutator (p q : Rat) :
 2*p*q-2*(p*q*(p+q-p*q))=2*p*(1-p)*q*(1-q) := by grind
theorem half_projection_reference :
 ((1:Rat)/2)*((1:Rat)/2)*((1:Rat)/2+(1:Rat)/2-((1:Rat)/2)*((1:Rat)/2))=3/16 := by grind
theorem half_commutator_reference : 2*((1:Rat)/2)^4=1/8 := by grind
#print axioms free_endpoints_inverse
#print axioms full_lattice
#print axioms oriented_path_tree
#print axioms connected_phase_net_invariant
#print axioms minimum_pair_no_internal_repeat
#print axioms adjacent_coordinate_external
#print axioms centered_four_reference
#print axioms centered_commutator
#print axioms half_projection_reference
#print axioms half_commutator_reference
end Bgs.NativeFourNonlinearSpectralBlocksFinite
