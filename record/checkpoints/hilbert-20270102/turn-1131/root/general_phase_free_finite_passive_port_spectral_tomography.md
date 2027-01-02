# Phase-free reconstruction of a uniformly separated deterministic unitary spectrum from polylogarithmically many passive ports

Let $U$ be ANY deterministic $N$-dimensional simple unitary, $N\ge2$, with angular eigenvalues $\lambda_j=e^{i\theta_j}$. Measure circular distances in radian unfolded units $q=N\,{\rm dist}_{\mathbb S^1}(\theta,\phi)$. Suppose the actual closed adjacent gaps are at least $s>0$ (so necessarily $s\le2\pi$). Open $K$ independent genuinely Haar rank-one ports on the SAME fixed closed $U$. In each trial observe only the $N-1$ complex eigenvalues of the actual nonnormal rank-one compression; do not observe the direction, the closed eigenvectors, the Schur phase, the missing determinant, or its residues. Use the same angular origin for every observation (it may be unknown and common).

**Finite theorem.** For $0<\epsilon\le \min(1,s/10)$ and $0<\eta<1/2$, there is an explicit phase-free estimator that, from
$$
 K=\left\lceil C\,\epsilon^{-2}\log^2\!\left(\frac{2N}{\epsilon\eta}\right)\right\rceil
$$
independent ports, recovers all $N$ original eigenangles, up to the one common origin, with a matching of maximum radian-unfolded error at most $\epsilon$, with probability at least $1-\eta$. The constants can be chosen absolute uniformly in the source, dimension, separation and precision. In particular for fixed nonzero separation and fixed accuracy it costs only $O(\log^2N)$ independent passive measurements, despite absence of any measured phase.

The same proof supplies a local uniform reconstruction guarantee on any arc for which every nearest closed site's nonlocal reciprocal-square energy, defined in Section 4, is at most $c_0\epsilon^{-2}$. The algorithm may run globally and the guarantee only concerns the designated arc. Bad or nearly colliding input sites need not be reconstructed by this finite estimate; arbitrary-multiplicity and weak-limit passive replica identifiability is the distinct theorem in the spectral lane. For literal cold native BGS the requisite separation or energy control is not known. This is a whole finite-source tomography statement, not a proof of native Sine₂ and not a replacement of the true unobserved signed chronology by independent ports.

## 1. Exact opening equations and a Haar weight envelope

In a closed eigenbasis the port spectral weights are $w_j$, the normalized iid exponential variables, and put $e_j=Nw_j$. The compression cofactor polynomial has the secular equation
$$
 \sum_{j=1}^N \frac{w_j}{z-\lambda_j}=0.
 \tag{1}
$$
This follows by the complementary minor identity or by multiplying by the closed characteristic polynomial. For positive weights and simple input all compression eigenvalues lie strictly in the disk (a unit-modulus compression eigenvalue would be an eigenvector of the normal closed matrix orthogonal to the port). At any interior zero $z=r e^{i\alpha}$ of (1), the real part of $\sum_jw_j(z+\lambda_j)/(z-\lambda_j)=-1$ gives the exact normalized identity
$$
 1=\sum_j w_j\frac{1-r^2}{|z-\lambda_j|^2}
   =\sum_j \frac{e_j}{N}P_z(\theta_j).
 \tag{2}
$$
This is also the positive row identity of the prior shallow square-gap census. A zero at the center is not used in the estimator. Put $b=-N\log r$. For $0<b\le1$ and $0\le q=N\,{\rm dist}(\alpha,\theta_j)\le\pi N$,
$$
 P_z(\theta_j)=\frac{\sinh(b/N)}{\cosh(b/N)-\cos(q/N)}
             \le C\frac{Nb}{b^2+q^2}.
 \tag{3}
$$
Indeed $\sinh(b/N)\le C b/N$, $\cosh v-1\ge v^2/2$, and $1-\cos t\ge 2t^2/\pi^2$ for $|t|\le\pi$.

