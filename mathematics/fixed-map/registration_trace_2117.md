# BGS-TRACE-2117: A growing-order scalar moment ratio and tilted extreme tails for complete compatible returns

For true uniform compatible twists, at every admitted clock the successive normalized scalar moment ratio is at most exp(−c exp(−Ds) log N) uniformly over 1≤s≤c*log log N. This is a relative growing-order bound including the stated tilted tails, not Haar moments or the value of the individual untwisted return.

The full independent-source-checked proof is preserved, rather than replaced by this registration anchor:

- [native_growing_scalar_moment_ladder_and_tilted_extremes.md](native_growing_scalar_moment_ladder_and_tilted_extremes.md), exact SHA-256 `6b7deb736fbfab4d76f80b5233e3958d24164cadbf52b807dd8ef6ee18394097`.

Dependencies and scope: The full scalar emission and separation estimates of TRACE2116, the strict native pressure from TRACE1297, the normalized transfer and coding in TRACE1221 and the fixed Gibbs inputs of TRACE1303. The previously used homoclinic density is transitive through TRACE2116.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
