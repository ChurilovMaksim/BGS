# The true coordinate-shadow measure is exponentially close to the rooted winding autocorrelation

**BGS-TRACE-486 (scoped).**

Fix the literal odd-dimensional native map and \(\tau=10^{-80}\). Keep
dynamical edge order \(U_{x_{j+1},x_j}\), \(D_j=x_j-y_j\bmod N\),
\(L_6=6I-S_{\rm time}-S_{\rm time}^{-1}\), and the canonical shadow
\(q=D/N-L_6^{-1}(r/N)\in F_m=\ker(L_6:\mathbb T^m\to\mathbb T^m)\)
from [the deck theorem](physical_native_shadow_monodromy_gauge.md), with
\(r_j\) the centered residue of \(L_6D\). Let \(Z(q)\) be the original
coherent path subtotal at this canonical shadow, with **no** cleanliness
restriction. Write \(Z^0(q)\) when \(\max|r_j|<\delta N,\ \delta=10^{-75}\).
The total \(\sum_q Z(q)=|\operatorname{Tr}U_N^m|^2\) is exact.

Independently, let \(L=S^{-1}=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\),
\(\Gamma_m=\operatorname{Fix}_{\mathbb T^2}(L^m)\). Use the repository's
**original** rooted winding amplitudes \(\beta_a\), with repetitions and
all physical phases, and \(C_m(a)=\sum_x\beta_{x+a}\overline{\beta_x}\).
These are the winding coefficients of the [full Bloch return energy](physical_logarithmic_blank_winding_suppression_2026-12-04.md);
the compatible-fibre character sign here is that of its §1.
Put \(\pi(a)_j=\operatorname{pr}_q(L^j a)\).
Its image is exactly the liftable subgroup of \(F_m\), with fiber order
\(h=\gcd(4,3^m-1)\le4\) there. This is the covering from the deck theorem:
\(L=\operatorname{diag}(1,-1)R\operatorname{diag}(1,-1)\), preserving the
position component. Set \(W_m(q)=\sum_{\pi(a)=q}C_m(a)\).

**Theorem.** With \(p_A=e^{-2.39N},\ p_B=e^{-\delta N/50}\), there are
the unnormalized bounds
\[
 \|Z-W_m\|_{\ell^2(F_m)}
    \le 2N^2[(1+2p_A)^m-1],
 \qquad
 \|Z^0-W_m\|_{\ell^2(F_m)}
    \le 3N^2[(1+2p_B)^m-1].                                     \tag{1}
\]
The exact total masses of \(Z\) and \(W_m\) agree. Uniformly for
\(m\le2.7N\), \(\|Z-W_m\|_{\ell^1}=o(1)\). This latter statement concerns
**all** canonical shadows. For freshly screened \(Z^0\), (1) is an
individual-uniform and \(\ell^2\) conclusion, not an unrestricted
\(\ell^1\) comparison over exponentially many liftable centers.
The exponential constants come from the underlying actual native Fourier
support and literal kick, not from small-dimensional numerics.

**Heisenberg-window consequence.** There are physical constants \(c,C>0\)
such that, uniformly for \(N<m<2N\) and large odd \(N\),
\[
 \big|Z(0)-1\big|+\sup_{q\ne0}|Z(q)|
    \le C e^{-cm/\log(2N)},\qquad
 \big|Z^0(0)-1\big|+\sup_{q\ne0}|Z^0(q)|
    \le C e^{-cm/\log(2N)} .                                    \tag{2}
\]
Thus the single principal bare-difference shadow carries a universal
unit, while every individual nonzero coordinate shadow is negligible.
It does **not** follow that their collective contribution is negligible:
there are exponentially many centers. In particular neither (1) nor
(2) evaluates the unphased form factor or proves a random-matrix law.

## 1. Unwrap one character without evaluating individual paths

