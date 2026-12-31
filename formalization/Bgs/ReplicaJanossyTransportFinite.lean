import Lean

/-! Finite algebraic kernels for replica/Fisher, whole-bin backward transport, and
Neumann Janossy extremality. Does not formalize the stochastic or thermodynamic proofs. -/
namespace Bgs.ReplicaJanossyTransportFinite

theorem neumannTransfer (d j : Int) :
    (d+j-1)^2 - (d-j)^2 = (2*d-1)*(2*j-1) := by grind

theorem oddSquares (j : Int) : (j+1)^2 - j^2 = 2*j+1 := by grind

theorem fractionalEdgeCost (j u : Rat) :
    (1-u)*j^2+u*(j+1)^2-(j+u)^2 = u*(1-u) := by grind

theorem grandCanonical (v : Rat) : v^3-3*v+2=(v-1)^2*(v+2) := by grind

theorem inwardOutwardBookkeeping (n d inside : Int) :
    (n-inside)-(d-inside)=n-d := by omega

theorem twoReplicaComparison (d r e1 e2 : Rat)
    (h : d ≤ r+e1+e2) (h1 : e1 ≤ e2) : d ≤ r+2*e2 := by grind

theorem entropyGap (e1 e2 i1 i2 a1 a2 : Rat)
    (h1 : e1-i1=a1) (h2 : e2-i2=a2) :
    2*((e1-e2)-(i1-i2))=2*(a1-a2) := by grind

theorem quantizerSquare (a b : Rat) : (a+b)^2 ≤ 2*(a^2+b^2) := by
  by_cases h : 0 ≤ a-b
  · have hh := Rat.mul_nonneg h h
    grind
  · have h' : 0 ≤ b-a := by grind
    have hh := Rat.mul_nonneg h' h'
    grind

theorem backwardBinSplit (n j b small big : Rat) (h : n/2 ≤ small+big)
    (h1 : small ≤ j*b) (h2 : j*b ≤ n/4) : n/4 ≤ big := by grind

theorem cubeOne (b c : Nat) (h : b ≤ c) : b^2 * c ≤ c^3 := by
  have hh : b*b ≤ c*c := Nat.mul_le_mul h h
  have hhh := Nat.mul_le_mul_right c hh
  simpa [Nat.pow_succ, Nat.pow_zero, Nat.one_mul] using hhh

theorem cubeHeavy (b : Nat) (cs : List Nat) (h : ∀ c ∈ cs, b ≤ c) :
    b^2 * cs.sum ≤ (cs.map (fun x => x^3)).sum := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    have h1 := cubeOne b c (h c (by simp))
    have h2 := ih (by intro x hx; exact h x (by simp [hx]))
    simpa [Nat.mul_add] using Nat.add_le_add h1 h2

theorem cubeMerge (u v : Nat) : u^3+v^3 ≤ (u+v)^3 := by grind

theorem cubeDisjoint (cs : List Nat) : (cs.map (fun x => x^3)).sum ≤ cs.sum^3 := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    exact Nat.le_trans (Nat.add_le_add_left ih (c^3)) (cubeMerge c cs.sum)

#print axioms neumannTransfer
#print axioms oddSquares
#print axioms fractionalEdgeCost
#print axioms grandCanonical
#print axioms inwardOutwardBookkeeping
#print axioms twoReplicaComparison
#print axioms entropyGap
#print axioms quantizerSquare
#print axioms backwardBinSplit
#print axioms cubeOne
#print axioms cubeHeavy
#print axioms cubeMerge
#print axioms cubeDisjoint
end Bgs.ReplicaJanossyTransportFinite
