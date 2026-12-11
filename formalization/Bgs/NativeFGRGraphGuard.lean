import Bgs.PrimitiveEdgeFourierVariance

/-!
Selected exact obligations for the native axis-seed and FGR calculation.
This is a finite arithmetic check, not a proof of operator perturbation,
the graph Poincaré inequality, or any ordered-clock limit.
-/
set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

namespace Bgs.NativeFGRGraphGuard
open Bgs.PrimitiveEdgeFourierVariance

def axes : List Mode := [(1,0),(-1,0),(0,1),(0,-1)]

def cat (n : Mode) : Mode := (3*n.1+2*n.2,4*n.1+3*n.2)
def catInv (n : Mode) : Mode := (3*n.1-2*n.2,-4*n.1+3*n.2)

def finiteOrbit (n : Mode) : List Mode :=
  [n,cat n,cat (cat n),cat (cat (cat n)),
   catInv n,catInv (catInv n),catInv (catInv (catInv n))]

theorem exact_axis_coeffs : axes.map coeff = [(200,-20),(200,20),(-12,-16),(-12,16)] :=
  by decide

theorem finite_seed_isolation :
    axes.all (fun n => (support.filter (fun k => (finiteOrbit n).contains k)) == [n]) = true :=
  by decide

theorem full_orbit_search_margin : (5 : Nat)^4 > 200 := by decide

theorem coefficient_and_graph_margin :
    (16 : Nat)*2 = 32 ∧ (2 : Nat)*(3+6) = 18 ∧ (9 : Nat) < 16 ∧
    (12 : Nat)^2 + 16^2 = 400 ∧ (4000 : Nat)^2 = 40000*400 := by decide

theorem Schur_constants :
    (225 : Nat)*22*30+15*14000*30+15*21*225+1125 < 7000000 ∧
    (15 : Nat)^2+2*15^2*21 < 10000 ∧
    (15 : Nat)^2*21^2 < 100000 ∧
    (22 : Nat)*30*21 < 14000 ∧
    (20 : Nat)*(1000000+30)*22 < 21*1000000*21 := by decide

/-- All denominators have been cleared. The left sides are monotone in N. -/
def inwardMargin (N : Nat) : Prop :=
  let d := (10 : Nat)^80
  6000*N^6 < 2*d^2 ∧
  6000*N^6 < d^2 ∧
  80000*N^3*(28000000*N*d + (60000000*N^4 + 2436000000)*N^2) < d^2

theorem literal_margin_100000 : inwardMargin 100000 := by unfold inwardMargin; decide
theorem literal_margin_extended : inwardMargin (2*10^16) := by unfold inwardMargin; decide

#print axioms exact_axis_coeffs
#print axioms finite_seed_isolation
#print axioms full_orbit_search_margin
#print axioms coefficient_and_graph_margin
#print axioms Schur_constants
#print axioms literal_margin_100000
#print axioms literal_margin_extended

end Bgs.NativeFGRGraphGuard
