import Lean
namespace Bgs.NativeQuadraticQuarticGuard
private def Horner (cs : List Int) (x : Int) : Int :=
  cs.foldr (fun c y => c + x*y) 0
private def L1 (cs : List Int) : Nat := (cs.map Int.natAbs).foldl (· + ·) 0
private def mulLinear (cs : List Int) (h : Int) : List Int :=
  ((cs.map (fun x => -h*x)) ++ [0]).zipWith (· + ·) (0 :: cs)
private def modes : List Int := [-9,-8,-7,-6,-5,-2,-1,1,2,5,6,7,8,9]
private def filterPoly (k : Int) : List Int :=
  (modes.filter (· != k)).foldl mulLinear [0,0,1]
theorem filter_poly_one_exact : filterPoly 1 = [0,0,914457600,914457600,-334834704,-334834704,31268056,31268056,-1278337,-1278337,26043,26043,-259,-259,1,1] := by native_decide
theorem filter_poly_two_exact : filterPoly 2 = [0,0,457228800,228614400,-510338952,-255169476,55466642,27733321,-2406536,-1203268,50556,25278,-512,-256,2,1] := by native_decide
theorem filter_poly_one_horner : Horner (filterPoly 1) 1 = 1219276800 := by native_decide
theorem filter_poly_two_horner : Horner (filterPoly 2) 2 = -6706022400 := by native_decide
theorem filter_poly_one_l1 : L1 (filterPoly 1) = 2563730000 := by native_decide
theorem filter_poly_two_l1 : L1 (filterPoly 2) = 1538238000 := by native_decide
theorem integer_carry_identity : 2 + 8*b + 41*b = 49*b + 2 := by omega
theorem integer_carry_margin (b : Nat) (hb : 1 ≤ b) : 49*b + 2 + 31 ≤ 82*b := by omega

#print axioms filter_poly_one_exact
#print axioms filter_poly_two_exact
#print axioms filter_poly_one_horner
#print axioms filter_poly_two_horner
#print axioms filter_poly_one_l1
#print axioms filter_poly_two_l1
#print axioms integer_carry_identity
#print axioms integer_carry_margin
end Bgs.NativeQuadraticQuarticGuard
