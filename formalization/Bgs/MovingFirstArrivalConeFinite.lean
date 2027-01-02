import Std
import Std.Tactic

/-! Native moving first-arrival cone: finite exact record expansion for
arbitrary chronological noncommuting two-by-two rational blocks, and
arbitrary-length combinatorial flight budgets. The analytic tail estimates,
native propagator and asymptotic BGS are written, not formalized. -/
namespace Bgs.MovingFirstArrivalCone
structure M where
  a : Rat
  b : Rat
  c : Rat
  d : Rat
  deriving DecidableEq, Repr

def zero : M := ⟨0,0,0,0⟩
def plus (x y : M) : M := ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d⟩
def mul (x y : M) : M := ⟨x.a*y.a+x.b*y.c,x.a*y.b+x.b*y.d,x.c*y.a+x.d*y.c,x.c*y.b+x.d*y.d⟩

theorem plus_zero (x : M) : plus x zero = x := by cases x; simp [plus,zero]; grind
theorem times_zero (x : M) : mul x zero = zero := by cases x; simp [mul,zero]; grind
theorem split_one (h n x : M) : plus (mul h x) (mul n x) = mul (plus h n) x := by
  cases h; cases n; cases x; simp [plus,mul]; grind
theorem advance_three (h n x y : M) :
  plus (mul h x) (plus (mul n x) (mul (plus h n) y)) = mul (plus h n) (plus x y) := by
  cases h; cases n; cases x; cases y; simp [plus,mul]; grind

def msum : List M → M
  | [] => zero
  | x::xs => plus x (msum xs)

def branch (h n : M) : List M → List M
  | [] => []
  | x::xs => mul h x :: mul n x :: branch h n xs

/-- The order on the left is important: each new moving detector acts last. -/
theorem branchExact (h n : M) (l : List M) : msum (branch h n l) = mul (plus h n) (msum l) := by
  induction l with
  | nil => simp [msum,branch,times_zero]
  | cons x xs ih => simp only [branch,msum,ih]; exact advance_three h n x (msum xs)

def paths (dates : List (M×M)) (l : List M) : List M := match dates with
  | [] => l
  | (h,n)::ds => paths ds (branch h n l)
def freeRun (dates : List (M×M)) (x : M) : M := match dates with
  | [] => x
  | (h,n)::ds => freeRun ds (mul (plus h n) x)

/-- All hit/miss chronologies sum to the free run, no commutativity used. -/
theorem fullChronology (dates : List (M×M)) (l : List M) :
  msum (paths dates l) = freeRun dates (msum l) := by
  induction dates generalizing l with
  | nil => rfl
  | cons d ds ih => rcases d with ⟨h,n⟩; simp [paths,freeRun,ih,branchExact]

def longCount (T : Nat) : List Nat → Nat
  | [] => 0
  | j::l => if T<j then longCount T l+1 else longCount T l

def shortCount (T : Nat) : List Nat → Nat
  | [] => 0
  | j::l => if j≤T then shortCount T l+1 else shortCount T l

theorem splitCounts (T : Nat) (l : List Nat) : longCount T l + shortCount T l = l.length := by
  induction l with
  | nil => rfl
  | cons j l ih => by_cases h : T<j <;> simp [longCount,shortCount,h,show j≤T ↔ ¬T<j by omega] <;> omega

theorem longBudget (T : Nat) (l : List Nat) : (T+1)*longCount T l ≤ l.sum := by
  induction l with
  | nil => simp [longCount]
  | cons j l ih => by_cases h : T<j <;> simp [longCount,h,Nat.mul_add] <;> omega

def xUp : M := ⟨0,1,0,0⟩
def xDown : M := ⟨0,0,1,0⟩
theorem reversingBlocksChangesRun : mul xUp xDown ≠ mul xDown xUp := by simp [xUp,xDown,mul]; grind

#print axioms fullChronology
#print axioms longBudget
end Bgs.MovingFirstArrivalCone
