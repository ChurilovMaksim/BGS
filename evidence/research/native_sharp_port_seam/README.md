# Half-weight at a native sharp port seam

At physical clock one, the two coincident-phase fixed-point branches at the rounded q=1/2 seam split their nonzero leading amplitude by the factor (1+eta)/2 under common port phase eta. Their sum cancels at eta=-1 at leading order. A classical binary choice of port at the seam fails, even with separate labels for the two unequal amplitudes. No Heisenberg-time extrapolation is asserted.

[Analytic proof](../../../mathematics/fixed-map/physical_native_sharp_port_seam_clock.md) · [Finite replay](../../../computations/verification/replay_bgs_native_half_turn_and_seam_exact.py)

Independent internal analytic review; no external refereeing or Lean formalization is claimed. Finite exact controls cover phase aliases, fourth roots, and the odd-grid seam. The half-width stationary limit is analytic, not inferred from a finite trace fit.

```text
54 finite exact phase, Maslov-convention and seam-grid controls
93 finite exact root, strict and dressed overlap controls
Toy controls only; no native Heisenberg trace computed.
```
