import Std
/- Exact finite affine-word histograms at p=7, K=3, through fourth order.
   These are finite certificates, not the analytic global semicircle theorem. -/
namespace Bgs.MagneticTraceSmall
set_option maxRecDepth 100000
set_option maxHeartbeats 0
structure State where
  u : Int
  v : Int
  l : Int
  d : Int
  deriving Repr

def letters : List (Int × Int) :=
  [(-1,1),(-1,4),(-1,2),(1,1),(1,4),(1,2)]

def step (s : State) (z : Int × Int) : State :=
  let e := z.1
  let h := z.2
  {u := (h*s.u)%7, v := (h*(s.v-e))%7,
   l := (s.l+e*s.u)%7, d := (s.d+e*s.v-4)%7}

def states : Nat → List State
  | 0 => [{u:=1,v:=0,l:=0,d:=0}]
  | m+1 => (states m).flatMap (fun s => letters.map (step s))

def coefficient (s : State) (t : Int) : Int :=
  (List.range 7).foldl (fun acc k =>
    let x : Int := Int.ofNat k
    let pos : Int := if (s.u*x+s.v)%7=x ∧ (s.l*x+s.d)%7=t then 1 else 0
    let neg : Int := if (-s.u*x+s.v)%7=x ∧ (-s.l*x+s.d)%7=t then 1 else 0
    acc+pos-neg) 0

def histogram (m : Nat) : List Int :=
  (List.range 7).map (fun t => (states m).foldl (fun a s => a+coefficient s (Int.ofNat t)) 0)

def canonical (m : Nat) : List Int :=
  let c := histogram m
  c.map (fun a => a-c.getD 6 0)

/- On the one-dimensional odd block at p=7,K=3,
A_q=(z^2+z^5-z-z^6-1)/3, z=e_7(q).
Hence the trace histogram is 2 times the m-th cyclic power of S.
This calculation is independent of affine-word enumeration. -/
def baseCoefficients : List Int := [-1,-1,1,0,0,1,-1]

def cyclicConvolution (a b : List Int) : List Int :=
  (List.range 7).map (fun t =>
    (List.range 7).foldl (fun acc j =>
      acc + a.getD j 0 * b.getD ((t+7-j)%7) 0) 0)

def coefficientPower : Nat -> List Int
  | 0 => [1,0,0,0,0,0,0]
  | m+1 => cyclicConvolution (coefficientPower m) baseCoefficients

def closedCanonical (m : Nat) : List Int :=
  let c := (coefficientPower m).map (fun x => 2*x)
  c.map (fun x => x-c.getD 6 0)

theorem first_closed_anchor : closedCanonical 1 = [0,0,4,2,2,4,0] := by decide +kernel
theorem trace1 : canonical 1 = closedCanonical 1 := by decide +kernel
theorem trace2 : canonical 2 = closedCanonical 2 := by decide +kernel
theorem trace3 : canonical 3 = closedCanonical 3 := by decide +kernel
/-- Evaluate each one of the seven exact coefficients once, rather than
    recomputing the full histogram inside the canonical normalization. -/
private theorem coefficient_sum_four_0 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 0)) 0 = 58 := by
  decide +kernel

private theorem coefficient_sum_four_1 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 1)) 0 = 6 := by
  decide +kernel

private theorem coefficient_sum_four_2 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 2)) 0 = -16 := by
  decide +kernel

private theorem coefficient_sum_four_3 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 3)) 0 = -18 := by
  decide +kernel

private theorem coefficient_sum_four_4 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 4)) 0 = -18 := by
  decide +kernel

private theorem coefficient_sum_four_5 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 5)) 0 = -16 := by
  decide +kernel

private theorem coefficient_sum_four_6 :
    (states 4).foldl (fun a s => a + coefficient s (Int.ofNat 6)) 0 = 6 := by
  decide +kernel

private theorem histogram_four_exact : histogram 4 = [58,6,-16,-18,-18,-16,6] := by
  unfold histogram
  rw [show List.range 7 = [0,1,2,3,4,5,6] by decide]
  simp only [List.map_cons, List.map_nil, coefficient_sum_four_0, coefficient_sum_four_1, coefficient_sum_four_2, coefficient_sum_four_3, coefficient_sum_four_4, coefficient_sum_four_5, coefficient_sum_four_6]

theorem trace4 : canonical 4 = closedCanonical 4 := by
  rw [canonical, histogram_four_exact]
  decide +kernel
#print axioms first_closed_anchor
#print axioms trace1
#print axioms trace2
#print axioms trace3
#print axioms trace4
end Bgs.MagneticTraceSmall
