import Std
namespace BGS.CriticalOppositeGaussian

/-- Integer-scaled square-root inequality for nonnegative roots. The proof polynomially clears rational denominators as well. -/
theorem square_root_transport_up (r q : Nat) (h : q ≤ r) :
    (r-q)*(r-q) ≤ r*r-q*q := by
  have hr : r = (r-q)+q := by omega
  have hm := congrArg (fun x : Nat => x*x) hr
  simp only [Nat.add_mul, Nat.mul_add] at hm
  omega

theorem square_root_transport_down (r q : Nat) (h : r ≤ q) :
    (q-r)*(q-r) ≤ q*q-r*r := by
  exact square_root_transport_up q r h

/-- When local labels are kept, deleting all other terms of a finite nonnegative sum cannot increase it. -/
theorem selected_energy_le_total (p : α → Bool) (f : α → Nat) (l : List α) :
    (l.filter p |>.map f |>.sum) ≤ (l.map f |>.sum) := by
  induction l with
  | nil => simp
  | cons a l ih =>
    cases hp : p a <;> simp [hp, List.map_cons, List.sum_cons] <;> omega

/-- Centering by a reference value is an exact affine operation under an unchanged mark total. -/
theorem gauge_subtraction (a b x y c : Int) (h : a+b=0) :
    a*(x-c)+b*(y-c)=a*x+b*y := by
  simp only [Int.mul_sub]
  have hh : a*c+b*c=0 := by rw [← Int.add_mul, h]; simp
  omega

#print axioms square_root_transport_up
#print axioms square_root_transport_down
#print axioms selected_energy_le_total
#print axioms gauge_subtraction
end BGS.CriticalOppositeGaussian
