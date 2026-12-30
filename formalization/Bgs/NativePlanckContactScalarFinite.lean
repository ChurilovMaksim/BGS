import Lean

/-! Exact finite constituent algebra of the Planck-capacity obstruction.
The Heisenberg limit, Gaussian integral, positive semidefinite order and physical
Gabor package are proved analytically in the accompanying note, not by these guards. -/
namespace Bgs.NativePlanckContactScalarFinite

def centeredTerms (t : Rat) : List Rat → List Rat
  | [] => [1]
  | c :: cs =>
    (centeredTerms t cs).map (fun v => t*v) ++ (centeredTerms t cs).map (fun v => c*v)

theorem sumScale (a : Rat) (l : List Rat) :
    (l.map (fun v => a*v)).sum = a*l.sum := by
  induction l with
  | nil => simp
  | cons c cs h => simp [h, Rat.mul_add]

theorem tensorAllOrders (t : Rat) (cs : List Rat) :
    (centeredTerms t cs).sum = (cs.map (fun v => t+v)).prod := by
  induction cs with
  | nil => simp [centeredTerms]; grind
  | cons c cs ih => simp [centeredTerms, sumScale, ih]; grind

theorem linearFactor (t z c : Rat) (h : 1+t*z ≠ 0) :
    1+z*(t+c) = (1+t*z)*(1+z/(1+t*z)*c) := by grind

theorem centeredPolynomial (t z : Rat) (h : 1+t*z ≠ 0) (cs : List Rat) :
    (cs.map (fun c => 1+z*(t+c))).prod =
      (1+t*z)^cs.length * (cs.map (fun c => 1+z/(1+t*z)*c)).prod := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    simp only [List.map_cons, List.prod_cons, List.length_cons, Rat.pow_succ]
    rw [linearFactor t z c h, ih]
    grind

theorem phaseFreeTwoCell (a b c d : Int) :
  2*(a^2+b^2+c^2+d^2)-((a+c)^2+(b+d)^2)=(a-c)^2+(b-d)^2 := by grind

theorem unevenCellSaturating (a b : Rat) :
   (a+b)^2 + (a-b)^2 = 2*(a^2+b^2) := by grind

theorem twoShorePopulation (a b c d : Rat) :
  (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

theorem scalarTilt (t m n g : Rat) :
  t*m*(n+m)+g = t*m*n+t*m^2+g := by grind

-- Three levels along each of three blocks produce 9 labels and capacity 1/3;
-- temporal linear and all-date costs are different.
theorem distinctCosts (m : Rat) : (1/3:Rat)*m^2 = m*((1/3)*m) := by grind

-- Positive coefficient lower bounds cannot be substituted into z=-1.
theorem alternatingControl : (0:Int) < 3+3+1 ∧ (1:Int)-3+3-1=0 := by decide

#print axioms tensorAllOrders
#print axioms linearFactor
#print axioms centeredPolynomial
#print axioms phaseFreeTwoCell
#print axioms unevenCellSaturating
#print axioms twoShorePopulation
#print axioms scalarTilt
#print axioms distinctCosts
#print axioms alternatingControl
end Bgs.NativePlanckContactScalarFinite
