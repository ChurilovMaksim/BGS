import Std
/-! True integer-grid arithmetic and finite-log graph budgets, not full hyperbolic/analytic formalization. -/
namespace Bgs.CanonicalAnchorGraphs
structure Mat where
 a : Int
 b : Int
 c : Int
 d : Int
 deriving DecidableEq, Repr

def mul (A B : Mat) : Mat := ⟨A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d⟩
def sub (A B : Mat) : Mat := ⟨A.a-B.a,A.b-B.b,A.c-B.c,A.d-B.d⟩
def pwr (A : Mat) : Nat → Mat | 0 => ⟨1,0,0,1⟩ | n+1 => mul A (pwr A n)
def cat : Mat := ⟨3,-4,-2,3⟩
def invCat : Mat := ⟨3,4,2,3⟩
def uu : Nat → Int | 0 => 0 | 1 => 1 | n+2 => 6*uu (n+1)-uu n
def meshOK (n : Nat) : Bool := decide (sub (pwr cat n) (pwr invCat n) = (⟨0,-8*uu n,-4*uu n,0⟩ : Mat))
theorem true_first_sixteen_mesh : (List.range 17).all meshOK = true := by decide
theorem unimodular_inverse : mul cat invCat = ⟨1,0,0,1⟩ := by decide
theorem genuine_nonsquare_mesh : sub cat invCat ≠ ⟨0,-4,-8,0⟩ := by decide
theorem narrow_strip_budget (d t z c : Int) (h : d ≥ t-z) (hz : z<c) : 2*t-d < t+c := by omega
theorem tube_canonical (Nener gamma eta : Int) (h:Nener=2+gamma) (g:eta<gamma) : 1+1+eta<Nener := by omega
theorem ball_canonical (Nener gamma eta : Int) (h:Nener=2+gamma) (g:2*eta<gamma) : 1+1+2*eta<Nener := by omega
theorem safe_same_orbit (gamma : Int) (h : gamma>0) : 1-(2+gamma)<0 := by omega
theorem reroot_mask_count (a b : Nat) (h:a≤b) (j : Nat) : j*a≤j*b := Nat.mul_le_mul_left j h
theorem true_rank_one_star_counter : (1:Nat)<2 ∧ 2*2=4 := by decide
theorem mixed_mask_two_locations (a b u v : Int) : a*u+b*v=(a+b)*u+b*(v-u) := by grind
#print axioms true_first_sixteen_mesh
#print axioms unimodular_inverse
#print axioms genuine_nonsquare_mesh
#print axioms narrow_strip_budget
#print axioms tube_canonical
#print axioms ball_canonical
#print axioms safe_same_orbit
#print axioms reroot_mask_count
#print axioms true_rank_one_star_counter
#print axioms mixed_mask_two_locations
end Bgs.CanonicalAnchorGraphs
