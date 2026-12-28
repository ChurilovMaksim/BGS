import Std
/- Finite arithmetic and geometric core. No analytic WKB or asymptotic
   operator norm is postulated as a Lean theorem. -/
namespace BGS.NativePolynomialForceFloorConicFinite

/-- Stable modes which stay in the stable cone shrink by a factor at least four.
    Sizes are nonnegative in scaled integer units, with the projected remainder. -/
theorem stableCore (m b : Nat) (hs : 100*b ≤ 19*m) : 4*b ≤ m := by omega

/-- The neutral belt emits an unstable vector after the expanding step.
    Integer inequalities record the independent absolute endpoint bounds. -/
theorem neutralCore (m u s : Nat) (hu : 20*u ≥ 57*m) (hs : 100*s ≤ 19*m) :
    2*s ≤ u ∧ 2*m ≤ u := by omega

/-- A common-site force recurrence is reversible; a two-sided wrapped maximum
    requires paying for ascent from both ends, rather than only one. -/
theorem twoShoreLength (l r overlap a b t : Nat)
    (left : t ≤ l+a) (right : t ≤ r+b) (join : l+r ≤ overlap+1) :
    2*t ≤ overlap+1+a+b := by omega

/-- A complete non-base run with s>0 high stretches has at most 2s low
    intermediate stretches when its initial/final pieces are included. -/
theorem intermediateCount (s p : Nat) (nonempty : 0<s) (hi : p ≤ s+1) : p ≤ 2*s := by omega

/-- If every stretch pays a lower unit price, the sum of ten discretized
    height levels is pointwise bounded by the actual integer height scale. -/
theorem tierPrice (height j : Nat) (h : j ≤ 9) (p : 10*j ≤ height) :
    j ≤ 9 ∧ j+j+j+j+j+j+j+j+j+j ≤ height := by omega

/-- Exact rational guard for the nine-level sum. -/
theorem nineLevelStrict : (8748156177 : Nat)*10000 > 2358*37085148100 := by decide
/-- Numeric low-run reset price at sigma=1/500 is strictly below .00025. -/
theorem endpointTariff : (50 : Nat)*100000 < 25*500*500 := by decide

/-- A table of fully signed difference subtotals may be restricted after
    absolute majorization; no comparable step applies to unsigned raw paths. -/
theorem absSubsetMonotone (remaining selected total : Nat)
    (partition : total = remaining + selected) : selected ≤ total := by omega
end BGS.NativePolynomialForceFloorConicFinite
