import Bgs.PrimitiveEdgeFourierVariance

/-! Exact 32-mode arithmetic for the unit-mark Heisenberg susceptibility.
This verifies the coefficient, the native mode exclusions and selected
literal finite guard integers. The sinc multiplier, all physical matrix
or dynamical estimates, and the large-window limit are mathematical proofs
in the accompanying notes, not in this certificate. -/
set_option autoImplicit false
namespace Bgs.PellMarkedResponse
open Bgs.PrimitiveEdgeFourierVariance

def Ti (n : Mode) : Mode := (3*n.1-2*n.2, -4*n.1+3*n.2)
/-- Convert the ordinary midpoint coefficient to the raw modular Weyl convention. -/
def raw (n : Mode) : GI :=
  let v := coeff n
  let sg : Int := if n.1*n.2 % 2 == 0 then 1 else -1
  (sg*v.1,sg*v.2)
def weight (n : Mode) : Int :=
  dot (raw n) (raw n) + dot (raw n) (raw (T n)) + dot (raw n) (raw (Ti n))
def score : Int :=
  (support.map fun n => weight n * (f n - 8*n.1*n.2)).sum

set_option maxRecDepth 10000
set_option maxHeartbeats 8000000
theorem coefficient :
    score = 1917945792 ∧
    4000000*score = 29967903 * (16*(4000:Int)^2) ∧
    support.all (fun n => decide (0 < weight n)) = true := by decide

theorem seven_mode_filter :
    support.filter (fun n => n.1 % 7 == 0 && n.2 % 7 == 0) = [(-7,0),(7,0)] := by decide

def pellPair : Nat → Nat × Nat
  | 0 => (1,0)
  | r+1 => let p := pellPair r; (p.1+2*p.2,p.1+p.2)
def u (r : Nat) := (pellPair r).1

theorem selected_literal_indices :
    u 23 = 318281039 ∧
    u 83 = 29468083200663558275864384257639 ∧
    u 105 = 7769927470067109254612252866121474934193 ∧
    (u 105)^2 ≤ 10^80 ∧
    (u 105) > (228*10^23)*(3240000000000*105) := by decide

private theorem eq_zero_of_large_dvd (w : Nat) (k : Int)
    (hlt : k.natAbs < w) (hd : (w:Int) ∣ k) : k = 0 := by
  by_cases hn : k = 0
  · exact hn
  · have ha := Nat.le_of_dvd (Int.natAbs_pos.mpr hn) (Int.natAbs_dvd_natAbs.mpr hd)
    change w ≤ k.natAbs at ha
    omega

/-- Every nonzero native mode is discarded by every coordinate modulus ≥10,
not just 41 and the handful checked by the finite Pell replay. -/
theorem native_high_filter (w : Nat) (hw : 10 ≤ w)
    (n : Mode) (hn : n ∈ support) :
    ¬ ((w:Int) ∣ n.1 ∧ (w:Int) ∣ n.2) := by
  rcases n with ⟨k,l⟩
  have nz := (support_complete (k,l)).mp hn
  have hk : k.natAbs ≤ 9 := by
    by_cases h : k.natAbs ≤ 9
    · exact h
    · exact False.elim (nz (coeff_outside k l (Or.inl (by omega))))
  have hl : l.natAbs ≤ 1 := by
    by_cases h : l.natAbs ≤ 1
    · exact h
    · exact False.elim (nz (coeff_outside k l (Or.inr (by omega))))
  intro h
  have x := eq_zero_of_large_dvd w k (by omega) h.1
  have y := eq_zero_of_large_dvd w l (by omega) h.2
  subst k
  subst l
  exact nz (by decide)

private theorem u_nondec (j : Nat) : u j ≤ u (j+1) := by
  simp [u,pellPair]

theorem pell_high_filter (r : Nat) (hr : 5 ≤ r)
    (n : Mode) (hn : n ∈ support) :
    ¬ ((u r:Int) ∣ n.1 ∧ (u r:Int) ∣ n.2) := by
  have h41 : 41 ≤ u r := by
    obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hr
    clear hr
    induction j with
    | zero => decide
    | succ j ih => exact Nat.le_trans ih (u_nondec (5+j))
  exact native_high_filter (u r) (by omega) n hn

/-- Integer majorant for the off-return budget in the literal signed packet.
The full residual sum S_r is bounded by r*(u(floor(r/3)))², by monotonicity
and the proper divisors of odd r. The surviving linear sum is at most
(3+49·1_{3|r})/3. Multiplication by 3N⁵ clears every denominator. -/
def farGuard (r : Nat) : Bool :=
  let n := u r
  let a := 3+(if r%3 == 0 then 49 else 0)
  let b := if r == 47 then 9 else 1
  decide (23000*r^3*a*10^80 + 21000000*r^3*(u (r/3))^2*n^3 < 3*b*n^5)

theorem literal_far_guards :
    ((List.range 30).map (fun i => 47+2*i)).all farGuard = true := by decide

#print axioms literal_far_guards
#print axioms native_high_filter
#print axioms pell_high_filter
#print axioms coefficient
#print axioms seven_mode_filter
#print axioms selected_literal_indices
end Bgs.PellMarkedResponse
