# An absolute first-arrival cone and sparse short flights in the full native zero-twist trace

**Object.** The unchanged physical map $U_N=e^{iN10^{-80}A_N}M_N$, raw modular midpoint, zero character. No pin average, no test perturbation, and no heated or independently marked map. We use its actual entry estimate $\max_{x,y}|(U_N^j)_{xy}|\le C^j/\sqrt N$ for $j\ge1$ (the physical fixed-power plane-comb estimate, as used in TRACE433 and TRACE824 §2). TRACE732 §2 already proved the scalar ordered first-return bound at a stationary position and pruned a fixed number of short, prescribed root gaps. TRACE823–824 pruned many simultaneous *two-shore site coincidences* by a different signed, clock-averaged argument. Neither of those assertions is being reproved as a new contact theorem here.

Our exact records specify the full list of returns to **arbitrary moving, spatially extended coordinate detectors**; calculate a matrix first-arrival amplitude inside each interval and only then take absolute values. All claims below are at *each fixed clock*, including Heisenberg clocks. They survive adversarial bounded weighting across complete records, but not unrestricted masks inside the individual first-arrival amplitudes.

## Uniform moving-detector theorem

Let $W$ be any finite unitary of dimension $D$ with $\max_{x,y}|(W^j)_{xy}|\le C_*^j/\sqrt D$ in its given basis, $C_*\ge2$. Consider a fixed positive clock $m$ and any finite partition of that basis into sets $S_i$ of size at most $d$. For each root cell $i$ independently prescribe any moving sequence of coordinate projectors $P_s=P_{i,s}$ for $0\le s\le m$, all of ranks at most $d$, with $P_0=P_m$ the projector onto $S_i$. No common intermediate partition, time homogeneity, or adjacency of the selected labels is required. Put
\[
 H=\sqrt D/d,\quad T=\lfloor\log H/(4\log(2C_*))\rfloor,\quad L=\log T/T.
\]
Take $T\to\infty$, and clocks $m\asymp N$ in the native applications. Weights and choices are deterministic or chosen after seeing $W$; all bounds are simultaneous over the stated choices. Define the *actual* first arrival between two detector times by
\[
 B_{s,t}=P_tW(I-P_{t-1})W\cdots(I-P_{s+1})WP_s,\quad 0\le s<t\le m.
\]
For $t=s+1$ this means $P_t W P_s$. For an entire time record $\pi=(0=s_0<s_1<\dots<s_k=m)$, let $E_i(\pi)=B_{s_{k-1},s_k}\cdots B_{s_0,s_1}$, $k=k(\pi)$; $h(\pi)=\#\{j:s_j-s_{j-1}\le T\}$. Rank marks of operator norm $\le1$ at the recorded arrivals can be interposed in any product for an upper bound; with no marks, expansion of $I=P_t+(I-P_t)$ at every interior date gives exactly
\[
 D^{-1}\operatorname{Tr}W^m=D^{-1}\sum_i\sum_{\pi}\operatorname{Tr} E_i(\pi).                 \tag{1}
\]
Let $M_i(\pi)=\prod_j\Vert B_{s_{j-1},s_j}\Vert$, so $|\operatorname{Tr}E_i|\le |S_i| M_i$. For every fixed $\epsilon>0$, all sufficiently large $T$ satisfy
\[
 \sum_{\pi:k(\pi)\ge (1+\epsilon)m/T}M_i(\pi)\le 2e^{-(\epsilon\log2)m/2},                 \tag{2}
\]
\[
 \sum_{\pi}M_i(\pi)\le 2e^{2mL},\qquad
 \sum_{\pi:h(\pi)\ge A mL/\log H} M_i(\pi)\le 2e^{-(A/4-2)mL},                             \tag{3}
\]
for any fixed $A>0$. Integer cutoffs are interpreted literally, so no rounding loss occurs. In particular with $A=40$ the discarded records have at most $2e^{-8mL}$ absolute mass, even at *all* multiplicities. With $C_*$ fixed and $H$ a positive power of $N$, the surviving records have at most $(1+\epsilon)m/T=O(N/\log N)$ arrivals and fewer than $40mL/\log H=O(N\log\log N/\log^2 N)$ flights of length at most $T$. The second condition is not a consequence of the first: it is subsampling of the short flights even below the total depth cone.

