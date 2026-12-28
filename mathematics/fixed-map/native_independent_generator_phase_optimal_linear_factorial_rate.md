# Conditional linear factorial and signed canonical stability at the full native iid phase logarithmic window

**Registry:** BGS-TRACE-1995. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Short quantitative companion.** Use the exact actual independent bounded mean-zero generator-phase family of [native independent generator phase all order log transport](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_independent_generator_phase_all_order_log_transport.md) (frozen SHA75b07093…), with \(\epsilon_N=b_N/N\), \(L_N=\lfloor c\log N\rfloor\), and put
\[
        R_N=b_N/\sqrt{L_N}+b_N^2L_N/N .
\]
For every fixed order k≥2, assume the original literal or the random phase-perturbed source has one averaged normalized unit-bin moment \(\mathbb E M_p=\mathbb E N^{-1}\sum_j c_j^p\le C_p\) for a fixed \(p>k\) (or a uniform source-bin cap). Then on \(R_N\to0\), for each fixed compact common-origin local kth factorial test of the sharp hierarchy, including fixed hard interval products,
\[
             \boxed{\mathbb E|\mathcal M_{k,N}(V;f)-
                            \mathcal M_{k,N}(U;f)|\le C_{f,p,k}R_N.}\tag{1}
\]
Moreover the maintained literal weighted signed canonical pair statistic (or the fixed compact Heisenberg-band weights of the sharp linear canonical theorem) satisfies under any fixed \(p>2\)
\[
                    \boxed{\mathbb E|V_N(V)-V_N(U)|\le C_{w,p}R_N.}\tag{2}
\]
The random source need not be independent of the matching. The common scalar shift is removed by rotating the uniform origin and changes a fixed-bin moment by at most a constant factor. In particular these conditional rates hold on the entire \(b_N=o(\sqrt{\log N})\) window, not only an order-dependent subwindow from RMS/max interpolation. They do not prove the occupancy assumption or evaluate either endpoint.

**Proof.** Choose fixed \(s\ge (k-1)(p-1)/(p-k)>k-1\) (s≥1), or s≥k−1 for a uniform cap. The actual all-order phase matching has \(\bar e_s=(\mathbb E N^{-1}\sum_i|\delta_i|^s)^{1/s}\le C_s R_N\) on this same logarithmic window. Take the measurable minimum-cost matching at this one chosen s with common scalar first removed. The linear-rate theorem [sharp linear factorial and canonical transport rates](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/sharp_linear_factorial_and_canonical_transport_rates.md) exact dbf4ab02… is not simply used with a samplewise random source constant. Instead apply its deterministic derivation on the joint probability of noise and normalized bins/labels/origin. Source \(L^p\) bound is exactly the assumed \(\mathbb E M_p\); the bad transport energy mean is \(\bar e_s^s\). The pointwise near/far bad-arrival estimate (5) of the sharp hierarchy and its product-measure Hölder summation give \(\|B\|_k^k\le C\bar e_s^{k-1}\) at either endpoint, because its exponent is at least k−1. Also \(\|B\|_1\le C\bar e_s^s\), and \(\|G\|_p\le C\) for the good local counts (fixed-radius source convolution). These norms are joint over noise and origin, or over noise and bins for the canonical proof. Then exactly as the linear-rate theorem, interpolate with \(q=p/(p-k+1)\) and weight \(1-k/p\) on L1 to obtain
\[
       \|B\|_q\le C\bar e_s^{s(1-k/p)+(k-1)/p}
                                 \le C\bar e_s^{k-1}.              \tag{3}
\]
The last exponent inequality is our threshold choice. Hölder gives the joint integrated all-mixed bad mass \(\mathbb E\int[BG^{k-1}+B^k]du/N\le C\bar e_s^{k-1}\). For a uniform cap, \(G\) is bounded and the cap's bad moment exponent \(sk/(s+1)\ge k−1\) gives the same conclusion. The good-only weighted displacement bound applies on the joint noise-and-label measure by Hölder at s and s/(s−1), the source moment exponent \(1+(k−1)s/(s−1)\le p\), and fixed-radius Young; cap s=1 uses direct L1. This yields \(C\bar e_s\). Thus even the expected absolute difference of the origin-averaged functionals is bounded by the integrated absolute tuple differences, proving (1).

For the global canonical kernel use k=2, choose fixed \(s\ge(p-1)/(p-2)>1\), or s≥1 for a uniform cap. The linear canonical proof uses summable nonnegative bin envelopes K,K' for normalized kernel amplitude and appropriately scaled derivative, true for the maintained w. The good-good bound is \(C N^{-1}\sum_i |\delta_i|(K'*c)_{j_i}\); joint Hölder and fixed summable Young give \(C\bar e_s\) at the same \(q_0\) exponent. For either endpoint, bad-bad absolute kernel score is at most \(C\mathbb E N^{-1}\sum b_j^2\le C\bar e_s\). Mixed score is bounded by joint product-measure Hölder at \(p/(p-1),p\), the joint Young bound \(\|K*g\|_p\le\|K\|_1\|g\|_p\), and (3) at k=2 (or bounded cap and bad L1 mass). Both bad-containing endpoint contributions are therefore O(\(\bar e_s\)). No truncated Fourier tail rate or additional growing-momentum estimate is needed; this is the direct signed global rate (2).

All inequalities concern actual matched spectra, independent of phase-family averaging mechanism beyond the higher-moment matching theorem. The factor R_N is explicit and order-independent although constants depend on the fixed order and source moment. Equation (1) is for origin-averaged tests (not an almost-sure fixed-origin bound), (2) for the full weighted trace scalar. Native TRACE1380's logarithmic aggregate arc estimate remains much weaker than a uniform micro count moment, so both results are conditional occupancy transfers rather than a proof of native UI or BGS. Inherited finite and Lean arithmetic controls from the two exact parent theorems verify the linear exponent and displacement budget constituents; the new step is their product-measure combination, not a separately claimed formalization of the full analytic theorem.
