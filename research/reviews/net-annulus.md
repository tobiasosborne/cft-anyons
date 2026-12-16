# Referee questions for L17

*16 December 2026. Writer’s record for [L17](../net-annulus.md). Independent review pending.*

Check the dependence on continuum data and the schedule in the original slot count. Audit both operator inclusions. In particular try to distinguish the sector by a sequence with unobserved ancillary correlations. Check the tested bra after dropping the roots, the dependence of the matrix on the offset, the cut changes and the normality argument. Check the exact turn and multiplicities and the difference between label convergence and a full Hilbert-space inductive tower.

## Independent assessment — 16 December 2026

This review is conditional on L16 (accepted in the scope recorded in
[its review](net-matrices.md)), on reviewed L14–L15 in their recorded
scopes — in particular L15 §1 with the *strict* inequality
$N>\max_q\|K_{q,n}\|$ and L15 §4 with uniform finite-energy
approximability of outputs — and behind them on A1, A2, L7, L8 §§2–3 and
L10 as reviewed. I made no edit to the study. I tried first to falsify
§2 (1), the whole-space trace-norm heat identity; the attempt is
recorded before the verdict it survived.

**Exact input (§1).** The theorem needs, and states: a site $Y$ with
vacancy, generating $\mathcal C$ by tensor powers, with two unit copies
in some power — hence $2^m$ copies in the $m$-fold tensor of that power,
which is the arbitrarily-many-copies input of L14, with block cost still
$O(\log N)$ slots; the universal all-simples site works in a *nontrivial*
category exactly as argued (pairs $(1,1)$ and $(a,a^\vee)$), and the
nontriviality qualifier is essential. Probe $c=Y$ is then the L7 input,
taken as reviewed. On the continuum side: the L16 §1 net with *all*
inequivalent irreducible sectors listed, and a unitary braided
identification $\mathrm{DHR}(\mathcal A)\simeq Z(\mathcal C)$ matching
twists, so the finite trial list of L14 is exhausted by
$q=X^\vee$, $\theta_{X^\vee}=\theta_X$ (true in any ribbon category,
the twist of a dual being the same scalar), with one common lift $t_X$
used in L16 (2)–(3), in the selector, and in the mark. Finiteness of the
sector list is therefore part of the hypothesis via the finite centre;
an unlisted trial with no assigned program is excluded by §1, not
handled. Every finite choice — split factors, approximants, localisers,
energies — is made from the supplied net. §4's circularity warning is
accurate and must travel with any citation: L17 cannot prove existence
of its input net, in particular not of a Haagerup net.

**Schedule and norms.** With $\Delta_n=\dim V_n^{\otimes n}$,
$\|K_{X,n}\|=(n+\log\Delta_n)^2$ and $d_n^n=\Delta_n$; L15 §1 requires
$N=nR\ge\max(2n,\Delta_n)$ and $N>\|K_{X,n}\|$ strictly, and §1's
"choose $N=nR$ as in L15 §1" imports both. I stress the strictness
because §2's multiplicity sentences need it: under it,
$K^{\rm last}_{q,N}=EK_{q,n}E^*+N(1_{\mathcal D}-EE^*)$ has every
$K_{q,n}$-eigenvalue strictly below the complement eigenvalue $N$, norm
exactly $N$, commutes with $S_N|_{\mathcal D}$, and has heat trace
$\operatorname{Tr}e^{-bK_{q,n}}+O(N^2e^{-bN})$, uniformly bounded by
L16 §6. The choice is always possible after $V_n$ is fixed, at the
advertised price: total slots $Nm_N$ with $m_N=O(\log N)$, interaction
range $2m_N$ original slots with period $m_N$, polynomial-in-$N$
couplings through $s_N=N^2$ in L14 (2), and $N$ at least exponential in
the coarse data. "Logarithmic range" is true only with that period and
schedule attached.

