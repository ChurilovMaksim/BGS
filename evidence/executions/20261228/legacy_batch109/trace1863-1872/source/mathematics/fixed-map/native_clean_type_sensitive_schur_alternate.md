# Independent type-sensitive clean Schur check at p=20

**Companion to BGS-TRACE-1871.** Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


This is an alternate exact constant path for the stronger physical clean norm, intended as a proof audit/companion rather than another registered theorem. It uses the same fixed $\tau=10^{-80}$, clean aperture and exact zero-deck sine Dyson expansion as `native_clean_seven_power_contraction.md`. We prove $\|Q_{20}TQ_{20}^{-1}\|\le 1/(3\cdot10^{11})$, with condition number $(8R)^{40}$, at any actual no-alias aperture with total-cutoff norm error $\delta_N\le.01$. The concurrent stronger constant by pinned uses a different relative moment and sharper estimates; neither requires a change to the physical coupling.

For $p=20$ replace $Q_7$ by $Q_p$. The admitted block geometric Schur sum is $s_p+c_p$ as in the earlier source, where $s_p=2^{-2p}+2^{-3p}+2^{-4p}$ and $c_p=2^{-2p}/(1-2^{-p})$. The far blocks satisfy $x=|u|_*>r/20$ and $x>r'/121$, and for any nonzero integral total jump $x\ge1/\sqrt2>.7$.

The key improvement is to distinguish the type of the transition. Write $w(l)=Q_p(l)^{1/p}$, so stable values are $2^{k+1}$ and unstable values $2^{-(k+1)}$; $4r<2^{k+1}\le8r$. On stable-to-stable transitions the base ratio is $\le2r'/r\le12+8x$, using $r'\le6r+x$ and $r>1/4$. On unstable-to-unstable transitions it is $\le2r/r'\le12+48x$ using $r\le6(r'+x)$, $r'>1/4$. Since $x>.7$ each of these is $<66x$. On stable-to-unstable transitions the ratio is at most 1. On unstable-to-stable transitions the unstable coordinate of $l$ and stable coordinate of $l'$ are dominant, so
\[
 x=|l'-Al|_*\ge(\lambda r-|l'_u|)+(r'-\lambda^{-1}|l_s|)\ge (\lambda-\lambda^{-1})r>5r,
 \quad r'\le\lambda^{-1}r+x<1.04x.
\]
The first bound uses $|l'_u|\le r'$ and the triangle inequality even if one of the displayed lower terms is negative. Thus $64rr'<14x^2$. The full far weighted ratio in each of the four cases is respectively bounded by $(66x)^p,(66x)^p,1,(14x^2)^p$.

Use the stronger exact relative jump moment $e^{4x}$. The actual symbol support and relative sine bound give generator weighted norm at most $176e^{36}|l|_*<D|l|_*$, $D=2\cdot10^{18}$, since $176(11/4)^{36}<D$. The same rising-factorial Dyson calculation as (2) in the earlier source gives weighted nonzero jump row and column sums at most $2D\tau |l|_* e^{2D\tau |l|_*}$. For a cat-step column use $|Al|_*\le12r$, and for a reversed-kick row use $|l'|_*\le2r'$. Divide the relative exponential charge into $e^{19x/5}$ for the power ratio and $e^{x/5}$ for the far distance. Since $8/3<e$, the exact sup of $x^k e^{-19x/5}$ is bounded by $(15k/152)^k$. Therefore in all cases the ratio times $e^{-19x/5}$ is bounded by
\[
 M_p=(66\cdot15p/152)^p+[14(15p/76)^2]^p+1.
\]
The leftover $e^{-x/5}$ gives e-fold column decay $e^{-r/100}$ and row decay $e^{-r'/605}$. Absorb the exponentially tiny relative-Dyson corrections to obtain $e^{-r/101}$ and $e^{-r'/606}$. Since $\sup_{r\ge0}r e^{-r/d}=d/e<3d/8$, the far column and row bounds are the **equal** exact numbers
\[
 B_c=24D\tau\cdot38M_p,\qquad B_r=4D\tau\cdot228M_p.
\]
For $p=20$ they are $<11/10^{13}$ (about $1.0861916944\cdot10^{-12}$) while the admitted block sum is $<182/10^{14}$. Thus the complete norm is bounded by
\[
 (101/100)(s_{20}+c_{20})+B_c<1/(3\cdot10^{11}),
\]
exactly checked by the accompanying rational Lean and Python files. The condition number is $(8R)^{40}$.

The same common-cut Parseval argument in the clustered-carry source applies with this norm. When the independently verified entropy $\log|\mathcal S|\le K\log\lambda+o(m)$ and rectangular cutoff are inserted, the rooted preprefix allowed active fraction is any fixed $\epsilon<\log(3\cdot10^{11})/(\log(3\cdot10^{11})+\log\lambda)$, subject to the stated fixed cutoff entropy budget; this is approximately 93.7%. In particular 93% through $3N$ is well within both margins. This is still a clustered sector, not coverage of an arbitrary distributed dense carry word. The primitive-root exclusion budget remains independent. The finite Python test checks exact surd type classification and inequalities including reverse crossings, separate from rational constant evaluation. Neither those tests nor the finite Lean statements certify the analytic Fourier or phase argument.
