import Bgs.PrimitiveEdgeFourierVariance

/-! Exact Pell recurrence, eight full period-two endpoint values reconstructed
from the actual midpoint Fourier symbol, and their scaled exterior determinant.
The finite-coupling analytic disk and infinite-dimensional rank are not formalized. -/
set_option autoImplicit false
namespace Bgs.EdgeFunctionalCalculusArithmetic
open PrimitiveEdgeFourierVariance
abbrev AB := Int × Int
def ad (a b : AB) : AB := (a.1+b.1,a.2+b.2)
def sc (k : Int) (a : AB) : AB := (k*a.1,k*a.2)
def mu (a b : AB) : AB := (a.1*b.1+2*a.2*b.2,a.1*b.2+a.2*b.1)
def pw : AB → Nat → AB
 | _,0 => (1,0)
 | a,n+1 => mu a (pw a n)

def pell : Nat → AB
 | 0 => (1,0)
 | n+1 => let (a,b) := pell n; (3*a+4*b,2*a+3*b)
theorem pell_norm (n : Nat) : (pell n).1^2 - 2*(pell n).2^2 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    obtain ⟨a,b⟩ := pell n
    simp only [pell] at *
    grind

def cyc (x : Mode) : Mode := ((3*x.1+4*x.2)%8,(2*x.1+3*x.2)%8)
-- Twice cosine/sine at eighth roots, encoded in Z[sqrt(2)].
def cs : List AB := [(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)]
def sn : List AB := [(0,0),(0,1),(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1)]
def component (x : Mode) (q : Bool) : AB :=
   (support.map fun n =>
     let z := coeff n
     let t := ((n.1*x.1+n.2*x.2)%8).toNat
     let r := ad (sc (-z.2) (cs.getD t (0,0))) (sc (-z.1) (sn.getD t (0,0)))
     sc (if q then n.1 else n.2) r).foldl ad (0,0)
-- 512000 X_0=4 rawU(x)-3 rawV(x)-rawV(Sx).
def endpoint (x : Mode) : AB :=
  ad (sc 4 (component x true)) (ad (sc (-3) (component x false))
                                   (sc (-1) (component (cyc x) false)))
def reps : List Mode := [(2,0),(2,1),(2,2),(2,3),(2,4),(2,6),(6,1),(6,3)]
def exactPoints : List (AB × AB) :=
 [((12136,0),(-12648,0)),((12240,5),(12240,-117)),
  ((12356,0),(-12700,0)),((12240,117),(12240,-5)),
  ((12344,0),(-12472,0)),((12124,0),(-12420,0)),
  ((-12560,-27),(-12560,107)),((-12560,-107),(-12560,27))]
def moments : Array (Array AB) :=
 (exactPoints.map fun ⟨x,y⟩ =>
   ((List.range 8).map fun j => ad (pw x (j+1)) (pw y (j+1))).toArray).toArray
def exterior : AB := Id.run do
  let A := moments
  let mut ds : Array AB := #[(1,0)]
  for i0 in List.range 255 do
    let mask := i0+1
    let cols := (List.range 8).filter (fun j => mask.testBit j)
    let row := A.getD (cols.length-1) #[]
    let mut s : AB := (0,0)
    for j in cols do
      let v := mu (ds.getD (mask-2^j) (0,0)) (row.getD j (0,0))
      let parity := (cols.filter fun h => h>j).length % 2
      s := ad s (if parity==0 then v else sc (-1) v)
    ds := ds.push s
  return ds.getD 255 (0,0)
def detNum : Int := 1831820813017781309194703338943081590243271028548296949738399159961596378090669749535540673879917369281092939205358877514137600000

set_option maxHeartbeats 150000000
set_option maxRecDepth 1000000
theorem native_full_phase : reps.map (fun x => (endpoint x,endpoint (cyc x))) =
  exactPoints.map (fun ⟨z,w⟩ => (sc 16 z,sc 16 w)) := by decide
theorem scaled_exterior : exterior = (detNum,0) := by native_decide

-- Independent kernel-checkable approximate right inverse, in units 10^-6.
-- Every entry of I-M_0*B has magnitude <.001 at BOTH radical endpoints;
-- together with B's norm bound and the analytic perturbation this alone
-- certifies the literal full rank without relying on native_decide.
def inverseRows : Array (Array Int) :=
 #[#[-192971750752,146993409787,-19987900046,-81984210975,127727145454,-44779962410,-77042569622,142046116403],
   #[-42628405250,380024559503,472169839605,-257058634756,-167253741214,-508192708050,717189191002,-594223456472],
   #[3759367422925,-2903212069897,202332106956,1797018288303,-2633587322441,884232095723,1513165224845,-2619321263089],
   #[820486575859,-7607414337989,-9452814683624,5405471181773,2886334492766,10149609808067,-14042031072681,11840091714617],
   #[-24367447855505,19096269122999,-28513934371,-13056758065759,18129475604007,-5812348139816,-9936097256951,15975457032083],
   #[-5164406481466,50690531581010,63198450656932,-37907868202970,-16100994126982,-67497168008742,91551468217921,-78768830117871],
   #[52542258780045,-41829081292304,-2881397187471,31470916470571,-41661064783887,12716211612838,21817101986122,-32175026100475],
   #[10590254810035,-112427890989277,-141099829425850,88644238117189,28612031898275,149462819449023,-198749741013761,174966144215419]]
def K : Int := 1000000
def Den : Int := 2*32000^8
def scaleRoot : Int := 10^40
def sqrtLo : Int := 14142135623730950488016887242096980785696
def defect (i j : Nat) : AB :=
 let a := moments.getD i #[]
 let r := ((List.range 8).map (fun h =>
    sc (((inverseRows.getD h #[]).getD j 0)*(32000:Int)^(7-h)) (a.getD h (0,0)))).foldl ad (0,0)
 ad r (if i==j then (-Den*K,0) else (0,0))
def oneDefect (i j : Nat) : Bool :=
 let u := defect i j
 let lim := Den*K*scaleRoot
 [sqrtLo,sqrtLo+1].all (fun t =>
    let a := (u.1*scaleRoot+u.2*t)*1000
    decide ((-lim) < a ∧ a < lim))
def allDefects : Bool :=
 (List.range 8).all fun i => (List.range 8).all fun j => oneDefect i j

theorem inverse_residual_certificate :
    allDefects = true ∧ sqrtLo^2<2*scaleRoot^2 ∧
    2*scaleRoot^2<(sqrtLo+1)^2 ∧
    ((List.range 8).all fun i => (List.range 8).all fun j =>
       (((inverseRows.getD i #[]).getD j 0).natAbs < 200000000000000)) = true := by decide

theorem determinant_guards :
    466*(2:Int)^8*32000^36 < detNum*10^38 ∧
    detNum*10^38 < 468*(2:Int)^8*32000^36 ∧
    8*40320*8*251*(10:Nat)^54 < 2*48*(10^61-1) ∧
    9*(10:Nat)^6 > 4001*100 := by decide
#print axioms pell_norm
#print axioms native_full_phase
#print axioms scaled_exterior
#print axioms inverse_residual_certificate
#print axioms determinant_guards
end Bgs.EdgeFunctionalCalculusArithmetic