For $K$ independent genuine ports define the good mark event $\max_{a\le K,j\le N}e_{a,j}\le B$, with
$$
 B=4\log(4NK/\eta).
 \tag{4}
$$
The exact single marginal $w_j\sim{\rm Beta}(1,N-1)$ gives $\Pr(e_j>B)\le e^{-B/2}$ when $B<N$, and zero otherwise. The union bound yields probability of failure at most $\eta/2$ with room to spare. No within-port independence is used. Conversely for $0<u\le1$ there is an absolute $c>0$ such that
$$
 \Pr(e_j\le u)=1-(1-u/N)^{N-1}\ge c u.
 \tag{5}
$$
We will use independence across genuine different ports for the same fixed label.

## 2. A shallow eigenvalue cannot be a spurious spectral site on the mark event

Select the observed compression centers whose depth satisfies
$$
 0<b\le d,\qquad d=c_*\epsilon^2/B,
 \tag{6}
$$
where $c_*>0$ is a sufficiently small fixed absolute number. This observed selection does not use any unknown weights. For arbitrary angle $\alpha$, if its nearest closed site's distance is at least $\epsilon$, separation of the actual closed spectrum implies
$$
 \sum_j (N\,{\rm dist}(\alpha,\theta_j))^{-2}
 \le C(\epsilon^{-2}+s^{-2})\le C'\epsilon^{-2}.
 \tag{7}
$$
For example order the points separately on each side of $\alpha$ in a half circle; after the first on each side distances are bounded below by the integer multiples of $s$ up to an immaterial constant. Sum the inverse squares. This accounts for circular wrap by taking the shorter arcs. On event (4), a selected zero whose center were at least $\epsilon$ from every site would, by (2),(3),(7), obey
$$
 1\le C B b \sum_j (b^2+q_j^2)^{-1}
   \le C' B d/\epsilon^2<1 .
$$
Thus every selected observed center is within $\epsilon$ (in fact we could use a smaller fixed tolerance by adjusting $c_*$) of a true closed site. This is deterministic on the global mark envelope event, not an independence statement between the zero's location and its marks.

## 3. Every true site is found with high probability through one sufficiently small mark

Fix a genuine label $\lambda_j$ and write
$$
 A_j(z)=\sum_{k\ne j}\frac{w_k}{z-\lambda_k}.
$$
At the old site,
$$
 \Re(\lambda_j A_j(\lambda_j))=(1-w_j)/2
$$
exactly because $\Re[1/(1-e^{it})]=1/2$ for nonzero $t\bmod2\pi$. Let
$$
 \rho=d/(16N).
$$
All other closed sites are at chord distance at least $cs/N$ from $\lambda_j$, and $\rho\ll s/N$. In the closed complex disk $|z-\lambda_j|\le\rho$ one has on the mark event
$$
 |A'_j(z)|\le C N B\sum_{k\ne j}q_{jk}^{-2}
            \le C N B/s^2 ,
 \qquad q_{jk}=N\,{\rm dist}(\theta_j,\theta_k).
 \tag{8}
$$
Here chord distances on the disk remain comparable to their distances at the center by the triangle inequality and the separation, and reciprocal squares of angular separation sum at most $C/s^2$ by the same ordered packing. Consequently
$$
 \sup_{|z-\lambda_j|\le\rho}|A_j(z)-A_j(\lambda_j)|
       \le C\rho NB/s^2\le C d B/s^2
       =C c_*\epsilon^2/s^2 .
$$
Take $c_*$ small enough that this is at most $1/8$.

If the raw mark of this site satisfies $e_j\le d/256$, equivalently $w_j\le\rho/16$, then $\Re(\lambda_j A_j(\lambda_j))\ge (1-\rho/16)/2>3/8$ and $|A_j|\ge1/4$ on the whole disk. On its boundary $|(z-\lambda_j)A_j(z)|\ge\rho/4>w_j$. Rouché's theorem applied to
$$
 w_j+(z-\lambda_j)A_j(z)
