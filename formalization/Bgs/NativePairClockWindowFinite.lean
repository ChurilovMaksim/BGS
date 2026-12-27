import Std
/-! Exact finite Dirichlet energy and fixed half-grid arithmetic.
No analytic quantum gap or conditional averaging theorem formalized here. -/
namespace Bgs.NativePairClockWindowFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def sq (x:Int) := x*x
def energy (a:List Int) : Int :=
 let b:=0::a++[0]
 (List.zipWith (fun x y=>sq (y-x)) b (b.drop 1)).sum
def norm (a:List Int) : Int := (a.map sq).sum
def cross (a:List Int) : Int := (List.zipWith (·*·) a (a.drop 1)).sum
def test (j s:Nat) : Bool :=
 let a:List Int := (List.range (j+1)).map fun k=>(((k*k+s*k+3*s)%11 : Nat):Int)-5
 energy a==2*norm a-2*cross a
theorem dirichletRecords : (List.range 10).all (fun j => (List.range 9).all (test j)) = true := by decide
theorem halfKernelDet : (1:Int)*(1:Int)-(-2)*(-1) = -1 := by decide
def check (m:Nat) : Bool :=
 (List.range m).all (fun a =>
 (List.range m).all (fun b =>
   let A:Int:=a; let B:Int:=b; let M:Int:=m
   ((2*A-4*B)%M==0 && (-2*A+2*B)%M==0) ==
                                      (2*A%M==0 && 2*B%M==0)))
theorem fixedTorsionGrid : [1,2,3,4,5,7,11,16,24,41].all check = true := by decide
#print axioms dirichletRecords
#print axioms halfKernelDet
#print axioms fixedTorsionGrid
end Bgs.NativePairClockWindowFinite
