import Std
/-! Exact constituent rational margins and a small signed-lattice geometry table.
Analytic layer-cake, infinite triangular resolvent and deck identities are separate. -/
namespace Bgs.NativeLargeBetaEscapeFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
-- λ^-1<43/250=.172, λ>29/5=5.8, jump/R≤51/100.
theorem plateauStable : 51*250*4 < 100*(250-43)*3 := by decide
theorem plateauUnstable : 51*5*4 < 100*(29-5)*3 := by decide
theorem exteriorStable : (250-43)*100*4 > 51*250*4+250*100 := by decide
theorem exteriorUnstable : (29-5)*100*4 > 51*5*4+5*100 := by decide
theorem cutoffFactorial : 5*272*2 < 100*32 := by decide
theorem noAliasMargin : 12*1600+9*51 < 13*1600 := by decide
theorem noAliasRadius : 13 < 1000 := by decide
-- Represent a+b√2, using doubled coordinate forms to avoid fractions.
abbrev S := Int × Int
def neg (x:S) : S := (-x.1,-x.2)
def add (x y:S) : S := (x.1+y.1,x.2+y.2)
def sg (x:S) : Int :=
 if x.1=0 then (if x.2>0 then 1 else if x.2<0 then -1 else 0)
 else if x.2=0 then (if x.1>0 then 1 else -1)
 else if x.1*x.2>0 then (if x.1>0 then 1 else -1)
 else if x.1*x.1>2*x.2*x.2 then (if x.1>0 then 1 else -1)
 else (if x.2>0 then 1 else -1)
def ab (x:S) : S := if sg x<0 then neg x else x
def pos (x:S) : S := if sg x>0 then x else (0,0)
def u (k:S) : S := ab (2*k.1,k.2)
def s (k:S) : S := ab (2*k.1,-k.2)
def chi (k:S) : S := pos (add k (-12,0))
def T (k:S) : S := (3*k.1+2*k.2,4*k.1+3*k.2)
def cl (k:S) : Nat := if sg (add (u k) (-16,0))>0 then 2 else if sg (add (s k) (-16,0))>0 then 0 else 1
def check (k v:S) : Bool :=
 let kp:=add (T k) v
 let stable:=add (chi (s k)) (neg (chi (s kp)))
 let unstable:=add (chi (u kp)) (neg (chi (u k)))
 sg stable≥0 && sg unstable≥0 && cl kp≥cl k &&
 (cl k==1 || sg (add (add stable unstable) (-4,0))≥0)
def pts : List S := [-10,-8,-4,0,4,8,10].flatMap fun i =>
 [-10,-5,0,5,10].map fun j => (i,j)
def jumps : List S := [(0,0),(1,0),(-1,0),(0,1),(0,-1),(2,2),(-2,-2),(3,0),(-3,0)]
theorem signedPlateauTable : pts.all (fun k => jumps.all (check k)) = true := by decide
#print axioms plateauStable
#print axioms plateauUnstable
#print axioms exteriorStable
#print axioms exteriorUnstable
#print axioms cutoffFactorial
#print axioms signedPlateauTable
end Bgs.NativeLargeBetaEscapeFinite
