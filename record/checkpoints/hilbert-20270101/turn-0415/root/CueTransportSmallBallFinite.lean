import Std
/-!
Finite grid sublemma and exact constants. Continuous transport integration,
determinantal negative association, entropy and Dyson diffusion are outside
this Lean kernel.
-/
namespace Bgs.CueTransportSmallBallFinite

def cd (n x y : Nat) : Nat := min ((x+n-y)%n) ((y+n-x)%n)
def cell (n l x b : Nat) : Nat := ((x+n-b)%n)/l
def crossings (n l x y : Nat) : Nat :=
  ((List.range l).filter (fun b => cell n l x b != cell n l y b)).length

def checkPair (m l x y : Nat) : Bool :=
  crossings (m*l) l x y ≤ min l (cd (m*l) x y)

def checkGrid (m l : Nat) : Bool :=
  (List.range (m*l)).all (fun x =>
    (List.range (m*l)).all (fun y => checkPair m l x y))

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem finiteBoundaryCheck :
    ((List.range 5).map (fun i => (List.range 5).all
      (fun j => checkGrid (i+2) (j+1)))).all id = true := by decide

theorem finiteBoundaryExample : crossings 12 4 11 1 = 2 := by decide
theorem finiteNoCrossing : crossings 12 4 5 5 = 0 := by decide

-- If one class has at least half the cells and the L1 budget bounds the
-- number of offending cells by p*m/8 (cleared denominators), it is below
-- p*M/2, where p=1/64.
theorem classThreshold (m M k : Nat) (hM : m ≤ 2*M) (hk : 512*k ≤ m) :
    128*k ≤ M := by omega

-- Literal rational constants used in the small-ball proof.
theorem pThresholdClearDenominators : (64 : Nat)*8 = 512 := by decide
theorem transportThresholdClearDenominators : (2 : Nat)*4096*2 = 16384 := by decide

end Bgs.CueTransportSmallBallFinite
