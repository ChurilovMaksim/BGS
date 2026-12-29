import Std
/-! Finite polynomial/occupancy skeleton, separate from the Bessel product/CLT/thermodynamics. -/
namespace Bgs.W6BesselOccupancy

def order (x : List (Nat×Nat)) := (x.map Prod.snd).sum

def tiltedWeight (t : Nat) (x : List (Nat×Nat)) := (x.map (fun v=>(t*v.1)^v.2)).prod

theorem commonTilt (t : Nat) (x : List (Nat×Nat)) :
  tiltedWeight t x=t^(order x)*tiltedWeight 1 x := by
  induction x with
  | nil => simp [order,tiltedWeight]
  | cons a xs ih =>
    simp only [order,tiltedWeight,List.map_cons,List.sum_cons,List.prod_cons] at *
    rw [ih,Nat.pow_add,Nat.mul_pow]
    simp [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]

def factorial : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*factorial n

def labelDen (t : List Nat) := (t.map factorial).prod

/-- Appending an occurrence multiplies the genuine once-only divisor by precisely n+1. -/
theorem addOnePenalty (pre post : List Nat) (n : Nat) :
  labelDen (pre++(n+1)::post)=(n+1)*labelDen (pre++n::post) := by
  induction pre with
  | nil => simp [labelDen,factorial,Nat.mul_assoc]
  | cons x pre ih =>
    simp only [labelDen,List.cons_append,List.map_cons,List.prod_cons] at *
    rw [ih]
    simp [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]

def pairs : Nat → Nat
  | 0 => 0
  | n+1 => n + pairs n

theorem addOneCollision (pre post : List Nat) (n : Nat) :
    ((pre++(n+1)::post).map pairs).sum=n+((pre++n::post).map pairs).sum := by
  induction pre with
  | nil => simp [pairs,Nat.add_assoc]
  | cons x pre ih =>
    simp only [List.cons_append,List.map_cons,List.sum_cons] at *
    rw [ih]; omega

/-- Factorial square in each local Bessel series has the exact consecutive coefficient ratio. -/
theorem besselDenRecurrence (n : Nat) :
  factorial (n+1)*factorial (n+1)=(n+1)*(n+1)*(factorial n*factorial n) := by
  simp [factorial,Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]

end Bgs.W6BesselOccupancy
#print axioms Bgs.W6BesselOccupancy.commonTilt
#print axioms Bgs.W6BesselOccupancy.addOnePenalty
#print axioms Bgs.W6BesselOccupancy.addOneCollision
#print axioms Bgs.W6BesselOccupancy.besselDenRecurrence
