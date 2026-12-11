import Std
namespace NativeWardResidualGuard

abbrev Mat := Int × Int × Int × Int
def mulM : Mat → Mat → Mat
 | (a,b,c,d),(e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def subM : Mat → Mat → Mat
 | (a,b,c,d),(e,f,g,h) => (a-e,b-f,c-g,d-h)
def scaleM (u : Int) : Mat → Mat
 | (a,b,c,d) => (u*a,u*b,u*c,u*d)
def trM : Mat → Int
 | (a,_,_,d) => a+d

def B : Mat := (6,-1,1,0)
def Bi : Mat := (0,1,-1,6)
def IdM : Mat := (1,0,0,1)
def powB : Nat → Mat
 | 0 => IdM
 | n+1 => mulM B (powB n)
def uPair : Nat → (Int × Int)
 | 0 => (0,1)
 | n+1 => let (a,b) := uPair n; (b,6*b-a)
def oddScalar (k : Nat) : Int :=
  1+((List.range k).map fun j => trM (powB (j+1))).sum
def check (k : Nat) : Bool :=
  (subM (powB (2*k)) IdM == scaleM (uPair k).1 (mulM (powB k) (subM B Bi))) &&
  (subM (powB (2*k+1)) IdM == scaleM (oddScalar k) (mulM (powB k) (subM B IdM)))

/-- The arithmetic signs and odd/even indices are tested separately from exponential bounds. -/
theorem finite_pell_transfer : (List.range 8).all check = true := by decide

/-- Once a previous/current pair is fixed, the forced recurrence has a unique successor. -/
theorem next_unique (N x y b z w : Int)
    (hz : z = (6*y-x-b)%N) (hw : w = (6*y-x-b)%N) : z=w := hz.trans hw.symm

def liftCharge (a b : Int) := ((4*b-3*a).natAbs + a.natAbs)
def caps : Bool :=
  ((List.range 19).all fun j => liftCharge 0 (Int.ofNat j-9) ≤ 36) &&
  ([(-1 : Int),1].all fun ell => (List.range 17).all fun j => liftCharge ell (Int.ofNat j-8) ≤ 36)

theorem finite_native_frequency_cap : caps = true := by decide

#print axioms finite_pell_transfer
#print axioms next_unique
#print axioms finite_native_frequency_cap
end NativeWardResidualGuard
