import Lean
theorem upper_charge_positive (N q l : Int) (hq : N ≤ q) (hl : l < N) : 0 < q-l := by omega
theorem reflected_charge (N q l : Int) :
    (N-1-q)-(N-1-l) = -(q-l) := by omega
theorem reflected_centered_heat (L q l : Int) :
    ((2*L-q)-L)^2 - ((2*L-l)-L)^2 = (q-L)^2 - (l-L)^2 := by grind
theorem upper_tail_exponent (N j : Int) : (N-j)+j=N := by omega
theorem lower_tail_exponent (N j : Int) : (j+1)=(j-N+1)+N := by omega
theorem reciprocal_complement_centroid (s n : Int) :
    (n-1)*s+((2-n)-1)*s=0 := by grind
theorem reciprocal_complement_twice (n : Int) : 2-(2-n)=n := by omega
theorem complement_laplace_size (p k : Int) : (p-k)+k=p := by omega
theorem swap_half_sign_exponent (p r : Int) : r*(p-r)=(p-r)*r := by grind
