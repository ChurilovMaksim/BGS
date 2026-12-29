# The same exact power code carries the outgoing norm in explicit native defect registers

**Companion to BGS-TRACE-1856.** Exact foreground compression and approximate ambient transport of outgoing native Schaeffer registers on the same single code; no invariant target copy.

Use the native data, isometry $Z$, multiplicity $k\le M$ and exact powers of the logarithmic theorem at its historically reviewed source SHA-256 `7015820525bb378b1a9b5223f9a27404c6aef1ef947b6dc820ef8bc760799e65`, at $\|B\|\le e^{-20/\ell}$ and horizon $p=\lfloor m/8\rfloor$. The stronger conclusion here is about **actual forward trajectories in norm**, including the part that leaves the target subspace. It does not assert invariance, exact iteration on a reducing subspace, or equality of mixed native moments with $B^{*s}B^t$.

There exist isometries $H_j:\mathbb C^k\to\mathcal H$, $1\le j\le p$, with mutually orthogonal ranges perpendicular to $Z$, and some fixed $\delta>0$ (possibly smaller than earlier exponents), for which $\mathcal U=[Z,H_1,\ldots,H_p]$ is isometric and
\[
 \big\|D\,\mathcal U_{<p}-\mathcal U\mathcal S_B\big\|\le C N^{-\delta},\qquad
 \mathcal S_B(x_0,x_1,\ldots,x_{p-1})=(Bx_0,F_Bx_0,x_1,\ldots,x_{p-1}),\quad F_B=(I-B^*B)^{1/2}.                 \tag{1}
\]
Here $\mathcal U_{<p}=[Z,H_1,\ldots,H_{p-1}]$, the domain is the **whole** direct sum of $p$ target registers, and the sum-norm estimate is independent of $k$ and of normality. The exact identities $Z^*D^sZ=B^s$ from the earlier theorem persist on this same $Z$, for every $0\le s\le p$. Iterating (1) only until the stored registers reach $p$ gives $O(pN^{-\delta})$-accurate actual norm trajectories of this finite isometric dilation, not merely expectation values. Outgoing history and exact compressed dynamics coexist.

## Joint Gram control with unequal dates

In the colored construction let $Y(e_j\otimes x)=D^j Sx$ for $0\le j<\ell$, with the previously normalized start isometry $S$. At $0\le u,v\le p$ the $(i,j)$ block of $(D^uY)^*D^vY$ is the two-date Gram element at $i+u,j+v$. Both dates are $<m$ since $\ell-1+p<m$. Its difference from $\mathbf1_{i+u=j+v}I$ has norm $O(N^{-\kappa})$ uniformly, by the original colored cross-block bounds; row/column summation costs only $O(\ell)$, not the multiplicity. For $v\ge u$ the ideal block matrix is $J_\ell^{v-u}\otimes I$, precisely the model of $Y^*D^{v-u}Y$; for $u>v$ use the adjoint. The same Gram normalization and register reversal as before preserve this op-norm error, as does the final exact power-code isometry chosen by Brouwer. Thus
\[
 Z^*(D^u)^*D^vZ=T_{v-u}+O(\epsilon),\quad
 T_j=B^j\ (j\ge0),\quad T_{-j}=(B^j)^*\ (j>0),\qquad \epsilon=O(\ell N^{-\kappa}).               \tag{2}
\]
The error is uniform over all pairs. When one date is zero, the equality is exact. In particular every detected forward trajectory preserves norm to $O(\epsilon)$ through the tested interval, independently of how contractive $B$ is. The lost target norm must reside off the code, not in an exactly invariant simulation.

## The actual escaping columns

Set $C_j=D^j Z-D^{j-1}ZB$ and $E_j=C_jF_B^{-1}$ for $1\le j\le p$. Since $1-\|B\|^2\gtrsim 1/\ell$, $\|F_B^{-1}\|\le C\sqrt\ell$. The identities
\[
 Z^*E_j=0,\qquad D Z=ZB+E_1F_B,\qquad D E_j=E_{j+1}\quad(1\le j<p)                        \tag{3}
\]
are **exact**, regardless of the orthogonality of the escaping columns to each other. The first uses $Z^*D^jZ=B^j$ simultaneously, the last two are algebra. By (2), for $h=j-i$,
\[
 C_i^*C_j=T_h-T_{h-1}B-B^*T_{h+1}+B^*T_hB+O(4\epsilon)
            =\mathbf1_{i=j}(I-B^*B)+O(4\epsilon).                    \tag{4}
\]
For $h>0$ the two cancellations hold in the written order, not by normality; for $h<0$ take the adjoint. At $h=0$ use $T_{-1}=B^*$. Hence with $E=[E_1,\ldots,E_p]$,
\[
 Z^*E=0,\quad \|E^*E-I\|\le C p\ell\epsilon.
\]
Set $H=E(E^*E)^{-1/2}$ at all sufficiently large $N$ and write $H=[H_1,\ldots,H_p]$. Then $Z^*H=0$, $H^*H=I$, and $\|H-E\|\le C p\ell\epsilon$. Before this polar correction (3) gives literally $D[Z,E_1,\ldots,E_{p-1}]=[Z,E_1,\ldots,E_p]\mathcal S_B$. The right-hand finite-column map $\mathcal S_B$ is an isometry because $B^*B+F_B^2=I$. Replacing $E$ by $H$ on both sides therefore costs at most $2\|E-H\|$, proving (1) with a power-small exponent. There is no term growing with $k$.

More concretely, with $P_Z=ZZ^*$ the outgoing norm satisfies
\[
 Z^*(D^s)^*(I-P_Z)D^s Z=I-(B^s)^*B^s+O(\epsilon),\quad1\le s\le p.
\]
In general this is order one, even when the error in (1) is tiny: for $B=0$ essentially the full vector leaves the code at the first step, rather than disappearing from the retained native system. This distinction prevents mistaking spatial compressions of powers for intertwining the target itself. If a simultaneous finite-rank perturbation of arbitrary operator norm was admitted by vanishing on every construction column before Gram normalization as in the earlier finite-rank setup, the raw positive powers there coincide and all these same comparisons/identities on their tested columns persist; the unperturbed contraction suffices for the error bound when replacing $E$ by $H$. Indeed all columns used to make $Z,E,H$ are linear combinations of constrained native dates at indices at most $\ell-1+p<m$, so the perturbation vanishes on their spans, including the polar correction differences. No assertion is made for an uncontrolled perturbation on arbitrary vectors outside those columns.

The target register is the usual finite initial segment of the classical isometric defect dilation (Schäffer/Sz.-Nagy); no priority for that dilation is claimed. The additional statement is its quantitative spatial norm realization by the actual monitored trajectories, at the same $k$ and finite-level exact compressed powers. General exact finite-list power compression under a large spectral polynomial hull also predates this work (Müller–Tomilov, Theorem 1.3); that criterion does not apply to a finite matrix with finite spectrum or provide this native dimension and radial boundary.
