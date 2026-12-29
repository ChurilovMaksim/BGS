import Lean

/-! Finite kernels of the exact native-prefix realization: cell allocations,
protected rotations, right-inverse alias tests and first/second-count control.
The large-N motif, fixed-point analytic fitting, UI, and BGS are not proved here. -/
namespace Bgs.NativeExactPrefixTaggedUniversality

def budget (prior : Int) : List Int → Int
 | [] => 0
 | v::xs => (v-prior)+budget v xs

def lastValue (x : Int) : List Int → Int
 | [] => x
 | v::xs => lastValue v xs

theorem floor_budget_telescopes (start : Int) (xs : List Int) :
  budget start xs = lastValue start xs-start := by
 induction xs generalizing start with
 | nil => simp [budget,lastValue]
 | cons v xs ih => simp only [budget,lastValue,ih];omega

theorem hard_fill_or_delete (old target : Nat) :
 old-(old-target)+(target-old)=target := by omega

theorem no_sum_alias (R H h j : Int) (hr:2*H<R) (hh:0<h) (hj:0<j)
 (hx:h≤H) (hy:j≤H) : 0<h+j ∧ h+j<R := by omega

theorem difference_alias_only_equal (R H h j m : Int) (hr:2*H<R)
 (hh:0<h) (hj:0<j) (hx:h≤H) (hy:j≤H) (eq:h-j=m*R) : h=j := by
 by_cases e:m=0
 · simp [e] at eq; omega
 · by_cases s:0<m
   · have hR : 0<R := by omega
     have p : 0 ≤ (m-1)*R := Int.mul_nonneg (by omega) (by omega)
     grind
   · have hR : 0<R := by omega
     have p : 0 ≤ (-m-1)*R := Int.mul_nonneg (by omega) (by omega)
     grind

theorem high_amplitude (q n : Nat) : q*n*(q*n)=q*(q*(n*n)) := by grind

theorem nonresonant_placement (q a b : Nat) (hq : 0<q) (h : ¬ a∣b) :
 ¬ (q*a) ∣ (q*b) := by
 intro hdiv
 obtain ⟨s,hs⟩:=hdiv
 apply h
 refine ⟨s,?_⟩
 exact Nat.eq_of_mul_eq_mul_left hq (by simpa [Nat.mul_assoc] using hs)

def mass : List Nat → Nat
 | [] => 0
 | x::xs => x+mass xs

def sq : List Nat → Nat
 | [] => 0
 | x::xs => x*x+sq xs

theorem cap_uses_only_first_tail (xs : List Nat) (M : Nat) (hh : ∀ i∈xs,i≤M) :
 sq xs ≤ M*mass xs := by
 induction xs with
 | nil => simp [sq,mass]
 | cons x xs ih =>
   have hx:x≤M:=hh x (by simp)
   have ht:∀ i∈xs,i≤M:=by intro i h; exact hh i (by simp [h])
   have hz:=ih ht
   have hmul:=Nat.mul_le_mul_right x hx
   simp only [sq,mass,Nat.mul_add]
   omega

theorem circular_shift_preserves_det_exponent (k step total : Int) :
 total+k*step-total=k*step := by omega

theorem real_reserve_zero_preserves_sum (g r s : Rat) (h:r+s=0) :
 g+r+s=g := by grind

theorem band_cross_average (k off diag : Rat) (h:off=0) :
 k*diag+k*off=k*diag := by grind
end Bgs.NativeExactPrefixTaggedUniversality

#print axioms Bgs.NativeExactPrefixTaggedUniversality.floor_budget_telescopes
#print axioms Bgs.NativeExactPrefixTaggedUniversality.hard_fill_or_delete
#print axioms Bgs.NativeExactPrefixTaggedUniversality.no_sum_alias
#print axioms Bgs.NativeExactPrefixTaggedUniversality.difference_alias_only_equal
#print axioms Bgs.NativeExactPrefixTaggedUniversality.high_amplitude
#print axioms Bgs.NativeExactPrefixTaggedUniversality.nonresonant_placement
#print axioms Bgs.NativeExactPrefixTaggedUniversality.cap_uses_only_first_tail
#print axioms Bgs.NativeExactPrefixTaggedUniversality.circular_shift_preserves_det_exponent
#print axioms Bgs.NativeExactPrefixTaggedUniversality.real_reserve_zero_preserves_sum
#print axioms Bgs.NativeExactPrefixTaggedUniversality.band_cross_average
