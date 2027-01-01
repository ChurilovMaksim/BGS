import Std
/-! c505c550: exact finite pieces. The analytic comparison and positive-width quadrature are not formalized here. -/
namespace BGS.BareAnchor
structure I2 where
  q : Int
  p : Int
deriving DecidableEq, Repr
def V (a b : I2) := I2.mk (a.q+b.q) (a.p+b.p)
def sig (a b : I2) := a.q*b.p-a.p*b.q
def L (a : I2) := I2.mk (3*a.q-4*a.p) (3*a.p-2*a.q)
def powL : Nat → I2 → I2
| 0, v => v
| n+1, v => L (powL n v)
/-- In the required symmetric torus gauge the factor of two is forced. -/
theorem polarizationDouble (n j z w : I2)
  (h : sig n j + sig n w + sig z j=0) :
  n.q*j.p+j.q*n.p+sig n w+sig j z
     =2*(sig n w+n.q*j.p) := by
  simp only [sig] at *
  have h₁ : z.q*j.p=j.p*z.q := Int.mul_comm _ _
  have h₂ : z.p*j.q=j.q*z.p := Int.mul_comm _ _
  have h₃ : n.p*j.q=j.q*n.p := Int.mul_comm _ _
  omega
theorem lambda5Columns :
 powL 5 ⟨1,0⟩=⟨3363,-2378⟩ ∧ powL 5 ⟨0,1⟩=⟨-4756,3363⟩ := by decide
theorem firstLayerDeterminant : (82:Int)*82-(-116)*(-58) = -4 := by decide
theorem smallNonresonances :
 ((-4:Int)%41=37) ∧ ((-32:Int)%41=9) ∧ ((-196:Int)%41=9) ∧ ((-1152:Int)%41=37) := by decide
theorem absPairingBudget (n x y : Nat) :
 (n*x)*(n*y)≤(1+n*x)*(1+n*y) := by
 apply Nat.mul_le_mul <;> omega
theorem twiceCentered (l₀ l₁ k m d : Int):
 (l₀-(k+d))+(k+d+l₁-m)=(l₀-k)+(k+l₁-m) := by omega
theorem antipodalObstruction (m t : Int):
 ((m-(m-t))=t) ∧ (((m-t)+m-2*m)= -t) ∧ (-( -t)-2*t= -t) := by omega
theorem radicalSquareBudget (d r : Nat) (h : r≤41*d) : r*r≤(41*d)*(41*d) :=
 Nat.mul_le_mul h h
theorem twoShoreNormalization (free band pair norm : Int)
 (h₁ : free=2) (h₂ : band=1) (h₃ : pair=2) (h₄ : norm=2) :
 free+band-pair-norm= -1 := by omega
theorem branchCentroid (a t : Int) : (a+t)-(a-t)=2*t := by omega
#print axioms polarizationDouble
#print axioms lambda5Columns
#print axioms firstLayerDeterminant
#print axioms smallNonresonances
#print axioms absPairingBudget
#print axioms twiceCentered
#print axioms antipodalObstruction
#print axioms radicalSquareBudget
#print axioms twoShoreNormalization
#print axioms branchCentroid
end BGS.BareAnchor
