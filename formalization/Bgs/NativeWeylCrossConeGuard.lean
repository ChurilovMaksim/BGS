import Lean

/-! Integer-cover geometry and rational margins for the Weyl cross-cone.
These are not formalizations of quantum propagation, weighted operators,
or any asymptotic spectral statement. -/
namespace Bgs.NativeWeylCrossConeGuard

/-- Both coordinate wedges, omitting the origin, without a radial cutoff. -/
def cross (v : Int × Int) : Prop :=
  (v.1 ≠ 0 ∨ v.2 ≠ 0) ∧ (9*v.2^2 ≤ 8*v.1^2 ∨ 9*v.1^2 ≤ 2*v.2^2)

def step (v : Int × Int) : Int × Int :=
  (3*v.1+2*v.2, 4*v.1+3*v.2)

def orbit (v : Int × Int) : Nat → Int × Int
  | 0 => v
  | n+1 => step (orbit v n)

/-- A forward-invariant sector and its opposite. -/
def sector (v : Int × Int) : Prop :=
  (0 < v.1 ∧ v.1 ≤ v.2 ∧ v.2 ≤ 2*v.1) ∨
  (v.1 < 0 ∧ 2*v.1 ≤ v.2 ∧ v.2 ≤ v.1)

private theorem shrink (x y : Int) (hne : x ≠ 0 ∨ y ≠ 0)
    (h : 289*y^2 ≤ 288*x^2) : y.natAbs < x.natAbs := by
  by_cases hh : y.natAbs < x.natAbs
  · exact hh
  have he := Int.ofNat_le.mpr (Nat.mul_self_le_mul_self
    (show x.natAbs ≤ y.natAbs by omega))
  rw [Int.natAbs_mul_self, Int.natAbs_mul_self] at he
  have hx := Int.sq_nonneg x
  have hy := Int.sq_nonneg y
  have hs (a : Int) : a^2 = a*a := by grind
  simp only [hs] at h hx hy
  have h0 : x*x = 0 := by omega
  have h1 : y*y = 0 := by omega
  rw [Int.mul_eq_zero] at h0 h1
  omega

theorem linearCover (v : Int × Int) (h : cross v) :
    v.2.natAbs < v.1.natAbs ∨ 2*v.1.natAbs < v.2.natAbs := by
  have hv := h.1
  have hx := Int.sq_nonneg v.1
  have hy := Int.sq_nonneg v.2
  rcases h.2 with hor|vert
  · exact .inl (shrink v.1 v.2 hv (by omega))
  · have hs := shrink v.2 (2*v.1) (by omega) (by
      rw [show (2*v.1)^2 = 4*v.1^2 by grind]
      omega)
    rw [Int.natAbs_mul] at hs
    exact .inr hs

theorem enters (v : Int × Int) (h : cross v) : sector (step v) := by
  have hv := h.1
  have hl := linearCover v h
  simp only [sector, step]
  omega

theorem stays (v : Int × Int) (h : sector v) : sector (step v) := by
  simp only [sector, step] at h ⊢
  omega

theorem disjoint (v : Int × Int) (h : sector v) : ¬cross v := by
  intro hc
  have hl := linearCover v hc
  unfold sector at h
  omega

/-- Every positive iterate, with arbitrary integer input and no bound
on time. This is a lift statement: do not reduce the orbit modulo N. -/
theorem noForwardReturn (v : Int × Int) (h : cross v) (k : Nat) (hk : 0 < k) :
    ¬cross (orbit v k) := by
  apply disjoint
  induction k with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => exact enters v h
    | succ k => exact stays _ (ih (by omega))

private def reflect (v : Int × Int) : Int × Int := (v.1, -v.2)

private theorem reflectCross (v : Int × Int) (h : cross v) : cross (reflect v) := by
  simp only [reflect, cross] at h ⊢
  have he : (-v.2)^2 = v.2^2 := by grind
  rw [he]
  omega

def backward (v : Int × Int) (k : Nat) : Int × Int := reflect (orbit (reflect v) k)

