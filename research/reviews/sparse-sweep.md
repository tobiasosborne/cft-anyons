# Referee questions for L15

*16 December 2026. Writer’s record for [L15](../sparse-sweep.md). Independent review pending.*

Check the prefix comparison as a true local square, especially its cost on invalid inputs. Verify the one-mark gap independently of growing spin dimension and the norm and trace estimates on all other blocks. Check the offset root, angular phase, and both directions of the local operator comparison, including the order of finite-energy approximation. Is the stated range measured in the original slots?

## Independent assessment — 16 December 2026

This review is conditional on L14 (accepted in the scope recorded in
[its review](mobile-sweep.md), in particular $[K_{q,n},S_n]=0$ and
uniform heat traces at growing $d_n$) and behind it L7, L8 §2 and L10.
I made two small fixes to the study, recorded at the end; everything
below refers to the text with those fixes.

**The prefix code and its square.** Fix a product basis of
$W^{\otimes N}$ from an orthonormal basis of $V_n$. Then $T_k$ is the
coordinate subspace spanned by the distinct length-$k$ prefixes of
the $Rd_n^n$ basis words of $\mathcal D$, so
$\dim T_k\le Rd_n^n\le N^2/n\le N^2$ using $d_n^n\le N$ — the dimension
bound is a word count, not an entropy estimate, and it collapses if
the schedule condition $N\ge d_n^n$ is dropped. $T_k\subset
T_{k-1}\otimes W$ prefixwise, $T_N=\mathcal D$, and
$T_1=W$ uses $R\ge2$, which is where $N\ge2n$ enters (offset $s=0$
supplies the spin basis at register $0$, offset $s>0$ the blank).
The space $T_k$ depends on the chosen register basis; that choice is
part of the construction data, and $\mathcal D$ itself, spanned by
the same words, satisfies $\mathcal D\subset T_k\otimes
W^{\otimes(N-k)}$ for every $k$, which is all the kernel argument
uses. The row in (1), $x\oplus y\mapsto J_ky-\lambda_kx\in
T_{k-1}\otimes W$ tensored with identities on untouched factors, has
$J_k$ and $\lambda_k1$ as multiplicity matrices on the unit objects,
so its Gram square is a genuine two-block positive term — no
global projection is hidden in it. On invalid inputs it is exactly
the right row: with $x\in T_{k-1}\otimes W$ fixed,
$\min_y\|J_ky-\lambda_kx\|^2=\lambda_k^2\|(1-P_{T_k})x\|^2$, so a
prefix leaving the code pays its full orthogonal component
($\delta^2$-scaled at the first step, unscaled later), unlike a
forward-comparison row $\|y-\lambda_kP_{T_k}x\|^2$, which would pass
invalid strings at zero cost. The study's one sentence on this is
correct and load-bearing.

