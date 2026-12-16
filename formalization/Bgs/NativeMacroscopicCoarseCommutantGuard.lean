import Lean

namespace BGS.NativeMacroscopicCoarseCommutantGuard

def step (v : Int × Int) : Int × Int :=
  (3*v.1 - 2*v.2, -4*v.1 + 3*v.2)

def fifth (v : Int × Int) := step (step (step (step (step v))))

theorem horizontal : fifth (7,0) = (23541,-33292) := by decide
theorem vertical : fifth (0,1) = (-2378,3363) := by decide
theorem taylored : (2801 : Nat)*(2000*7*20*2801+20000) = 2196824300000 := by decide
theorem nonzeroGrid (a b : Nat) (ha : a < 41) (hb : b < 41)
    (hx : (7*a) % 41 = 0) (hy : b % 41 = 0) : a = 0 ∧ b = 0 := by omega

end BGS.NativeMacroscopicCoarseCommutantGuard
