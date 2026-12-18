# When does the graph of all height changes wind?

*18 December 2026. A105, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Increasing the imaginary time with the circumference invalidates the fixed-time spectral remainder in [A100](winding-transfer.md). Can paths in the positive trivalent model cover the whole ring well before the time needed by a travelling probe?

## 1. Covering the ring

**Inputs.** Use the strict positive Haagerup height model of A100 §1 with ordinary trace and fixed bond, $N\ge6$ and $T\ge1$. Thus an invertible height $g_i$ has only neighbour $r_i$, and any two noninvertible heights $r_i,r_j$ are compatible. Local changes affect just the centre of a triple. Nonzero rates are in $[b_-,b_+]$ for $0<b_-\le b_+<\infty$ by [A95 §§1–2](positive-heights.md), and all compatible changes have such rates. Diagonal weights are exponentials of integrals of bounded real functions on the triples. Use $B_i,J_0$ of [A99 §4](trivalent-winding.md) for the off-diagonal matrices and an upper bound on their norms. Write $M_S$ for the number of changes at sites in $S$ in the ordinary history of $e^{TL}$. The event $W$ uses every vertical circle and the full interval $[i-1,i+1]$ at every change of site $i$.

**Output A105.1.** There exist positive constants $c,C$ depending only on the bond, uniform in $N,T$, with
$$
      1-\exp(-cN e^{-CT})\ \le\ \Pr(W^{\rm c})\ \le\ C N e^{-cT}.       \tag{1}
$$
In particular $\Pr(W)$ tends to zero for $T\le a\log N$ and to one for $T\ge A\log N$, for some $0<a<A<\infty$. At $T=\alpha N$ for any fixed $\alpha>0$, the failure probability is exponentially small in $N$ with a lower bound of the same exponential order.