theorem backwardStart (v : Int × Int) : backward v 0 = v := by
  simp [backward, orbit, reflect]

theorem backwardStep (v : Int × Int) (k : Nat) :
    step (backward v (k+1)) = backward v k := by
  simp only [backward, orbit, reflect, step, Prod.mk.injEq]
  constructor <;> omega

theorem noBackwardReturn (v : Int × Int) (h : cross v) (k : Nat) (hk : 0 < k) :
    ¬cross (backward v k) := by
  intro hc
  have he := reflectCross _ hc
  apply noForwardReturn _ (reflectCross v h) k hk
  simpa [backward, reflect] using he

/-- Ceiling envelope for retained paths, once the radius recurrence
is supplied. R and J₀ are the integer input and additive budgets. -/
theorem radiusBound (R J₀ L : Nat) (r : Nat → Nat) (h0 : r 0 ≤ 2*R)
    (hs : ∀ i < L, r (i+1) ≤ 6*r i + J₀) (j : Nat) (hj : j ≤ L) :
    r j + J₀ ≤ 6^j * (2*R + J₀) := by
  induction j with
  | zero => simp only [Nat.pow_zero, Nat.one_mul]; omega
  | succ j ih =>
    have h := ih (by omega)
    have h' := hs j hj
    rw [Nat.pow_succ, Nat.mul_comm (6^j) 6, Nat.mul_assoc]
    omega

/-- All intermediate labels lie strictly inside the centered square.
The theorem is conditional only on the indicated path and cutoff bounds. -/
theorem noWrap (N R J₀ L : Nat) (hN : 0 < N) (hL : 6^L * (50*(R+J₀)) ≤ N)
    (r : Nat → Nat) (h0 : r 0 ≤ 2*R) (hs : ∀ i < L, r (i+1) ≤ 6*r i+J₀)
    (j : Nat) (hj : j ≤ L) (q p : Int) (hq : q.natAbs ≤ r j)
    (hp : p.natAbs ≤ 2*r j) :
    25*r j ≤ N ∧ 2*q.natAbs < N ∧ 2*p.natAbs < N := by
  have hr := radiusBound R J₀ L r h0 hs j hj
  have hpow := Nat.pow_le_pow_right (by decide : 0 < 6) hj
  have hmul := Nat.mul_le_mul_right (2*R+J₀) hpow
  have hscale := Nat.mul_le_mul_left (6^L)
    (show 25*(2*R+J₀) ≤ 50*(R+J₀) by omega)
  rw [← Nat.mul_assoc, Nat.mul_comm (6^L) 25, Nat.mul_assoc] at hscale
  omega

theorem centeredUnique (N : Nat) (x y : Int) (hx : 2*x.natAbs < N)
    (hy : 2*y.natAbs < N) (h : (N:Int) ∣ x-y) : x = y := by
  have hd := Int.natAbs_sub_le x y
  have := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h (by omega)
  omega

/-- Wider two-wedge variant. Only lags of absolute value at least two
are excluded here. The first lag does admit a return, as below. -/
def wider (v : Int × Int) : Prop :=
  (v.1 ≠ 0 ∨ v.2 ≠ 0) ∧ (289*v.2^2 ≤ 512*v.1^2 ∨ 289*v.1^2 ≤ 128*v.2^2)

theorem widerFirstReturn : wider (1,-1) ∧ wider (step (1,-1)) := by
  simp only [wider, step]
  decide

theorem widerCover (v : Int × Int) (h : wider v) :
    3*v.2.natAbs < 4*v.1.natAbs ∨ 3*v.1.natAbs < 2*v.2.natAbs := by
  have hv := h.1
  have ht (z : Int) : (3*z)^2 = 9*z^2 := by grind
  rcases h.2 with hor|vert
  · have hs := shrink (4*v.1) (3*v.2) (by omega) (by
      rw [ht, show (4*v.1)^2 = 16*v.1^2 by grind]
      omega)
    rw [Int.natAbs_mul, Int.natAbs_mul] at hs
    exact .inl hs
  · have hs := shrink (2*v.2) (3*v.1) (by omega) (by
      rw [ht, show (2*v.2)^2 = 4*v.2^2 by grind]
      omega)
    rw [Int.natAbs_mul, Int.natAbs_mul] at hs
    exact .inr hs

