import Std
/-! Exact finite rank, local transfer, and scalar kernels; no claim to a Lean
    proof of the native compressed-operator estimates or deterministic process calculus. -/
namespace Bgs.NativeTenPortShadow

theorem clip_lower (a b k : Int) (h : a ≤ b) (g : a≤k) : a ≤ min b k := by omega
theorem cohort_bounded_after_rank (h r e F k : Int) (hh : h≤k)
    (hr : 0≤r) (he : 0≤e) (hf : h-r-e≤F) : h-r-e ≤ min F k := by omega
theorem cap_cost_integer (a s : Int) :
   a*a-4*s*(a-s)=(a-2*s)*(a-2*s) := by grind
theorem sharp_huber_cost (a s : Int) : 4*s*(a-s) ≤ a*a := by
  have v : 0 ≤ (a-2*s)*(a-2*s) := by
    by_cases h : 0 ≤ a-2*s
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have e := cap_cost_integer a s
  omega
theorem modulo_count_density (deep other : Nat) (h : other=40*deep) :
   41*(24*deep+16*other)=(16*41+8)*(deep+other) := by omega
theorem five_deep_clip (a b c d e : Nat) (ha:a≤24) (hb:b≤24) (hc:c≤24)
    (hd:d≤24) (he:e≤24) : a+b+c+d+e≤120 := by omega
theorem geometry_price_order (r : Nat) (h:r≤10) : 6≤16-r := by omega
theorem square_compact_guards : 3560*1000 + 56*1000 + 64*1000 ≤ 3680*1000 := by decide
theorem common_scan_error (actual fine error : Int) (h:actual≤fine+error)
    (b:fine≤3679) (c:error≤1) : actual≤3680 := by omega
theorem safe_native_sine_gap (A S : Int) (h : 3780 < A) (s : S < 3680) : 100 < A-S := by omega
theorem disjoint_union_rank_not_single : (10:Nat)+10>10 := by decide
theorem exact_repeated_old (n : Nat) : 5*41*(41*n)=1681*(5*n) := by omega

#print axioms clip_lower
#print axioms cohort_bounded_after_rank
#print axioms cap_cost_integer
#print axioms sharp_huber_cost
#print axioms modulo_count_density
#print axioms five_deep_clip
#print axioms geometry_price_order
#print axioms square_compact_guards
#print axioms common_scan_error
#print axioms safe_native_sine_gap
#print axioms disjoint_union_rank_not_single
#print axioms exact_repeated_old
end Bgs.NativeTenPortShadow
