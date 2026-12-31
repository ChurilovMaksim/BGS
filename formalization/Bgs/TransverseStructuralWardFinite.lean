import Lean

/-! Exact determinant and localized-conjugator kernels. -/
namespace Bgs.TransverseStructuralWardFinite

theorem cramerFirst (p q r s a b : Rat) :
  (p*s-q*r)*a=s*(p*a+r*b)-r*(q*a+s*b) := by grind

theorem cramerSecond (p q r s a b : Rat) :
  (p*s-q*r)*b=p*(q*a+s*b)-q*(p*a+r*b) := by grind

theorem cramerGap (p q r s a b : Rat) (hd : p*s-q*r≠0)
    (h1 : p*a+r*b=0) (h2 : q*a+s*b=0) : a=0 ∧ b=0 := by
  have ha := cramerFirst p q r s a b
  have hb := cramerSecond p q r s a b
  rw [h1,h2] at ha hb
  grind

/-- The diagonal group action on two coordinates lifts conjugation on the first. -/
theorem collectiveFirstLift {α β : Type} (f finv : α → α) (g ginv : β → β)
    (x : α → α) (rightinv : ∀ b, g (ginv b)=b) (p : α × β) :
    (f (x (finv p.1)), g (ginv p.2)) = (f (x (finv p.1)), p.2) := by rw [rightinv]

theorem nonzeroIntDet (d : Int) (h : d≠0) : d≤ -1 ∨ 1≤d := by omega

#print axioms cramerFirst
#print axioms cramerSecond
#print axioms cramerGap
#print axioms collectiveFirstLift
#print axioms nonzeroIntDet
end Bgs.TransverseStructuralWardFinite