private def sameSign (v : Int × Int) : Prop :=
  (0 < v.1 ∧ 0 < v.2) ∨ (v.1 < 0 ∧ v.2 < 0)

private theorem widerOrbitSign (v : Int × Int) (h : wider v) (k : Nat) :
    sameSign (orbit v (k+1)) := by
  induction k with
  | zero =>
    have := widerCover v h
    change sameSign (step v)
    simp only [sameSign, step]
    omega
  | succ k ih =>
    change sameSign (step (orbit v (k+1)))
    simp only [sameSign, step] at ih ⊢
    omega

theorem widerNoForwardReturn (v : Int × Int) (h : wider v) (k : Nat) (hk : 2 ≤ k) :
    ¬wider (orbit v k) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j+2 := ⟨k-2, by omega⟩
  have hs := widerOrbitSign v h j
  intro hc
  change wider (step (orbit v (j+1))) at hc
  have he := widerCover _ hc
  simp only [sameSign, step] at hs he
  omega

private theorem reflectWider (v : Int × Int) (h : wider v) : wider (reflect v) := by
  simp only [reflect, wider] at h ⊢
  rw [show (-v.2)^2 = v.2^2 by grind]
  omega

theorem widerNoBackwardReturn (v : Int × Int) (h : wider v) (k : Nat) (hk : 2 ≤ k) :
    ¬wider (backward v k) := by
  intro hc
  have he := reflectWider _ hc
  apply widerNoForwardReturn _ (reflectWider v h) k hk
  simpa [backward, reflect] using he

/-- Squared rational slopes are safely inside both sectors:
9*(94/100)^2 < 8 and 9*(47/100)^2 < 2. -/
private theorem slopeSquare (x y : Int) (a : Nat) (h : 100*y.natAbs ≤ a*x.natAbs) :
    10000*y^2 ≤ (a:Int)^2*x^2 := by
  have he := Int.ofNat_le.mpr (Nat.mul_self_le_mul_self h)
  simp only [Int.natCast_mul] at he
  have hs (z : Int) : (z.natAbs:Int) * (z.natAbs:Int) = z^2 := by
    rw [← Int.natCast_mul, Int.natAbs_mul_self]
    grind
  have hL : (100*(y.natAbs:Int))*(100*y.natAbs) = 10000*y^2 := by
    rw [← hs y]
    grind
  have hR : ((a:Int)*x.natAbs)*(a*x.natAbs : Int) = (a:Int)^2*x^2 := by
    rw [← hs x]
    grind
  exact hL ▸ hR ▸ he

theorem horizontalInside (q p : Int) (hq : q ≠ 0) (h : 100*p.natAbs ≤ 94*q.natAbs) :
    cross (q,p) ∧ p.natAbs < q.natAbs := by
  have he := slopeSquare q p 94 h
  have he' : 10000*p^2 ≤ 8836*q^2 := by simpa using he
  have := Int.sq_nonneg q
  simp only [cross]
  omega

theorem verticalInside (q p : Int) (hp : p ≠ 0) (h : 100*q.natAbs ≤ 47*p.natAbs) :
    cross (q,p) ∧ q.natAbs < p.natAbs := by
  have he := slopeSquare p q 47 h
  have he' : 10000*q^2 ≤ 2209*p^2 := by simpa using he
  have := Int.sq_nonneg p
  simp only [cross]
  omega

/-- Count budget from the two disjoint rational sectors on square
shells 1,...,R. Each sign of the dominant coordinate contributes
2*floor(slope*radius)+1 choices of the other coordinate. -/
def sectorCount : Nat → Nat
  | 0 => 0
  | R+1 => sectorCount R + 4*(94*(R+1)/100 + 47*(R+1)/100 + 1)

