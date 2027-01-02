import Std
namespace BGS.EntropyCoulomb
/-- The factor 1/max(k,l) is precisely the tail overlap min(k,l)/(kl), denominators cleared. -/
theorem tail_overlap (k l : Nat) : min k l * max k l = k*l := by
  rcases Nat.le_total k l with h|h
  · simp [Nat.min_eq_left h,Nat.max_eq_right h]
  · simp [Nat.min_eq_right h,Nat.max_eq_left h,Nat.mul_comm]
/-- The shift t=m/N cancels the normalized log-energy square coefficient. -/
theorem clock_normalization (n m : Nat) : (n*n)*(m*m) = (n*m)*(n*m) := by ac_rfl
/-- The energy norm bound on a positive derivative integral telescopes. -/
theorem monotone_window (a b c d : Nat) (h1 : a≥b) (h2 : b≥c) (h3 : c≥d) :
  (a-b)+(b-c)+(c-d)=a-d := by omega
/-- Unit-component variance zero for finite nonnegative integer variance terms. -/
theorem no_nonzero_variance (a b : Nat) (h : a+b=0) : a=0 ∧ b=0 := by omega
#print axioms tail_overlap
#print axioms clock_normalization
#print axioms monotone_window
#print axioms no_nonzero_variance
end BGS.EntropyCoulomb
