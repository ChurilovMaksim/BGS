import Std

/-! Finite combinatorial components of the *translated* W6 aperture proof.
No Lean claim is made about semiclassical inputs, Hellinger contraction or
the unproved global pinned limit. Only Lean's standard library is needed. -/
namespace Bgs.NativeTranslatedMixedOrderSignedFinite

/-- Fixed-coset subtraction eliminates its (unbounded) translation. -/
theorem translationEliminates (u a b : Int) : (u+a)-(u+b)=a-b := by omega

/-- Same-carry-word propagation preserves the homogeneous difference. -/
theorem homogeneousStep (a b x u y v d : Int) :
    (a*x+b*y+d)-(a*u+b*v+d)=a*(x-u)+b*(y-v) := by
  rw [Int.mul_sub, Int.mul_sub]; omega

/-- A common denominator for the difference of two translated rational values. -/
theorem commonDenomIdentity (u a b q r : Int) :
    (u*(q*r)+a*r)-(u*(q*r)+b*q)=a*r-b*q := by omega

/-- The arithmetic behind the nine-list bound: differences of differences
have one of three integer values in each coordinate. -/
theorem endpointTrichotomy (n : Int) (lo : -2<n) (hi : n<2) :
    n = -1 ∨ n=0 ∨ n=1 := by omega

/-- All pairs in the nine admissible addresses have distinct base-three codes. -/
theorem endpointAddressInjective (a b c d : Int)
    (ha : -1≤a ∧ a≤1) (hc : -1≤c ∧ c≤1)
    (eq : a+3*b=c+3*d) : a=c ∧ b=d := by omega

theorem endpointAddressRange (a b : Int) (ha : -1≤a ∧ a≤1) (hb : -1≤b ∧ b≤1) :
    0≤(a+1)+3*(b+1) ∧ (a+1)+3*(b+1)<9 := by omega

/-- The global bounded true-root mask survives any sublist in its low branch. -/
def mass {α : Type} (w : α → Nat) (xs : List α) : Nat :=
  match xs with | [] => 0 | x::rest => w x + mass w rest

theorem sublistMass {α : Type} (w : α→Nat) (p : α→Bool) (xs : List α) :
    mass w (xs.filter p) ≤ mass w xs := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih => cases hp : p x <;> simp [mass, List.filter, hp] <;> omega

theorem splitMass {α : Type} (w : α→Nat) (p : α→Bool) (xs : List α) :
    mass w (xs.filter p) + mass w (xs.filter (fun x => !(p x))) = mass w xs := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih => cases hp : p x <;> simp [mass, List.filter, hp] at * <;> omega

theorem splitBudget {α : Type} (w : α→Nat) (p : α→Bool) (xs : List α) (a b : Nat)
    (lo : mass w (xs.filter p) ≤ a) (hi : mass w (xs.filter (fun x => !(p x))) ≤ b) :
    mass w xs ≤ a+b := by have h := splitMass w p xs; omega

def countCarries (w : List Bool) : Nat := mass (fun c => if c then 1 else 0) w

theorem countAppend (x y : List Bool) : countCarries (x++y)=countCarries x + countCarries y := by
  induction x with
  | nil => simp [countCarries, mass]
  | cons b x ih => cases b <;> simp [countCarries, mass] at * <;> omega

theorem repeatedCarries (k : Nat) (word : List Bool) :
    countCarries (List.replicate k word).flatten = k*countCarries word := by
  induction k with
  | zero => simp [countCarries,mass]
  | succ k ih => simp only [List.replicate_succ, List.flatten_cons, countAppend, ih, Nat.succ_mul]; omega

/-- Without enough copies the analytic mixed-support strip need not be empty. -/
theorem strictBoundary (lo hi s : Nat) (h1 : lo<s) (h2 : s<hi) : lo+1<hi := by omega

end Bgs.NativeTranslatedMixedOrderSignedFinite
