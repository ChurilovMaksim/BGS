import Std
/-! Finite heterogeneous score tilting, absolute summation and sparse-site
mass controls. No formalization of pressure, Gaussian contours or the asymptotic. -/
namespace Bgs.NativeLiouvilleEntropyPulse

abbrev Term := Nat × Nat

def eval (z : Nat) : List Term → Nat
  | [] => 0
  | (w,k)::xs => w*z^k + eval z xs

def shift (p : Term) (xs : List Term) : List Term :=
  xs.map (fun q => (p.1*q.1,p.2+q.2))

def products (xs ys : List Term) : List Term :=
  xs.flatMap (fun p => shift p ys)

theorem evalAppend (z : Nat) (xs ys : List Term) :
    eval z (xs++ys) = eval z xs+eval z ys := by
  induction xs with
  | nil => simp [eval]
  | cons p xs ih =>
    rcases p with ⟨w,k⟩
    simp [eval,ih,Nat.add_assoc]

theorem evalShift (z : Nat) (p : Term) (xs : List Term) :
    eval z (shift p xs) = (p.1*z^p.2)*eval z xs := by
  induction xs with
  | nil => simp [eval,shift]
  | cons q xs ih =>
    rcases q with ⟨w,k⟩
    change ((p.1*w)*z^(p.2+k)+eval z (shift p xs)) =
           (p.1*z^p.2)*(w*z^k+eval z xs)
    simp [ih,Nat.pow_add,Nat.mul_add,Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]

theorem evalProduct (z : Nat) (xs ys : List Term) :
    eval z (products xs ys) = eval z xs*eval z ys := by
  induction xs with
  | nil => simp [products,eval]
  | cons p xs ih =>
    rcases p with ⟨w,k⟩
    change eval z (shift (w,k) ys ++ products xs ys) =
          (w*z^k + eval z xs)*eval z ys
    simp [evalAppend,evalShift,ih,Nat.add_mul]

/-- Integer de-normalized positive tilt on one sharp score window. -/
def accepted (cut : Nat) : List Term → Nat
  | [] => 0
  | (w,k)::xs => (if k≤cut then w else 0)+accepted cut xs

def majorant (cut : Nat) : List Term → Nat
  | [] => 0
  | (w,k)::xs => w*2^(cut-k)+majorant cut xs

theorem scoreTiltUpper (cut : Nat) (xs : List Term) :
    accepted cut xs ≤ majorant cut xs := by
  induction xs with
  | nil => simp [accepted,majorant]
  | cons p xs ih =>
    rcases p with ⟨w,k⟩
    have hp : 0 < (2:Nat)^(cut-k) := Nat.pow_pos (by decide)
    have hw : w ≤ w*2^(cut-k) := by
      calc w = w*1 := by simp
           _ ≤ w*2^(cut-k) := Nat.mul_le_mul_left _ hp
    by_cases h : k≤cut <;> simp [accepted,majorant,h] <;> omega

theorem selectedMassCap (s : List Nat) (K : Nat) (h : ∀ a ∈ s, a≤K) :
    s.sum ≤ s.length*K := by
  induction s with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have hh := ih (fun x hx => h x (by simp [hx]))
    simp [Nat.succ_mul]
    omega

end Bgs.NativeLiouvilleEntropyPulse
#print axioms Bgs.NativeLiouvilleEntropyPulse.evalAppend
#print axioms Bgs.NativeLiouvilleEntropyPulse.evalShift
#print axioms Bgs.NativeLiouvilleEntropyPulse.evalProduct
#print axioms Bgs.NativeLiouvilleEntropyPulse.scoreTiltUpper
#print axioms Bgs.NativeLiouvilleEntropyPulse.selectedMassCap
