import Lean
theorem pair_positive_coefficient (P C I : Int) :
    (P-I) + (-(C-I)) = P-C := by omega
theorem pair_negative_coefficient (P C J : Int) :
    (-J) + (P-(C-J)) = P-C := by omega
theorem omitted_reciprocal_count (p r : Int) : p-(p-r)=r := by omega
theorem paired_first_order_height (H h hi hr : Int) :
    (-H+hi)+(h-hi) = -(H-h) ∧ hr+(-H+h-hr)=-(H-h) := by omega
theorem paired_first_order_center (S si sr : Int) :
    (S-si)-(S-si)=0 ∧ sr-sr=0 := by omega
theorem slow_relative_error_exponent (H k : Int) :
    H+k-H=k := by omega
