import Std
/-! Critical tower digit divisibility, localized primitive marker, and toral winding kernels. -/
namespace Bgs.W6CriticalDigitsDiniPhase

theorem protectedDigit (p k n : Nat) (h : k ≤ n) : p^k ∣ p^n := by
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le h
  subst n
  exact ⟨p^j,by simp [Nat.pow_add]⟩

theorem disjointCanonical (N : Nat) (h : 0 < N) : 7*N < 5*(41*N) := by omega

theorem properDivisorHalf (e D : Nat) (he : 0 < e) (h : e ∣ D) (hne : e < D) : 2*e ≤ D := by
  obtain ⟨k,hk⟩ := h
  have two : 2 ≤ k := by
    by_cases hub : 2 ≤ k
    · exact hub
    · have hc : k=0 ∨ k=1 := by omega
      rcases hc with h0 | h1
      · simp [h0] at hk;omega
      · simp [h1] at hk;omega
  have bounds := Nat.mul_le_mul_left e two
  omega

/-- A proper nonzero period forces a marker far outside a fixed excursion core. -/
theorem markerEscapes (K D e : Nat) (he : 0 < e) (hd : e ∣ D) (hsmall : e < D)
    (room : 4*K < D) : ∃ w, e ∣ w ∧ K < w ∧ w < D-K := by
  have half:=properDivisorHalf e D he hd hsmall
  have rem:=Nat.mod_lt K he
  have reco:=Nat.mod_add_div K e
  refine ⟨e*(K/e)+e, ?_, ?_, ?_⟩
  · exact ⟨K/e+1,by simp [Nat.mul_add]⟩
  · omega
  · omega

/-- (Lᵀ-I)(a,b)=0 on the actual native integer winding lattice is trivial. -/
theorem windingFixed (a b : Int) (h1 : 2*a-2*b=0) (h2 : -4*a+2*b=0) :
    a=0 ∧ b=0 := by omega

def action (h : Nat → Int) (c : Int) : Nat → Int
  | 0 => 0
  | n+1 => action h c n + (c+h (n+1)-h n)

theorem telescoping (h : Nat → Int) (c : Int) (n : Nat) :
    action h c n=(n:Int)*c+h n-h 0 := by
  induction n with
  | zero => simp [action]
  | succ n ih =>
    simp [action,ih,Int.add_mul]
    omega

end Bgs.W6CriticalDigitsDiniPhase
#print axioms Bgs.W6CriticalDigitsDiniPhase.protectedDigit
#print axioms Bgs.W6CriticalDigitsDiniPhase.disjointCanonical
#print axioms Bgs.W6CriticalDigitsDiniPhase.markerEscapes
#print axioms Bgs.W6CriticalDigitsDiniPhase.windingFixed
#print axioms Bgs.W6CriticalDigitsDiniPhase.telescoping
