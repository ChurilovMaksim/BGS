import Std
/-! Finite algebra kernels for all-returning-twist fidelity. No formalization of Egorov, analyticity or its asymptotic trace-null lemma. -/
namespace Bgs.AllTwistPhaseMesh

theorem rectangle_product_error (a b e f : Int) :
  (a+e)*(b+f)-a*b = a*f+b*e+e*f := by grind

theorem lift_rescale_congruence (c x w N z : Int) (h : c*x=w+N*z) :
    c*x-w=N*z := by omega

theorem lifted_residue_equivalence (x w N : Int) :
    (∃ z, x = w + N*z) ↔ (∃ z, x-w = N*z) := by
  constructor <;> rintro ⟨z,h⟩ <;> exact ⟨z,by omega⟩

theorem exact_pell_norm (x y : Int) :
    (3*x-4*y)^2-2*(-2*x+3*y)^2=x^2-2*y^2 := by grind

theorem positive_weight_bound (a b C : Nat) (h : a ≤ C) : a*b ≤ C*b :=
    Nat.mul_le_mul_right b h

def mass : List (Nat × Nat) → Nat
  | [] => 0
  | (_,b)::l => b+mass l

def overlap : List (Nat × Nat) → Nat
  | [] => 0
  | (a,b)::l => a*b+overlap l

theorem overlap_max (l : List (Nat × Nat)) (M : Nat)
    (h : ∀ p ∈ l, p.1 ≤ M) : overlap l ≤ M*mass l := by
  induction l with
  | nil => simp [overlap,mass]
  | cons p l ih =>
    rcases p with ⟨a,b⟩
    have ha : a ≤ M := h (a,b) (by simp)
    have hl := ih (fun p hp => h p (by simp [hp]))
    have hz := Nat.mul_le_mul_right b ha
    simp only [overlap,mass,Nat.mul_add]
    omega

def triangular : Nat → Nat
  | 0 => 0
  | n+1 => triangular n + n

theorem fejer_pair_count (n : Nat) : 2*triangular n+n=n*n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [triangular,Nat.mul_add,Nat.add_mul] at *
    omega

theorem adaptive_real_mass (a b : Int) : (a+b*0)*a+(b-a*0)*b=a*a+b*b := by grind

theorem adjacent_deficit (u v : Int) : (u+v)^2+(u-v)^2=2*(u^2+v^2) := by grind

theorem full_canonical_sign (n m : Int) : (n-m)+(m-n)=0 := by omega

#print axioms rectangle_product_error
#print axioms lift_rescale_congruence
#print axioms lifted_residue_equivalence
#print axioms exact_pell_norm
#print axioms positive_weight_bound
#print axioms overlap_max
#print axioms fejer_pair_count
#print axioms adaptive_real_mass
#print axioms adjacent_deficit
#print axioms full_canonical_sign
end Bgs.AllTwistPhaseMesh
