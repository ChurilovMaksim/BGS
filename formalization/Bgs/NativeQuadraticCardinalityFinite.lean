import Lean

/-! Exact finite second-jet arithmetic; no W6 analytic trace or canonical
limit is formalized. The formal first coefficient stands for i times v,
so the cross term of two first derivatives carries the sign -2. -/
namespace Bgs.NativeQuadraticCardinalityFinite

structure Jet where
  first : Int
  j0 : Int
  j1 : Int
  j2 : Int

def step (p : Int × Int) (j : Jet) : Jet :=
  ⟨j.first+p.1, j.j0-p.2, j.j1+p.2-p.1*p.1,
     j.j2-2*j.first*p.1⟩

def jets (xs : List (Int × Int)) : Jet :=
  xs.foldr step ⟨0,0,0,0⟩

def firstSum (xs : List (Int × Int)) : Int := (xs.map Prod.fst).sum
def neutralSum (xs : List (Int × Int)) : Int := (xs.map Prod.snd).sum
def squareSum (xs : List (Int × Int)) : Int := (xs.map (fun p=>p.1*p.1)).sum

theorem firstExact (xs : List (Int × Int)) : (jets xs).first = firstSum xs := by
  induction xs with
  | nil => rfl
  | cons p rest ih =>
    simp [jets, step, firstSum] at *
    omega

theorem zeroExact (xs : List (Int × Int)) : (jets xs).j0 = -neutralSum xs := by
  induction xs with
  | nil => rfl
  | cons p rest ih =>
    simp [jets, step, neutralSum] at *
    omega

theorem oneExact (xs : List (Int × Int)) :
    (jets xs).j1 = neutralSum xs-squareSum xs := by
  induction xs with
  | nil => rfl
  | cons p rest ih =>
    simp [jets, step, neutralSum, squareSum] at *
    omega

theorem twoExact (xs : List (Int × Int)) :
    (jets xs).j2 = squareSum xs-firstSum xs*firstSum xs := by
  induction xs with
  | nil => rfl
  | cons p rest ih =>
    have hfirst := firstExact rest
    simp [jets, step, firstSum, squareSum] at *
    rw [ih, hfirst]
    simp only [Int.add_mul, Int.mul_add]
    rw [Int.mul_comm p.1 ((List.map Prod.fst rest).sum)]
    rw [Int.mul_assoc]
    simp only [show (2:Int) = 1+1 by omega, Int.add_mul, Int.one_mul]
    omega

theorem totalExact (xs : List (Int × Int)) :
    (jets xs).j0+(jets xs).j1+(jets xs).j2
      = -(firstSum xs*firstSum xs) := by
  rw [zeroExact, oneExact, twoExact]
  omega

end Bgs.NativeQuadraticCardinalityFinite

#print axioms Bgs.NativeQuadraticCardinalityFinite.firstExact
#print axioms Bgs.NativeQuadraticCardinalityFinite.zeroExact
#print axioms Bgs.NativeQuadraticCardinalityFinite.oneExact
#print axioms Bgs.NativeQuadraticCardinalityFinite.twoExact
#print axioms Bgs.NativeQuadraticCardinalityFinite.totalExact
