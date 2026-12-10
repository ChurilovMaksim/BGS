import Bgs.PrimitiveEdgeFourierVariance

/-! Exact sorted-clock third Haar correlation checks for the ordinary
midpoint Fourier force D=(g_q-g_p)/2 at zero coupling. π/4000 is stripped.
The analytic separation of the two outer gaps (g,h≤2), the physical-scale
pressure comparison, and the quantum local limit theorem are not formalized. -/
set_option autoImplicit false
namespace Bgs.EdgeSkewCoefficient
open PrimitiveEdgeFourierVariance

def src (n : Mode) : GI :=
  let w := n.1-n.2
  let c := coeff n
  (-w*c.2,w*c.1)
def cmul (a b : GI) : GI :=
  (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def sourceTable : List (Mode × GI) :=
  (support.filter fun n => src n != (0,0)).map fun n => (n, src n)

-- Sum in (clock 0, clock g, clock g+h) order. The missing earliest
-- frequency is exactly minus the sum of the two later transported modes.
def row (g h : Nat) : Nat × GI := Id.run do
  let ns := sourceTable
  let ys := ns.map fun ⟨m,c⟩ => (iterate (g+h) m,c)
  let mut count : Nat := 0
  let mut z : GI := (0,0)
  for ⟨n,a⟩ in ns do
    let t := iterate g n
    for ⟨u,b⟩ in ys do
      let k : Mode := (-t.1-u.1,-t.2-u.2)
      if k.1.natAbs ≤ 9 && k.2.natAbs ≤ 1 then
        let c := src k
        if c != (0,0) then
          let res := cmul (cmul a b) c
          count := count + 1
          z := (z.1+res.1,z.2+res.2)
  return (count,z)
def rows : List (Nat × GI) :=
  (List.range 3).flatMap fun g => (List.range 3).map fun h => row g h

set_option maxHeartbeats 100000000
set_option maxRecDepth 1000000

theorem finite_native_support : sourceTable.length = 30 := by decide
theorem sorted_native_correlations :
  rows = [(318,(-15456000,0)),(32,(75275040,0)),(0,(0,0)),
          (0,(0,0)),(2,(-14352000,0)),(0,(0,0)),
          (0,(0,0)),(0,(0,0)),(0,(0,0))] := by decide

-- Tie multiplicity one, one equal pair three, all distinct six.
theorem ordered_integer_sum :
    (-15456000:Int) + 3*75275040 - 6*14352000 = 124257120 ∧
    318 + 3*32 + 6*2 = (426:Nat) ∧
    124257120 * 400000000 = 776607 * (4000:Nat)^3 ∧
    3*75275040 - 12*14352000 = (53601120:Int) := by decide

-- Last Cauchy margin after denominator clearance.
-- err=(6*.06)*10^42/(10^61-1), no floating point.
theorem cauchy_and_winding :
    36*(10:Nat)^63 < 3700*(10^61-1) ∧
    (3-1:Int)*(3-1)-2*4 = -4 := by decide

#print axioms finite_native_support
#print axioms sorted_native_correlations
#print axioms ordered_integer_sum
#print axioms cauchy_and_winding
end Bgs.EdgeSkewCoefficient
