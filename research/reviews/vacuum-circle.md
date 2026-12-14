# Review of `research/vacuum-circle.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of G3 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [disk.md](../disk.md), [field.md](../field.md), [two-edges.md](../two-edges.md), [virasoro.md §5](../virasoro.md) and the reviews of H16 and H19. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G3 | **Accepted with corrections**, for a unitary fusion category with its standard spherical structure, any $u\ne0$, the vacuum space $\mathrm{Hom}(1,Y^{\otimes N})$, $N\ge1$, and the sign $-L$. Conditional on the standard planar calculus (P). No uniform gap. |

## What was checked

- **Conjugate pair.** With $R$ and $\bar R$ from one standard solution, every zigzag in the cups, the reconnection rule and the partial trace is an identity. Loops give $\delta$ in either orientation because $R^*R=\bar R^*\bar R$. No Frobenius–Schur sign appears, and for self-dual $u$ the sign $\nu_u$ cancels in $RR^*$.
- **Seam.** $U_{2N}=r^{-1}(1\otimes RR^*)r$ is the cap-cup across the cut. Rotating a cup vector is one zigzag, so the disk rule holds at the seam exactly. For $N=1$ both $U_1$ and $U_2$ act on $v_0$ by $\delta$.
- **Loops round the hole.** They occur, for example in $U_1U_2$ at $N=1$. On the vacuum space the region inside such a loop is a capped input, a scalar because $\mathrm{Hom}(1,1)=\mathbb C$. This is the only place the vacuum space is essential.
- **Factorisation.** With a through strand, no cap encloses its end, so one rotation makes all caps planar. With none, the outer region meets the inner boundary in a gap, since every inner cap cuts off a disk on one side. Caps and cups have norm $\sqrt\delta$, rotations are unitary.
- **Sandwich.** Gluing $D$ to $v_0$ creates only contractible loops, so $\langle v_0,wv_0\rangle=\delta^{s+a+b}$ with the same $s$ as in the norm bound.
- **Rank one.** $E=U_1U_3\cdots U_{2N-1}$ equals $v_0v_0^*$ on the vacuum space. It does not need the odd cups to commute, since one fixed ordering is subtracted from $L^N$ and from $M^N$ alike.
- **Perron steps.** Irreducibility uses H16 Step 4 and the reconnection words of H19 Step 3, which are purely combinatorial. A positive diagonal makes $M$ primitive and $M^N$ irreducible. The comparison lemma is proved in full. Uniqueness inside $V$ uses the left eigenvector through $\langle\xi,v_P\rangle$, so injectivity of $J$ and the Gram matrix are never needed. This matters, since the Gram matrix can be singular.

## Corrections to the brief

1. *Redundant step.* The brief compared powers of $L$ with the disk radius before the uniqueness trick. The trick alone gives both conclusions, because $L|_V$ is a quotient of $M$ and $Jr\ne0$. The study drops the first comparison.
2. *Partial trace.* H19 called $\mathrm{ptr}(U_{n-1})$ a scalar via $\mathrm{End}(u)=\mathbb C$. For non-simple $u$ that fails, and the study uses the zigzag, which gives exactly $1$.
3. *Ordering of $E$.* The study fixes one ordered word and does not appeal to commutation of the odd moves in the link module.
4. *Half-$E_8$.* The isometry $\iota$ intertwines the seam on $V$ only. That suffices to match ground vectors and expectations with H16, but invariance of $\iota K_N$ is left open.
5. *Bicategory.* The $2$-categorical version is stated as open. The proof uses only (P), but (P) for a rigid C$^*$ $2$-category with simple units was not checked here.

## Attempts to break it

- *Full cyclic space.* The norm bound uses that a loop round the hole gives $\delta$. In the full cyclic space other flux sectors give other values. The bound is not claimed there, and G3 does not reprove H16 on that space.
- *Size of the vacuum space.* For $E_8$ the space $K_N$ has dimension $1,2,5,14,43,143,506,1870$ for $N=1,\dots,8$, against Catalan numbers $1,2,5,14,42,132,429,1430$. So from $N=5$ the space $V^\perp$ is nonzero and the strict inequality is doing work.
- *Separation.* The bound of Step 7 decays fast. At $\delta=2\cos(\pi/30)$ the difference $\rho-\rho(A_{\rm link})^{1/N}$ is about $2.0,\ 0.25,\ 0.022,\ 1.4\cdot10^{-3},\ 7\cdot10^{-5}$ for $N=1,\dots,5$. It certifies uniqueness and nothing quantitative.
- *Trivial cases.* For $\delta=1$ the space is one-dimensional. For $N=1$ the space is $\mathrm{End}(u)$ and $L$ is $\delta$ on $V^\perp$ at most, against $2\delta$ on $V$.

## Diagnostics, not proofs

A script built the link module for $2N\le10$ at $\delta=2\cos(\pi/30)$. It confirmed $M^N-M_E\ge0$ entrywise and $\rho(M^N-M_E)<\rho(M)^N$. In the Temperley–Lieb realisation, where the vacuum space is the Gram quotient, 3000 random words up to length 12, the seam included, gave $\|w\|/\delta^N\langle v_0,wv_0\rangle\le0.253$ for each $N\le5$. The $E_8$ dimensions are walk counts from the end of the long arm. The vacuum space of $E_8$ itself, where $V^\perp\ne0$, was not built.

## Not checked

- Input (P) in detail, including $r^{|X|}=1$ for non-simple $u$. It is standard for standard solutions, but no source was consulted.
- The tube-algebra identification of $\iota K_N$ and the bicategorical extension.
- Novelty.

## Integration check

The orchestrator should add a register row for G3 with dependencies H16 and H19, scope as in the verdict, and the condition (P). H19 item 1 now holds on the vacuum space for arcs of any $n\le2N$ strands and for non-simple $u$. The ground orbit is cyclic as in H19.

## Integration check

Astra checked the seam tensor factors, the norm comparison and the removal of one ordered word. On a loop-free annular diagram with no through strands, the connected complementary region between the two systems of caps meets both boundary circles. Cutting along a joining arc there gives the scalar factorisation. The strict comparison is at fixed length. The planar assumption remains explicit. [Penneys, Definition 4.3](https://arxiv.org/pdf/1808.00323#page=24) gives the alternating endomorphism spaces and cup conventions. Its correspondence uses a generator of a two-shaded category. For an ordinary fusion category one can take the off-diagonal copy of $u$ in its two-by-two matrix category and restrict to the generated subcategory. G3 is accepted under (P).
