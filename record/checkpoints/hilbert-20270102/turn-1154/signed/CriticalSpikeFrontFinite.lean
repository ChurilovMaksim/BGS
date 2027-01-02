import Lean

/-! Exact finite constituents of the bare-spike and native specialisation arguments;
no assertion that the number-theoretic independence theorem is formalized here. -/
namespace Bgs.CriticalSpikeFrontFinite

theorem annulusTelescopes (a b c d : Int) :
  a-b+(b-c)+(c-d)=a-d := by omega

theorem twoShifts (d v T π : Int) :
  (v-T)+(d+π-v-T)=d+π-2*T := by omega

theorem nonzeroPositiveMiddle (L : Nat) (hl : 120≤L) :
  116≤L-1 ∧ 100+16≤L-1 := by omega

theorem representativeParity (m q i j Δ : Int) (h : 2∣m+q) (hd : 2∣Δ) :
  2∣(m+q+Δ*(i-j)) := by
   obtain ⟨a,ha⟩:=h
   obtain ⟨b,hb⟩:=hd
   exact ⟨a+b*(i-j),by grind⟩

theorem reversibleShift (q Δ i j : Int) : (q+Δ*(i-j))+(q+Δ*(j-i))=2*q := by grind

theorem expTailCenter (e D q u T : Int) :
  D+e+(q+u)-2*T=(D+q-2*T)+e+u := by omega

theorem diagonalSurvives (a d r : Int) (hd : r<d) (ha : d≤a+r) : 0<a := by omega

theorem weightedNullImpossible (diag off maximum residual : Int)
    (hmax : maximum>0) (hdom : diag>off)
    (hup : diag*maximum≤residual) (hdown : residual≤off*maximum) : False := by
   have h:=Int.mul_lt_mul_of_pos_right hdom hmax
   omega

theorem signedTwoByTwo (p q : Int) (hp : 0<p) (hq : 0<q) :
  (p+q)^2-(p-q)^2=4*p*q ∧ 0<p*q := by
  constructor
  · grind
  · exact Int.mul_pos hp hq

theorem nonemptyClockWeights (a b u v : Int) (ha : a<0) (hb : b<0)
    (hu : 0<u) (hv : 0≤v) : a*u+b*v<0 := by
  have x:=Int.mul_neg_of_neg_of_pos ha hu
  have y:=Int.mul_nonpos_of_nonpos_of_nonneg (Int.le_of_lt hb) hv
  omega

end Bgs.CriticalSpikeFrontFinite
