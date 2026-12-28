import Lean

/-! Scoped finite Boolean coupling, rank-to-fast assignment, and literal arithmetic endpoints. The physical common-seam estimates, cotangent transport and Sine process are analytic inputs, not formalized here. -/
namespace Bgs.MultilagOnsiteColorFinite

def miss (b : Bool) : List Bool → Nat
 | [] => 0
 | x::xs => (if x=b then 0 else 1)+miss b xs

theorem noMissIff (b : Bool) (xs : List Bool) : miss b xs=0 ↔ ∀ x∈xs,x=b := by
  induction xs with
  | nil => simp [miss]
  | cons x xs ih => by_cases h : x=b <;> simp [miss,h,ih]

/-- Boolean union bound, pointwise in the common origin, without independence. -/
theorem anyMisCoupled (b : Bool) (xs : List Bool) :
  (if miss b xs=0 then (0:Nat) else 1) ≤ miss b xs := by split <;> omega

/-- Deleting a slow block after the four regular shifted tags are reserved removes
only colocated unshifted labels. -/
theorem shiftedTemplateCounts (full fast : Nat) (h : 4≤fast) (hh : fast≤full) :
  full-4 = (fast-4)+(full-fast) ∧ fast-4+2+2=fast := by omega

theorem fiveFastMass :
  8*(41^4+41^3+41^2+41+1)*5=41^5-1 := by decide

theorem templateMovement (a b c small : Rat) (ha : a<76638/1000000) (hb : b<13461/1000000)
    (hc : c<526/1000000) (hs : small<1/10^20) : a+b+c+small<906251/10000000 := by grind

theorem shiftedNativeMarginals (w d : Rat) (hw : w<906251/10000000) (hd : d≤2*w+34/100000) :
    1/2-d>3184/10000 ∧ 1-3*d>4552/10000 := by grind

theorem multiLagLiteralEndpoints :
   1-8*(418:Rat)/1000000 > 99665/100000 ∧ 1-4*(8634:Rat)/100000 = 65464/100000 ∧
   481/35 < (1375:Rat)/100 ∧ 13/3 < (434:Rat)/100 := by grind

end Bgs.MultilagOnsiteColorFinite
