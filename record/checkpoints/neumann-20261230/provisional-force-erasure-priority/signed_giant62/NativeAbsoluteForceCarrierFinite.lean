import Lean
/-! Exact finite integral interfaces. The native Hellinger and asymptotic
claims are not inferred from these finite computations. -/
namespace Bgs.NativeAbsoluteForceCarrierFinite
abbrev V := Int × Int
def T (x : V) : V := (3*x.1+2*x.2,4*x.1+3*x.2)
def S (x : V) : V := (3*x.1-2*x.2,-4*x.1+3*x.2)
def nr (x : V) : Int := 2*x.1^2-x.2^2
def Tp : Nat → V → V
| 0, x => x
| n+1, x => T (Tp n x)
def raw : List V :=
 ([-9,-8,-7,-6,-5,-2,-1,1,2,5,6,7,8,9] : List Int).map (fun x =>(x,0)) ++
 ([-8,-7,-6,-1,0,1,6,7,8] : List Int).flatMap (fun x => [(x,-1),(x,1)])
def same41 (u v : V) : Bool := ((u.1-v.1)%41==0) && ((u.2-v.2)%41==0)
def actualTest (u v : V) (r : Nat) : Bool :=
 ((nr u == nr v) && same41 (Tp r u) v) ==
 (((r==0) && (u == v)) || ((r==1) && (T u == v)) || ((r==4) && (S u == v)))
def table : Bool := raw.all fun u => raw.all fun v => (List.range 5).all fun j => actualTest u v j
set_option maxRecDepth 100000 in
set_option maxHeartbeats 1500000 in
theorem completeRawTable : table=true := by decide
theorem rawCount : raw.length=32 := by decide
theorem nativeNorm (x : V) : nr (T x)=nr x := by simp [nr,T]; grind
theorem nativeInverse (x : V) : S (T x)=x := by
  apply Prod.ext <;> simp [S,T] <;> grind
theorem adjugateInteger (a b c d x y : Int) :
 (d*(a*x+b*y)-b*(c*x+d*y), -c*(a*x+b*y)+a*(c*x+d*y))=((a*d-b*c)*x,(a*d-b*c)*y) := by
 apply Prod.ext <;> simp <;> grind
theorem carrierStep (N h v y d t : Int) (hh : h=N*v-y) :
 t*h-d=N*(t*v)-(t*y+d) := by grind
theorem nullOneTwoCluster (a b : Nat) (h : 3≤a) : ¬ a+b≤2 := by omega
theorem throughFive (a b : Nat) (ha : 3≤a) (hb : 3≤b) : ¬ a+b≤5 := by omega
theorem trueCost (a b c d : Rat) : (a+b)*(c+d)=a*c+b*c+a*d+b*d := by grind
theorem absNoZeroCoset (a b : Int) (h : a=b) : a-b=0 := by omega
#print axioms completeRawTable
#print axioms rawCount
#print axioms nativeNorm
#print axioms nativeInverse
#print axioms adjugateInteger
#print axioms carrierStep
#print axioms nullOneTwoCluster
#print axioms throughFive
#print axioms trueCost
#print axioms absNoZeroCoset
end Bgs.NativeAbsoluteForceCarrierFinite
