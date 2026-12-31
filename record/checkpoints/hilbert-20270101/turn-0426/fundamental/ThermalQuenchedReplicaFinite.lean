import Lean

/-! Finite algebraic checks for the grand-canonical and true-heat replica arguments.
They do not formalize the continuous kernel, quantum data processing or the limit. -/
namespace Bgs.ThermalQuenchedReplicaFinite

theorem excitationPartition (e e0 mu l z beta : Rat) :
  beta*(e-mu*l)+(beta*(mu*l-e0)+z) = beta*(e-e0)+z := by grind

theorem chemicalGapAbove (j l : Nat) (h : l ≤ j) : l*(j-l) ≤ j*j-l*l := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le h
  subst j
  grind

theorem chemicalGapBelow (j l : Nat) (h : j ≤ l) : l*(l-j) ≤ l*l-j*j := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le h
  subst l
  have he : j+k-j = k := by omega
  rw [he]
  have he2 : (j+k)*(j+k)=j*j+((j+k)*k+j*k) := by grind
  rw [he2]
  omega

theorem entropyMargin (beta gap cL logK last op : Rat)
    (h : (cL-logK)/2-last-op ≤ beta*gap)
    (hK : logK ≤ cL/4) (h1 : last ≤ cL/16) (h2 : op ≤ cL/16) :
    cL/4 ≤ beta*gap := by grind

theorem twoSourceReplica (q0 q1 p00 p01 p10 p11 a b c d : Rat)
    (rev : q0*p01 = q1*p10) :
  q0*(p00*a+p01*b)*(p00*c+p01*d)+q1*(p10*a+p11*b)*(p10*c+p11*d) =
  q0*a*((p00*p00+p01*p10)*c+(p00*p01+p01*p11)*d) +
  q1*b*((p10*p00+p11*p10)*c+(p10*p01+p11*p11)*d) := by grind

theorem varianceCenters (q p a b : Rat) (h : q+p=1) :
  q*(a-(q*a+p*b))^2+p*(b-(q*a+p*b))^2 = q*a^2+p*b^2-(q*a+p*b)^2 := by grind

theorem gramTaggedTwoSlots (a b c d e f : Rat) :
  (a*a+b*b+c*c)*(d*d+e*e+f*f)-(a*d+b*e+c*f)^2 =
  (a*e-b*d)^2+(a*f-c*d)^2+(b*f-c*e)^2 := by grind

theorem taggedPairs (m : Nat) : m*(m+1)*(m+2) = m^3+3*m^2+2*m := by grind

theorem stationaryScoreCross (p0 p1 g0 g1 a : Rat) (hm : p0*g0+p1*g1=0) :
  p0*(a+g0)^2+p1*(a+g1)^2=(p0+p1)*a^2+p0*g0^2+p1*g1^2 := by grind

#print axioms excitationPartition
#print axioms chemicalGapAbove
#print axioms chemicalGapBelow
#print axioms entropyMargin
#print axioms twoSourceReplica
#print axioms varianceCenters
#print axioms gramTaggedTwoSlots
#print axioms taggedPairs
#print axioms stationaryScoreCross
end Bgs.ThermalQuenchedReplicaFinite
