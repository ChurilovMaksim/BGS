import Std
/-! Finite rational witnesses for the principal-angle square root thresholds, not a proof of the Hardy-space model. -/
namespace HardyAperture
abbrev cut (a x l h t:Rat) := l*l ≤ a*(1-x) ∧ h*h ≥ x*(1-a) ∧ 0<h ∧ h<l ∧ (l-h)^2>t
theorem early100 : cut (36/41:Rat) (41/500:Rat) (448901/500000:Rat) (100001/1000000:Rat) (159/250:Rat) := by decide +kernel
theorem early500 : cut (36/41:Rat) (41/100:Rat) (179939/250000:Rat) (223607/1000000:Rat) (49/200:Rat) := by decide +kernel
theorem early1000 : cut (36/41:Rat) (41/50:Rat) (397553/1000000:Rat) (79057/250000:Rat) (13/2000:Rat) := by decide +kernel
theorem scalarOne : cut (36/41:Rat) (131211/1000000:Rat) (436703/500000:Rat) (126497/1000000:Rat) (557/1000:Rat) := by decide +kernel
theorem scalarTwo : cut (36/41:Rat) (131211/500000:Rat) (402377/500000:Rat) (178893/1000000:Rat) (391/1000:Rat) := by decide +kernel
theorem scalarThree : cut (36/41:Rat) (393633/1000000:Rat) (729671/1000000:Rat) (219099/1000000:Rat) (13/50:Rat) := by decide +kernel
theorem scalarFour : cut (36/41:Rat) (131211/250000:Rat) (322959/500000:Rat) (252993/1000000:Rat) (77/500:Rat) := by decide +kernel
theorem earlyRankTwo : cut (31/41:Rat) (41/250:Rat) (159009/200000:Rat) (200001/1000000:Rat) (7/20:Rat) := by decide +kernel
theorem n33RankTwo : cut (31/41:Rat) (131211/250000:Rat) (299693/500000:Rat) (178893/500000:Rat) (57/1000:Rat) := by decide +kernel
theorem n33Cover : (131211/1000000-1614/100000:Rat)^2>(233/1000:Rat)^2*(10/41) := by decide +kernel
def a : Rat := 3/4
def c : Rat := 2*(22/7)/(a*(41/5))
def height : Rat := 1-2*((a*(607/525))/(2+a*(607/525))+(41/5)/32*(c^2*(233/1000)^2+c*(1614/100000)))
def r : Rat := 4724/10000
def line : Rat := (height-r^2)/(r*(1-height))
theorem n33TrueLine : line>442/1000 ∧ line^2>195/1000 ∧ line^2/((22/7)^2/6)>118/1000 := by decide +kernel
theorem darkSummand (k n d:Nat) (h:d≤n) : k*d+k*(n-d)=k*n := by
  have he : d+(n-d)=n := by omega
  rw [←Nat.mul_add, he]
#print axioms early100
#print axioms early500
#print axioms early1000
#print axioms scalarOne
#print axioms scalarTwo
#print axioms scalarThree
#print axioms scalarFour
#print axioms earlyRankTwo
#print axioms n33RankTwo
#print axioms n33Cover
#print axioms n33TrueLine
#print axioms darkSummand
end HardyAperture
