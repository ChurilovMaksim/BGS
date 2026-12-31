import Lean

theorem root_two_upper : (1414214 : Nat)^2 > 2*1000000^2 := by decide
theorem root_l_lower : (2412467 : Nat)^2*50 < 291*1000000^2 := by decide
theorem overlap_crude_lower : (586210 : Nat)^2*291 < 100*1000000^2 := by decide
theorem overlap_precise_upper : (577745 : Nat)^2*(291^2+50^2) > 2*291*50*1000000^2 := by decide
theorem strict_sum_rational : (1414214 : Nat)*1000000 + (577745-0 : Nat)*1412467 < (994000+586210)*1412467 := by decide
theorem cone_expansion_margin : (9999 : Nat)*5827999*50 > 291*10000*1000000 := by decide
