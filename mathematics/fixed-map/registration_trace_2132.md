# BGS-TRACE-2132: Quantitative escape of the native winding ensemble from all proper closed projective subgroups

On the native 41-power tower, every translated complete winding square of radius floor(b N^(1+10^-62)) has mean squared operator-norm distance at least an inverse power of log N from every proper closed projective subgroup, with freely moving base, input and output charts common across the square. Reducible or primitive groups have a constant bound; the slower bound covers unrestricted imprimitive block size. This is not a normalized Hilbert--Schmidt gap, a bound for one specified winding, or a zero-twist pair law.

## Proof and dependencies

The connected-normalizer proof uses the native two-anchor flux of TRACE2129, true leaf transport and the all-base translated box estimate from TRACE1253/2121/2122/2124. The universal argument uses the Gibbs character controls of TRACE1296/1297/1878 and the ordered positive-frame moments of TRACE1308. Etingof and Milne supply the classical connected compact group and center classification only; the finite near-scalar observation is proved directly (historical context: Jordan via Breuillard).

- [native_connected_group_and_full_irreducible_normalizer_escape.md](native_connected_group_and_full_irreducible_normalizer_escape.md) (SHA256 12612c71574166273a093e17bd77b613b34c933fd458c54cf2b81fcd4d702a42)
- [native_inverse_polylogarithmic_escape_from_every_proper_closed_projective_subgroup.md](native_inverse_polylogarithmic_escape_from_every_proper_closed_projective_subgroup.md) (SHA256 e579cbc09b7673b8fb7da47f94256e2f5019c47aea06177edaacd7b4935382fd)

Finite checks do not formalize the analytical proof or imply full BGS.