theorem countEstimate (R : Nat) : 282*R^2 ≤ 100*sectorCount R + 118*R := by
  induction R with
  | zero => simp [sectorCount]
  | succ R ih =>
    have h : 564*(R+1) ≤ 400*(94*(R+1)/100+47*(R+1)/100+1) + 400 := by omega
    rw [sectorCount, show (R+1)^2 = R^2 + 2*R+1 by grind]
    omega

theorem countDensity (R : Nat) (hr : 200 ≤ R) :
    7*(2*R+1)^2 < 10*sectorCount R := by
  have h := countEstimate R
  have hl := Nat.mul_le_mul_right R hr
  rw [show (2*R+1)^2 = 4*R^2 + 4*R+1 by grind]
  rw [show R*R = R^2 by grind] at hl
  omega

/-- Finite geometric majorant with z=50/51 ≥ exp(-1/50). -/
def shellSum (L : Nat) : Rat :=
  ((List.range L).map (fun m : Nat => (m:Rat)^2 * (50/51:Rat)^m)).sum

theorem shellExact (L : Nat) :
    shellSum L + (51*(L:Rat)^2 + 5100*L + 257550) * (50/51:Rat)^L = 257550 := by
  induction L with
  | zero =>
    have hz : shellSum 0 = 0 := rfl
    rw [hz, Rat.pow_zero]
    grind
  | succ L ih =>
    have hs : shellSum (L+1) = shellSum L + (L:Rat)^2 * (50/51:Rat)^L := by
      simp only [shellSum, List.range_succ, List.map_append, List.map_cons,
        List.map_nil, List.sum_append, List.sum_singleton]
    rw [hs, Rat.pow_succ, Rat.natCast_add]
    grind

theorem shellBound (L : Nat) : shellSum L ≤ 2*51^3 := by
  have hl : 0 ≤ (L:Rat) := Rat.natCast_nonneg
  have hl2 := Rat.pow_nonneg (n := 2) hl
  have hp := Rat.pow_nonneg (n := L) (show (0:Rat) ≤ 50/51 by grind)
  have ht := Rat.mul_nonneg (show 0 ≤ 51*(L:Rat)^2 + 5100*L + 257550 by grind) hp
  have he := shellExact L
  grind

theorem shellBudget (L : Nat) :
    (8*3/10^77:Rat) * shellSum L ≤ 6367248/10^77 ∧
    (6367248/10^77:Rat) < 1/10^69 := by
  have := shellBound L
  grind

theorem geometricMargins :
    ((29/10:Rat)^2 > 8) ∧
    (1/16:Rat) * (8/10) - 3/10^77 > 1/25 ∧
    (1:Rat) + (2+1/10^42)/(1-9/10) + 1/(1-9/10)^2 < 122 ∧
    (2*122/10^42:Rat) < 1/10^39 := by grind

/-- Rational comparisons used for the two forcing floors in the first
cone and the favorable one-ended estimate. -/
theorem forcingMargins :
    let l : Rat := 29/5
    let r : Rat := 10/7
    (l-3)^2 < 8 ∧ r^2 > 2 ∧
    (l-30/l)*2/(7*r) > 54/450 ∧
    (l-25/l)/(3*r) > 54/160 ∧
    (l-5/l)/(3*r) > 1 := by
  dsimp
  grind

/-- Wider-cone endpoint and insertion budgets, with exact lower
brackets for the expansion factor and sqrt(2). -/
theorem widerMargins :
    let l : Rat := 5828/1000
    let r : Rat := 1414/1000
    (l-3)^2 < 8 ∧ r^2 < 2 ∧ l^2 > 33 ∧
    (l-33/l)*r/(16*34) > 1/3000 ∧ r/(16*201) > 1/3000 ∧
    (l-(3333/100)/l)*r/(201/100) > 306/5000 ∧ 306/(16*l) < 4 := by
  dsimp
  grind

end Bgs.NativeWeylCrossConeGuard
