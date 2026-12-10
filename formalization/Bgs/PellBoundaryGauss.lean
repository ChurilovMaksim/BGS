import Bgs.PellMarkedResponse
/-! Raw adjugate phase and small-fibre checks for the strict Pell boundary.
No finite sine/cosine, mask quadrature, or complete physical sign is deduced
inside this file; these are independently outward-bounded in the replay. -/
set_option autoImplicit false
namespace Bgs.PellBoundaryGauss
open Bgs.PrimitiveEdgeFourierVariance
open Bgs.PellMarkedResponse

/-- The nonzero quadratic phase has the minus sign from raw shift-clock multiplication. -/
theorem adjugate_pairing (a b k l : Int) :
    l*(a*k-b*l)-k*(-2*b*k+a*l) = -b*(l*l-2*k*k) := by grind

/-- Multiplication by the adjugate of the divided Pell matrix. -/
theorem divided_inverse (a b k l : Int) :
    a*(a*k-b*l)+b*(-2*b*k+a*l) = (a*a-2*b*b)*k ∧
    2*b*(a*k-b*l)+a*(-2*b*k+a*l) = (a*a-2*b*b)*l := by grind

/-- The raw input-n signed sum multiplying pi²sqrt(2)/16 in the one-step
endpoint: multiply all Fourier coefficients by 4000 before summing. -/
def endpointSum : Int :=
  (support.map fun n =>
    if n.2.natAbs == 1 then
      (raw n).1 * (f n - 8*n.1*n.2) * (if n.1%2 == 0 then 1 else -1)
    else 0).sum

set_option maxHeartbeats 16000000
set_option maxRecDepth 10000

theorem signed_endpoint_coefficient :
    endpointSum = 288 ∧ 2000*endpointSum = 9*(16*(4000:Int)) := by decide

/-- Direct trace-superoperator propagation at N=7, including the two
nonzero native labels (±7,0) which reduce to the zero Weyl label. -/
def explicit7 (j : Nat) (n : Mode) : List Int :=
  (List.range 49).filterMap fun (h : Nat) =>
    let p : Int := Int.ofNat (h/7)
    let s : Int := Int.ofNat (h%7)
    let w : Mode := match j with
      | 0 => (p,s)
      | 1 => (3*p+2*s,4*p+3*s)
      | _ => (17*p+12*s,24*p+17*s)
    if (p-w.1-n.1)%7 == 0 && (s-w.2-n.2)%7 == 0 then
      some ((4*(n.2*p-n.1*s)) % 7)
    else none

def closed7 (j : Nat) (n : Mode) : List Int :=
  if j == 0 then
    if n.1%7 == 0 && n.2%7 == 0 then List.replicate 49 0 else []
  else [((if j == 1 then 5 else 2)*(n.2*n.2-2*n.1*n.1))%7]

theorem original_small_fibre_phases :
    (List.range 3).all (fun j => support.all fun n =>
       explicit7 j n == closed7 j n) = true := by decide

def firstResidues : List Nat :=
    ((List.range 22).map (fun i => 3+2*i)).map (fun r => u r % r)
theorem finite_native_boundary_residues :
    firstResidues = [1,1,1,7,1,1,2,1,1,14,1,16,16,1,1,7,34,1,20,1,1,38] := by decide

#print axioms adjugate_pairing
#print axioms divided_inverse
#print axioms signed_endpoint_coefficient
#print axioms original_small_fibre_phases
#print axioms finite_native_boundary_residues
end Bgs.PellBoundaryGauss
