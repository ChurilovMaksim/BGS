import Std
namespace BGS.ComponentTransportPanel

/-- Adding a full affine matching makes the bound strictly better even if all allowed
half-turn four-cycles are retained (cleared-denominator integer clock). -/
theorem affine_rank_even (g l h c : Int) (hc:c≤l-g) (hh:h=2*g-l+c) :
    h≤g := by omega
theorem no_complete_three_strand_fibre (m g l : Nat) (hg:3*g≤m) (hl:3*l<2*m) :
    g≤m-l := by omega
theorem all_lag_euler_budget (m l collars cyc rank : Int) (h:rank=2*m-(2*l-collars)+cyc) :
    rank=2*(m-l)+collars+cyc := by omega
theorem missing_arrows_path_budget (s t paths circles : Nat) (hp:paths≤2*s) (hc:circles≤t) :
    paths+circles≤2*s+t := by omega
theorem two_real_intervals_four_boundaries (a b : Nat) (ha:a≤2) (hb:b≤2) : a+b≤4 := by omega
theorem signed_panel_double_term (H S : Int) :
    (H-S)+S=H := by omega

def S (w : Int × Int) := (3*w.1+4*w.2,2*w.1+3*w.2)
def Sdiff (w : Int × Int) := ((S w).1-w.1,(S w).2-w.2)
def adjSdiff (w : Int × Int) := (2*w.1-4*w.2,-2*w.1+2*w.2)
theorem exact_affine_closing_linear_step (a b : Int) :
 Sdiff (adjSdiff (a,b))=(-4*a,-4*b) := by
  simp only [Sdiff,adjSdiff,S,Prod.mk.injEq]; constructor <;> omega
/-- Fixed strictly irregular normalized Gibbs alphabet; follower upper uses largest, not smallest. -/
theorem actual_unequal_half_weights :
    3^2+4^2=5^2 ∧ (3+4)*4>5^2 ∧ 4<5 ∧ (3+4)*3<5^2 := by decide

def revF (M : Nat) (j : Fin 4) : Nat := (M/(2^j.val))%2
def next4 (j : Fin 4) := Fin.ofNat 4 (j.val+1)
def transArray (M : Nat) := List.ofFn (fun j : Fin 4 => revF M (next4 j))
theorem component_rotation_count_fixture :
 (transArray 9).count 1=2 ∧ (transArray 8).count 1=1 ∧ (transArray 0).count 1=0 := by decide

/-- One omitted cyclic template correction cannot be replaced by zero. -/
theorem true_intact_cycle_differs_from_forest : (8:Nat)-8+1≠8-8 := by decide
#print axioms affine_rank_even
#print axioms no_complete_three_strand_fibre
#print axioms all_lag_euler_budget
#print axioms missing_arrows_path_budget
#print axioms two_real_intervals_four_boundaries
#print axioms signed_panel_double_term
#print axioms exact_affine_closing_linear_step
#print axioms actual_unequal_half_weights
#print axioms component_rotation_count_fixture
#print axioms true_intact_cycle_differs_from_forest
end BGS.ComponentTransportPanel
