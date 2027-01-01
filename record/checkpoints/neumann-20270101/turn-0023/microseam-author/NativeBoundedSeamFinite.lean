import Std
/-! Finite algebra/time components only; no claim to a Lean proof of Anosov holonomy or the oscillatory limiting theorem. -/
namespace BGS.BoundedSeam
abbrev Z2 := Int × Int
def L (x : Z2) : Z2 := (3*x.1-4*x.2,-2*x.1+3*x.2)
def S (x : Z2) : Z2 := (3*x.1+4*x.2,2*x.1+3*x.2)
theorem true_inverse_cat (p : Z2) : S (L p)=p ∧ L (S p)=p := by
  rcases p with ⟨x,y⟩
  simp only [L,S,Prod.mk.injEq];omega

theorem actual_even_lattice (p : Z2) : (L p).1%2=p.1%2 ∧ (L p).2%2=p.2%2 := by
  rcases p with ⟨x,y⟩
  simp only [L];omega

def quadr (u v : Int) := u*v
/-- Integer numerator of the odd comb winding quadratic, including the bilinear relative sign. -/
theorem full_deck_half_sign (u v a b : Int) :
  quadr (u+a) (v+b)-quadr u v-quadr a b-(u*b-a*v)=2*(a*v) := by
  simp only [quadr,Int.add_mul,Int.mul_add]; omega

def propagate {α : Type} (step : α → α) : Nat → α → α
 | 0, x => x
 | n+1, x => step (propagate step n x)
theorem same_rail_cocycle {α : Type} (step : α→α) (k l : Nat) (x : α) :
  propagate step (k+l) x=propagate step l (propagate step k x) := by
  induction l with
  | zero => rfl
  | succ l ih => exact congrArg step ih

def shifted (d : Int) (old new loc : Int) := new+d-old+loc
/-- Two regional shifts are exact opposites when the two original orbit reference strips are restored. -/
theorem matched_short_rail_time (m k : Int) (d : Int) : k+d+(m-k)-d=m := by omega

theorem two_transverse_seams_sign (p q u v : Int) :
   shifted p p q u + shifted (-p) q p v =u+v := by simp only [shifted];omega

def quadPhase (a u s : Int) := (a-1)*u*s
/-- The area of the ribbon in original stable/unstable coordinates for an affine amplifier, written without division. -/
theorem affine_flux (a s u v : Int) :
  quadPhase a v s-quadPhase a u s=(a-1)*(v-u)*s := by
  simp only [quadPhase,Int.mul_sub,Int.sub_mul]

theorem half_balance_lag_distance (s₁ s₂ t₁ t₂ d a b : Int)
  (h : d=(t₂-t₁)-(s₂-s₁)) (x : (s₂-s₁)-(t₂-t₁)≤a+b)
  (y : (t₂-t₁)-(s₂-s₁)≤a+b) : -(a+b)≤d ∧ d≤a+b := by omega

theorem free_reroots (m patterns : Nat) : m*(m*patterns) = m*m*patterns := by
  exact (Nat.mul_assoc _ _ _).symm

theorem bad_parity_literal : (1: Int)%2 ≠ 0 ∧ ((41: Int)*1)%2=1 := by decide
#print axioms true_inverse_cat
#print axioms actual_even_lattice
#print axioms full_deck_half_sign
#print axioms same_rail_cocycle
#print axioms matched_short_rail_time
#print axioms two_transverse_seams_sign
#print axioms affine_flux
#print axioms half_balance_lag_distance
#print axioms free_reroots
#print axioms bad_parity_literal
end BGS.BoundedSeam