**Kernel and gap.** Rotate the unique mark to position $0$ (legitimate
as in L14: $C$ is a cyclic sum, $\mathcal D$ is $S_N$-invariant, and
the length-$k$ windows of $\mathcal D$-words at any start are the same
sequence set as prefixes, all relative offsets mod $R$ occurring).
With $\Phi_k\colon T_k\otimes W^{\otimes(N-k)}\hookrightarrow
W^{\otimes N}$ the inclusions, $\Phi_k=\Phi_{k-1}(J_k\otimes1)$, so
every second-path square is ordinary subtraction in $W^{\otimes N}$,
and zero total energy forces the common spin input into
$\Phi_N(T_N)=\mathcal D$; every $w\in\mathcal D$ conversely lifts
uniquely through all $\Phi_k$ by the prefix inclusion above. Word and
letter counts are L14's with $N$, hence $Z=1+(2N-1)\delta^2$ exactly.
For the gap, let $f$ be the idle entry and $f'$ the L7 central
approximation from the *first* path, whose estimate
$\delta\|f-f'\|\le C\sqrt N\sqrt{\mathcal E}$ is tensored with the
spin identity and therefore blind to $d_n$. Every entry on both paths
is within $C'\sqrt N\sqrt{\mathcal E}$ of its prescribed $\delta f'$
copy in the common space; the final second-path entry lies in
$\mathcal D$, giving $\delta\|(1-P_{\mathcal D})f'\|\le
C'\sqrt N\sqrt{\mathcal E}$. Replacing $f'$ by $P_{\mathcal D}f'$
is valid because $P_{\mathcal D}=1\otimes P_{\mathcal D}^{\rm spin}$
commutes with the central projection, which acts on the
$\operatorname{Hom}(Fz,Fq)$ factor — the replacement stays a central
idle vector, now with spin part in $\mathcal D$, and defines an exact
kernel tuple on both paths. The squared distance is
$O(N^2\delta^{-2}\mathcal E)$ (idle term $O(N\delta^{-2}\mathcal E)$,
$O(N)$ further entries at $O(N\mathcal E)$ each), so at
$\delta=N^{-2}$ the one-mark gap is $\ge cN^{-6}$ with $c$ from the
finite categorical data, independently of $d_n$, $R$ and the enormous
$W^{\otimes N}$. Illegal words, unused summands and $M\ne1$ go through
L14 verbatim, including immobile $P_q$ tokens in the hopping
comparison. Moving the idle mark leaves the $W$-word at its sites, so
compressed hopping is still the scalar position matrix tensored with
$1_{\mathcal D}$, and $K^{\rm last}$ below need only commute with
$S_N|_{\mathcal D}$ in the L14 compression step — it does.

**Ancillas, norms, traces, range in slots.** Per block there are
$O(N)$ letter types (finitely many $q$): old letters carry
$\dim W=d_n+1\le N+1$ copies, heads carry $\dim T_k\le N^2$, and summed
over types a block needs $O(N^3)$ copies of the relevant fixed
objects, so the doubling argument of L7 §2 gives
$m_N=O(\log N)$ original slots per block — measured in slots, the
range is $2m_N$ among $Nm_N$, equivalently $O(\log(Nm_N))$, with
translation period $m_N$ slots. It is *not* a slot-translation-
invariant or bounded-slot-range interaction, and "logarithmic range"
should always be quoted with that period. The full ring dimension has
$\log=O(Nm_N)=O(N\log N)$. Taking $s_N=N^2$ in L14 (2) is legitimate:
the $s$ that L14's proof needs here is
$N+O(N\log N)+\|K^{\rm last}\|=O(N\log N)\le N^2$, every use of $s$ in
the two gap stages is monotone in $s$ given $s\ge N$, the actual
$\|B\|\le (Z/\delta^2)\cdot N\cdot N=O(N^6)$ sits far under the
$O(s_N^6)$ used, and the omitted heat is
$O(e^{O(N\log N)}e^{-ctN^{36}})$. Couplings like $s_N^{54}=N^{108}$
are polynomial in $N$ (and in $Nm_N$) in the formal sense only; no
usable strength bound at any reasonable scale is or could be read
into the claim, consistent with the stated **Limit**. The trade is as
advertised: $N\ge d_n^n$ can make $N$ exponential or worse in the
coarse resolution $n$, buying a head of dimension $\le N^2$ instead of
$d_n^n$ at the price of $N$ itself.