**Proof.** Write $A_{s,t}=P_t W^{t-s}P_s$. For $1\le t-s\le T$, the rectangular entry bound and the Hilbert–Schmidt estimate give $\Vert A_{s,t}\Vert\le d C_*^T/\sqrt D\le H^{-3/4}=:\eta$. Splitting at the *first* interior hit gives $B_{s,t}=A_{s,t}-\sum_{s<u<t}A_{u,t}B_{s,u}$, with the opposite order of matrix factors not interchangeable. Induction gives $\Vert B_{s,t}\Vert\le\eta(1+\eta)^{t-s-1}\le2\eta$ up to $T$, and contraction gives $\Vert B_{s,t}\Vert\le1$ at every length. Set $c_j=2\eta$ for $1\le j\le T$ and $c_j=1$ otherwise. Every word has weight at most $\prod c_{s_j-s_{j-1}}$, also with all the stated marks. For any $0<r<1$, $y\ge1$, the unrestricted positive generating sum at fixed depth $k$ is bounded coefficientwise after tilting by
\[
 \sum_{\pi:k(\pi)=k} r^m y^{h(\pi)} M_i(\pi)\le\Big(\sum_{j\ge1} c_j r^j y^{\mathbf1_{j\le T}}\Big)^k.                 \tag{4}
\]
At $r=1/2,y=1$ the parenthesis is at most $2\eta+2^{-T}\le 2\cdot2^{-T}$ eventually. Summing its powers starting at the first qualifying $k$ costs a factor at most 2. Thus the exponent of 2 in the estimate is $m-(T-1)(1+\epsilon)m/T\le-\epsilon m/2$ for large $T$. At $r=e^{-2L}$, $y=H^{1/4}$, the long part is $r^{T+1}/(1-r)=O(1/(T\log T))$ and the short part is at most $2T H^{-1/2}=o(1)$. Now the sum over all $k$ costs at most 2, and removing the tilt proves both inequalities (3). No combinatorial factor for the number of moving schedules is inserted: the upper envelope is valid for each and every schedule.

## Full physical scalar, temporal masks, and higher tensors

Apply (1) directly to the **native pair matrix** $W=U_N\otimes\overline{U_N}$: $D=N^2,C_*=C^2$, so $D^{-1}\operatorname{Tr} W^m=|\operatorname{Tr}U_N^m|^2/N^2$. The full $V_N$ thus has its canonical clocks and original normalization unchanged after both deletions, up to $O(N(e^{-c_\epsilon N}+e^{-cN\log T/T}))$. The estimates hold for arbitrary moving sets of $d=o(N)$ ordered position-pair labels as long as $T\to\infty$, including sparse moving subfamilies of spatial coincidences and displaced pairs. At the endpoint the cells partition the *entire* $N^2$-label space. The mass entering (1) was never a conditional subsystem. Absolute values may be taken per complete record, root cell and clock; arbitrary complex record multipliers of modulus at most one are allowed. The same holds for any bounded mask across $O(N)$ clocks in $[aN,bN]$, $0<a<b<\infty$. The bounds in (3) are independent of whether the native energy is bounded or diverges. For $r$ tensor factors, any choices $U$ or $\bar U$ give the same rule with $D=N^r,C_*=C^r$; no finite-Haar computation is used.

There is also a genuinely separate-shore version. Expand each of $N^{-1}\operatorname{Tr}U^m$ and its conjugate by its own independent moving detectors of ranks $d=o(\sqrt N)$, with the same bound on $T$ using $D=N,C_*=C$. On pairs of records delete any event where either record violates either bound. Its normalized absolute mass at this clock is at most
\[
  8 e^{2mL}\,[e^{-\epsilon(\log2)m/2}+e^{-8mL}],
\]
by (2),(3), rank summation $\sum_i|S_i|=N$, and the union bound. Distinct shores may now be coupled by *any* unit-modulus-bounded function of both complete records, their root labels, and the clock. For rank one this means an arbitrary pair of ordered lists of *actual physical first-return durations*, with the matrix amplitudes already summed over unrecorded interiors. This is not a claim about absolute raw microscopic path weights inside those intervals. In particular, uncontrolled one-flight duration $m$ survives. No common orbit or zero-cost W6 flight has been assumed or inferred.

## Sharpness and scope

The near-critical joint rank hypothesis cannot be extended to $d=N$ for this uniform *operator-record* bound, even for the actual native map. For $W=U_N\otimes\overline{U_N}$ take at every date the full coincidence projector onto the $N$ labels $(x,x)$. The exactly normalized identity vector $N^{-1/2}\sum_x e_x\otimes\bar e_x$ belongs to that projector and is fixed by $W$. Therefore the all-one-step record $(PWP)^m$ has operator norm one at every clock. The theorem covers $d=N/\omega(1)$ but fails at $d=N$ in the uniform operator form, not necessarily in a signed canonically normalized trace (one invariant direction is small). This is also why one cannot obtain a bound for unrestricted synchronized coincidences by a careless union over rank slices.

For a unitary cyclic shift of length $T+1$ monitored at a single basis site, all early returns through $T$ vanish, while at $m=q(T+1)$ there is exactly one nonzero record: all $q$ successive flights of length $T+1$, with amplitude one. Hence from short *free return* data through $T$ alone one cannot replace the slope 1 in (2) by any fixed smaller slope. This comparator is not claimed to satisfy the native full entry estimate or to refute a stronger map-specific cone at a longer admissible $T$. The geometric W6 labels and physical position return histories are different; this direct clearing of two entire sectors of the exact full trace does not calculate the remaining long-flight, low-density interference. In particular it proves neither $V_N\to8/3$ nor any infinite-tower failure of it.
