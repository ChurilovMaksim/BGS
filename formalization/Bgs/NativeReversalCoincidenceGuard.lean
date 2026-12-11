import Std
/-! Exact finite geometry checks for the surviving physical phase-space
set. There is no Lean claim for the 768 interval certificates, the
Gaussian estimates, the Morse argument, or the pair large deviation. -/
namespace Bgs.NativeReversalCoincidence

abbrev Site := Nat × Nat
def grid : List Site :=
  [0,4].flatMap (fun x => (List.range 8).map (fun p => (x,p)))
def act (z : Site) : Site :=
  ((3*z.1+56-4*z.2)%8,(3*z.2+56-2*z.1)%8)
def reflect (z : Site) : Site := (z.1,(8-z.2)%8)

theorem gridSixteen : grid.eraseDups.length = 16 := by decide
theorem invariant : grid.all (fun z => grid.contains (act z) && grid.contains (reflect z)) = true := by decide
theorem allDouble : grid.all (fun z => act (act z) == z) = true := by decide
theorem fixedFour : (grid.filter (fun z => act z == z)).length = 4 := by decide
theorem fourSheetCount : 14 * 14 * 4 = 768 + 16 := by decide
theorem sineMargin : 8 * 10000 > 9 * 94^2 := by decide
theorem signedRowMargin : 49 * 940 > 14305 + 95 + 30000 := by decide
theorem exponentialSlack : 12 * 2 * (450-401) > 1000 := by decide
#print axioms gridSixteen
#print axioms invariant
#print axioms allDouble
#print axioms fixedFour
#print axioms fourSheetCount
#print axioms sineMargin
#print axioms signedRowMargin
#print axioms exponentialSlack
end Bgs.NativeReversalCoincidence
