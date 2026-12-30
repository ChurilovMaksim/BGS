import Lean
/- Exact finite cyclic incidence, Gram algebra and remote trace controls.
   The physical Gaussian decay estimates and limiting freeness are analytic inputs, not claimed formalized here. -/
namespace Bgs.NativeFreeBernoulliShiftFinite
section ShortestComponentArc
variable {Color : Type}
def ShortestOn (C : Nat → Color) (i j : Nat) : Prop :=
  ∀ a b, i ≤ a → a < b → b ≤ j → C a = C b → j-i ≤ b-a
theorem interior_avoids_left (C : Nat → Color) (i j h : Nat)
 (hm : ShortestOn C i j) (hi : i<h) (hj : h<j) : C h ≠ C i := by
 intro he
 have hz:=hm i h (by omega) hi (by omega) he.symm
 omega
theorem interior_avoids_right (C : Nat → Color) (i j h : Nat)
 (hm : ShortestOn C i j) (hi : i<h) (hj : h<j) : C h ≠ C j := by
 intro he
 have hz:=hm h j (by omega) hj (by omega) he
 omega
theorem two_interiors_independent (C : Nat → Color) (i j h k : Nat)
 (hm : ShortestOn C i j) (hi : i<h) (hk : h<k) (hj : k<j) : C h ≠ C k := by
 intro he
 have hz:=hm h k (by omega) hk (by omega) he
 omega
theorem interior_compensation_outside (C : Nat → Color) (i j h b : Nat)
 (hm : ShortestOn C i j) (hi : i<h) (hj : h<j) (hne : h≠b) (he : C h=C b) :
 b<i ∨ j<b := by
 by_cases hl : b<i
 · exact Or.inl hl
 by_cases hr : j<b
 · exact Or.inr hr
 have hb₁ : i≤b := by omega
 have hb₂ : b≤j := by omega
 by_cases hh : h<b
 · have hz:=hm h b (by omega) hh hb₂ he
   omega
 · have hz:=hm b h hb₁ (by omega) (by omega) he.symm
   omega
end ShortestComponentArc
theorem affine_relative_exponents (i j h m a b c : Int) :
 (h*m+b)-(i*m+a)-((h*m+b)-(j*m+c))=(j-i)*m+(c-a) := by grind
theorem endpoint_divergence_interior_independent (k a u : Int) : (a+u)+(k-(a+u))=k := by omega
theorem two_weight_CS_exact (p q a b c d : Rat) :
 (p*a^2+q*b^2)*(p*c^2+q*d^2)-(p*a*c+q*b*d)^2=p*q*(a*d-b*c)^2 := by grind
theorem partial_gram_planck_balance (rank rankScale S N : Rat) :
   (rank*N)*(rankScale*S) = N*rankScale*(rank*S) := by grind
theorem remote_copy_indices_disjoint (j k h : Int) (hk : k≠0) (hh : h>2*(Int.natAbs k : Int))
 : j≠j+k ∧ j≠j+h ∧ j+k≠j+h ∧ j+k≠j+h+k := by
 have hp : k ≤ (Int.natAbs k : Int) := by omega
 omega
section RemoteTrace
variable {M R : Type} (mul : M → M → M) (tr : M → R) (one : M)
variable (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
variable (cyclic : ∀ a b, tr (mul a b)=tr (mul b a)) (right1 : ∀ a, mul a one=a)
include assoc cyclic right1 in
theorem exact_remote_involution_transport (D E X V : M) (hD : mul D D=one)
 (hE : mul E V=mul V D) :
 tr (mul (mul (mul D X) E) V)=tr (mul X V) := by
 calc
  tr (mul (mul (mul D X) E) V) = tr (mul (mul D X) (mul E V)) := by rw [assoc]
  _ = tr (mul D (mul X (mul V D))) := by rw [hE,assoc]
  _ = tr (mul (mul X (mul V D)) D) := cyclic _ _
  _ = tr (mul X (mul V (mul D D))) := by rw [assoc,assoc]
  _ = tr (mul X V) := by rw [hD,right1]
end RemoteTrace
theorem half_projection_second_moment : (1:Rat)/2*(6/16)=3/16 := by grind
theorem rank_one_purity_diagonal (p q c : Rat) : p^2+q^2+2*p*q*c=(p+q)^2-2*p*q*(1-c) := by grind
#print axioms interior_avoids_left
#print axioms interior_avoids_right
#print axioms two_interiors_independent
#print axioms interior_compensation_outside
#print axioms affine_relative_exponents
#print axioms endpoint_divergence_interior_independent
#print axioms two_weight_CS_exact
#print axioms partial_gram_planck_balance
#print axioms remote_copy_indices_disjoint
#print axioms exact_remote_involution_transport
#print axioms half_projection_second_moment
#print axioms rank_one_purity_diagonal
end Bgs.NativeFreeBernoulliShiftFinite
