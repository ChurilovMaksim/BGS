# BGS-TRACE-2114: Unbiased subcritical Weyl readout and a polynomially conditioned conic endpoint

Fresh, clock-dependent Weyl tags give an unbiased readout of the unknown full pin with subcritical control. At the endpoint the explicit one-step conic metric yields convergence in probability for order N/log N tags per clock, not a rate or almost-sure endpoint, nor the value of the original pin.

The full independent-source-checked proof is preserved, rather than replaced by this registration anchor:

- [native_subcritical_unbiased_weyl_readout_of_whole_pin.md](native_subcritical_unbiased_weyl_readout_of_whole_pin.md), exact SHA-256 `21969caecd0e260120e794051a1dde7074a984d84373b9ebe932a6c058d6e0ff`.
- [native_polynomial_conditioned_cone_and_endpoint_pin_readout.md](native_polynomial_conditioned_cone_and_endpoint_pin_readout.md), exact SHA-256 `b102752b6b4721fcc07f6049464d01a3ab440d8b1cd4072c514d4775feb0121b`.

Dependencies and scope: TRACE1506 already gives the all-label logarithmic arc estimate, TRACE1509 the sparse-high estimate, TRACE2107 the actual conic low-range series, and TRACE2113 the correlated positive-frame variant. The prior TRACE1099 low-ball bound also suffices for the endpoint application; neither that bound nor TRACE1506 is claimed as new.

[Prior-input and attribution supplement](../../evidence/research/neumann_20261228_frontier_wave_6/prior_inputs/subcritical_weyl_readout_prior_inputs.md), SHA-256 `c4b3f14c14b88fd6cbfb3e98bf33e5fa792de522ccb3038b4347e00e56db1b44`.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
