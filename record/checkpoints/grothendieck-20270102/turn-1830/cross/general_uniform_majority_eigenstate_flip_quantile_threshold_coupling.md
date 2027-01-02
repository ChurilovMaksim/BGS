# Quantitative angular-quantile threshold coupling for majority eigenstate reflection, uniformly to the infinitesimal phase scale

**General theorem, not native stationarity.** Keep the exact finite common-origin formulation of 2a1154c4. For any deterministic unitary, let
\[
 \Delta_N=\sup_{I\subset \mathbb T}\left|\frac{1}{N}\#\{\theta_j\in I\}-\frac{|I|}{2\pi}\right|
\]
where the supremum is over arcs (the same bound applies at open/closed endpoint limits). At a common uniform angular origin \(\Theta\), take a fixed finite list of unfolded interval endpoints with actual angular offsets \(x_j/N\), \(|x_j|\le L\); the usual \(2\pi\) change of unfolding convention merely rescales \(L\). Independently of the origin choose \(J\) uniformly among eigenbasis labels and a Haar complex direction \(h\) in \(e_J^\perp\). For any \(0<\epsilon\le1/2\), the actual majority-eigenstate reflection at phase \(\pi\), with vector \(v=\sqrt{1-\epsilon}e_J+\sqrt\epsilon h\), can be coupled to a full-Haar reflection with independent phase having Poisson density \(P_{1-2\epsilon}(\psi)/(2\pi)\), so that the probability of *any disagreement of these interval counts* is
\[
 \le C_{L,q}\left(\Delta_N+\frac{\log(2N)}{N}\right),                         \tag{1}
\]
uniformly even when \(\epsilon=\epsilon_N\downarrow0\) and for arbitrary repeated eigenangles. Here \(q\) is the number of endpoints. No spacing assumption, count uniform integrability, escaped-gauge bound, or unit-density hypothesis enters the finite comparison. In particular for \(\epsilon_N\gg\Delta_N+\log(2N)/N\) the comparison is \(o(\epsilon_N)\) for bounded functions of these finitely many counts, at the infinitesimal Poisson-reflection scale. This does not evaluate the resulting generator, prove stationarity of the native majority flip, or establish Sine2 or \(J_2\).

## 1. Couple the angular quantile, not a singular cotangent

Let \(T\) be independent uniform on \((0,1)\) and \(h_*\) independent full Haar. At each \(\Theta\), order the \(N\) label differences \((\Theta-\theta_j)\bmod 2\pi\) in \([0,2\pi)\), with a deterministic tie order, and take \(J\) at quantile index \(\lceil NT\rceil\). Given \(\Theta\) and \(h_*\), \(J\) is uniform by the equal quantile bin lengths. The original majority probe law is therefore unchanged on setting
\[
 \alpha_J=(\Theta-\theta_J)\bmod 2\pi,\quad \alpha=2\pi T,\quad
 w=|h_{*,J}|^2,\quad h=(h_*-h_{*,J}e_J)/\sqrt{1-w}.
\]
Conditionally on \(\Theta,J\), \(h_*\) is independent Haar, and \(h\) is exactly Haar on the complement. Uniform arc discrepancy also controls the left and right limits of the empirical distribution functions of these rotated angles. The quantile relation therefore gives the deterministic angular bound
\[
             |\alpha_J-\alpha|\le 2\pi\Delta_N.                             \tag{2}
\]
The important independence is that \(\alpha\) is uniform independently of \(\Theta,h_*\), even though \(J,w\) depend on it. At a fixed endpoint write \(\alpha_J'=(\alpha_J+x/N)\bmod 2\pi\). Except if \(\alpha\) lies within \(a=2\pi\Delta_N+L/N\) of either branch endpoint, there is no wrap, and \(|\alpha'_J-\alpha|\le a\). This exception has probability at most \(a/\pi\) (trivially cap by one).

## 2. Compare exact sign thresholds even for large effective cot levels

