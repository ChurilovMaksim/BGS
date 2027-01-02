import Std.Tactic

theorem survivalStep (a q k : Nat) (ha : q ≤ a) (hk : k ≤ q) : q-k ≤ a-k := by omega

theorem categoricalMass (a b c : Int) (h : a+b+c=1) : a+b = 1-c := by omega

theorem contactTelescope (a b : Int) : 1 - (1-a)*(1-b)=a+(1-a)*b := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

theorem typeCount (m k : Nat) (hk : k < m) : 0 < m-k := by omega

#print axioms survivalStep
#print axioms categoricalMass
#print axioms contactTelescope
#print axioms typeCount
