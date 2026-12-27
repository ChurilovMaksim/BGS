import Std
/-! Exact finite rectangle, symplectic-unit and graph-route guards.
The general algebraic exponential-polynomial/Markov result is not formalized here. -/
namespace NativeAllClockWeylEscape
set_option maxHeartbeats 0
set_option maxRecDepth 10000

abbrev V := Nat × Nat

def rectangle : List V :=
  (List.range 19).flatMap (fun x => (List.range 3).map (fun y => (x,y)))

def normClass (v : V) : Int :=
  (2*(Int.ofNat v.1-9)^2-(Int.ofNat v.2-1)^2)%41

theorem isolatedRectangle :
    rectangle.filter (fun v => normClass v == 39) = [(0,1),(18,1)] := by
  decide

theorem cyclicDeterminants :
    Nat.gcd (9*36) 41 = 1 ∧ Nat.gcd 4 41 = 1 ∧ Nat.gcd 2 41 = 1 := by
  decide

theorem exactC5Arithmetic :
    3363-1=41*82 ∧ 2378=41*58 ∧ 4756=41*116 ∧
    82%41=0 ∧ (116*9)%41 != 0 := by
  decide

def cmod (v : V) : V :=
  ((3*v.1+2*v.2)%41,(4*v.1+3*v.2)%41)

def iter (f : V → V) : Nat → V → V
  | 0,v => v
  | n+1,v => f (iter f n v)

theorem orbitOfNine :
    (List.range 5).map (fun j => iter cmod j (9,0)) =
    [(9,0),(27,36),(30,11),(30,30),(27,5)] ∧
    (List.range 5).all (fun j => iter cmod j (9,0)  !=  (32,0)) = true := by
  decide

theorem orderGuard :
    iter cmod 5 (9,0) = (9,0) ∧
    (List.range 4).all (fun j => iter cmod (j+1) (9,0)  !=  (9,0)) = true := by
  decide

-- shortest signed elementary step list ending at 1
def toOne (N a : Nat) : List Nat :=
  let k := (N+1-a)%N
  if k ≤ N/2 then (List.range k).map (fun j => (a+j+1)%N)
  else (List.range (N-k)).map (fun j => (a+N-j-1)%N)

def route (N : Nat) (v : V) : List V :=
  let b := if v.2==0 then 1 else v.2
  (if v.2==0 then [(v.1,1)] else []) ++
  (toOne N v.1).map (fun a => (a,b)) ++
  (toOne N b).map (fun d => (1,d))

def near (N a b : Nat) : Bool :=
  ((a+1)%N==b) || ((b+1)%N==a)

def elementary (N : Nat) (v w : V) : Bool :=
  (v.2 != 0 && w.2==v.2 && near N v.1 w.1) ||
  (v.1 != 0 && w.1==v.1 && near N v.2 w.2)

def valid (N : Nat) (v : V) : List V → Bool
  | [] => v==(1,1)
  | w::ws => (w != (0,0)) && elementary N v w && valid N w ws

def routeCheck (N : Nat) : Bool :=
  ((List.range N).flatMap (fun x => (List.range N).map (fun y => (x,y)))).all
    (fun v => v==(0,0) ||
      (route N v).length ≤ N-1 && valid N v (route N v))

theorem routesOddPrime : routeCheck 3 = true ∧ routeCheck 7 = true := by
  decide

theorem routesOddComposite : routeCheck 9 = true ∧ routeCheck 15 = true := by
  decide

theorem primitiveExponentNativeArithmetic :
    (2*41-2)*(5*41/41)=400 ∧ (2*(41^2)-2)*(5*41)=688800 := by
  decide

#print axioms isolatedRectangle
#print axioms cyclicDeterminants
#print axioms exactC5Arithmetic
#print axioms orbitOfNine
#print axioms orderGuard
#print axioms routesOddPrime
#print axioms routesOddComposite
#print axioms primitiveExponentNativeArithmetic
end NativeAllClockWeylEscape