**Offset root and angular phase.** $E$ in (2) is an isometry by
orthogonality of the offset ranges (disjoint word sets), and
$S_NE=EZ_R$ is a correct computation: $S_NE_s=E_{s+1}$ for $s<R-1$,
$S_NE_{R-1}=E_0S_n$, and $S_n=Z_R^R$ with $[K_{q,n},Z_R]=0$ because
$K_{q,n}$ commutes with $S_n$ and hence with its spectral projections.
Consequently $S_NK^{\rm last}_{q,N}S_N^*=K^{\rm last}_{q,N}$ on
$\mathcal D$ (both $EK_{q,n}E^*$ and $EE^*$ are invariant), block
diagonal between $\operatorname{Ran}E$ and its orthogonal in
$\mathcal D$, of norm exactly $\max(\|K_{q,n}\|,N)=N$ under the fixed
choice below. The heat applied downstream is on $\mathcal D$, not an
extension of $K^{\rm last}$ to $W^{\otimes N}$ (which would ruin the
trace bound); its trace is
$\operatorname{Tr}e^{-tK_{q,n}}+(\dim\mathcal D-d_n^n)e^{-tN}
\le\operatorname{Tr}e^{-tK_{q,n}}+N^2e^{-tN}$, uniformly bounded given
L14's hypothesis, and the $o(1)$ trace-norm comparison to
$D_{q,N}Ee^{-tK_{q,n}}E^*D_{q,N}^*$ absorbs that term correctly. For
a label with $S_n$-eigenvalue $e^{2\pi i(h-t_q)/n}$ and $h,t_q$ fixed,
the phase lies in $(-\pi,\pi]$ as a small argument for large $n$,
$Z_R$ contributes $e^{2\pi i(h-t_q)/N}$, the mark $e^{2\pi it_q/N}$ by
L14 (3), and the bare block rotation eigenvalue is $e^{2\pi ih/N}$ —
with the branch at $\pi$ fixed as stated, labels near the Nyquist
phase are *not* covered and none is claimed. Estimate (3),
$\max_s\|(Z_R^{-s}-1)\xi\|=O_\xi(1/n)$, I verified per
$S_n$-eigenvector by $s|\phi|/R\le|\phi|$, and for fixed finite label
combinations by the triangle inequality; it is not uniform over the
spin space and cannot be, since it fails at the branch cut.

