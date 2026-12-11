import Lean.Elab.Tactic.Omega

namespace Bgs.NativeSecondClockFiltration
set_option maxHeartbeats 10000000
set_option maxRecDepth 20000

def rows : List (List Nat) :=
  [[26215,0,0,28312,37225,37987,32793,32744,27550],
   [26215,0,0,28312,37225,32793,37987,27550,32744],
   [0,17594,23529,62458,19569,62710,15494,54682,41356],
   [0,17594,23529,62458,19569,15494,62710,41356,54682],
   [0,26162,24092,46416,42146,48543,7863,13295,12313],
   [0,10610,47552,58868,46160,34316,22344,14827,20733],
   [0,49984,10800,51368,51006,53183,53846,65364,23991],
   [0,42352,27155,56859,50559,31790,51221,56161,33308],
   [0,19425,39191,14840,56402,64388,14586,19031,64838]]

def steps : List (Nat × Nat) := [(0,5),(1,12609),(2,50653),(2,49793),(2,33822),(0,38926),(1,58555),(0,50022),(0,18243)]

/-- Finite-field row operations, checked pivot inverse at every step. -/
def check : List (Nat × Nat) → List (List Nat) → Bool
  | [], A => A.isEmpty
  | (k,inv)::left, A =>
    let p := 65537
    let row := A[k]?.getD []
    let pivot := row.headD 0
    let rest := A.take k ++ A.drop (k+1)
    let elim := fun (q : List Nat) =>
      let c := (q.headD 0 * inv) % p
      q.tail.zipWith (fun x y => (x+p-(c*y)%p)%p) row.tail
    (pivot*inv)%p == 1 && check left (rest.map elim)

theorem exact_nine_nonsingular : rows.length=9 ∧ steps.length=9 ∧ check steps rows=true := by decide

/-- The order-one and order-two conjugate rows force both paired-charge differences to zero. -/
theorem paired_differences (u v : Int) (h : u+v=0) (g : 587520*u+602880*v=0) : u=0 ∧ v=0 := by omega

theorem walk_moments : (2*(12:Nat)^2-16)=272 ∧ 272=17*16 ∧ 17-9=8 := by decide

/-- Explicit safe angular tail at the pinned coupling at the largest certified l1 cutoff. -/
theorem high_frequency_tail : (14:Nat)*7*10^22*10^28*14*(2*10^26)<10^80 := by decide
end Bgs.NativeSecondClockFiltration
#print axioms Bgs.NativeSecondClockFiltration.exact_nine_nonsingular
#print axioms Bgs.NativeSecondClockFiltration.paired_differences
#print axioms Bgs.NativeSecondClockFiltration.walk_moments
#print axioms Bgs.NativeSecondClockFiltration.high_frequency_tail
