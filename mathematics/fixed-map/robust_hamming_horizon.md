# Robust form of the finite-spectrum coding horizon

**Companion to BGS-TRACE-1885.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


With the notation and hypotheses of the fixed-mesh binary-coding theorem in TRACE1880, let \(d_H(u,v)=L^{-1}\#\{j:u_j\ne v_j\}\) and \(W_{1,H}\) denote 1-Wasserstein for this *normalized Hamming cost*. Let \(L_N\to\infty\), \(h=h(a)\). If \(r=\limsup_N(\log N)/L_N<h\), then
\[
 \liminf_N W_{1,H}(P^b_{N,a,L_N},Q^b_{a,L_N})
 \ \ge\ H_{\rm Ber}^{-1}(h-r),
\]
where the inverse is on \([0,1/2]\), and logarithms are natural. Under the supercritical schedule this is strictly positive, not just maximal total variation. This is a lower bound for distortion, not an assertion of the exact full rate-distortion curve.

Indeed for \(0<\delta<1/2\) a Hamming ball of radius \(\lfloor\delta L\rfloor\) has at most \(\exp[L H_{\rm Ber}(\delta)]\) words (multiply the binomial sum by the least mass of such a word under iid Bernoulli(\(\delta\))). The native support size is at most \(N(L+1)\); expand it by all such balls. If \(H_{\rm Ber}(\delta)<h-r\), choose a fixed positive typicality tolerance smaller than the strict gap. The AEP upper bound on the mass of each typical word times the expanded cardinal tends to zero, and atypical mass tends to zero. Under any coupling a \(Q\)-sample outside the expansion has normalized Hamming distance greater than \(\delta\) from every possible native word. Let \(\delta\uparrow H_{\rm Ber}^{-1}(h-r)\). Below \((1-\varepsilon)\log N/h\), the deterministic construction in the main proof has TV tending to zero, hence also \(W_{1,H}\to0\) since the cost is at most one. These thresholds still concern growing coded windows, not the physical weak limit on bounded windows.
