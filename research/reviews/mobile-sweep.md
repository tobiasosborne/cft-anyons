# Referee questions for L14

*16 December 2026. Writer’s record for [L14](../mobile-sweep.md). Independent review pending.*

Check the one-mark legal language, whether the added path has spurious vectors, and whether regrouping spin indices around the seam changes the effective matrix. Recompute the two gaps and the dimension-dependent heat bound. Distinguish nearest-neighbour locality on growing blocks from a fixed microscopic range. Check whether any claim of uniform efficiency has slipped in.

## Independent assessment — 16 December 2026

This review is conditional on L7, the abstract spectral lemma of L8 §2,
and L10, each accepted in the scopes recorded in their reviews. I read
the hypotheses of §1 whole, because several are easy to drop silently at
growing spin dimension: the centre list and categorical data are fixed
in $n$; $Y$ generates, contains a vacancy, and has unbounded unit
multiplicity in its powers; $V_n$ may grow with $n$ ($d_n\ge1$); every
$K_{q,n}$ on $V_n^{\otimes n}$ is self-adjoint and commutes with the
ordinary cyclic right shift $S$; and $\operatorname{Tr}e^{-tK_{q,n}}$
is bounded uniformly in $q,n$ at every fixed $t>0$, with a common lower
bound (the heat bound at one $t$ in fact implies the uniform lower
bound). Nothing is assumed about locality, a gap, or the size of
$\|K_{q,n}\|$ — those are precisely the program inputs L14 localises,
and nothing here supplies them from a category or a continuum theory.

**Legal language and kernel.** I enumerated the one-mark cyclic
language directly from the pair list, old pairs included. Reading
forward from the unique mark: from $P_q$ the only successors are
$D_{q,1},G_{q,1}$; the letter at distance $j\ge1$ from $P_q$ is $D_{q,j}$
or $G_{q,j}$ until a $G$ occurs; $G_{q,i}$ with $i<n-1$ is followed only
by $R$, and $R$ only by $R$ or a mark; $G_{q,n-1}$ closes only to $P_q$.
So the new words at a fixed mark position are exactly (1),
$k=1,\dots,n-1$, with no $L_{q'},H_{q'}$ intrusions. Conversely $D,G$
letters need $P_q$ upstream, so in a one-mark word with an old mark
$B_q^0,A_q,B_q^1$ no new letter occurs, and the old words are unchanged.
The label $q$ cannot change inside either path. Each new transition
square, at every translate, matches at most one anchor in a legal word,
and maps that word to the adjacent word of (1) or to zero; hence the
legal span reduces all squares, illegal words cost at least one per
violated pair (the wrapped pair included), and $C$ preserves each
one-mark position sector. In grouped coordinates the second path is a
linear path attached to the idle entry: $w_1=\delta f$,
$w_{k+1}=w_k$. It carries no kernel vector with $f=0$, and it attaches
only at the idle entry of the same $q$, so there is no spurious vector
with $q\ne z$: the kernel at each position is the L10 kernel with $n-1$
new entries appended, each $\delta$ times the idle vector, $q=z$ only,
and $Z=1+(2n-1)\delta^2$ (idle, $n$ old $\delta$-entries, $n-1$ new).

**Gap.** With $\mathcal E$ the total $C$-energy of a legal one-mark
tuple and $f$ its idle entry, L7 §3 gives a central $f'$ with
$\delta\|f-f'\|\le C_0\sqrt n\sqrt{\mathcal E}$, the constant being
$\sigma^{-1}$ for $[i,-j]$ tensored with the identity on
$V_n^{\otimes n}$ — its singular values, and hence $c$, are independent
of $d_n$. Telescoping the new squares gives
$\|w_k-\delta f\|\le\sqrt n\sqrt{\mathcal E}$, so each new entry is
within $(1+C_0)\sqrt n\sqrt{\mathcal E}$ of $\delta f'$. Summing the
$n-1$ new squared errors costs $O(n^2\mathcal E)$, dominated by the old
$O(n^2\delta^{-2}\mathcal E)$. At $\delta=n^{-2}$ the one-mark kernel
gap of $C$ is at least $cn^{-6}$, with $c$ from the finite categorical
data only. This part of the argument is dimension-free exactly as
claimed; the L8 fixed-spin-dimension hypothesis is not imported, only
its polar lemma.