**Falsification attempt on (1) — every complement tail.** Write (1) as a
comparison on the *entire* finite puncture space $K_{X,N}$ and hunt for
a low-energy vector outside $\operatorname{Ran}\Lambda_{X,n}$,
$\Lambda=D^{\rm idle}ET$. The orthogonal complement decomposes, through
the construction, into: (i) mark counts $\ne1$, illegal words and unused
block summands; (ii) one-mark selector excitations, including trial
labels $q'\ne X^\vee$ and incoherent mark-position combinations;
(iii) offset complement $\mathcal D\ominus\operatorname{Ran}E$,
including offset-phase combinations orthogonal to the coherent root sum;
(iv) spin complement $\operatorname{Ran}(1-TT^*)$ — wrong flag counts,
wrong sector slots, free multiplicity patterns; (v) the continuum tail
$(1-P_{X,n})H_X$, which is absent from both sides. Each is penalised
with trace to spare: (i)–(ii) sit above $\gtrsim s_N^{18}=N^{36}$ after
the two reviewed L14 stages, against
$\log\dim K_{X,N}=O(N\log N)$, contributing
$O(e^{O(N\log N)}e^{-cbN^{36}})$; trial separation in (ii) is the L7
generating-probe step at the *actual* puncture, with the matched trial
the only kernel line. (iii) has energy exactly $N$ and trace at most
$N^2e^{-bN}$. (iv) has energy $(n+\log\Delta_n)^2$ and trace
$\exp(\log\Delta_n-b(n+\log\Delta_n)^2)\to0$; the flag multiplicity is
not a free copy — $\dim\operatorname{Ran}T=\operatorname{rank}P_{X,n}$ —
so no mark, offset, flag or unused-sector copy survives at bounded
energy, as §2 claims. On $\operatorname{Ran}\Lambda$ the comparison is
exact before the L14 perturbation: $K_{X,n}$ is block-diagonal for
$\operatorname{Ran}T\oplus\ker T^*$ with $T^*e^{-bK}T=P e^{-bD_X}P$,
$K^{\rm last}E=EK$, and L14 §3 with the L15 §2 prefix kernel gives
$\|e^{-bH_{X,N}}-D e^{-bK^{\rm last}}D^*\|_1\to0$; the $E(1-TT^*)E^*$
piece has trace equal to the L16 complement trace since $E^*E=1$, and
$\operatorname{Tr}(Pe^{-bD_X})\uparrow\operatorname{Tr}e^{-bD_X}$ closes
(v). Embedding choices do not open a loophole: the register basis behind
$T_k$, the intertwiner behind $E_{X,0}$ (unique up to a multiplicity
unitary commuting with all $W$-operators), the localisers, and the block
embeddings all enter the *definition* of $K_{X,n}$ and $\Lambda$
together, and (1) is proved for the resulting pair for every such
choice. I found no tail, at any $b>0$, that the stated penalties miss.
One caveat on a neighbouring sentence: eigenvalue convergence with
multiplicity in a fixed window does *not* follow from (1) alone in the
abstract; it follows here because the same L14 gaps push every
complement eigenvalue to infinity. The study's sentence is true in the
construction, with that justification.

**Vacuum minimum, subtraction, real time, rotations (§2).** The claim
that the vacuum minimum tends to $0$ and ground vectors converge up to
phase uses more than $D_0\ge0$ plus trace-class: it uses
$\operatorname{spec}D_0\subset\mathbb Z_{\ge0}$ with simple eigenvalue
$0$ on the rotation-invariant vacuum, i.e. the conformal-net input
behind L16 §1, giving $e^{-bD_0}$ an isolated simple top eigenvalue $1$.
Under that input, trace-norm (hence operator-norm) convergence gives
both conclusions, and subtracting the common finite minimum
$c_N\to0$ multiplies heats by $e^{bc_N}\to1$, preserving (1) with the
same limit. Readers quoting §2 for an abstract $D\ge0$ must add
"simple isolated $0$" by hand. Real-time intertwining on
$\operatorname{Ran}\Lambda$, locally uniformly, is the reviewed L14
comparison composed with the exact relations $e^{iuK}T=Te^{iuD_X}P$ and
$K^{\rm last}E=EK$; no trace-norm claim at real time is made or true.
For rotations: a fixed $D_X$-eigenvector of energy $h$ has
$S_n$-eigenvalue $e^{2\pi i(h-t_X)/n}$ by L16 (3); for
$n>2|h-t_X|$ its argument lies in the principal branch, $Z_R$
contributes $e^{2\pi i(h-t_X)/N}$, the mark $e^{2\pi it_X/N}$ by L14 (3)
with the *same* lift at $q=X^\vee$, and the bare block rotation
eigenvalue is exactly $e^{2\pi ih/N}$. Density of finite-energy vectors
plus uniform boundedness gives strong label convergence of $U_N^{l_N}$
for $l_N/N$ tending to a lifted angle, and the exact full turn
$U_N^N=\theta_X$ on the whole puncture is annular geometry (A2),
consistent on $\operatorname{Ran}\Lambda$ since $e^{2\pi ih}=\theta_X$.
Labels near the Nyquist phase at small $n$ are not covered and none is
claimed. This is label convergence through the varying maps $\Lambda$;
there is no fixed Hilbert-space inductive tower in L17, and §4 does not
pretend otherwise — that is L22–L25's separate construction.

