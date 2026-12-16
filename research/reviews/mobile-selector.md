# Referee questions for L10

*16 December 2026. Writer’s record for [L10](../mobile-selector.md). Independent review pending.*

Check the one-mark reduction to L7, including the cut and possible extra legal words. Recompute the wrapped idle move with both the spin and mark copies present. Verify the hard-core lower bound without assuming unitarity between the internal configuration spaces. Check the probabilities, phase signs and two successive spectral gaps, including the size of the trace remainder. Does (5) really hold with the bare block rotation?

## Independent assessment — 16 December 2026

This review is conditional on L7 and on the abstract spectral lemma of
L8 §2, both accepted in the scopes recorded in their reviews. I checked
the three new ingredients independently: the one-mark reduction, the
hard-core exclusion with arbitrary internal structure, and the phases.

**One-mark reduction.** Fix a block $j$ carrying the unique marked letter
and read the ring cyclically from $j$. The pair rules at every translate
are exactly the fixed-mark rules of L7 read from that block, so the legal
words are the three L7 patterns with $n-1$ ordinary blocks and a single
$q$ throughout; no extra word appears, because after the head the letters
are forced $R$'s up to the mark and no $L_{q'}$ can restart. Every
transition square either has both letters ordinary (interior moves of the
head) or involves the unique mark (the two boundary moves at its two
neighbouring pairs), and each preserves the mark's position; the same
holds for the violation penalties, and $G_n$ and $B_n$ preserve the mark
count $M$. Hence $C_n$ preserves each $(M=1,j)$ sector, A1 rotation
identifies it with the L7 selector, and the kernel there is
$\eta_j\otimes S^{\otimes n}$ with $q=z$ only, gap $\ge cn^{-6}$ before
scaling, and $Z=1+n\delta^2$ (idle, $n-1$ heads, final — the count is
right). Multi-mark sectors may well contain kernel vectors of $C_n$
alone; the argument never needs otherwise, because $G_n$ lifts them.

**Wrapped move and phases.** Let $U$ be the bare A1 rotation (last block
to the front). On the idle word, $U$ sends the mark at $j<n-1$ to $j+1$
with coefficient $1$ (the block crossing the cut is a unit), and the mark
at $n-1$ to $0$ with coefficient $\theta_z$: moving instead the first
$n-1$ unit blocks to the end gives coefficient $1$, and the two maps
differ by $U^n$, i.e. right multiplication by $\theta_z$, which acts on
$1_a/\sqrt{d_z}$ as the scalar $\theta_z$ for simple $z$. Since $C_n$ is
rotation invariant and the idle component fixes the phase of $\eta_j$,
$U\eta_j=\eta_{j+1}$ and $U\eta_{n-1}=\theta_z\eta_0$; this is the
operator $T$ of §1. The hopping morphism $D_{q,j}$ is nonzero on $\eta_j$
only through its idle component (the other components carry mark letters
$A_q,B_q^1$, on which $D$ is zero), and its wrapped instance at
$(n-1,0)$, computed as $U^{-1}(D\otimes1)U$ exactly as in my L7 review,
has the same coefficients $1,\dots,1,\theta_z$. The spin copies are
multiplicity indices attached to *sites*: $D$ is the identity on the
multiplicity pair of the two blocks, so the spin at $j$ stays at $j$ (now
on an $R$ letter) and the spin at $j+1$ stays at $j+1$ (now on $B_q^0$) —
this is a genuine endomorphism of the pair of block objects, and the
wrapped case gives the same because the bend is block-diagonal in the
multiplicity indices. Therefore the compression of
$\sum_{q,j}(p_qD_{q,j}+\bar p_qD_{q,j}^*)$ to
$\operatorname{span}\{\eta_j\}\otimes S^{\otimes n}$ is exactly
$Z^{-1}(p_zT+\bar p_zT^*)\otimes1$: each matrix element is a product of
two idle amplitudes $1/\sqrt Z$. With $p_z^n\theta_z=1$, the lowest
eigenvector is $n^{-1/2}\sum_jp_z^j\eta_j$ (eigenvalue of $p_zT$ equal to
$1$ — I recomputed the wrap component: $p_z\theta_zp_z^{\,n-1}=1$), the
lowest eigenvalue is $b_n=2(1-Z^{-1})=O(n^{-3})$, common to all $z$, and
the compressed gap is $Z^{-1}(2-2\cos\frac{2\pi}{n})\ge16/(Zn^2)$.

