import Std

namespace UpperHalfSlip

-- The actual active hinge implies one date is in the large calendar range.
theorem large_date (L d r s j : Nat)
    (hd : 42 * L ≤ 10 * d) (hk : d + j ≤ r + s) :
    21 * L ≤ 10 * max r s := by
  have hr := Nat.le_max_left r s
  have hs := Nat.le_max_right r s
  omega

-- On the primitive anti-diagonal there is no wrap at j=0,1.
theorem no_wrap (d r s j : Nat) (hr : 1 ≤ r) (hs : 1 ≤ s)
    (hj : j ≤ 1) (hk : r + s = d + j) : max r s ≤ d := by
  have hrd : r ≤ d := by omega
  have hsd : s ≤ d := by omega
  exact Nat.max_le.mpr ⟨hrd, hsd⟩

-- On small E tail, t<1.25d, i.e. at most one wrap.
theorem short_wrap (L d r s : Nat) (hd : 42 * L ≤ 10 * d)
    (he : 100 * (r + s) < 100*d + 103*L) : 4 * max r s < 5*d := by
  have hm : max r s ≤ r+s := Nat.max_le.mpr ⟨by omega, by omega⟩
  omega

-- Fixed numerical margins in integer millionths, conservative H > 1.76.
theorem margin_chart : (1029000 : Nat) - 2273 > 1020000 := by decide
-- For trace N^1.022 * exp[(-1/2+.01/1.76) H d], d/L≥4.2.
theorem margin_trace : (23191 : Nat) * 1000000 > 1029000 * 22000 := by decide
theorem margin_large_excess : (1030000 : Nat) - 2273 > 1020000 := by decide

#print axioms large_date
#print axioms no_wrap
#print axioms short_wrap
#print axioms margin_chart
#print axioms margin_trace
#print axioms margin_large_excess
end UpperHalfSlip
