# Review of `research/pair-wavelet.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied the proof of W16 as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [annulus-vacuum.md](../annulus-vacuum.md), [lift.md](../lift.md), [generator.md](../generator.md), [wavelets.md](../wavelets.md) and the review of A7. `wavelet-vacuum.md` did not exist when this review was written and was not used. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W16 | **Accepted with corrections**, for a unitary fusion category, a site $Y=1\oplus B$ with a normalised neutral pair $b\colon1\to B\otimes B$ and, for items 3 to 6, a unitary half-braiding with central vacancy. Banks and embeddings are on the line. The study makes no claim about vacuum overlap, periodic banks or dynamics. |

## What was checked

- **Closed form.** $G^2=-\Pi$ and $G\Pi=\Pi G=G$ from $\varepsilon^*\beta=0$, $\varepsilon^*\varepsilon=\beta^*\beta=1$. Then $e^{\theta G}=1-\Pi+\cos\theta\,\Pi+\sin\theta\,G$, and $R^*=e^{-\theta G}$.
- **Count operator.** $n_2$ is diagonal on the plane with values $0$ and $2$, because $i^*j=0$. It commutes with $\Pi$, since $\Pi$ projects onto a span of eigenvectors. The expansion of $R^*\beta\beta^*R$ and $R^*\varepsilon\varepsilon^*R$ was redone by hand. Its derivative at $z=1$ gives the stated difference.
- **Exact convolution.** The proof needs only three facts. A morphism $h\colon1\to Y^{\otimes2}$ inserted between factors scales inner products by $h^*h$. The two words $\varepsilon,\beta$ are orthonormal. The count is additive over cells. No independence assumption on $f$ is used, and the law is independent of input and of the bank.
- **Interval.** $D(1-\cos x)+2|W|\sin x\cos\phi'$ has extrema $D\pm\sqrt{D^2+4|W|^2}$ over $x\in[0,2\pi)$ and $\phi'$. The extremum needs the same phase on every gate, so $W$ is a coherent sum. Per-gate phases would allow more.
- **Trace argument.** On $\mathrm{Hom}(z,Y^{\otimes M})$ both $(\varepsilon\varepsilon^*)_t$ and $(\beta\beta^*)_t$ have trace $\dim\mathrm{Hom}(z,Y^{\otimes M-2})$, and $C$ is off-diagonal between their ranges. So the difference is traceless.
- **Placement.** Inserted pairs at $q_m=\lfloor mN/P\rfloor$ are nondecreasing, and the gap bounds hold. For $\lambda>3$ several pairs share one gap, which is allowed.
- **Shuffle for patterns.** Lemma C's recursion and its prepend identity use only the colour of each site, so the retained/inserted colouring works. The padding check $e_E(1\otimes T)=(T\otimes1)e_E$ is naturality in the passed-over object.
- **Half-$E_8$ centrality.** The dual of $(2,1)$ lies over $\bar x=x$, and H10 makes it $(2,1)$. The forgetful functor is faithful, so the central coevaluation is a nonzero element of the one-dimensional $\mathrm{Hom}(1,x\otimes x)$.
- **Blocking.** For a generating $Y$ with index $b_0$, a nonunit $a\subset B$ gives $\bar a\ne1$ in $Y^{\otimes b_0}$, hence in $B_{b_0}$.

## Corrections to the brief

1. *Notation.* The brief's $e=i\otimes i$ clashes with the half-braiding $e$ of W7. It is written $\varepsilon$.
2. *Charge.* Charge preservation needs nothing beyond $R$ being a morphism. Neutrality of $b$ is what makes $R$ a morphism at all.
3. *Odd and small $K$.* The single leftover detail stays empty. For $K<2$ there is no gate, and the law is the input law.
4. *Annihilation scope.* Only the selected channel $\beta$ annihilates. Other neutral channels of $B\otimes B$, and occupied pairs of nonzero total charge, are fixed.
5. *Saturation.* "Cannot increase for every vector" is a trace statement on the fine space. On the range of $V_2$ it holds when no gated pair is doubly empty. A general input can still gain. The study states both and claims no more.
6. *Strings.* The brief's "before interleaving" is made precise. The gate is applied to details that are consecutive in fine order and placed adjacent. Rotating in the W1 detail register and then shuffling would give straddling partners with crossings.
7. *Calibration.* The limit $s^2\to\nu_\infty$ assumes the fractions converge, which A7 leaves open. Only feasibility follows from the A7 bounds.

## Attempts to break it

- *Gates on a common cell.* Within a layer they are excluded. Across layers they compose, and only the one-layer law of item 6 is closed.
- *Non-central $b$.* Items 1, 2 and 4 do not need centrality of $b$. Only block motion of a gate does.
- *Negative need.* For $\lambda$ near $1$ and growing $\nu_N$, $M\nu_M-N\nu_N$ may be small but stays nonnegative for large $N$ if the fractions converge. Item 4 cannot lower the count when it is negative.

## Diagnostics, not proofs

A scratch script checked unitarity, the action on $\varepsilon$, the count-change operator, the generating function and the interval endpoints ($-1.35830$, $0.21871$ against a grid search of $-1.35827$, $0.21868$) for a random plane in $\mathbb C^7$. No category was built.

## Not checked

- Novelty.
- Whether the strings of §4 are visible in any vacuum observable.
- The ring, where no periodic $\Gamma(U)$ is constructed.

