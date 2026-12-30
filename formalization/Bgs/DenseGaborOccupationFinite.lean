import Lean
/-! Exact finite ingredients of the dense temporal occupation/holomorphic companion.
It does not formalize Gaussian integration, Ehrenfest dispersion or a BGS limit. -/
namespace Bgs.DenseGaborOccupationFinite
def occurs (a : Nat) : List Nat → Nat
 | [] => 0
 | b::bs => (if a=b then 1 else 0)+occurs a bs
def crossings : List Nat → List Nat → Nat
 | [], _ => 0
 | a::as, bs => occurs a bs + crossings as bs
theorem occursAppend (a : Nat) (bs cs : List Nat) :
    occurs a (bs++cs)=occurs a bs+occurs a cs := by
  induction bs with
  | nil => simp [occurs]
  | cons b bs ih => simp [occurs,ih,Nat.add_assoc]
theorem crossingAppendLeft (as bs cs : List Nat) :
    crossings (as++bs) cs = crossings as cs+crossings bs cs := by
  induction as with
  | nil => simp [crossings]
  | cons a as ih => simp [crossings,ih,Nat.add_assoc]
theorem crossingAppendRight (as bs cs : List Nat) :
    crossings as (bs++cs) = crossings as bs+crossings as cs := by
  induction as with
  | nil => simp [crossings]
  | cons a as ih => simp [crossings,ih,occursAppend]; omega
theorem doubleMarkedRepeatedDates :
    crossings [1,1,2,1] [1,2,2,1]=8 ∧
    crossings [1,1,1] [1,1,1]=9 := by decide
theorem tensorTwoSlot (x y u v : Int) :
    (x*u+y*v)^2=x^2*u^2+x*y*u*v+y*x*v*u+y^2*v^2 := by grind
-- The difference between the real and circular complex Gaussian moment
-- exponents: the holomorphic self contractions cancel identically.
theorem holomorphicCrossOnly (a b : Rat) :
    ((a+b)^2-(a-b)^2)/4=a*b := by grind
theorem realSelfTerms (a b : Rat) :
    (a+b)^2-(a^2+b^2)=2*a*b := by grind
-- Exact finite weighted edge expansion without chronology or sign assumptions.
def products : List Int → List Int
 | [] => [1]
 | x::xs => products xs ++ (products xs).map (fun c => x*c)
theorem scaleSum (x : Int) (xs : List Int) :
    (xs.map (fun c => x*c)).sum=x*xs.sum := by
  induction xs with
  | nil => simp
  | cons c cs ih => simp [ih,Int.mul_add]
theorem weightedIntersections (xs : List Int) :
    (products xs).sum=(xs.map (fun c=>1+c)).prod := by
  induction xs with
  | nil => simp [products]
  | cons x xs ih => simp [products,scaleSum,ih]; grind
#print axioms occursAppend
#print axioms crossingAppendLeft
#print axioms crossingAppendRight
#print axioms doubleMarkedRepeatedDates
#print axioms tensorTwoSlot
#print axioms holomorphicCrossOnly
#print axioms realSelfTerms
#print axioms scaleSum
#print axioms weightedIntersections
end Bgs.DenseGaborOccupationFinite
