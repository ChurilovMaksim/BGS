# Exact invariant recovery degree, as a corollary of the free canonical orbit

At one fixed nonzero real algebraic \(s\) and \(N=41^n,n\ge3\), form the actual field
\[
 K=\mathbb Q\big(I_{g,m}(s):g\in G,\ m\ge1\big)\subset\mathbb R .
\]
This need not be algebraic over \(\mathbb Q\). Nevertheless simultaneous relabeling \(I_{g,m}\mapsto I_{tg,m}\) defines a faithful action of \(G\) by field automorphisms of \(K\). Indeed, take any rational polynomial relation in a finite number of these *numerical* intensities, expand the trace/inverse-trace products and collect equal real algebraic frequency labels. Lindemann-Weierstrass at the common nonzero algebraic \(s\) says their coefficients vanish identically. Applying the algebraic automorphism on coefficients and their frequency labels proves the relabeled numerical relation at the same \(s\), exactly as in the main proof. The inverse relabeling gives equality of the relation ideals, hence an automorphism of the generated field. Relabeling composes correctly by its values on generators; this requires no consistent choice of splitting-field extensions and does not apply an algebraic automorphism directly to a transcendental matrix exponential. The free \(C_g\)-orbit supplies faithfulness.

Let \(K^G\) be the field of invariants of all the clock readings together. Then
\[
 \operatorname{minpol}_{K^G} C_1(X)=\prod_{g\in G}(X-C_g(s)),
 \qquad [K:K^G]=[K^G(C_1):K^G]=\varphi(N),\qquad K=K^G(C_1).
\]
For the minimum polynomial, the displayed product is invariant and monic; any polynomial over the invariants vanishing at \(C_1\) vanishes at all \(\varphi(N)\) distinct orbit elements. This elementary argument already proves the exact recovery-degree obstruction. To conclude that the entire extension is generated use Artin's elementary finite-group fixed-field theorem, or the following direct interpolation, which needs no such citation: for \(y\in K\) the unique polynomial \(P_y\in K[X]\) of degree \(<|G|\) interpolating \(P_y(C_g)=g(y)\) exists by orbit distinctness; every \(t\in G\) permutes the input/output pairs together, so all of its coefficients belong to \(K^G\). Evaluating at \(C_1\) gives \(y=P_y(C_1)\). This holds for arbitrary rational operations on finitely many exact invariant aggregated data, at arbitrary clocks; no formula of algebraic degree below \(\varphi(N)\) over the invariant field can have the literal canonical value as a root. It does not impose a numerical approximation lower bound or constrain access to noninvariant data, nonrational symmetry-breaking advice, or a limiting law common to all twists.
