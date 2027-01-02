import Std
/-! Finite interval and rank kernels for native arbitrary-start matrix frames. -/
namespace Bgs.WindowFrame
def window (f : Nat→Int) (s : Nat) : Nat→Int
 | 0 => 0
 | n+1 => window f s n + f (s+n)
/-- Exact (not distributional) one-date transport of a contiguous statistic. -/
theorem shiftExact (f : Nat→Int) (s n : Nat) :
  window f (s+1) n-window f s n = f (s+n)-f s := by
  induction n with
  | zero=>simp [window]
  | succ n ih=>simp only [window]; have hh : s+1+n=s+(n+1) := by omega
               rw [hh];omega
/-- Genuine closed endpoints cost at most p when a [0,1] readout shifts by p. -/
theorem shiftCost (f : Nat→Int) (cap : Int) (hf : ∀ i, 0≤f i ∧ f i≤cap) (s n : Nat) :
  ∀ p : Nat, window f (s+p) n-window f s n ≤ (p:Int)*cap := by
  intro p; induction p with
  | zero=>simp
  | succ p ih=>have hh:=shiftExact f (s+p) n
               have hu:=(hf (s+p+n)).2; have hl:=(hf (s+p)).1
               have hj : s+(p+1)=s+p+1 := by omega
               rw [hj];grind
/-- Shift cost in the opposite direction too; handles arbitrary starts before smoothing. -/
theorem shiftCostReverse (f : Nat→Int) (cap : Int) (hf : ∀ i, 0≤f i ∧ f i≤cap) (s n : Nat) :
  ∀ p : Nat, window f s n-window f (s+p) n ≤ (p:Int)*cap := by
  intro p; induction p with
  | zero=>simp
  | succ p ih=>have hh:=shiftExact f (s+p) n
               have hu:=(hf (s+p)).2; have hl:=(hf (s+p+n)).1
               have hj : s+(p+1)=s+p+1 := by omega
               rw [hj];grind
/-- Cardinality loss with one end stub for each periodic small-label trajectory.
    Here b is the number of occurrences, first/last the two time coordinates. -/
theorem hitsCap (period b lo hi start len : Nat) (hb : b>0)
    (packing : (b-1)*period ≤ hi-lo) (bounds : start≤lo ∧ hi<start+len) :
    b*period ≤ len+period := by
  have h : b=b-1+1 := by omega
  calc b*period=(b-1+1)*period := congrArg (·*period) h
       _=(b-1)*period+period := by grind
       _≤len+period := by omega
/-- Sharp scalar-gap arithmetic for a 41-group image and source counting norm. -/
theorem chamberGap (N2 kernel atom : Nat) (hk : 41*kernel≤N2) (ha : atom≤kernel) :
    40*N2≤41*(N2-atom) := by omega
/-- A rank-s capture cannot beat s times the greatest single eigenvalue. -/
theorem rankCap (L : List Nat) (a : Nat) (h : ∀ x∈L, x≤a) :
    L.sum≤L.length*a := by
  induction L with
  | nil=>simp
  | cons x q ih=>have hx : x≤a := h x (by simp)
                 have hq : ∀ y∈q, y≤a := by intro y hy;exact h y (by simp [hy])
                 have ht:=ih hq
                 simp only [List.sum_cons,List.length_cons,Nat.add_mul,Nat.one_mul];omega
/-- Positive time average cannot discard its aligned first summand. -/
theorem firstTermNecessity (x : Nat) (l : List Nat) : x≤(x::l).sum := by simp
#print axioms shiftExact
#print axioms shiftCost
#print axioms shiftCostReverse
#print axioms hitsCap
#print axioms chamberGap
#print axioms rankCap
#print axioms firstTermNecessity
end Bgs.WindowFrame