**⟨1⟩1.** For $s\ge0$,
$$
             \mathbb E e^{sM_S}\le
                 \exp\big(T J_0\,\#S\,(e^s-1)\big).                   \tag{2}
$$

**Proof.** Multiplication of each selected off-diagonal weight by $e^s$ adds $(e^s-1)\sum_{j\in S} B_j$ to the real symmetric generator inside the trace. Every ordered eigenvalue increases by at most the norm of the perturbation by the variational principle. Divide the new heat trace by the old one.

**⟨1⟩2.** A specified site $i$ has probability at most $C_1e^{-c_1T}$ to be constant.

> **⟨2⟩1.** Take $S=\{i-2,\ldots,i+2\}$. Choose $D>5J_0(e-1)+1$ and a fixed $\epsilon>0$ with $\epsilon D<1/4$. Divide $[0,T]$ into $\lfloor T/\epsilon\rfloor$ intervals of length $\epsilon$ and a remainder. Condition on all histories outside the middle three sites and the endpoint values of the three sites on this partition. Call a full interval available if $i\pm2$ do not change in it and the three inner heights each agree at the ends. Except on a set of probability at most $e^{-T}$ there are at least $T/(2\epsilon)$ available intervals for $T\ge4\epsilon$.
>
> **Proof.** Every unavailable interval costs at least one of the $M_S$ changes. Apply (2) at $s=1$ and use the choice of $\epsilon$.
>
> **⟨2⟩2.** In each available interval the conditional probability of a change at $i$ is at least a constant $p_0>0$, independently across the intervals given the conditioning.
>
> **Proof.** The product over triples in A100.1 step 2 splits by intervals after conditioning. The factors for exterior changes in an available interval are independent of the inner histories since sites $i\pm2$ do not change. At most five diagonal terms vary, with a uniform bound above and below on their exponential factors. The total inner mass before normalisation is bounded above after common factors are removed, by the finite sum over initial colours and the exponential series for three sites with bounded rates. For a lower bound first replace any invertible neighbours of $i$ by $r_0$. An invertible has only noninvertible neighbours, so this is allowed, and the two replacements do not interfere. Both neighbours of $i$ are now noninvertible. Change $i$ to a different compatible noninvertible and back, then undo the replacements. The path has two to six changes. Integrate their times over the ordered simplex. The lower rate bound gives a uniform positive mass.
>
> **⟨2⟩QED.** The probability of no change at $i$ is bounded by $e^{-T}+(1-p_0)^{T/(2\epsilon)}$ for the stated lengths. Adjust the prefactor on bounded lengths.

**⟨1⟩3.** In a block of four consecutive sites let $F$ denote that the middle two are constant. Let $M$ count all changes on the four sites and their two immediate exterior neighbours. For some constant $D_0\ge1$ independent of $N,T$, conditionally on the entire exterior,
$$
         \Pr(F\mid{\rm ext})\ge
             e^{-D_0 T}\,\mathbb E\big[e^{-D_0 M}\mid {\rm ext}\big].   \tag{3}
$$

> **⟨2⟩1.** Map each compatible inner history to one in $F$. Put $r_0$ on both middle sites throughout. On each of the two outer sites keep every noninvertible value and send every invertible to $r_0$. Delete changes whose two new values agree. This gives another compatible history with no new changes.
>
> **Proof.** All four new trajectories are noninvertible. When an exterior neighbour is invertible, its inner neighbour already had the forced noninvertible value and keeps it. The time boundary remains periodic. Compatibility on both sides of any retained change suffices for positivity, including at the two exterior neighbours.
>
> **⟨2⟩2.** Write $H$ for the product of the time densities on these six centres. For a history $x$ and its image $y$,
> $$
>                         H(x)\le e^{D_1(T+M)} H(y).
> $$
>
> **Proof.** Only these centres have variable factors. Compare the diagonal exponentials over time $T$, and bound each deleted rate by $b_+$ and each ratio of retained rates by $b_+/b_-$. Enlarge $D_1$ to be positive.
>
> **⟨2⟩3.** After multiplying the original density by $e^{-D_0 M}$ with $D_0$ sufficiently large, its image density with respect to the ordinary counting and ordered-time measure is at most $e^{D_0T}H(y)$ on $F$.
>
> **Proof.** Fix the ordered retained times and their sites. The inner history had at most $6^4$ initial choices. At each of the $l$ retained inner times there are at most six choices of original target height. For $k$ deleted times one may freely integrate an ordered simplex of volume $T^k/k!$, choosing one of four sites and one of six colours at each time. Merging with the fixed retained times determines their order outside null sets. The change of time coordinates is a permutation on each ordering region. In step 2, $M\ge l+k$, so $D_0-D_1\ge\log6$ absorbs the retained choices. Sum the remaining bound $6^4 e^{D_1T}\sum_{k\ge0}(24T)^k/k!$. Enlarge $D_0$ using $T\ge1$.
>
> **⟨2⟩QED.** Integrate step 3 over the output and divide by the common conditional normalisation. This proves (3) for almost every exterior.

**⟨1⟩4.** For $k=\lfloor N/6\rfloor$ take $k$ disjoint six-site intervals, with the four inner sites of each as the blocks of step 3. Then $\Pr(W)\le\exp(-c_2N e^{-C_2 T})$.

> **⟨2⟩1.** Condition on the complement of the four-site blocks. Their interiors are independent. For block $j$ let $G_j=\{M_j\le LT\}$ using its six-site count and a fixed $L>48J_0+1$. Put $p=\exp(-D_0(1+L)T)$ and $u=\log(1+p)$. Then
> $$
>          \mathbb E\big[\mathbf1_{F_j^{\rm c}} e^{u\mathbf1_{G_j}}
>                                      \mid {\rm ext}\big]\le1.
> $$
>
> **Proof.** There are at least two fixed sites between variable blocks. Each triple and each nearest-neighbour constraint meets at most one variable block, giving the factorisation. Step 3 gives $\Pr(F_j\mid{\rm ext})\ge p\Pr(G_j\mid{\rm ext})$. Expand the exponential.
>
> **⟨2⟩2.** With $M_{\rm all}$ the total count,
> $$
>        \Pr(W)^2\le e^{-uk}\mathbb E e^{u M_{\rm all}/(LT)} .
> $$
>
> **Proof.** A100.1 step 1 implies that $W$ excludes every $F_j$. Multiply the preceding conditional estimates, uncondition and use $\sum_j\mathbf1_{G_j}\ge k-M_{\rm all}/(LT)$. Cauchy–Schwarz gives the stated bound.
>
> **⟨2⟩QED.** In (2) use $s=u/(LT)\le1$ and $e^s-1\le 2s$. Since $k\ge N/12$, the logarithm in step 2 is at most $-uN/24$. Use $u\ge p/2$.

**⟨1⟩QED.** The lower bound in (1) is step 4. Failure requires a constant site by A100.1 step 1. Sum step 2 over $N$ sites for the upper bound. The regimes follow by substitution into (1), using $1-e^{-x}\ge x/2$ on $[0,1]$ for the last assertion.

**Scope.** This is a covering problem. A path counted by $W$ may reverse time and choose a different branch at every site. At $T=A\log N$ even the union over all starting sites of the forward chains in A99.3 has probability tending to zero by its factorial bound. The logarithmic time concerns neither this tagged experiment nor a change of sector nor the size of the energy gap.
