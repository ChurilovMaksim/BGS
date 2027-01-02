import Lean

/-! Exact finite/integer core of reciprocal-front compression and branch budgets.
The weighted hyperbolic/connection approximation remains the analytic argument. -/
namespace Bgs.ReciprocalFronts

theorem windingInvariant (k l m j : Int) :
    k*(l+j)-(m+k*j)=k*l-m := by rw [Int.mul_add]; omega

theorem relativeScheduleInvariance (l x y z j : Int) :
    ((l+j+x)-(l+j+y), (l+j+z)-(l+j+x))=((l+x)-(l+y),(l+z)-(l+x)) := by
  apply Prod.ext <;> simp <;> omega

theorem lagArithmetic (C A k l n t : Int) :
    C*l+A=t*(k*l-n) ↔ (C-t*k)*l= -(A+t*n) := by
  rw [Int.mul_sub, Int.sub_mul, Int.mul_assoc]; omega

theorem smallRemainder (u l v : Int) (hl : 0<l) (hlo : -l<v) (hhi : v<l)
    (h : u*l= -v) : u=0 ∧ v=0 := by
  have zl : 0≤l := by omega
  by_cases hu : 0<u
  · have hh := Int.mul_le_mul_of_nonneg_right (show (1:Int)≤u by omega) zl
    rw [Int.one_mul] at hh
    omega
  · by_cases hv : u<0
    · have hh := Int.mul_le_mul_of_nonneg_right (show u≤(-1:Int) by omega) zl
      rw [Int.neg_one_mul] at hh
      omega
    · have h0 : u=0 := by omega
      simp [h0] at h
      exact ⟨h0, by omega⟩

/-- Wrap-aware equality for any fixed physical cycle multiplier t. -/
theorem compressedLagGuard (C A k l n t : Int) (hl : 0<l)
    (hlo : -l<A+t*n) (hhi : A+t*n<l) :
    C*l+A=t*(k*l-n) ↔ C=t*k ∧ A+t*n=0 := by
  rw [lagArithmetic]
  constructor
  · intro hx
    have hh := smallRemainder _ _ _ hl hlo hhi hx
    exact ⟨by omega, hh.2⟩
  · rintro ⟨hc,ha⟩
    simp [hc,ha]

theorem singletonSlip (l x y : Int) (h : (l+x)-(l+y)≠0) : x-y≠0 := by omega
theorem durationBalance (l x y z : Int) :
    l+z=(l+x)+(z-x) ∧ (l+y)+(x-y)=l+x := by omega
theorem boxBound (a b kR nR l : Int) (ha : -2*kR≤a ∧ a≤2*kR)
    (hb : -2*kR≤b ∧ b≤2*kR)
    (h : 4*kR+2*nR<l) (tN : Int) (ht : -2*nR≤tN ∧ tN≤2*nR) :
    -l < a-b+tN ∧ a-b+tN < l := by omega

theorem twoComponents (a b D : Nat) (h : 2*D≤a+b) : D≤a ∨ D≤b := by omega

theorem collarBudget (A B E gap : Int) (ha : 4*A≤gap) (hb : 4*B≤gap)
    (he : 3*A≤E) : 2*(A+B-gap)≤-gap ∧ 3*(A-E)≤ -2*E := by omega

theorem shortWindow (s v e : Int) (f : Int → Int) :
    (f (s+v+e)-f s)-(f (s+v)-f s)= f (s+v+e)-f (s+v) := by omega

#print axioms windingInvariant
#print axioms relativeScheduleInvariance
#print axioms lagArithmetic
#print axioms smallRemainder
#print axioms compressedLagGuard
#print axioms singletonSlip
#print axioms durationBalance
#print axioms boxBound
#print axioms twoComponents
#print axioms collarBudget
#print axioms shortWindow
end Bgs.ReciprocalFronts
