import Std.Tactic

-- A nonnegative rank-two mean trace splits into its coordinate blocks.
theorem positive_mean_block_sum (x y : Int) (hx : 0≤x) (hy : 0≤y) : 0≤x+y := by omega

-- Squared shell-sum bounds use only positive diagonal terms.
theorem shell_square_split (x y : Int) : (x+y)^2 ≤ 2*x*x+2*y*y := by
  have h : 0≤(x-y)*(x-y) := by
    by_cases h0 : 0≤x-y
    · exact Int.mul_nonneg h0 h0
    · have h1 : x-y≤0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1
  grind

-- The exact identity underlying coordinate trace subtraction.
theorem center_trace_remove (a m e : Int) : (a+m+e)-m=a+e := by omega

#print axioms positive_mean_block_sum
#print axioms shell_square_split
#print axioms center_trace_remove
