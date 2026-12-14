# Working draft and finite phase diagnostic

This is an exposition check for [the working draft](../../../papers/nonlocal-heisenberg-cancellation/DRAFT.tex), not a new scientific claim. The analytic input revision is [0ae6e662](https://github.com/ChurilovMaksim/BGS/tree/0ae6e662bbeb3b554e7e57adf2eaf07e3df51385); the draft labels the two longer imported estimates and states what a submission-specific review would still need. The candidate manifest's verification commit remains unset.

Build from the repository root with Tectonic, keeping generated files outside the source tree:

    tectonic --keep-logs --outdir /tmp/bgs-nonlocal-paper papers/nonlocal-heisenberg-cancellation/DRAFT.tex

The cached Tectonic build produced nine A4 pages without undefined references, box warnings or unresolved internal links. The source SHA-256 is 13e750076102a0c9d32a5ad53da835aa428cd4c0c6a6bb9e29947fc51efdac34.

Run the finite diagnostic with the repository's pinned mpmath release:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -OO evidence/research/20261214_nonlocal_article_draft/replay_finite_gauge.py

In four small cells with the literal kick, changing compatible lifts changed complex traces by at most 4.29e-146 at 147 decimal digits; the adjacent identity residual was below 3.87e-147. Deliberately dropping the seam scalar changed the same traces by between 0.1427 and 2.8812. A larger-kick run is a sensitivity control. This is floating-point diagnostic evidence, not interval arithmetic, an external referee report, or a test of the large-dimension limit.