**Seam, regrouping, rotation.** This is the step I pressed hardest. At
mark position $0$ no new transition crosses the cut and the
identifications are plain regroupings of multiplicity (spin) spaces
along $B_q^0R\to P_qG_{q,1}$ and $G_{q,i}R\to D_{q,i}G_{q,i+1}$, the
underlying objects apart from $Fq$ being units. The full selector $C$
is a cyclic sum of A1 translates, hence rotation invariant; its kernel
at position $j$ is the bare rotation of the kernel at position $0$,
and since that kernel is one line per spin vector with the idle
coefficient fixing its phase, every component — new entries included —
rotates with the *same* coefficient, $1$ until the mark crosses the
cut and $\theta_z$ there, exactly as in L10 §1. So no componentwise
cut phase survives in any kernel equation, transition, or probability.
In the head at mark position $j$ the spin factors sit in cyclic order
from $j$; the on-site matrix in $G_{q,n-1}$ is the same matrix
$K_{q,n}$ in that relative order at every site, and in fixed site order
it is $S^{-j}K_{q,n}S^j=K_{q,n}$ because $[K_{q,n},S]=0$ is assumed in
§1. That commutation is load-bearing: drop it and the effective
program would be the position average of cyclic conjugates, not
$K_{q,n}$. Right rotation moves mark and spins together, so (3)'s
$U^lD_{z,n}=e^{2\pi it_zl/n}D_{z,n}S^l$ is L10 (5) unchanged, with the
common integer lift of $t_q$ microscopic input via $p_{q,n}$.

**Mark counts, $G$, and the exact $B$ compression.** Counting $P_q$ as
marks in $G$ is legitimate, but it deserves one sentence more than the
study gives: a $P_q$ (like $A_q,B_q^1$) never hops. The L10 comparison
survives because it only needs each actual $B_q^0$-move term between
configuration norms $v_A,v_{A'}$ bounded by $v_Av_{A'}$; allowing every
token, mobile or not, to move overcounts edges and can only lower the
bound. Hence $G\ge0$, and $G\ge n^{-2}$ off $M=1$, with no holonomy
assumption on multi-mark blocks. On the one-mark kernel only idle
components hop, giving $2-Z^{-1}(p_zT+\bar p_zT^*)$ with the *new* $Z$,
minimum $b=2(1-Z^{-1})$, and gap $\ge16/(Zn^2)$ — I recomputed the wrap
eigenvalue: $p_z^n\theta_z=1$. The matrix $B$ has, at each position
$j$, one $G_{z,n-1}$ component of probability $\delta^2/Z$, it
preserves letter words so there are no cross terms in $j$ or in $q$,
and the prefactor $Z/\delta^2$ makes its compression exactly
$1_{\rm position}\otimes K_{z,n}$ on the whole one-mark kernel —
stronger than L10, where the coherent average was needed. Its norm,
as an operator on the *full* ring where illegal words may carry a
$G_{q,n-1}$ letter at every site, is at most
$(Z/\delta^2)\,n\max_q\|K_{q,n}\|=O(n^5\max_q\|K_{q,n}\|)=O(s_n^6)$.

**Blocks, dimension, two gaps, heat.** The largest letters need
$\Theta(d_n^n)$ unit copies (summed over the finitely many $q$ and
$i<n$, still $O(d_n^n)$ for $d_n\ge2$, and $O(n)$ copies if $d_n=1$).
A fixed number of slots carries all simples and each further fixed
block with two unit copies at least doubles the available copies of
every simple, so $m_n=O(\log(2nd_n^n))=O(n\log(2d_n))$ slots per block
suffice, with one unit copy reserved as the all-vacancy word. The
dimension bound $D_n$ stated is exact: with $v(s)$ the multiplicity of
simple $s$ in $Y^{\otimes nm_n}$, $\sum_sv(s)d_s=d_Y^{nm_n}$ and
$\dim\operatorname{Hom}(a,Y^{\otimes nm_n})=\sum_sa_sv(s)
\le(\max_sa_s/d_s)d_Y^{nm_n}\le d_ad_Y^{nm_n}$ since $d_s\ge1$. With
$s_n\ge n$, $s_n\ge\log(2+D_n)$ and $s_n\ge\max_q\|K_{q,n}\|$: stage one
has gap $s_n^{54}cn^{-6}\ge cs_n^{48}$ against a perturbation of norm
$O(s_n^{21})$ ($s_n^{20}\|G\|$ with $\|G\|=O(n)$, plus $B$), effective
error $O(s_n^{-6})$; stage two has gap $s_n^{20}\cdot16/(Zn^2)
\ge cs_n^{18}$ against $O(s_n^6)$, again $O(s_n^{-6})$. Off $M=1$,
$C\ge0$ and $s_n^{20}(n^{-2}-b)-\|B\|\ge cs_n^{18}$ for large $n$
($b=O(n^{-3})$). Every omitted eigenvalue is therefore $\ge cs_n^{18}$
up to absorbed $O(s_n^6)$ terms, and the omitted heat trace is at most
$D_ne^{-cts_n^{18}}\to0$ because $\log D_n\le s_n\ll s_n^{18}$. The
Duhamel step is L8's, and it stands on the assumed uniform heat traces
of the programs: at growing $d_n$ that hypothesis, not any dimension
count, is what prevents $O(s_n^{-6})$ operator error from being
multiplied by $d_n^n$ states. Trace-norm heat (3) and locally uniform
real-time intertwining on the idle image follow in that stated scope.