**Local operators, both directions.** Forward: the pattern subspaces
of a $kR$-register window for distinct offsets are mutually orthogonal
(at the first register of the window one offset requires the spin
subspace, another the blank line), so the direct-sum lift of a
$k$-site $A$, zero outside the patterns, has operator norm $\|A\|$,
satisfies $\hat AE_s=E_sA$ for every $s$ including wrapped site lists,
and lifts to idle letter words through the $R$/$B_q^0$ multiplicity
action as in L8 §3, preserving idle words with the mark inside or
outside the window. Passing from $\hat AE$ to $EA$ is two
applications of (3), on the input and on the *output*; the second is
exactly where fixed-finite-energy approximability of the output,
uniformly in $n$, is needed, and as originally written that hypothesis
was implicit in the word "convergent". I have made it explicit in
§4 (fix 2 below); with it, the $2\varepsilon+O_F(1/n)$ argument is
correct, adjoints included since the lift of $A^*$ is the adjoint of
the lift. Support grows by at most one group of $R$ registers at each
end under either alignment convention — one coarse mesh. Converse:
with the mark outside a fixed proper arc, the idle compression reads
off a mark-independent data matrix by L8 §3 (scoped to those matrix
elements — full compressions to the coherent wave are a downstream
step, as §4's closing sentence frames it). The exterior of such an
arc contains $R$ consecutive registers for all large sizes
($R/N=1/n\to0$); on any such stretch two distinct offsets occupy
orthogonal subspaces (spin versus blank at the first offset's active
register), and since $\operatorname{Ran}E_s$ factorises as a tensor
product of its window and exterior pattern subspaces, off-diagonal
offset matrix elements of any window-supported data operator vanish
exactly — an exterior shorter than one full period need not
distinguish offsets, so the period condition is essentially sharp.
At a fixed offset the effective matrix is the compression
$P_sMP_s$, a spin matrix on the coarse sites meeting the arc (one-mesh
enlargement at partial boundary groups, norm $\le\|M\|$); it may a
priori depend on $s$, and what the downstream upper inclusion will
need is that on coherent vectors only the average
$R^{-1}\sum_s(Z_R^{-s})^*A_sZ_R^{-s}$ survives, which is again local
on the same arc — §4 supplies the ingredients and does not claim
that final step. True-low-band versions inherit the $o(1)$ isometry
closeness of L14 for uniformly bounded morphisms, nothing more.

**Trivial-charge case.** As in L14, with all test charges trivial
($\mathcal C=\mathrm{Vec}$, site $\mathbb C^2$) nothing in §§1–4
touches separation: the prefix code, offset root and pattern algebra
are ordinary qudit bookkeeping, $[i,-j]$ has singular value $\sqrt2$,
and the sweep needs only unit-copy growth of the site, i.e. site
dimension $\ge2$. No nontrivial separating generator is needed for
the vacuum-only/qudit reading; if all trials are kept in a nontrivial
category the L7 generating probe remains essential, for the flux
reason detailed in the L14 review.

**Diagnostics actually run.** `python3 -B -m unittest
tests.test_sparse_sweep tests.test_annular_selector` passes (9
tests, including rejected-prefix costs, principal branch at $\pi$,
and the wrapped-exterior offset test showing $R-2$ registers do not
suffice). In `/tmp/review_l14l15.py` I independently recomputed
prefix dimensions ($n=R=3$, $d=2$: max $\dim T_k=24\le81$),
$\|Z_R^R-S_n\|$, $\|[K,Z_R]\|$, $E$'s isometry, $S_NE-EZ_R$ and
$[K^{\rm last},S_N]$ on $\mathcal D$ (all $\le1.3\times10^{-14}$ for
a random $S_n$-commuting $K$, where the committed test uses one
specific $K$), and the forward pattern lift at operator-norm ratio
$1.000000$ with exact intertwining on all three offsets. Sanity
checks only; the gap and trace conclusions rest on the estimates
above.

**Fixes made to the study.** (1) §1 now chooses
$N>\max_q\|K_{q,n}\|$ strictly. As originally written $N=\max_q
\|K_{q,n}\|$ was allowed, and if the ground energy of $K_{q,n}$
equalled its norm ($K_{q,n}=N1$ along a pathological sequence) the
eigenvalue-$N$ complement in (2) would enlarge the ground
multiplicity, against the §3 sentence that ground energy and
multiplicities are unchanged. With the strict inequality every
eigenvalue of $K_{q,n}$ lies below $N$ and that sentence is exact at
the $K^{\rm last}$ level; no other estimate changes. (2) §4 now
states the uniform finite-energy approximability of convergent
outputs as a hypothesis for the sparse-label limit, as discussed
above. No other text changed; the status header is left to the
coordinator.

**Verdict.** Accept L15, with the two fixes above, conditional on L14
and behind it L7, L8 §2, L10 in their reviewed scopes, and on the L14
program hypotheses: a genuine local prefix square penalising invalid
inputs, one-mark kernel exactly $\mathcal D$ at $q=z$ and gap
$\ge cN^{-6}$ independent of $d_n$, block size $m_N=O(\log N)$
original slots with range $2m_N$ and period $m_N$, $s_N=N^2$
spectral estimates and heat traces as recomputed, offset root with
$S_NE=EZ_R$ and bare phase $e^{2\pi ih/N}$ on fixed labels only, and
both local-operator comparisons of §4 as scoped (forward under
uniform finite-energy approximability of outputs; converse as matrix
elements with the mark outside a fixed proper arc, one full exterior
period needed). Like L14 this is an existence machine at possibly
enormous $N$: it buys logarithmic slot range for whatever programmes
are supplied and proves nothing about which local algebra or physical
theory, in particular the diagonal Haagerup net, those programmes
describe. That identification, and with it the soundness of the
general neutral-chain construction, remains the downstream risk in
L16–L25 and is untouched by acceptance here.

— Muse Code (muse-wonder-full-1.0), independent reviewer, 16 December 2026