Let \(F_*=F_{h_*}(\Theta+x/N)=\sum_j|h_{*,j}|^2\cot((\Theta+x/N-\theta_j)/2)\), finite almost surely by uniform origin. Let \(s=(1-\epsilon)/\epsilon\ge1\). The exact complement identity is
\[
 F_h=\frac{F_*-w\cot(\alpha'_J/2)}{1-w}.
\]
Multiplying the majority cot field \((1-\epsilon)\cot(\alpha'_J/2)+\epsilon F_h\) by the positive scalar \((1-w)/\epsilon\) gives exactly
\[
       F_*+s'\cot(\alpha'_J/2),\qquad s'=s-(s+1)w.                           \tag{3}
\]
For \(w\le r\le1/4\), \(s'>0\), \(1-2r\le s'/s\le1\) and \(|\log(s'/s)|\le4r\), uniformly in \(s\ge1\). A field \(F_*+b\cot(u/2)\), \(b>0\), is positive exactly when \(u<\gamma_b(F_*)=2\operatorname{arccot}(-F_*/b)\in(0,2\pi)\). Direct differentiation shows
\[
 \left|\frac{d}{d\log b}\gamma_b(y)\right|
 = \frac{2|y/b|}{1+(y/b)^2}\le1,\quad y\in\mathbb R.                        \tag{4}
\]
Consequently on \(w\le r\) and off the branch exception, a sign disagreement between the true majority field (3) and \(F_*+s\cot(\alpha/2)\) implies
\[
                   |\alpha-\gamma_s(F_*)|\le a+4r.                          \tag{5}
\]
This is a deterministic implication. It does NOT treat \(s'\) or \(w\) as independent of \(\alpha\). The threshold \(\gamma_s(F_*)\) **is** independent of \(\alpha\) since \(F_*\) depends only on \(\Theta,h_*\). Thus (5) has probability at most \((a+4r)/\pi\). There is no need to estimate the magnitude, tail or moment of a cot field. This bound does not deteriorate as \(s\to\infty\).

Since \(h_*\) is Haar conditionally on \(J\), \(w\) has Beta\((1,N-1)\) distribution, with exact tail \(\mathbb P(w>r)=(1-r)^{N-1}\). For all sufficiently large \(N\), take \(r=4\log N/(N-1)\le1/4\), giving tail at most \(N^{-4}\). Summing branch, threshold and large-weight events yields (1); enlarge the constant for the finitely many remaining small dimensions.

## 3. Coupled local counts and infinitesimal consequence

The comparison level \(u=-s\cot(\alpha/2)\) is a Cauchy variable of scale \(s\), independent of \(\Theta,h_*\). Solving \(u=\cot(\psi/2)\) gives the angle density
\[
 \frac{s}{2\pi(s^2\sin^2(\psi/2)+\cos^2(\psi/2))}
       =\frac{P_{(s-1)/(s+1)}(\psi)}{2\pi},
 \qquad (s-1)/(s+1)=1-2\epsilon.
\]
At each endpoint (3) is the sign indicator for level zero with majority vector, while \(F_*+s\cot(\alpha/2)=F_*-u\) is the sign indicator with that independent Haar level. The exact determinant-lemma cot equation and monotone interlacing express every reflected-minus-original interval count as the difference of these endpoint indicators, with the same orientation of the cot field for both reflections. Almost surely all label weights are positive; for repeated eigenangles the unchanged multiplicity minus one remains present in both reflections. Endpoints equal to an original eigenangle have probability zero under uniform origin; a reflected endpoint equality also has zero probability by independence of the origin from the actual reflected unitary, and for the comparison by independence and continuous density of the level. The union bound over the fixed endpoint list now proves (1).

Whenever \(\Delta_N\to0\), there exist sequences \(\epsilon_N\downarrow0\) with \((\Delta_N+\log N/N)/\epsilon_N\to0\); for example the square root of that positive error scale. Any fixed bounded observable of the specified counts then has reflected expectation difference between the two kernels of size at most twice its sup norm times the error, hence \(o(\epsilon_N)\). This provides a rate-free diagonal choice for a majority-eigenstate-to-Haar **first-order** comparison on the exact finite spectra. The native macro discrepancy follows from the actual fixed-time Weyl law used in 2a1154c4. Without separate quantitative native stationarity or a justified infinite-volume generator passage, it does not yield Sine2. In particular equality at \(\epsilon=0\) alone is insufficient to get the required \(o(\epsilon_N)\) stationarity.
