import Lean.Elab.Tactic.Omega
namespace Bgs.NativeThreeClockTorus

def third (k : Nat) := min k 17+min k 16+4*min k 8
def relative (k : Nat) := 2*min k 16+4*min k 8
def joint (k : Nat) := min k 23+min k 2+min k 16+4*min k 8
theorem terminal_dimensions : third 16=64 ∧ third 17=65 ∧ relative 15=62 ∧ relative 16=64 ∧ joint 22=72 ∧ joint 23=73 := by decide
/-- The CRT orbit count over four parity classes is independent of the finite-field minor computation. -/
theorem orbit_coverage : 4*(2*2+2*6)=64 ∧ 8*2+8*6=64 ∧ 16+6+1=23 := by decide
/-- Only records modular nonzero residues, not the analytic rank proof. -/
theorem determinant_units : (1373463:Nat)%7340033≠0 ∧ 4991203%7340033≠0 ∧ 2210185%7340033≠0 ∧ 93600519%998244353≠0 ∧ 618026871%998244353≠0 ∧ 163764957%998244353≠0 := by decide
end Bgs.NativeThreeClockTorus
#print axioms Bgs.NativeThreeClockTorus.terminal_dimensions
#print axioms Bgs.NativeThreeClockTorus.orbit_coverage
#print axioms Bgs.NativeThreeClockTorus.determinant_units
