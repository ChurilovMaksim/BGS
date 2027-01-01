import Std
namespace BGS.NativePartialFreeGap

def posSlots : List Bool → Nat
 | [] => 0
 | true :: xs => 1 + posSlots xs
 | false :: xs => posSlots xs

def freeSlots : List Bool → Nat
 | [] => 0
 | true :: xs => freeSlots xs
 | false :: xs => 1 + freeSlots xs

def enumeratedMass (a b : Nat) : List Bool → Nat
 | [] => 1
 | true :: xs => (a*a+b*b)*enumeratedMass a b xs
 | false :: xs => ((a+b)*(a+b))*enumeratedMass a b xs

theorem two_pressure_partition (a b : Nat) (xs : List Bool) :
    enumeratedMass a b xs =
    (a*a+b*b)^(posSlots xs)*((a+b)*(a+b))^(freeSlots xs) := by
  induction xs with
  | nil => simp [enumeratedMass,posSlots,freeSlots]
  | cons h t ih =>
    cases h <;> simp only [enumeratedMass,posSlots,freeSlots,ih,Nat.pow_add,Nat.pow_one] <;> ac_rfl

theorem clocks_accounted (xs : List Bool) : posSlots xs + freeSlots xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons h t ih => cases h <;> simp [posSlots,freeSlots] <;> omega

theorem full_binary_model : enumeratedMass 3 4 [true,false,true,false,false] =
    25^2*49^3 := by decide

theorem temporal_discount (f e eps j : Int) :
    (f+e*j)+(-f-eps*j)=(e-eps)*j := by simp[Int.sub_mul]; omega

theorem strict_discount_exponent (b e : Nat) (he : 0<e) : 2*b<2*b+e := by omega

theorem at_least_half_unclaimed (u shared : Nat) (h : 2*shared≤u) :
    u≤2*(u-shared) := by omega

theorem duplicate_source_impossible (s d target count : Nat)
    (registered : Nat → Nat → Prop)
    (uniq : ∀ i j t, registered i t → registered j t → i=j)
    (h₁ : registered s target) (h₂ : registered ((s+d)%count) target)
    (hn : (s+d)%count≠s) : False := by
  exact hn ((uniq _ _ _ h₂ h₁))

theorem conditional_second_phase (u z ω : Int) : (u+z)*ω = u*ω+z*ω := by simp[Int.add_mul]

theorem signed_areajacobian_time_slide (p q z : Int) :
    (z-p)-(z-q)+(p-q)=0 := by omega

theorem inverse_signed_sum (v₀ v₁ w₀ w₁ : Int)
    (h : v₀-w₀=w₁-v₁) : (v₀-w₀)+(v₁-w₁)=0 := by omega

theorem opposite_fundamental_face (q x : Int) (h₀ : -q ≤ x) (h₁ : x < q) :
    -q < -x ∧ -x ≤ q := by omega

theorem positive_negative_start (o d t : Int) (h₀ : t=o+d) : t-d=o := by omega

theorem ordinary_half_commutator (a b c d : Int) :
    a*b+c*(2*b+d)-(a+c)*(b+d)=b*c-a*d := by
    have hj : 2*b=b+b := by omega
    rw [hj]
    simp only [Int.add_mul,Int.mul_add,Int.mul_comm b c]
    omega

#print axioms two_pressure_partition
#print axioms clocks_accounted
#print axioms full_binary_model
#print axioms temporal_discount
#print axioms strict_discount_exponent
#print axioms at_least_half_unclaimed
#print axioms duplicate_source_impossible
#print axioms conditional_second_phase
#print axioms signed_areajacobian_time_slide
#print axioms inverse_signed_sum
#print axioms opposite_fundamental_face
#print axioms positive_negative_start
#print axioms ordinary_half_commutator
end BGS.NativePartialFreeGap
