import Lean

/-! Finite parity, the no-alias reduction and exact coefficients of ERR-147.
The Fourier trace in the analytic proof is not formalized here. -/
namespace Bgs.RawSixModeQuarticGaugeFinite

theorem parityOfClosedWord (a b c : Int) (ha : (a+c)%2=0) (hb : (b+c)%2=0) :
    (a+b+c)%2=c%2 := by omega

theorem flowPreservesModTwo (x y : Int) : (3*x+2*y)%2=x%2 ∧ (4*x+3*y)%2=y%2 := by omega

theorem noCubicAlias (n k : Int) (hn : 5 ≤ n) (hl : -3 ≤ k) (hu : k ≤ 3) (hd : n ∣ k) :
    k=0 := by
  by_cases zero : k=0
  · exact zero
  · by_cases pos : 0 < k
    · have := Int.le_of_dvd pos hd
      omega
    · have neg : 0 < -k := by omega
      have := Int.le_of_dvd neg (Int.dvd_neg.mpr hd)
      omega

private def ds : List (Int × Int) := [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)]
private def triples := ds.flatMap fun p => ds.flatMap fun q => ds.filterMap fun r =>
  if p.1+q.1+r.1=0 ∧ p.2+q.2+r.2=0 then some (p,q,r) else none

theorem twelveOrientedOrders : triples.length = 12 := by decide

theorem cubicParity : triples.all (fun ⟨p,q,r⟩ => (p.1*p.2 + q.1*q.2 + r.1*r.2)%2 == 1) = true := by decide

theorem realTriadNumerator : (200 : Int)*((-12)*(-6)+(-16)*(-8)) - (-20)*((-16)*(-6)-(-12)*(-8)) = 40000 := by decide

theorem normalizedCube : (12*15^3*40000 : Nat)*3200=81*4000^3 := by decide

theorem normalizedSquaredError : (2*30^2*(6^2+8^2) : Nat)*800=9*4000^2 := by decide

#print axioms parityOfClosedWord
#print axioms flowPreservesModTwo
#print axioms noCubicAlias
#print axioms twelveOrientedOrders
#print axioms cubicParity
#print axioms realTriadNumerator
#print axioms normalizedCube
#print axioms normalizedSquaredError
end Bgs.RawSixModeQuarticGaugeFinite
