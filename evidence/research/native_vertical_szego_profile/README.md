# Actual vertical insertion trace-norm profile and strict skew part

23 December 2026. **Scope:** Effective semiclassical shift calculus gives a leading normalized nuclear profile at N^(-3/2), including coherent shared carrier, and a strictly positive leading skew part and nuclear-minus-purity gap. Coarse actual marked spectral measure is asymptotically uniform; its commutant-diagonal squared mass is o(N^(-3/2)). This is not a bound for the dense Heisenberg echo or its sign.

**Independent review:** Independent audit of fixed-window backward-kick normal form, finite shifts and trace polynomial approximation, Gaussian/Fresnel skew positivity, radial-tail removal, short-log actual marked traces and commutant Cesaro. Inherited midpoint replay checks phase conventions only.

**Reproduction:**
- `python computations/verification/native_all_vertical_midpoint_exact.py` and `python -OO computations/verification/native_all_vertical_midpoint_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_vertical_szego_profile.md`](../../../mathematics/fixed-map/native_vertical_szego_profile.md). No new Lean certification or external peer review is asserted.