$$
therefore gives exactly one zero in that disk, since $(z-\lambda_j)A_j(z)$ has one and $A_j$ has none. It is not the old pole since $w_j>0$, and so it is an actual compression eigenvalue by (1). Its modulus is strictly below one, radial deficit at most $\rho$, and depth at most $2N\rho\le d$; its radian-unfolded angular separation from $\lambda_j$ is at most $2N\rho\le d/8<\epsilon/4$. Thus it is among the observations in (6). The mark-bound event was used only as a deterministic implication; it is not being reconditioned on and no independence from $e_j$ is needed.

For each fixed label, by (5), the probability no trial has $e_j\le d/256$ is at most $\exp(-cKd)$. Union bound over all $N$ labels and add probability of failure of (4). With
$$
 L_*=\log(2N/(\epsilon\eta)),\quad
 K=\lceil C_*\epsilon^{-2}L_*^2\rceil
$$
we have $B=4\log(4NK/\eta)\le C'_{C_*}L_*$, with $C'_{C_*}=O(1+\log C_*)$. Thus $Kd\ge (c_* C_*/C'_{C_*})L_*$. Choose the fixed $C_*$ large enough that $N e^{-cKd}\le\eta/2$. This proves simultaneous good detection of all old labels and absence of false centers off their $\epsilon$-neighborhoods with probability at least $1-\eta$.

**Estimator:** union all the selected observed centers on the circle, and join two by an edge if their radian-unfolded circular distance is at most $2\epsilon$; use connected components. On the proved event every label has a selected center in its $\epsilon$-neighborhood, any two centers in one such neighborhood are joined, and any centers in different neighborhoods are at least $s-2\epsilon\ge8\epsilon$ apart. There are exactly $N$ components; select any center in each (or its circular average within that component). They match the original labels bijectively to maximum error $\epsilon$. The procedure uses only complex compression eigenvalues and the common angle coordinate; no measured port vector, scalar spectral argument, phase link between vector choices or determinant is required. If the event fails no guarantee is asserted. For a finite number of omitted center zero eigenvalues the depth is infinite, hence they never enter the selected list.

## 4. Local energy formulation, and distinction from the unresolved native claim

The proof in fact uses only the individual old-site energy
$$
 H_j=\sum_{k\ne j} [N\,{\rm dist}(\theta_j,\theta_k)]^{-2}.
$$
For any old label with $H_j\le H$, its minimum nonzero separation to the rest is at least $H^{-1/2}$. Section 3 applies with $s^{-2}$ replaced by $H$, as long as $\epsilon^2 H$ is bounded by a small fixed constant; in particular this detects all such labels, simultaneously with the same $K,B,d$, even if the remaining spectrum clusters elsewhere. The derivative estimate is by the true full old spectrum in (8), not by the cropped arc. On an angle whose closest old site $j$ has this same energy bound, let $q_{\min}$ be its distance to that site in unfolded units. For $k\ne j$ the triangle inequality and nearest-site property give $q_k\ge q_{jk}/2$, so
$$
 \sum_k q_k^{-2}\le q_{\min}^{-2}+4H_j.
$$
Thus the no-false-center conclusion of Section 2 applies throughout that site's Voronoi arc if $q_{\min}\ge\epsilon$ and $\epsilon^2H_j$ is small enough. In particular on an arc whose every nearest site has bounded $H_j$ the observed selected centers recover the good true sites to the stated tolerance, with the understood boundary collar and using the global independent trials. No assertion is made for bad-site Voronoi arcs; such arcs can be long, so it would be incorrect to infer globally small error simply from a small fraction of bad labels without checking this geometry.

A uniform bound on $H_j$ for ALL actual native labels would be a strong inverse-square spacing statement not yet available. This theorem therefore gives a conditional efficient finite reconstruction interface and a genuine positive spectral tomography result for separated deterministic inputs; it is complementary to the general passive-replica weak-limit inverse using arbitrarily shallow joint laws, and does not identify any unobserved native residual as independent port noise.