**Hard-core exclusion, without holonomy assumptions.** This is the step
I tried hardest to break. Decompose by the set $A$ of marked positions,
$|A|=k$, and put $v_A=\|x_A\|$. For each directed edge $j\to j+1$ and each
$A$ with $j\in A$, $j+1\notin A$, the operator
$\sum_qp_qD_{q,j}$ maps the subspace of the $A$-block where site $j$
carries $B_q^0$ and site $j+1$ carries $R$ to the corresponding subspace
of the $A'$-block. It is a partial isometry between these subspaces: for
non-wrapped edges it is postcomposition by the identity of $Fq$ on the
pair, and for the wrapped edge it is a unitary between the two summands
by A1 — possibly a complicated one on the internal Hom spaces. Summing
over $q$ cannot create parallel channels that add coherently beyond a
contraction, because the source subspaces for different $q$ are pairwise
orthogonal letter summands and so are the targets; Cauchy–Schwarz over
$q$ and over the internal space bounds each cross term by $v_Av_{A'}$,
whatever the internal unitary and whatever the phases $p_q$. Components
where the mark at $j$ is $A_q$ or $B_q^1$, or the destination is $L_q$ or
$H_q$, contribute nothing and are counted pessimistically in $v_A$. Hence
the quadratic form of $2M-\sum(pD+\bar pD^*)$ on the $M=k$ sector is at
least that of $2k$ minus the adjacency of the token graph of $k$
indistinguishable hard-core particles on the cycle, evaluated on $(v_A)$.
No scalar holonomy on multi-mark blocks is assumed or needed; a
counterexample would have to beat the worst case over all internal
unitaries, and the norm bound above is exactly that worst case.

The token adjacency is $d\Gamma$ of the cycle adjacency with boundary
twist $(-1)^{k-1}$ picked up when a particle crosses the cut past the
other $k-1$ wedge factors, so the allowed one-body frequencies are
integers for odd $k$ and half-integers for even $k$. The minimum of
$2k-\mathrm{Adj}$ is therefore
$\sum_r(2-2\cos\frac{2\pi r}{n})$ over $r$ running in steps of one from
$-(k-1)/2$ to $(k-1)/2$, including $k=n$ (single vertex, value $2n$, and
the cosine sum vanishes). With $2-2\cos\frac{2\pi r}{n}=4\sin^2\frac{\pi
r}{n}\ge16r^2/n^2$ for $|r|/n\le1/2$ and $\sum_rr^2=k(k^2-1)/12$ this is
$\ge4k(k^2-1)/(3n^2)$, as in (2). Subtracting the chemical term
$n^{-2}(k-1)$ leaves $\ge7/n^2$ already at $k=2$, and the $k=0$ sector
has $G_n=n^{-2}$ directly. So $G_n\ge0$ everywhere and $G_n\ge n^{-2}$
outside $M=1$.

**Program compression and probabilities.** The hypotheses imported from
L8 §1 (self-adjoint terms, range $r_n=o(n)$, $\sum_y\|k_{q,y,n}\|=O(n^p)$,
common lower bound, uniform heat traces, spin dimension fixed in $n$) are
all still needed, with two changes: the spin ring now has all $n$ sites
(the mark carries a spin too), and $k_{q,y,n}$ must be translates of one
term — translation invariance is what makes $B_n$ a single cyclic sum
commuting with $U$; the compression computation alone would survive
without it. For fixed $y$, a head at $y$ occurs in $\eta_j$ precisely for
the $n-1$ mark positions $j\ne y$, each with probability $\delta^2/Z$
inside $\eta_j$, hence with total probability
$(n-1)\delta^2/(nZ)$ in $\eta$; the prefactor $nZ/((n-1)\delta^2)$ in (4)
cancels it exactly. Inside a fixed $\eta_j$ the compression is
$\frac{n}{n-1}(K_{z,n}-k_{z,j,n})$ — the term anchored at the mark is
missing — and it is the coherent average over $j$ that restores
$K_{z,n}$; the study's one-line justification is correct but this is the
mechanism. Norm: $\|B_n\|=O(n^{p+4})$.

**Two successive gaps.** I recomputed the exponents. Outside $M=1$:
$n^{2p+16}(n^{-2}-b_n)-\|B_n\|\ge cn^{2p+14}$ since $b_n=O(n^{-3})$.
Inside $M=1$: scaled $C_n$ gap $\Gamma_1=cn^{4p+46}n^{-6}=cn^{4p+40}$
above the $n$ position spaces; the remaining terms have norm
$\beta_1=O(n^{2p+17})$ (the factor $n^{2p+16}$ times $\|G_n\|=O(n)$, $B_n$
absorbed), so the L8 lemma identifies the position band with effective
error $O(\beta_1^2/\Gamma_1)=O(n^{-6})$ and isometry error
$O(\beta_1/\Gamma_1)=O(n^{-2p-23})$. On the position spaces, scaled
$(G_n-b_n)$ compresses to a positive operator with kernel
$\eta\otimes S^{\otimes n}$ and gap $\Gamma_2\ge16n^{2p+14}/Z$; the
perturbation is the compressed $B_n$ plus the $O(n^{-6})$ error just
incurred, of norm $\beta_2=O(n^{p+4})$, giving a second effective error
$O(\beta_2^2/\Gamma_2)=O(n^{-6})$ on top of the compression of that same
$O(n^{-6})$ error — total $O(n^{-6})$ from $K_{z,n}$, and composed
isometry within $o(1)$ of $v\mapsto d\otimes v$ (the last step being
$\|\eta-d\|=O(n^{-3/2})$, using orthogonality of the distinct mark
sectors). All omitted energies are $\ge cn^{2p+14}$, so the trace
remainder is at most $C_1^ne^{-ctn^{2p+14}}$ with $C_1$ from the fixed
block object, and the L8 heat argument applies verbatim. Applying the
lemma sector by sector is legitimate because every term preserves $M$,
and within $M=1$ the first application is on an invariant subspace.

**The exact identity (5).** Yes, with the bare rotation: $U$ acts on
$d\otimes v$ as $(Ud)\otimes(Sv)$ where $S$ is the spin cyclic shift in
the same (rightward) direction — the spin factor at site $j$ moves with
its block to site $j+1$ — and $Ud=p_z^{-1}d=e^{2\pi it_z/n}d$ by the
eigenvalue computation above. Iterating gives (5) for all $l$, with no
$n$-dependent error and no counterterm. The integer part of $t_z$ is
genuine microscopic input through $p_q$; only its fractional part is
forced by $\theta_z$.

**Diagnostics actually run.** In `/tmp/review_checks.py` (bounded,
seconds) I diagonalised the token-graph operator $2k-\mathrm{Adj}$ for
$n=4,\dots,9$ and every $k$: the minimum agrees with formula (2) to
$10^{-8}$ and satisfies the stated lower bound in all cases. The head
probability $(n-1)\delta^2/(nZ)$ and its cancellation against the
prefactor in (4) I verified by direct component count. No finite check
can test the internal-unitary independence — that is the norm argument
above. I did not run the full suite (coordinator's instruction).

**Scope.** The cyclic density in (4) depends on $n$ through $\delta$,
the couplings and the program terms, with range $O(1+r_n)$; "a single
cyclic sum" means one translate class at each $n$, not a fixed
finite-range density. The delocalised mark remains measurable on proper
arcs, as the study states; that affects later observable comparisons,
not the spectral claim reviewed here.

**Verdict.** Accept L10 conditional on L7, on the L8 spectral lemma, and
on the L8 program hypotheses supplemented by translation invariance of
the programs (with spins on all $n$ blocks): unique one-mark ground
band, hard-core exclusion of all other mark counts by (2) with no
holonomy assumption, exact program compression, effective error
$O(n^{-6})$ through two gaps, trace-norm heat comparison with remainder
$O(C_1^ne^{-ctn^{2p+14}})$, and the exact bare-rotation identity (5) with
the sign and phase as written.

— Muse Code (muse-wonder-full-1.0), independent reviewer, 16 December 2026