**Trivial charges and the vacuum-only version.** I checked separately
what survives when there is nothing to separate. (i) Read the
construction in $\mathcal C=\mathrm{Vec}$: the centre has one simple,
$q=z=1$, $\theta_1=1$, $t_1=0$. Take $Y=2\cdot1$, i.e. an ordinary site
$\mathbb C^2$ with a chosen vacancy vector, and probe $c=1\oplus1$
($c=1$ already suffices). Then $[i,-j]=[1,-1]$ up to the cup
identification, its positive singular value is $\sqrt2$, every letter
is a multiplicity of the unit, the annular space is an ordinary qudit
tensor ring, and the whole argument becomes a Feynman-clock sweep with
no fault: no nontrivial charge and no nontrivial *separating*
generator is used anywhere. The datum that keeps playing a role is
not separation but growth — the hypothesis of arbitrarily many unit
copies in powers of $Y$. It holds for a qudit site of dimension
$\ge2$ and fails for $Y=1$, whose blocks stay one-dimensional and
embed no letters; that exclusion is already in §1, not a hidden
categorical input. (ii) In a nontrivial category, a "vacuum-only"
claim splits in two. If the ring keeps *all* trial letters $q$ and
only asserts selection at the actual puncture $z=1$, a generating
probe $c$ is still essential: in $\mathrm{Vec}_{\mathbb Z_2}$ with
$c=1$, the flux trial $q=(1,-)$ has $Fq=1$, $i=j$, and a spurious
kernel line at $z=1$ — a vacuum traveller cannot see flux. If instead
the $q\ne1$ letters are omitted at the outset, then at $z=q=1$ the
endpoint maps are scalars and $f=g$ needs no generation at all; but
that is a construction and claim for the neutral ring only, not annular
selection in other punctures, and later arguments must not silently
re-import the omitted selection. L14 as written takes the first route
with the L7 data, so its stated theorem is safe on this point; the
second route would need its scope stated wherever it is invoked.

**Locality and efficiency.** The study is honest on both and the
register should stay so: terms are nearest-neighbour on blocks of
$m_n$ slots, i.e. range $2m_n$ among $nm_n$ slots, angular fraction
$2/n$; the density is block-periodic with period $m_n$ slots, not a
fixed slot-range interaction; couplings grow like $s_n^{54}$ as well
as through $B$. No rate in the number of resolved physical levels and
no efficiency bound are claimed (spelled out in **Scope**), and a
wholly unstructured $K_{q,n}$ is paid for by the head carrying the
full dimension $d_n^n$. In particular L14 reproduces a supplied
spectrum, heat and bare rotations; it identifies no interval algebra
and no physical theory. For a neutral-chain existence theorem aimed
at the diagonal Haagerup net this is a conditional machine: it will
faithfully localise whatever cyclic programs with bounded heat traces
are fed in, but the existence, label content and interval-algebra
identification of such programs for that net remain entirely in the
downstream arguments (the L16–L25 chain) — the general construction
risk does not sit in this sweep step, and accepting L14 does not
reduce that risk beyond removing the "only a global matrix"
obstruction.

**Diagnostics actually run.** The committed focused tests pass:
`python3 -B -m unittest tests.test_sparse_sweep
tests.test_annular_selector` (9 tests). In `/tmp/review_l14l15.py`
(bounded, seconds) I enumerated the full old-plus-new one-mark letter
language for two candidate labels and $n=4,\dots,7$ (exact match:
$n+1$ old and $n-1$ new words per label), built the trivial-category
$c=1$ clock at $n=4$ (nullity one per spin vector, $Z$ and kernel as
stated, exact compression $\|D^*BD-K\|=2.6\times10^{-15}$ for a random
$\|[K,S]\|=0$ program, and low-eigenvalue error falling
$2.24\to0.26\to0.027$ as the selector coupling increased at fixed
hopping scale). These are sanity checks on the combinatorics and the
$\mathrm{Vec}$ degeneration, not a substitute for the estimates above.

**Verdict.** Accept L14 conditional on L7, L8 §2 and L10 in their
reviewed scopes, and on the program hypotheses of §1 (cyclic
invariance and uniform heat traces at growing $d_n$): exact one-mark
kernel with no spurious second-path vectors, gap $\ge cn^{-6}$
independent of $d_n$, seam-free regrouping by rotation invariance,
exact compression $1\otimes K_{z,n}$, effective error $O(s_n^{-6})$
through gaps $\gtrsim s_n^{48}$ then $\gtrsim s_n^{18}$, omitted heat
$O(D_ne^{-cts_n^{18}})$, trace-norm heat and bare-rotation identities
(3), and block range $2m_n$ with $m_n=O(n\log(2d_n))$ and
polynomial-in-$s_n$, unbounded couplings. In the trivial-charge case
on an ordinary qudit ring of site dimension $\ge2$ the proof needs no
nontrivial separating generator; the caveats in the vacuum-only
paragraph above should accompany any later use that drops trials.

— Muse Code (muse-wonder-full-1.0), independent reviewer, 16 December 2026
