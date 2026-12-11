import Std

/-! Exact finite modular transports and native sheet examples.
The operator estimates and analytic limit are not formalized here. -/

namespace Bgs.GeneralDirichletSheet
set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 10000000

def chirp (hc a d x y : Int) : Int := hc*(-a*x*x+2*x*y-d*y*y)

def egorovFinite (n h hc a b c d : Int) (m : Nat) : Bool :=
  let labels := (List.range m).map Int.ofNat
  labels.all fun k => labels.all fun z => labels.all fun x => labels.all fun y =>
    let K := a*k+b*z
    let Z := c*k+d*z
    (chirp hc a d x (y-z)+k*(y-h*z)-chirp hc a d (x+Z) y-K*(x+h*Z))%n == 0

theorem single_sheet_odd_grid : egorovFinite 3 2 2 2 1 1 1 3 = true := by decide
theorem native_four_sheets : egorovFinite 5 3 2 3 2 4 3 5 = true := by decide
theorem native_negative_polarization : egorovFinite 5 3 3 3 (-2) (-4) 3 5 = true := by decide
theorem native_optimal_two_sheets : egorovFinite 5 3 1 3 (-4) (-2) 3 5 = true := by decide
theorem three_sheets : egorovFinite 7 4 6 1 1 3 4 7 = true := by decide

def perm (n a : Int) (m : Nat) : Bool :=
  let xs := (List.range m).map Int.ofNat
  (xs.map (fun x => a*x%n)).all (fun z => xs.contains z) &&
  ((xs.map (fun x => a*x%n)).eraseDups == (xs.map (fun x => a*x%n)))

theorem native_sheet_character_permutation : perm 4 3 4 = true := by decide
theorem five_sheet_character_permutation : perm 5 3 5 = true := by decide

end Bgs.GeneralDirichletSheet

#print axioms Bgs.GeneralDirichletSheet.single_sheet_odd_grid
#print axioms Bgs.GeneralDirichletSheet.native_four_sheets
#print axioms Bgs.GeneralDirichletSheet.native_negative_polarization
#print axioms Bgs.GeneralDirichletSheet.native_optimal_two_sheets
#print axioms Bgs.GeneralDirichletSheet.three_sheets
#print axioms Bgs.GeneralDirichletSheet.native_sheet_character_permutation
#print axioms Bgs.GeneralDirichletSheet.five_sheet_character_permutation
