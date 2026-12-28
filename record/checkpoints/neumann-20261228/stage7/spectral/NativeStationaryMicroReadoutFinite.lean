import Std
/-! Exact two-rail rank, force-to-displacement and open-chain exponent pieces only;
no assertion of formalization of finite-type analytic compactness or Markov asymptotics. -/
namespace BGS.NativeStationaryMicroReadoutFinite
theorem two_rails (u v : Int) (h₁ : v-3*u=0) (h₂ : v+u=0) :
    u=0 ∧ v=0 := by omega
theorem primitive_skew_deck (u v k l : Int) (h₁ : v-3*u=4*k)
   (h₂ : v+u=4*l) : u=l-k ∧ v=3*l+k := by omega
theorem force_from_three (a b c t : Int) (hu : a≤t ∧ b≤t ∧ c≤t)
    (hl : -t≤a ∧ -t≤b ∧ -t≤c) :
    -8*t≤6*b-a-c ∧ 6*b-a-c≤8*t := by omega
theorem raw_support_cancels_both_open_sums (s p : Nat) :
    (2+p)*s = s+s+p*s := by grind
theorem remaining_nonempty_chains (m s : Nat) (h : 4*s≤m) :
    s≤m-2*s := by omega
theorem packing_budget (D k : Nat) (h : D≤7*k) : D/7≤k := by omega
end BGS.NativeStationaryMicroReadoutFinite
#print axioms BGS.NativeStationaryMicroReadoutFinite.two_rails
#print axioms BGS.NativeStationaryMicroReadoutFinite.primitive_skew_deck
#print axioms BGS.NativeStationaryMicroReadoutFinite.force_from_three
#print axioms BGS.NativeStationaryMicroReadoutFinite.raw_support_cancels_both_open_sums
#print axioms BGS.NativeStationaryMicroReadoutFinite.remaining_nonempty_chains
#print axioms BGS.NativeStationaryMicroReadoutFinite.packing_budget