**Lower inclusion (§3).** The chain L16 spin matrix $\to$ L15 §4 offset
patterns $\to$ identity on idle letters is exact on
$\operatorname{Ran}D$ (same spin action on marked $B^0$ and unmarked
letters, mark object unchanged, cut changes acting only on categorical
factors), with support enlarged by at most one coarse mesh. The only
analytic step is removing the roots $Z_R^{-s}$: for fixed $\xi$,
$\max_s\|(Z_R^{-s}-1)T\xi\|\to0$ holds first on finite-energy $\xi$ by
L15 (3) and then for all $\xi$ by density with $\|Z_R^{-s}-1\|\le2$, and
for outputs it holds because $T(b_X\xi)$ is approximated uniformly in $n$
by $T\eta_0$ with $\eta_0$ a fixed finite-energy vector — so L15 §4's
explicit output clause is *satisfied*, not merely assumed. Adjoints
likewise. Inner continuity then gives the inclusion on the whole arc.

**Upper inclusion (§3) — roots, offsets, cuts, ancillas.** Let $a_N$ be
uniformly bounded, supported eventually in a fixed compact subarc, and
satisfy L16 (1) through $\Lambda$ with limits $(a_X)$. Dropping the
roots replaces $\Lambda\xi$ by $\Lambda'\xi$ at cost $o_\xi(1)$ on both
$\xi$ and $a_X\xi$, $\Lambda'$ still a partial isometry with
$\Lambda'^*\Lambda'=P$, so convergence through $\Lambda'$ follows by the
triangle inequality. In $\Lambda'$ the (mark, offset, flag) components
are mutually orthogonal with equal weights — marks by letter position,
offsets by blank/active pattern, flags by slot — so retaining marks in
a fixed exterior arc $J\Subset I'$ and flag cells whose whole $R$-group
lies in $J$, and rescaling by the reciprocal fraction product (both
fractions $\to|J|>0$), gives a uniformly bounded test bra whose pairing
with every unacted label is *exactly* $\langle P\zeta,P\eta\rangle$;
with the $o(1)$ root error restored, the tested element still tends to
$\langle\zeta,a_X\xi\rangle$. In a nonzero tested element the ket must
share the bra's exterior mark (marked vs unmarked letter at that block,
$a_N$ being the identity there), its offset (any full $R$-group in $J$
separates patterns, and $J$ contains such groups since a group has
angular width $1/n$), and its exterior flag with multiplicity factor
(slot subspaces at the active register). Compressing at the common mark
by L8 §3, then to the common offset, then to empty window flags, yields
per offset $s$ one $W$-matrix *independent of both exterior positions
and of $X$* — dependence on $s$ is genuine a priori and is correctly
removed by averaging: the tested element is exactly
$\langle P\zeta,\pi_X(\bar f_n)P\xi\rangle$ with
$\bar f_n=R^{-1}\sum_s f_n^{(s)}$ in the window algebra, hence in
$\mathcal A(I)$ for large $n$ under the compact-subarc support
hypothesis (no outer-regularity step is needed in L17's formulation,
unlike L16 §5's enlargements), and $\|\bar f_n\|\le\|a_N\|$. Wrapped
arcs change nothing: place the A1 cut in $J$, after which identical
mark positions carry cancelling phases, as do the flag phases
$e^{2\pi ift_X/n}$ on the diagonal. Weak convergence
$\bar f_n\to a_0$ and $a_X=\pi_X(a_0)$ follow as in L16 §5 (bounded
sequence, local normality), and the diagonal image is already a von
Neumann algebra, so weak closure adds nothing. Sector-distinguishing
ancilla tricks fail for the recorded reason: an offset-sign or
flag-detector operator has at best a weak averaged limit and an $O(1)$
strong residual on coherent labels (for the offset flip, distance
squared $2$ from *every* coherent vector), so it never satisfies the
hypothesis L16 (1) through $\Lambda$; anything that does satisfy it is
read off by the exterior test as a single $\bar f_n$. Leakage off the
idle code is likewise controlled because (1) compares full output
vectors in $K_{X,N}$.

**§4 products and limits.** Trace-norm convergence of products
containing at least one fixed positive-time heat is the standard
finite-rank approximation: replace the heat by (1), approximate
$e^{-bD_X}$ in trace norm by finite-rank operators, and use norm
convergence of bounded factors on the finitely many vectors involved,
adjoints included; real times and rotations may be inserted only in the
strong-on-labels sense. Extension from simples to a general outgoing
object by decomposition, and precomposition by dual arrows via L9 §4, is
finite linear algebra over A1 functoriality; I did not audit L9 and
record that clause as conditional on it. The recovered chiral net,
sectors and braiding are exactly the supplied ones; nothing about a
fusion category is inferred from spectra.

**Separate verdict: one neutral qudit ring, both momentum signs.** Take
$\mathcal C=\mathrm{Vec}$, site $\mathbb C^d$, $d\ge2$, with a chosen
vacancy vector ($Y=d\cdot1$; $d=1$ fails unit-copy growth and is
excluded), a single Hilbert space $\mathcal H$ carrying one vacuum
representation of a time-zero net $B$, energy $H\ge0$ and momentum $P$
with $[H,P]=0$, $e^{2\pi iP}=1$, $|P|\le H$,
$\operatorname{Tr}e^{-bH}<\infty$, $H\Omega=0$ simple and isolated — the
setting of L23–L25 as used for the diagonal theory in L32. Then the
whole L16–L17 argument specialises with *no* separation, centre or dual
puncture: the trial list is $\{1\}$, $t=0$, $\theta=1$, the annular
space is an ordinary tensor ring, and the reviewed trivial-category
cases of L14–L15 apply verbatim (probe $c=1$, singular value $\sqrt2$).
Cutoffs must be whole-$H$-grade projections in place of $1_{[0,n]}(D)$,
rotations are $e^{2\pi iuP}$, and L16 §6's matrix built from $H$ still
commutes with the shift precisely because $[H,P]=0$. With strict
$N>\|K_n\|$ and $N\ge d_n^n$, (1) holds on the entire finite ring for
$e^{-bH}$: complements (i)–(iv) above collapse to mark/selector,
offset ($N^2e^{-bN}$) and spin-penalty tails, all vanishing as computed.
Rotations extend to negative momenta, but the statement must be *reworded*
on import: on a fixed joint eigenvector of momentum $p\in\mathbb Z$ the
bare block rotation eigenvalue is $e^{2\pi ip/N}$ once $n>2|p|$, by the
same principal-branch computation with $\max_s\|(Z_R^{-s}-1)\xi\|
\le2\pi|p|/n$ for $p$ of either sign; L17 §2's letter, which identifies
momentum with chiral energy $h\ge0$, does not literally cover $p<0$.
Both operator inclusions give exactly $B(I)$ in its identity
representation — charged transitions of the diagonal theory are
internal operators of $B(I)$ on the one space $\mathcal H$, and fixed
products converge with no intermediate heat by L16 (1)'s triangle
inequality, with no loss under the physical projection because that
projection is onto all of $\mathcal H$. What remains external in this
verdict is $B$'s own split property, strong additivity, inner
continuity and type-III structure (L32 §1 via L31, not L17), and, for
L25, the L22–L24 tower inputs. Subject to those, L17 supplies exactly
what L25 §4 consumes: heat of the *actual* Hamiltonian at observation
size $l$, $\|e^{-tH_{l}}-\Lambda_le^{-tH}\Lambda_l^*\|_1\to0$ for each
fixed $t>0$ — not the inductive image of an old heat, whose vanishing
on the physical space L25 itself records.

**Does L23 need any unverified part of L16?** Directly, no. L23 §2
re-proves both spin-ring inclusions from its Gram identity (1) with no
charge localisers — the exterior-flag *idea* is L16 §5's, the proof is
its own — and L23 §3's appeal to L17 is sound once L17 is read as using
only program-level properties of its $T$-based matrices (partial-isometry
labels with $P\uparrow1$, shift intertwining, cyclic $K$ with uniform
heat and vanishing complement, spin-ring lower and upper inclusions),
all of which L23's purified programs supply; my audit of §§2–3 confirms
no other L16-specific construction is invoked. Transitive dependence is
different and should be stated plainly: L23 rests on L22, whose
existence step cites L16 §2 on the direct sum of sectors. That is the
*only* part of L16 in L23's ancestry, it is verified in the companion
review (including the direct-sum variant), and in the stripped diagonal
setting it must be underwritten by $B$'s split/strong-additivity input
rather than by chiral hypotheses. With those qualifications, L23–L25
and L32 do not inherit any still-unverified L16 claim through L17.

**Conditional, open, errors, biggest test.** Conditional on: L16 in its
reviewed scope; L14–L15 as reviewed, including strict $N$ and the
output-approximability clause (satisfied here as shown); A1, A2, L7,
L8, L10 as reviewed; L9 §4 for the general-object clause only; W54 only
for the words "energy labels", the operative sense being L16 (1); and
the §1 continuum identification, including the supplied net itself.
Open: all rates and finite specifiability (L18–L22), coherent refinement
across sizes (absent here by design), and existence of any input net
from categorical data — for the Haagerup programme this remains the
external continuum input of HJ4, untouched by acceptance here.
Factual errors: none found; the two places a citer must not over-read
are the tacit simple-isolated vacuum $0$ in §2 and the chiral
identification of momentum with energy in §2's rotation sentence, both
recorded above with their exact repairs of statement, neither requiring
a change to the proof. Biggest unresolved test: exhibit the hypotheses
concretely at the sparse sizes demanded here ($N\ge\Delta_n$) for any
nontrivial example beyond existence bookkeeping — the theorem gives no
feasible finite instance to falsify numerically, and its physical
content for Haagerup stands or falls with the supplied continuum
realisation and centre identification, not with the sweep.

**Diagnostics.** `/tmp/review_l16l17.py`: offset-root branches and
$O(|p|/n)$ bounds at $p<0$, flag-detector and offset-flip strong
residuals, complement log-traces, exterior rescaling identities — all
pass in seconds. They check finite combinatorics; (1) itself rests on
the reviewed gap and trace estimates recomputed above.

**Verdict.** Accept L17 *conditional on L16, reviewed L14–L15 (strict
$N>\max\|K\|$), A1, A2, L7, L8, L10, and its §1 supplied-net
identification*: whole-heat trace-norm convergence (1) on each entire
puncture space with no surviving mark, offset, flag or trial-sector
copy; locally uniform real-time intertwining and exact sampled bare
rotations on fixed labels; and exactly the diagonal common algebra (2)
by the two exterior tests, with trace-norm thermal products as in §4.
In the stripped single neutral qudit reading the same conclusions hold
for one vacuum representation with $H\ge0$ and momentum of both signs,
with momentum $p$ replacing chiral energy in the rotation formula and
$B$'s local properties imported from L32 §1; that is the form L23–L25
and L32 may cite. L17 remains an inverse construction from a supplied
conformal net at potentially enormous sparse sizes — acceptance removes
the "missing heat comparison" for the Haagerup application, and nothing
more.

— Muse Code (muse-wonder-full-1.0), independent reviewer, 16 December 2026
