import Std
/-! Finite telescoping behind the projective slope mass bound in a driven
Bowen cylinder. No claim to formalize Anosov dynamics, pressure or quantum calculus. -/
namespace Bgs.NativeDrivenEntropySparseSlope

abbrev Edge := Int × Int

def states (start : Int) : List Edge → Int
  | [] => 0
  | (next,_)::xs => start+states next xs

def last (start : Int) : List Edge → Int
  | [] => start
  | (next,_)::xs => last next xs

def shocks : List Edge → Int
  | [] => 0
  | (_,s)::xs => s+shocks xs

def increments (p q start : Int) : List Edge → Int
  | [] => 0
  | (next,_)::xs => q*next-p*start+increments p q next xs

def admissible (p q b start : Int) : List Edge → Prop
  | [] => True
  | (next,s)::xs => q*next-p*start ≤ b+s ∧ admissible p q b next xs

theorem exactSlopeBalance (p q start : Int) (xs : List Edge) :
  increments p q start xs = (q-p)*states start xs+q*last start xs-q*start := by
  induction xs generalizing start with
  | nil => simp [increments,states,last]
  | cons a xs ih =>
    rcases a with ⟨next,s⟩
    simp [increments,states,last,ih,Int.mul_add,Int.sub_mul]
    grind

theorem sumShocks (p q b start : Int) (xs : List Edge)
    (h : admissible p q b start xs) :
    increments p q start xs ≤ b*(xs.length : Int)+shocks xs := by
  induction xs generalizing start with
  | nil => simp [increments,shocks]
  | cons a xs ih =>
    rcases a with ⟨next,s⟩
    obtain ⟨ha,hb⟩ := h
    have H := ih next hb
    simp [increments,shocks,Int.mul_add]
    omega

theorem contractionMass (p q b start : Int) (xs : List Edge)
    (h : admissible p q b start xs) (hq : 0≤q) (hend : 0≤last start xs) :
    (q-p)*states start xs ≤ q*start+b*(xs.length : Int)+shocks xs := by
  have h1 := sumShocks p q b start xs h
  rw [exactSlopeBalance] at h1
  have h2 := Int.mul_nonneg hq hend
  omega

theorem sparseSubblock (r L sub total P Q : Nat) (hs : sub≤total)
    (hb : r≤L) (h : Q*total≤P*r) : Q*sub≤P*L :=
  Nat.le_trans (Nat.mul_le_mul_left Q hs) (Nat.le_trans h (Nat.mul_le_mul_left P hb))

end Bgs.NativeDrivenEntropySparseSlope
#print axioms Bgs.NativeDrivenEntropySparseSlope.exactSlopeBalance
#print axioms Bgs.NativeDrivenEntropySparseSlope.sumShocks
#print axioms Bgs.NativeDrivenEntropySparseSlope.contractionMass
#print axioms Bgs.NativeDrivenEntropySparseSlope.sparseSubblock
