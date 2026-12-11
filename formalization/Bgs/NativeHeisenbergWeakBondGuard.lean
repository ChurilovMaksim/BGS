import Std

/-! Axiom-free algebraic core of the weak-hop telescoping, valid for
noncommutative multiplication.  Numerical cutoff size, frame estimates,
Rellich continuation and analytic operator inequalities are NOT formalized. -/
namespace Bgs.NativeHeisenbergWeakBond

structure Alg (A : Type) where
  z : A
  e : A
  add : A → A → A
  mul : A → A → A
  addZero : ∀ a, add a z = a
  addAssoc : ∀ a b c, add (add a b) c = add a (add b c)
  mulOne : ∀ a, mul a e = a
  mulAdd : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)

def product {A : Type} (r : Alg A) (base : A) : List A → A
  | [] => base
  | x :: xs => product r (r.mul base (r.add r.e x)) xs

def increments {A : Type} (r : Alg A) (base : A) : List A → A
  | [] => r.z
  | x :: xs =>
    r.add (r.mul base x) (increments r (r.mul base (r.add r.e x)) xs)

/-- Finite ordered nonnormal product equals its start plus the sum of right
increments with the *left* prefix. No commutation of adjacent factors. -/
theorem prefixTelescopes {A : Type} (r : Alg A) (base : A) (xs : List A) :
    product r base xs = r.add base (increments r base xs) := by
  induction xs generalizing base with
  | nil => exact (r.addZero base).symm
  | cons x xs ih =>
    change product r (r.mul base (r.add r.e x)) xs =
      r.add base (r.add (r.mul base x) (increments r (r.mul base (r.add r.e x)) xs))
    calc
      _ = r.add (r.mul base (r.add r.e x))
           (increments r (r.mul base (r.add r.e x)) xs) := ih _
      _ = r.add (r.add base (r.mul base x))
           (increments r (r.mul base (r.add r.e x)) xs) :=
        congrArg (fun t => r.add t (increments r (r.mul base (r.add r.e x)) xs))
          ((r.mulAdd base r.e x).trans
           (congrArg (fun t => r.add t (r.mul base x)) (r.mulOne base)))
      _ = _ := r.addAssoc _ _ _

private theorem splitNat {a b : Nat} (h : a ≤ b) : a + (b-a) = b := by
  induction b generalizing a with
  | zero =>
    cases a with
    | zero => rfl
    | succ a => exact False.elim (Nat.not_succ_le_zero _ h)
  | succ b ih =>
    cases a with
    | zero => exact Nat.zero_add _
    | succ a =>
      calc
        Nat.succ a + (Nat.succ b - Nat.succ a) =
          Nat.succ a + (b-a) := congrArg (fun t => Nat.succ a + t)
            (Nat.succ_sub_succ_eq_sub b a)
        _ = Nat.succ (a+(b-a)) := Nat.succ_add _ _
        _ = Nat.succ b := congrArg Nat.succ (ih (Nat.le_of_succ_le_succ h))

/-- Twice the count m-d of linearly ordered clock pairs at positive lag d
turns into m after pairing opposite cyclic lags (the diagonal slot is
provided separately by the second derivative of one exponential). -/
theorem pairedLag (m d : Nat) : (m-d) + (m-(m-d)) = m := splitNat (Nat.sub_le m d)

def nearestSeventh (n : Nat) : Nat := (2*n+7)/14
def marked (n : Nat) : Nat := (nearestSeventh n+n-(n+1)/2)%n
#guard [marked 9, marked 11, marked 13, marked 17] == [5,7,8,10]
#print axioms prefixTelescopes
#print axioms pairedLag
end Bgs.NativeHeisenbergWeakBond