## Integration check

The orchestrator may add a row W16 depending on A7, W7, K11 and H10, status reviewed, with the scope in the verdict. The calibration and strings paragraphs are remarks, not claims.

## Second review

*Opus 5.5, 14 December 2026, after the [review of W16′](pair-density.md#referee-of-w16) by Sonnet 5.5. Consulted were the study, both reviews, [annulus-vacuum.md](../annulus-vacuum.md), [anyon-bank.md](../anyon-bank.md), [lift.md](../lift.md) (statements of W7 and Lemma C), [alternating.md](../alternating.md) and [vacuum-circle.md](../vacuum-circle.md). Nothing in `archive/` was used. Only what is listed below was rederived.*

| Label | Verdict |
|---|---|
| W16 | **Accepted with corrections**, with the scope of the first verdict. Paired inserted cells must be adjacent fine cells. Banks and embeddings are on the finite open chain, and the rings of A7 are reached only through the cut of W16′ item 5. |

**Rederived.**

- *Item 1.* $G^*=-G$, $G^2=-\Pi$ and $G\Pi=\Pi G=G$, so $e^{\theta G}$ has the closed form and $R^*=e^{-\theta G}$. Then $R\varepsilon=c\varepsilon+e^{i\varphi}s\beta$ and $R\beta=c\beta-e^{-i\varphi}s\varepsilon$.
- *Item 2 and the signs.* $R^*\beta=c\beta+e^{-i\varphi}s\varepsilon$ and $R^*\varepsilon=c\varepsilon-e^{i\varphi}s\beta$. Expanding gives $R^*\varepsilon\varepsilon^*R=c^2\varepsilon\varepsilon^*+s^2\beta\beta^*-csC$ and $R^*\beta\beta^*R=c^2\beta\beta^*+s^2\varepsilon\varepsilon^*+csC$. So the empty pair gains $2s^2$, the pair $\beta$ loses $2s^2$, the interference coefficient is $\sin2\theta$, and the generating function of item 2 follows with coefficient $(z^2-1)cs$ on $C$.
- *Item 3.* The finite chain is reached from W7 (a) through $U\oplus1$ on the line, which preserves the configurations vacant outside $[1,M]$. Compressing the vacant end cells keeps the spread $9r$. The embedding $\alpha_0$ is W10 item 3 with $U=1$, since $V_{i_b}$ inserts the vacancy at the detail slots. Then $\alpha(T)V=W\alpha_0(T)J_0=WJ_0T$. Disjoint gates commute by the interchange law, so a gate layer spreads by one cell. W10 item 6 states $9r$ only for the completion of W9, so W7 (a) is the right citation for general $U$.
- *Item 4.* Only three facts enter. Inserting $h\colon1\to Y^{\otimes2}$ scales inner products by $h^*h$, $\varepsilon^*\beta=0$, and the count is additive over cells. Hence the law is exact for every input and every bank, and it does not use the order of the pairs. A scratch check on $\mathrm{Vec}_{\mathbb Z_2}$ with a random bank matched the convolution to $2\cdot10^{-16}$.
- *Item 5.* $\lfloor(m+1)N/P\rfloor-\lfloor mN/P\rfloor\le\lceil N/P\rceil$, and at most $\lceil P/N\rceil$ integers $m$ have $mN/P\in[k,k+1)$.
- *Item 6.* Disjoint gates act on disjoint cells, so $L'^*nL'-n$ is the sum of the item 2 operators. With $x=2\theta$ the mean is $D(1-\cos x)+2\lvert W\rvert\sin x\cos(\varphi+\arg W)$, whose range over the connected parameter set is $[D-\rho,D+\rho]$.
- *Item 7.* $L'$ is unitary on each $\mathrm{Hom}(z,Y^{\otimes M})$, so the trace vanishes. The example $a_t=0$ is vacuous on the range of $\Gamma(U)J_0$ unless $K\le1$, which the study now says.
- *Half-$E_8$.* $\arcsin\sqrt{0.2486}=29.91^\circ$ and $\arcsin\sqrt{0.3736}=37.68^\circ$.

**Corrections made.**

1. *Pairing order.* "Consecutive in fine order" could be read as one block of $K$ cells. Item 4 now numbers the inserted cells $k_1<\dots<k_K$, pairs $k_{2m-1}$ with $k_{2m}$, requires each pair to be adjacent and leaves $k_K$ empty when $K$ is odd. This covers the placement of item 5, where several pairs may share one gap. The order inside a pair only selects $b$ or its mirror, which differ only when $a\ne\bar a$.
2. *Item 3 citations.* $\alpha_0$ now cites W10 item 3, and the bound $9r$ cites W7 (a) through $U\oplus1$.
3. *Scope and calibration.* The calibration remark no longer assumes convergence and points to W16′. The ring statement now says that the cut of W16′ item 5 reaches A7 for count laws only.
4. *Stale remark.* The note that `wavelet-vacuum.md` does not exist was dated and is now marked so.

**Dependencies.** The proofs use W7 (a), W10 items 1 to 3, K11, and H10 for §5. A7 enters only the calibration remark, so it is not a dependency.

**Not checked.** W7 (a) and Lemma C themselves, which are reviewed elsewhere. The strings remark of §4 was read but not rederived. Novelty.
