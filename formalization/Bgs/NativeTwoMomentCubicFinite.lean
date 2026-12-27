import Std
/-! Exact finite support and scalar margin guard for the native cubic
two-moment inverse. The N=41 cyclotomic polynomial/sine intervals are
independently executed in Python; analytic operator proof separate. -/
namespace Bgs.NativeTwoMomentCubic
set_option maxHeartbeats 0
set_option maxRecDepth 100000

abbrev V := Int × Int
def add (a b : V) : V := (a.1+b.1,a.2+b.2)
def det (a b : V) : Int := a.1*b.2-a.2*b.1
def parity (a : V) : Int := 2*(a.1%2)+(a.2%2)
def carriers : List V :=
 [(-9,0),(-8,-1),(-8,0),(-8,1),(-7,-1),(-7,0),(-7,1),(-6,-1),(-6,0),(-6,1),(-5,0),(-2,0),(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1),(2,0),(5,0),(6,-1),(6,0),(6,1),(7,-1),(7,0),(7,1),(8,-1),(8,0),(8,1),(9,0)]
def center41 (u : Int) : Int := (u+20)%41-20
def completeTrue (a b : V) : V := (24-a.1-b.1,2-a.2-b.2)
def complete41 (a b : V) : V :=
 let c := completeTrue a b
 (center41 c.1,center41 c.2)
def triplesAt (complete : V → V → V) : List (V × V × V) :=
 carriers.flatMap fun a => carriers.filterMap fun b =>
 let c := complete a b
 if (-9 ≤ c.1 && c.1 ≤ 9 && -1 ≤ c.2 && c.2 ≤ 1) && carriers.contains c then some (a,b,c) else none
def cross (q : V × V × V) : Bool :=
 let (a,b,c) := q
 let x := parity a; let y := parity b; let z := parity c
 x != 0 && y != 0 && z != 0 && x != y && y != z && x != z
def target (q : V × V × V) : Bool :=
 let (a,b,c) := q
 add (add a b) c == (24,2)
def target41 (q : V × V × V) : Bool :=
 let (a,b,c) := q
 let u := add (add a b) c
 u.1%41 == 24 && u.2%41 == 2
def crossTrue := (triplesAt completeTrue).filter cross
def cross41 := (triplesAt complete41).filter cross
def evenParity (q : V × V × V) : Bool :=
 let (a,b,c) := q
 let u := add (add a b) c
 parity u == 0
def allCubicTrue := (triplesAt completeTrue).filter evenParity
def within (k : Int) : Bool := decide (11 ≤ k ∧ k ≤ 54)
def detGate (q : V × V × V) : Bool :=
 let (a,b,c) := q
 let w : V := (0,4)
 within (det a w) && within (det b (add w a)) && within (det c (add (add w a) b))
def probeNoAlias41 : Bool :=
 !(carriers.any fun u => u.1%41 == 24 && u.2%41 == 2) &&
 !(carriers.any fun a => carriers.any fun b =>
   let u := add a b; u.1%41 == 24 && u.2%41 == 2)
theorem support_count : carriers.length=32 := by decide
theorem cubic_is_six : crossTrue.length=6 := by decide
theorem cubic_same_at_41 : cross41=crossTrue := by decide
theorem lower_alias_absent_at_41 : probeNoAlias41=true := by decide
theorem determinant_gate : crossTrue.all detGate=true := by decide
theorem all_even_cubic_is_nine : allCubicTrue.length=9 := by decide
theorem cubic_large_N_margin :
  (2*44^3*10000 : Nat) > 800^2*400 := by decide
theorem radius_native_bound :
  (10^18 : Nat) > 10^4*64*700^3*10^2*6 := by decide
theorem rough_native_margin :
  (2*12*6001*9*10^7*10^2*10^18 : Nat) < 10^80 := by decide
theorem absorb_native :
  (2*6*6001*9*10^7*10 : Nat) < 10^80 := by decide
theorem tail_native :
  (16*(700*10)^4*10^4 : Nat) < 10^80 := by decide

end Bgs.NativeTwoMomentCubic
#print axioms Bgs.NativeTwoMomentCubic.cubic_is_six
#print axioms Bgs.NativeTwoMomentCubic.cubic_same_at_41
#print axioms Bgs.NativeTwoMomentCubic.lower_alias_absent_at_41
#print axioms Bgs.NativeTwoMomentCubic.determinant_gate
#print axioms Bgs.NativeTwoMomentCubic.all_even_cubic_is_nine
#print axioms Bgs.NativeTwoMomentCubic.cubic_large_N_margin
#print axioms Bgs.NativeTwoMomentCubic.absorb_native

