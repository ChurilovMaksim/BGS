import Std
-- Exact finite return/survivor budget: losses of successive columns telescope.
theorem returnBudgetTwo (r a b l m : Int) (h1 : r = a+l) (h2 : a = b+m) :
    r = l+m+b := by omega
theorem returnBudgetThree (r a b c l m n : Int)
    (h1 : r = a+l) (h2 : a = b+m) (h3 : b = c+n) :
    r = l+m+n+c := by omega
-- High cyclic powers contain the same total return clock at every starting position.
theorem clockCycleThree (a b c : Nat) : a+b+c = b+c+a := by omega
theorem twoCyclesThree (a b c : Nat) :
    a+b+c+a+b+c = 2*(a+b+c) := by omega
theorem normalizedTailMass (N r s tail : Nat) (hr : r ≤ N)
    (h : s+tail = N-r) : r+s+tail=N := by omega
#print axioms returnBudgetTwo
#print axioms returnBudgetThree
#print axioms clockCycleThree
#print axioms twoCyclesThree
#print axioms normalizedTailMass
