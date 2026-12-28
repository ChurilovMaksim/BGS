import Std
/-! Genuine finite terminal-rail algebra, integer force recurrence, disjoint-threshold
    bookkeeping and literal fixed-time slack. Does not formalize HJ or asymptotic TV. -/
namespace BGS.NativeZeroForcePositionFinite
theorem terminal_rail_lattice (a b e h j : Int)
    (h₀ : -3*a+b+e=4*h) (h₁ : a+b+e=4*j) :
    a=j-h ∧ b=3*j+h-e := by omega
theorem terminal_direction_rank (a b : Int) (h : -3*a+b=0) (k : a+b=0) :
    a=0 ∧ b=0 := by omega
def next (v : Int × Int) (r : Int) : Int × Int := (v.2,6*v.2-v.1-r)
def prev (v : Int × Int) (r : Int) : Int × Int := (6*v.1-v.2-r,v.1)
theorem reverse_force (v : Int × Int) (r : Int) : prev (next v r) r = v := by
  rcases v with ⟨a,b⟩
  change (6*b-(6*b-a-r)-r,b)=(a,b)
  have t : 6*b-(6*b-a-r)-r=a := by omega
  rw [t]
theorem forward_force (v : Int × Int) (r : Int) : next (prev v r) r = v := by
  rcases v with ⟨a,b⟩
  change (a,6*a-(6*a-b-r)-r)=(a,b)
  have t : 6*a-(6*a-b-r)-r=b := by omega
  rw [t]
theorem two_small_cannot_cover (h a b w : Nat)
    (ha : 3*a<h) (hb : 3*b<h) (hw : h≤w) : ¬ w≤a+b := by omega
theorem literal_hj_error : 3200*3*10^16 < (10:Nat)^80 := by decide
end BGS.NativeZeroForcePositionFinite
#print axioms BGS.NativeZeroForcePositionFinite.terminal_rail_lattice
#print axioms BGS.NativeZeroForcePositionFinite.terminal_direction_rank
#print axioms BGS.NativeZeroForcePositionFinite.reverse_force
#print axioms BGS.NativeZeroForcePositionFinite.forward_force
#print axioms BGS.NativeZeroForcePositionFinite.two_small_cannot_cover
#print axioms BGS.NativeZeroForcePositionFinite.literal_hj_error
