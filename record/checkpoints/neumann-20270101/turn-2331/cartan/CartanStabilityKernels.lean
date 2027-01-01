import Std
namespace CartanStability
open Lean.Grind

section Noncommutative
variable {R : Type} [Ring R]
def comm (A B : R) := A*B-B*A
def jordan₂ (A B : R) := A*B+B*A

/-- Without division by 2: the ordinary commutator is an exact derivation
of the matrix Jordan product in every associative ring, not only in a test size. -/
theorem derivation_jordan (A X Y : R) :
    comm A (jordan₂ X Y) = jordan₂ (comm A X) Y + jordan₂ X (comm A Y) := by
  unfold comm jordan₂
  grind
theorem derivation_multiply (A X Y : R) :
    comm A (X*Y) = comm A X * Y + X * comm A Y := by
  unfold comm
  grind
theorem bracket_jacobi (A X Y : R) :
    comm A (comm X Y) = comm (comm A X) Y + comm X (comm A Y) := by
  unfold comm
  grind
theorem associative_recovery (X Y : R) : jordan₂ X Y + comm X Y = X*Y+X*Y := by
  unfold comm jordan₂
  grind
theorem subtract_central_jordan (A J Z : R) (h : A*Z=Z*A) :
    comm A (J-Z) = comm A J := by
  unfold comm
  calc
    _ = (A*J-J*A) - (A*Z-Z*A) := by grind
    _ = _ := by rw [h]; grind
theorem negative_inputs_comm (X Y : R) : comm (-X) (-Y)=comm X Y := by
  unfold comm
  grind
theorem negative_inputs_jordan (X Y : R) : jordan₂ (-X) (-Y)=jordan₂ X Y := by
  unfold jordan₂
  grind
theorem changed_comm_slots (X Y X' Y' : R) :
    comm X Y - comm X' Y' = comm (X-X') Y + comm X' (Y-Y') := by
  unfold comm
  grind
theorem two_gate_phase (v w U V : R) :
    v*(U*V)*w - (v*U*w)*(v*V*w) = v*U*(1-w*v)*V*w := by grind
theorem two_slot_product (x y u v : R) :
    x*y-u*v=x*(y-v)+(x-u)*v := by grind
theorem isotypic_transport (g H P Q : R) (h : H*P=Q*H) :
    g*P-Q*g=(g-H)*P-Q*(g-H) := by
  calc
    _ = (g*P-Q*g) - (H*P-Q*H) := by rw [h]; grind
    _ = _ := by grind
end Noncommutative

theorem su3_cubic_nonzero : (1:Int)^3 + 1^3 + (-2)^3 = -6 := by decide
theorem su2_cubic_zero (x : Int) : x^3+(-x)^3=0 := by grind
theorem jordan_variance_floor (r : Nat) (h : 8≤r) : 10*r≤16*(r-3) := by omega
theorem lie_variance_ceiling (r : Nat) (h : 8≤r) : 8*(r+1)≤9*r := by omega
theorem centered_log_winding (sum period winding : Int) (h : sum=period*winding) :
    sum-winding*period=0 := by grind
theorem component_giant_cost (D large other : Nat) (h : 3*D<4*large)
    (h' : large+other≤D) : D<2*(large-other) := by omega
theorem projection_giant_unique (D a b : Nat) (h : 3*D<4*a) (h' : a+b≤D) :
    4*b<D := by omega
theorem explicit_cartan_constant : 126*(15*10*2+1)<4*10000 := by decide

#print axioms derivation_jordan
#print axioms derivation_multiply
#print axioms bracket_jacobi
#print axioms associative_recovery
#print axioms subtract_central_jordan
#print axioms negative_inputs_comm
#print axioms negative_inputs_jordan
#print axioms changed_comm_slots
#print axioms two_gate_phase
#print axioms two_slot_product
#print axioms isotypic_transport
#print axioms su3_cubic_nonzero
#print axioms su2_cubic_zero
#print axioms jordan_variance_floor
#print axioms lie_variance_ceiling
#print axioms centered_log_winding
#print axioms component_giant_cost
#print axioms projection_giant_unique
#print axioms explicit_cartan_constant
end CartanStability