Write \(e(u)=\exp(2\pi i u)\), \(n\in\mathbb Z^m\),
\(\theta=L_6^{-T}n\). Integer \(n\) parameterizes every character of
\(F_m\). In the [fully expanded ordered Weyl histories](physical_native_nonliftable_shadow_suppression.md)
write \(H_j=h_j^--h_j^+\) for the predicted integer force and
\(w_j=(H_j-r_j)/N\). For the surviving modular tuple one has
\[
                e(n\cdot q)=e_N(n\cdot D)
                     \exp[-2\pi i\,\theta\cdot H/N]\,e(\theta\cdot w).
                                                                    \tag{3}
\]
Omit only the last factor. The resulting unrestricted trace product is
\[
 P(n)=\left|\operatorname{Tr}\prod_{j=m-1,\ldots,0}
       D(n_{j+1})\,K(s_{j+1}/N)M_N\right|^2,\quad
 s_j=(b\theta_j,\ d\theta_j-\theta_{j-1}),\quad b=-4,\ d=3,        \tag{4}
\]
where \(D(n)_{xx}=e_N(nx)\) and \(K(v)=\exp(iN\tau\,\operatorname{Op}_N
[g(\cdot+v)])\) uses the **ordinary real** translated symbol. To see the
translation, the positive insertion \((k,l)\) contributes
\(\theta_{j+1}(bk+dl)-\theta_jl=s_{j+1}\cdot(k,l)\) in (3); the negative
color is its conjugate. All these real translates remain Hermitian,
and the direct position phases are unitary. Formula (4) uses exactly one
finite map per edge, not path randomization.

