import Lean

/-! Checked finite algebra used by the opposite physical winding singular-tail proof.
No claim to formalize matrix logarithms, native trace estimates, or compact Lie classification. -/
namespace Bgs.OppositeBottTail

/-- A rank cost satisfying product subadditivity is paid twice per generator of a commutator. -/
theorem fourFactorRank {G : Type} (mul : G → G → G) (inv : G → G) (r : G → G → Nat)
    (rp : ∀ a b c d, r (mul a b) (mul c d) ≤ r a c+r b d)
    (ri : ∀ a b, r (inv a) (inv b)≤r a b) (x y X Y : G) :
    r (mul (mul (mul x y) (inv x)) (inv y)) (mul (mul (mul X Y) (inv X)) (inv Y))
    ≤ 2*(r x X+r y Y) := by
  have h1:=rp x y X Y
  have h2:=rp (mul x y) (inv x) (mul X Y) (inv X)
  have h3:=rp (mul (mul x y) (inv x)) (inv y) (mul (mul X Y) (inv X)) (inv Y)
  have hx:=ri x X
  have hy:=ri y Y
  omega

/-- A cyclic coboundary contributes zero to the unwrapped sum; only the jumps count. -/
def walkSum (p : Nat → Int) : Nat → Int
| 0 => 0
| n+1 => walkSum p n + (p (n+1)-p n)
theorem walkTelescopes (p : Nat → Int) (n : Nat) : walkSum p n = p n - p 0 := by
  induction n with
  | zero => simp [walkSum]
  | succ n ih => simp only [walkSum, ih]; omega

theorem closedWalk (p : Nat → Int) (n : Nat) (hc:p n=p 0) : walkSum p n=0 := by
  rw [walkTelescopes, hc]; omega

/-- Under full sign reversal of the second log both equal physical charges add. -/
theorem equalMinusConjugate (x y k : Int) (hx:x=k*k) (hy:y=k*k) : x - (-y) = 2*(k*k) := by omega

/-- Recenter at the idle label in both axial comparisons, then transfer bad counts on the three cosets. -/
theorem twoChartCost (a b c d e W : Nat) (hc : a≤c+d) (he : b≤c+e) (hw : W≤a+b) :
    W≤2*c+d+e := by omega

theorem positiveTail (w u t : Nat) (hw:0<w) (h:w≤t*u) : 0<u := by
  cases u with
  | zero => simp at h; omega
  | succ _ => omega

/-- Number of large singular values persists after a budgeted rank deletion. -/
theorem budgetResists (k dropped left budget : Nat)
    (cost:k≤dropped+left) (limit:dropped≤budget) (nontrivial:budget<k) : 0<left := by omega

/-- Integrating a clipped empirical singular-value profile; finite ordered-layer identity. -/
theorem layerBins (xs : List Nat) (j : Nat) :
    (xs.map (fun x => min x (j+1))).sum =
      (xs.map (fun x => min x j)).sum + (xs.filter (fun x => j < x)).length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    by_cases h : j < a
    · have h' : j+1≤a := by omega
      simp [h,ih,Nat.min_eq_right h',Nat.min_eq_right (Nat.le_of_lt h)]
      omega
    · have h' : a≤j := by omega
      simp [h,ih,Nat.min_eq_left h',Nat.min_eq_left (Nat.le_trans h' (Nat.le_succ j))]
      omega

#print axioms fourFactorRank
#print axioms walkTelescopes
#print axioms closedWalk
#print axioms equalMinusConjugate
#print axioms twoChartCost
#print axioms positiveTail
#print axioms budgetResists
#print axioms layerBins
end Bgs.OppositeBottTail
