import Lean
/-! Exact finite ingredients only: no formalization of stochastic calculus, heat kernels, local repulsion or BGS universality. -/
namespace Bgs.NativePlanckPhaseDiffusionFinite

def inner (a b : List Rat) : Rat := ((a.zip b).map (fun p => p.1*p.2)).sum

theorem rowSplit (a : Rat) (l : List Rat) : (a::l).sum - a = l.sum := by simp; grind
theorem thetaRemainder : (1+(22:Rat)/100)^2-1 < 1/2 := by grind
theorem centralSign (x e : Rat) (hx : 0 < x) (h : e ≥ -(x/2)) : 0 < x+e := by grind
theorem determinantNoise (a b c : Rat) : a+b+c-(a+b+c)=0 := by grind
theorem commutatorDeficit (u v : Rat) : 2*(u^2+v^2)-(u+v)^2=(u-v)^2 := by grind
theorem bracketUnfolding (n p h : Rat) (hn : n ≠ 0) (hp : p ≠ 0) :
    (n/(2*p))^2*(h/n^2)=h/(4*p^2) := by grind
theorem scalarChannelRemoval (q t : Rat) : (q-1)-(t-1)=q-t := by grind
theorem quotientTriangleLower (s c v : Rat) (h1 : v ≤ s+c) (h2 : c ≤ s) :
    v/2 ≤ s := by grind
theorem varianceQuotient (a b c : Rat) :
    ((a-c)^2 +(b-c)^2+(-a-b-c)^2) - (a^2+b^2+(a+b)^2)=3*c^2 := by grind
theorem windowExponent (k : Nat) (hk : k ≥ 1) :
    k*(k-1)+k=k*k := by
   cases k with
   | zero => omega
   | succ k => simp [Nat.succ_mul,Nat.mul_succ]
theorem anchoredExponent (k : Nat) : (k+1)*k+k+1=(k+1)^2 := by grind
theorem mobilityEscape (p d q : Rat) (hd : d≤p) (hp : p≤q) : d≤q := by grind
theorem meshBeatsPair (r : Rat) : r^6=r^5*r := by grind

#print axioms rowSplit
#print axioms thetaRemainder
#print axioms centralSign
#print axioms determinantNoise
#print axioms commutatorDeficit
#print axioms bracketUnfolding
#print axioms scalarChannelRemoval
#print axioms quotientTriangleLower
#print axioms varianceQuotient
#print axioms windowExponent
#print axioms anchoredExponent
#print axioms mobilityEscape
#print axioms meshBeatsPair
end Bgs.NativePlanckPhaseDiffusionFinite