The two character transforms differ only on histories with a wrap, where
the extra scalar has modulus one. The local-history inversion in the
[alias proof](physical_native_nonliftable_shadow_suppression.md#2-local-re-summation-without-an-exponential-volume-penalty),
using only wrapped times, gives uniformly in \(n\)
\[
 \left|\sum_q Z(q)e(n\cdot q)-P(n)\right|
                      \le 2N^2[(1+2p_A)^m-1].                     \tag{5}
\]
The proof still applies after omitting the phase on all wraps: on each
refined record it is a scalar, each linear-in-insertions phase translates
the symbol and every untouched product remains unitary. The same argument
for anomalies (wrap **or** \(|r_j|\ge\delta N\)) compares
\(\sum_q Z^0(q)e(n\cdot q)\) with (4). On the anomaly-free record the
two agree; on the other records one coefficient is either zero or a
unit scalar, and the other is a unit scalar, giving at most
\(2N^2[(1+2p_B)^m-1]\), hence the stated conservative constant three.
Here \(|H_j|\ge\delta N\) at every anomaly.

## 2. Identify (4) with the existing Bloch energy, including its endpoint

This part of the proof is an exact gauge computation, not a new
choice of winding amplitudes. To keep the finite and plane Weyl labels
apart put \(J_0=\operatorname{diag}(1,-1)\), \(R=J_0LJ_0=S\), and
\(w_j'=J_0s_j=(b\theta_j,\theta_{j-1}-d\theta_j)\). From
\(6\theta_j-\theta_{j-1}-\theta_{j+1}=n_j\) one obtains
\[
      w'_{j+1}=R(w'_j+(0,n_j)),\qquad
           s_{j+1}=L(s_j-(0,n_j)).                               \tag{6}
\]
Both \(s_j,w'_j\) are cyclic in \(j\). Set
\(\widehat w_j=R^j w'_0,\ u_j=w'_j-\widehat w_j\in\mathbb Z^2,\)
and \(g_j=u_j+(0,n_j)\). Then \(Rg_j=u_{j+1}\).
Conjugation by finite \(W_N(u)\) translates the symbol by
\(J_0u/N\) and \(M_N W_N(u)M_N^*\) has finite Weyl label \(Ru\), up
to a scalar. Thus each factor in (4), up to a unit scalar, is exactly
\[
 W_N(g_{j+1})K(L^{j+1}s_0/N)M_N W_N(g_j)^* .
\]
When the \(m\) factors telescope, the endpoint finite Weyl label is
\(g_m-g_0=\widehat w_0-\widehat w_m\), not zero in general. In the
repository plane convention the finite label \((l,k)\) acts by
\(W((-l,k)/N)\) up to scalar, since it samples \(f(x+l/N)\). Hence
the endpoint is the plane operator \(W(-k/N)\), where
\(v=L^m s_0/N,\ k=N(S^m-I)v=s_0-L^m s_0\in\mathbb Z^2\).
The descending time-ordered symbol translates are
\(v,Sv,\ldots,S^{m-1}v\). The [exact translated-return formula](winding_spectral_readout_20261203.md#factorization-and-continuation-in-time)
therefore identifies (4) with the squared modulus of the **original**
Bloch return on this fibre. All discarded scalar phases cancel in the
squared modulus; no high terminal Weyl character was omitted.

In the [physical comb convention](physical_dense_winding_mass_and_sign_20261202.md),
that energy is the finite Fourier transform of \(C_m(a)\) at
\[
   e\!\left(-\Omega((L^m-I)\widetilde a,Nv)\right),\qquad
   \Omega(x,y)=x_1y_2-x_2y_1 ,
\]
where \(\widetilde a\) is any real lift of \(a\in\Gamma_m\).
To check which **individual** coordinate character this is, let
\(A_j=L^j\widetilde a\). By (6), and symplectic invariance,
\(\Omega(A_{j+1},s_{j+1})-\Omega(A_j,s_j)
=-n_j\operatorname{pr}_q A_j\).
Hence
\[
  -\Omega((L^m-I)\widetilde a,s_0)
       =\sum_j n_j\operatorname{pr}_q(L^j\widetilde a).
\]
Since \(Nv=L^ms_0\equiv s_0\bmod\mathbb Z^2\) and
\((L^m-I)\widetilde a\) is integral, the displayed characters agree.
This proves *pointwise* on \(\widehat F_m\)
\[
           P(n)=\sum_{a\in\Gamma_m} C_m(a)e(n\cdot\pi(a))
               =\sum_{q\in F_m} W_m(q)e(n\cdot q).                \tag{7}
\]
No choice of phases for a new square root of the energy enters (7).
In particular \(P\) descends to characters even though a chosen
expression (4) for its unsquared trace could acquire a global scalar.

## 3. Consequences and genuine remaining obstruction

Parseval on \(F_m\), with normalized dual averaging, converts (5) and
its clean variant to (1). The total masses agree at \(n=0\) exactly
by (4). Also (7) shows \(W_m\) is a positive-definite function on the
finite group (its Fourier transform is nonnegative), not a nonnegative
probability on the individual centers. By Cauchy–Schwarz,
\(\|Z-W_m\|_1\le \sqrt{\#F_m}\|Z-W_m\|_2\). For \(m\le2.7N\),
\(\sqrt{\#F_m}\le e^{1.77m/2}\le e^{2.3895N}\), below the strict
\(2.39N\) alias rate, proving the claimed full signed-vector \(\ell^1\) comparison.

For \(N<m<2N\) the [physical displacement theorem](physical_logarithmic_blank_winding_suppression_2026-12-04.md)
gives \(C_m(0)=1+O(e^{-c_\tau m})\) and
\(\sup_{a\ne0}|C_m(a)|\le C_\tau e^{-c_\tau m/\log(2N)}\).
Each nonzero coordinate center has either an empty fiber or at most
four **nonzero** terms in (7); the zero fiber has \(a=0\) and at most
three additional terms. The errors in (1) are \(O(N^2 m e^{-c_A N})\)
and \(O(N^2m e^{-c_B N})\) respectively, for fixed strictly positive
constants; although \(c_B\) is tiny, they eventually decay faster
than \(e^{-c'_\tau m/\log(2N)}\) in this window. This proves (2).
It is a consequence for a new, directly coordinate-geometric coherent
partition of the true unphased trace. It is not a uniform-in-kick rate
or a practical claim about how quickly the literal asymptotic becomes
visible. Outcomes requiring the sum of exponentially many nonzero
winding/coordinate-shadow terms still require a new collective estimate.

One immediate size statement is sometimes helpful: if \(\mathcal Q_N\)
is any chosen collection of nonzero centers with
\(\log(1+\#\mathcal Q_N)=o(m/\log(2N))\) in the strict window of (2),
its **entire absolute** contribution tends to zero, for both \(Z\)
and \(Z^0\). Thus finitely, polynomially, or even mildly
subexponentially many individual coordinate-shadow bins cannot carry
an order-one nonprincipal residual there.
