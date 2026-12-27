import Lean

/-! Narrow finite constituents of the history, truncation and path-extremal argument.
These integer/rational identities do not formalize the dynamical escape,
matrix Fejér–Riesz theorem, or native asymptotic resolution law. -/
namespace Bgs.HardMonitorAllHorizonFinite

def sumFirst (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => sumFirst f n + f n

theorem finiteObservation (m e : Nat → Rat) (step : ∀ j, e j = m j - m (j+1))
    (n : Nat) : sumFirst e n + m n = m 0 := by
  induction n with
  | zero => simp only [sumFirst]; grind
  | succ n ih =>
    simp only [sumFirst]
    rw [step n]
    grind

theorem sumWithTail (f : Nat → Rat) (k l : Nat) :
    sumFirst f (k+l) = sumFirst f k + sumFirst (fun j => f (k+j)) l := by
  induction l with
  | zero => simp only [sumFirst,Nat.add_zero]; grind
  | succ l ih =>
    change sumFirst f (k+l) + f (k+l) = sumFirst f k + (sumFirst (fun j => f (k+j)) l + f (k+l))
    rw [ih]
    grind

theorem truncatedCrossing (f : Nat → Rat) {n s : Nat} (hs : s ≤ n) :
    sumFirst f n = sumFirst f (n-s) + sumFirst (fun j => f (n-s+j)) s := by
  have h := sumWithTail f (n-s) s
  have h₀ : n-s+s = n := by omega
  rw [h₀] at h
  exact h

theorem guardedLag {T M i j s : Nat} (hi : M+i < T) (hj : M+j+s < T+M) :
    M+i < M+j+s+T ∧ M+j+s < M+i+T := by omega

theorem terminalCannotMatch {T M i j s : Nat} (hi : M+i < T)
    (late : T+M ≤ M+j+s) : i ≠ j+s := by omega

theorem normalizedErrorIdentity (raw b coeff miss endpoint : Rat)
    (recurrence : raw = b*coeff + miss + endpoint) :
    raw-coeff = miss+endpoint-(1-b)*coeff := by grind

theorem simultaneousTailBudget {e miss endpoint correction : Rat}
    (hm : -e ≤ miss ∧ miss ≤ e)
    (he : -(e*e) ≤ endpoint ∧ endpoint ≤ e*e)
    (hc : -(e*e) ≤ correction ∧ correction ≤ e*e) :
    -(e+2*(e*e)) ≤ miss+endpoint+correction ∧
    miss+endpoint+correction ≤ e+2*(e*e) := by grind

def ceilCount (n h : Nat) := n/h + (if n%h=0 then 0 else 1)

theorem ceilBrackets (n h : Nat) (hh : 0<h) :
    n ≤ ceilCount n h*h ∧ ceilCount n h*h < n+h := by
  have hm := Nat.mod_lt n hh
  have hd := Nat.mod_add_div n h
  rw [Nat.mul_comm h (n/h)] at hd
  by_cases hz : n%h = 0
  · simp [ceilCount,hz]; omega
  · simp only [ceilCount,hz,if_false,Nat.add_mul,Nat.one_mul];omega

/-- h-step nilpotent shift: every residue-class chain has this maximal length. -/
theorem everyPathWithinCeiling {n h a q : Nat} (hh : 0<h)
    (atIndex : a + q*h < n) : q < ceilCount n h := by
  have bound := (ceilBrackets n h hh).1
  by_cases yes : q < ceilCount n h
  · exact yes
  · have hq : ceilCount n h ≤ q := by omega
    have hu := Nat.mul_le_mul_right h hq
    omega

theorem missingCoefficientForcesOne (q : Nat → Rat) {n h : Nat} (hn : 0<n)
    (hh : n≤h) (zeroBeyond : ∀s, n≤s → q s=0) :
    ∃s, 1≤s ∧ s≤h ∧ 1-q s=1 := by
  refine ⟨n,by omega,hh,?_⟩
  rw [zeroBeyond n (by omega)]
  grind

/-- Clearing denominator 9: (2,1,2)/3 is unit and both lag numerators equal four. -/
theorem threeTwoPrimal :
    (2 : Int)^2+1^2+2^2=9 ∧ (2 : Int)*1+1*2=4 ∧ (2 : Int)*2=4 := by decide

/-- Clear the positive denominator 18; the dual slack has diagonal 8 and
     off-diagonal entries -2,-7,-2. Every proper principal minor is positive. -/
theorem threeTwoDual :
    let v : Int := 8
    let a : Int := 2
    let b : Int := 7
    0 < v ∧ 0 < v*v-a*a ∧ 0 < v*v-b*b ∧
    v^3-2*a*a*v-b*b*v-2*a*a*b = 0 := by decide

#print axioms finiteObservation
#print axioms sumWithTail
#print axioms truncatedCrossing
#print axioms guardedLag
#print axioms terminalCannotMatch
#print axioms normalizedErrorIdentity
#print axioms simultaneousTailBudget
#print axioms ceilBrackets
#print axioms everyPathWithinCeiling
#print axioms missingCoefficientForcesOne
#print axioms threeTwoPrimal
#print axioms threeTwoDual
end Bgs.HardMonitorAllHorizonFinite
