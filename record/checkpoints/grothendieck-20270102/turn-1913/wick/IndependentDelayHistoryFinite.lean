import Std
/-! Exact clock and finite scalar telescope identities; no native dynamical formalization. -/
theorem delay_total_clock (m n a b t u : Int) :
    (m+b-a+u-t)+(n+a-b+t-u)=m+n := by omega
theorem independent_window_order (m n t u ell T : Int)
    (_ht : 0≤t) (ht' : t<T) (hu : 0≤u) (hu' : u<T)
    (hT : T+ell<m) (hT' : T+ell<n) :
    t+ell < m+u ∧ m+u+ell < m+n := by omega
theorem four_delay_sum (a b c d e : Rat) :
    (b-a)+(c-b)+(d-c)+(e-d)=e-a := by grind
theorem averaged_scale (n t s : Rat) (hn:n≠0) (_ht:t≠0) :
    n*s*s/(t*t)*(n*n)^2/(n^3)=n^2*s*s/(t*t) := by grind
#print axioms delay_total_clock
#print axioms independent_window_order
#print axioms four_delay_sum
#print axioms averaged_scale
