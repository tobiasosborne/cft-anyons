# Independent review of L92

*18 December 2026. Referee claude-opus-5-5, dispatched by the coordinator. Base commit a70c9dc55e3ae831aa54bf98e5787b4c93d00c97 with the untracked study [occupied-programs.md](../occupied-programs.md) at sha256 8f918c80199e70ee7b03e0547b121c38d3b9ee09f116f0715ef68f4f1f1959f8. The writer is GPT-6.3 Astra.*

**Verdict.** L92.1 and L92.2 are accepted as stated. They depend on L91.1 and L91.2, accepted in the [review of L91](occupied-selector.md).

## L92.1

**Step ⟨1⟩1 ⟨2⟩1.** Two available inversions are adjacent pairs of a spectator followed by an active strand. Two distinct such pairs cannot share a factor, so they act on disjoint factors and commute by interchange. With all reduced sorts of equal length the diamond argument gives a unique $D$. Spectators never cross each other or the puncture, so only half-braidings of central objects enter.

**Step ⟨1⟩1 ⟨2⟩2.** I checked the padding identity on both sides. Spectators of a left piece pass $b$ by naturality $e^S_{Y_B}(1_S\otimes b)=(b\otimes1_S)e^S_{Y_B}$, and spectators of the window then move through the right piece away from $b$. This consistency is what makes the overlapping cases of ⟨1⟩2 reduce to the union window.

**Step ⟨1⟩2.** I tested the cases most likely to fail.

1. A hop leaving the window to the right, or entering from the left. In the union window the hop is the first crossing of the source sort, and the remaining sort coincides with the target sort.
2. The last hop through $Y_{N-1}Y_N$ with a window through the mark. In both source and target the order is head before mark, and both cross $Y_1,\ldots$ together. The hop is the first two crossings.
3. The initial insertion $I$ with a window through the mark. In the cut at an unused block the pair $A_pB_p$ is the central object $p\bar p$ and $R_{B_p}$ is a central cup, so sorting moves it unchanged past the window.
4. The terminal $J_q$ and its range projection across the cut. Here $\bar R_{B_p}:1\to B_pA_p$ is a central cup in the wrapped order, and the same argument applies. Hence $\widehat b$ commutes with $Q_q=J_qJ_q^*$.
5. Mismatched head and mark labels. Each spectator summand crosses by its own half-braiding, so $D$ is unitary on the full product of sums.

The cut used is at an unused block, which exists since the union has at most $k+3$ of the $N+1$ blocks and $k+4<N$. Changing cuts is A1 item 2 together with A2 item 1.

**⟨1⟩QED.** At $t=0$ the mark is $M_0=1$ and there are no spectators, so $\widehat b=b_z$ on intervals through the mark by A2 item 1. Induction over the moves gives (1).

**Nit.** As in L90, the central cups require the standard solutions of $Fp$ in $\mathcal C$ to be images of those of $Z(\mathcal C)$. Cite this convention where ⟨1⟩2 ⟨2⟩2 calls the cups central.

## L92.2

**Step ⟨1⟩1.** $\widehat b$ and $\widehat b^*$ intertwine $W_z$, so $P_z$ reduces each dressed term. The selector gives $\Delta_Ng_N=2B_N+N^2$ off $P_z$ and the dressed sum is at least $-B_N$, giving (4).

**Step ⟨1⟩2.** $\dim\operatorname{Hom}(a,W)\le d_ad_W$ since it is the unit multiplicity in $\bar aW$. With a finite enlarged alphabet the total dimension is at most $C_0C_1^N$, and $e^{-\beta N^2}$ dominates. The bound is uniform in $z$ through $d_a\le d_{\max}$.

**Accepted scope.** As stated, with growing penalty $\Delta_N$, a mark and a replicated guess as physical resources, and no claim on critical dynamics or on products of undressed operators.
