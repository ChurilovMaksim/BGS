import Lean

/-! Finite algebra of the true diagonal and off-diagonal brackets, energy detector
and absolute derivative normalization. No stochastic or limiting theorem is axiomatized. -/
namespace Bgs.AllSourceEnergyAndLowerLayerFinite

theorem terminalDampingSplits (r : Rat) (j k : Nat) :
    r^(j+k)=r^j*r^k := by
  induction k with
  | zero => simp [Rat.pow_zero]
  | succ k ih => rw [Nat.add_succ,Rat.pow_succ,Rat.pow_succ,ih,Rat.mul_assoc]

theorem terminalDifferenceFrequency (r : Rat) (d k : Nat) :
    r^(d+k+k)=r^d*(r^k*r^k) := by
  rw [terminalDampingSplits,terminalDampingSplits,Rat.mul_assoc]

theorem conjugateIndex (j k : Nat) : (j+k)-k=j := by omega

theorem exponentialIntegratedBracket (j k decay : Rat) (hk : k≠0) :
    (j*k)*(1-decay)/k=j*(1-decay) := by grind

theorem dampedNonlinearThreshold (c B u : Rat) :
    c*(2*(B+u))^2 = 4*c*(B+u)^2 := by grind

theorem twoModeMatchedCross (x y u v : Rat) :
    (x*u+y*v)^2+(x*v-y*u)^2=(x^2+y^2)*(u^2+v^2) := by grind

theorem entropyPotentialPerMode (q c : Rat) (hq : q≠1) :
    q*(c-1) + (q/(1-q))*((1-q)+q*c)=q*c/(1-q) := by grind

theorem gaussianEntropySlope (q c : Rat) (hq : q≠1) :
    q/(1-q)+q*(c-1)=q*(c+q/(1-q)) := by grind

theorem cumulantVarianceSquare (m variance : Rat) :
    (m^2+variance)^2-m^4 = 2*m^2*variance+variance^2 := by grind

theorem cauchyIndividualSlack (j i : Int) (h : i≤j) (d : Int) (hd : d≥0) :
    i*d≤j*d := Int.mul_le_mul_of_nonneg_right h hd

#print axioms terminalDampingSplits
#print axioms terminalDifferenceFrequency
#print axioms conjugateIndex
#print axioms exponentialIntegratedBracket
#print axioms dampedNonlinearThreshold
#print axioms twoModeMatchedCross
#print axioms entropyPotentialPerMode
#print axioms gaussianEntropySlope
#print axioms cumulantVarianceSquare
#print axioms cauchyIndividualSlack
end Bgs.AllSourceEnergyAndLowerLayerFinite
