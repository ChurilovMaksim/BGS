# BGS-TRACE-844: true contracting-leaf Weyl dispersion

[Maintained analytic proof](../../../mathematics/fixed-map/physical_native_true_contracting_leaf_weyl_dispersion.md).
Read-only reference revision: [27428fef2079a154e52f1f1c8a61f39cd411fc3d](https://github.com/ChurilovMaksim/BGS/tree/27428fef2079a154e52f1f1c8a61f39cd411fc3d).

## Technical review boundary

Separate internal independent reviews passed the complete non-affine plaque
argument, uniform holomorphic longitudinal contraction, C^1 area changes
and the finite-type mesh, the exact two-shore Hilbert–Schmidt comparison,
the single-point Dirichlet-action proof for the fixed smaller clocks, and the
application of TRACE-843 to raw unmasked compact Planck endpoint labels.
The .560 logarithmic window is for two raw centered Weyl endpoints of
radii at most a fixed multiple of sqrt(N), not for a modified carrier.
No microscopic unmarked form-factor or long-time echo conclusion follows.

## Finite check

From the repository root run:

~~~sh
node computations/verification/replay_bgs_contracting_leaf_window.js
~~~

The standard-library BigInt replay checks 96-term rational logarithm
enclosures, the .163 eligibility guard for n>=700, the .560 half-cover
arithmetic, the graph transform constants, 21,609 ordinary Weyl products
and 11,025 odd-alias identities. It does not run the physical map, verify
the analytic argument, or formalize any asymptotic conclusion.
