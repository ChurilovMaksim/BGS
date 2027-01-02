# Canonical-scale transfer of all nonnegative calendars to the genuine nonlinear primitive antidiagonal; erasure through 1.48 Lyapunov times

Use the fixed native map, $N=41^n$, $H=\log\lambda$, $L=(\log N)/H$, $\eta=10^{-5}$, $a=(H+\eta)/2$, $b=H-\eta$, original positive-calendar single-endpoint profile $a_{N,d}(t)$, area counterpart $G_{d,h}(t)$ and actual *nonlinear* primitive $P_t=\sum_{F^dX=X}A_X(N)R_d(X)^{-1/2}{\cal P}_{X,N}(t)$ of 4d36fddb, 806af14a. For either fixed half threshold $j=0,1$ (respective physical clock parity), write
$$ C_{d,N}(j)=N^2\sum_{r,s\ge0}(r+s-d-j+1)_+a_{N,d}(r)\bar a_{N,d}(s). $$
Indices stop at the physical macroscopic box $R$; no negative calendar extension. The actual negative contribution to the once-counted flight union at clock $m$ is $-(m/N)^2 C_{d,N}(j)$, up to the uniform exponentially small physical pair errors. Thus its canonical contribution after summing $m\asymp N$ with bounded weight and dividing by $N^2$ costs at most $C N^{-1}\sum_d|C_{d,N}|$; the clock and parity can be handled separately.

**Result.** For any fixed $D\le55$, uniformly at $j=0,1$,
$$ \frac1N\sum_{1\le d\le DL}\left|C_{d,N}(j)-\sum_{\substack{r,s\ge1\\r+s=d+j}}P_r\bar P_s\right|=O(N^{-.97}),\tag{1}$$
allowing a slightly smaller exponent if desired. In particular
$$\frac1N\sum_{d\le1.48L}|C_{d,N}(j)|=O(N^{-.02}).\tag{2}$$
This erases the entire original *nonnegative* calendar square through 1.48 Lyapunov times in the **canonical energy**, a genuine enlargement over 806af14a's per-clock .97L result, not a stronger per-clock theorem. The remaining relevant contribution is the signed antidiagonal on $1.48L<d\le DL$ (and larger slips plus negative calendars, and no-flight residual). No evaluation of that antidiagonal or total $J_2$ is asserted.

## Proof of (1): use the support of the hinge before estimating the actual area/tilt difference

Choose fixed $T=\lceil K\log N\rceil$ sufficiently large in terms of $D$ and requested accuracy; the true positive-tail bound 907d3fe2 and actual primitive late bound remove dates $>T$ to arbitrary inverse power after all polynomial weights. For any fixed $D,K$, 806af14a §4 (7) (its hypothesis $d,t\le C_0\log(3N)$ has no limitation to .97L) gives
$$ |N(a_{N,d}(t)-G_{d,h}(t))|\le C e^{ad}N^{-1}(\log N)e^{-bt}+O(N^{-M}). $$
The actual area integral unsigned half-density majorant in the same equation gives $|NG_{d,h}(t)|\le C e^{ad}N e^{-bt}$. Multiply before summing only on $r+s\ge k=d+j$ where the genuine hinge is nonzero. The two mixed errors are bounded by $C e^{2ad} \log N\, e^{-b(r+s)}$ per pair, and the two-error term is smaller. Hence the total per slip is at most
$$ C e^{2ad}\log N\sum_{q\ge k}(q-k+1)(q+1)e^{-bq}\le C(1+k)e^{2ad-bk}\log N .\tag{3}$$
For each $q=r+s$, there are at most $q+1$ pairs; summation is a convergent geometric polynomial series. All arbitrary errors can be made $O(N^{-M'})$ because the absolute factors are bounded by fixed powers of $N$ in this logarithmic box. Crucially this is NOT the old full rectangle error $O(e^{2ad}/N)$, which does not suffice in the critical range. Since $2a-b=2\eta$, the canonical sum of (3) after $N^{-1}$ is $O((\log N)^C N^{-1+110\eta/H})=O(N^{-.99})$ for $D\le55$.

Now use the exact true area current $NG_{d,h}(t)=P_t-P_{t+1}$ of 4d36fddb §1, and 806af14a §5 (8), keeping all its boundary terms:
$$\sum_{r,s\ge0}(r+s-k+1)_+\Delta P_r\overline{\Delta P_s}
=\sum_{r,s\ge1:r+s=k}P_r\bar P_s+2\Re\left(\overline{P_0}\sum_{s\ge k}P_s\right),$$
since $k\ge1$. The actual early primitive estimate (6) of 806af14a gives $|P_0|\le C(1+d)^2e^{ad}N^{-.98}$. The actual late-or-trivial estimate in the same equation, using the bound $v\le Ne^{-bt}$ at all nonnegative $t$, gives $\sum_{s\ge k}|P_s|\le C e^{ad}N e^{-bk}$ (this remains valid as a loose upper bound even when $k<L$). Thus the boundary costs at most $C(1+d)^2 e^{2ad-bk}N^{.02}$ per slip; after canonical division by $N$ and the logarithmic slip sum, this is $O(N^{-.98+110\eta/H}(\log N)^C)=O(N^{-.97})$. This proves (1).

## Proof of (2): an enlarged actual null sector

For each true primitive, using the early bound even as a loose upper bound when $v<1$, 806af14a §5 gives
$$ |P_t|\le C(1+d)^2e^{ad} N^{-.98}\exp[.98(H+\eta)t].$$
Consequently the canonical antidiagonal sum up to $1.48L$, including at most logarithmically many dates per slip, is bounded by
$$ C(\log N)^C N^{-2.96}\exp[(2a+.98(H+\eta))(1.48 L+1)]
= C(\log N)^C N^{-2.96+1.98\cdot1.48(1+\eta/H)}.$$
The exponent is below $-.0295$; hence the claimed $-.02$ saving, together with (1). We did not independently require small boundary traces or average over a twist. The actual primitive antidiagonal may have order larger than $N$ for larger $d$; the signed amplitudes on that antidiagonal, not the area-versus-tilted approximation, are now the central problem.
