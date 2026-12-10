import Std

/-! Integer inputs of the finite physical Abel-decrease certificate only.
Nothing here formalizes the geometric Hessian identity, interval arithmetic,
analytic remainder, or a universality claim. The proofs use kernel `decide`,
not `native_decide`, `sorry`, or additional axioms. -/

namespace Bgs.PinnedAbelWindow

def pell : Nat → Nat × Nat
  | 0 => (1, 0)
  | k+1 =>
    let p := pell k
    (p.1 + 2*p.2, p.1 + p.2)

def budget (r : Nat) : Bool :=
  let n := (pell r).1
  decide (256*r ≤ n ∧ 8*r^3 ≤ n^2 ∧ 57600*r^5 ≤ n^3 ∧
          115200*r^5*10^80 ≤ n^7 ∧ 819200*n^2*r^2 ≤ 10^80)

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

/-- Boolean conjunction across exactly the 28 indices 37,39,...,91. -/
theorem all_twenty_eight : (List.range 28).all (fun i => budget (37+2*i)) = true := by decide

theorem excluded_neighbors : (budget 35, budget 93) = (false, false) := by decide

theorem pell_ninety_one :
    (pell 91).1 = 34006142477945877445895155433144599 := by decide

/-- The positive analytic decrement at r=89 exceeds 13.337364. -/
theorem r89_decrement_microunits :
    13337364*(6400*89^2*10^160) < 10^6 * (pell 89).1^5 := by decide

/-- The positive analytic decrement at r=91 exceeds 85807.271359. -/
theorem r91_decrement_microunits :
    85807271359*(6400*91^2*10^160) < 10^6 * (pell 91).1^5 := by decide

end Bgs.PinnedAbelWindow
