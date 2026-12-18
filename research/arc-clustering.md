# Do separated hot measurements become independent?

*18 December 2026. A56, by GPT-6.3 Astra. [Review record](reviews/arc-clustering.md).*

**Question.** Can the spatial gluing comparison bound the covariance of two arbitrary measurements without assuming a limiting conformal theory?

**Idea.** Use many disjoint bands for the no-connection test in space. Its probability is then close to one. The normalised spatial transfer has only one direction left in a long empty strip.

## 1. Removing one eigenvalue

**Inputs.** Use [A52 §§1–2](turned-ring.md) and [A53 §§1–2](arc-heat.md), including the crossing input of [A44 §1](critical-rectangles.md), with $1<d\le2$. Keep $T$ fixed while the mesh count $M$ tends to infinity, $h=T/M$. At circumference $l$ use $R_w$ of A52.2, $\lambda_M=\|R_1\|>0$, $Z_M(l,T)$ of A53.1 and $P_M$ a projection onto one unit top eigenvector of $R_1$. Put $P_{1,M}=P_M$, $P_{w,M}=0$ for $w\ne1$, and $S_w=R_w/\lambda_M$.

**Output A56.1.** There are $K,c,T_0,L_0>0$ depending only on the categorical data and crossings such that, for $T\ge T_0$, $l\ge L_0T$,
$$
 \limsup_{M\to\infty}
 \left(\left|Z_M(l,T)/\lambda_M^l-1\right|
            +\sum_w\|S_w^l-P_{w,M}\|_1\right)\le K e^{-cl/T}.           \tag{1}
$$

**⟨1⟩1.** For the probability of [A53.1 ⟨1⟩3](arc-heat.md),
$\liminf_M p_M(l,T)\ge1-K_1e^{-c_1 l/T}$.

**Proof.** In A53.1 step 4 place $\lfloor l/\lceil T\rceil\rfloor-2$ disjoint bands strictly inside the cut strip. A blue path joining the two ends before gluing would cross every band in space. The joint event of these crossings of the separate bands has limiting probability given by A53.1 step 1, applied to this finite list at fixed $l,T$. In the continuous torus law a red circuit winding in time in any one band prevents the blue crossing there. The conditional probability of that circuit given the outside of its band is at least $p>0$ by [A48.2 ⟨1⟩4, ⟨2⟩1](charged-heat.md). Successive conditioning bounds the probability of no such circuit by $(1-p)^{\lfloor l/\lceil T\rceil\rfloor-2}$. Choose the thresholds large enough for the rectangles and for the band count to be at least $l/(4T)$.

**⟨1⟩2.** For each $w$,
$$
        \lim_{M\to\infty}\frac{\operatorname{Tr} R_w^l}{Z_M(l,T)}
                          =\mathbf1_{\{w=1\}}+O(e^{-c_2 l/T}) .
$$

**Proof.** A53.2 steps 1–2 and A53.1 step 1 give the limit $G_w^l(1,T)/Z(l,T)$. Before the turn the vector of normalised traces is $\mathbf d/\mathcal D+O(e^{-c_2 l/T})$. Apply $C\mathbf d=\mathcal D e_1$ from A52.1. Constants are uniform in the indicated range.

**⟨1⟩3.** $\lambda_M^l/Z_M(l,T)$ has lower and upper limits between $1-K_2e^{-c_3 l/T}$ and $1+K_2 e^{-c_3 l/T}$.

**Proof.** The lower bound is step 1 and A53.1 (3). For the upper bound use $\lambda_M^l\le\operatorname{Tr}R_1^l$ and step 2.

**⟨1⟩QED.** Increase $L_0$ so the lower bound is at least $1/2$. Invert and combine steps 2 and 3. Since $S_w^l-P_{w,M}\ge0$, its trace norm is its trace, even if the top eigenvalue was initially multiple. Sum over the fixed finite list.

## 2. Two separated arcs

**Inputs.** Use §1 with the finite Gibbs states $\omega_{z,N,\beta}$ of A53.2. Take two disjoint word arcs of lengths $a,b$ with gaps of lengths $j,k$ on the two sides, $N=a+j+b+k$. Write $m=\min(a,b,j,k)$, $T=N\beta$. Shorter supports may first be padded by identities. Use the same time cut for both insertions.

**Output A56.2.** If $T\ge T_0$ and $m\ge L_0 T$, after increasing the thresholds and $K$ when needed,
$$
 \sup_{\|A\|,\|B\|\le1}
 \left|\omega_{z,N,\beta}(AB)-
          \omega_{z,N,\beta}(A)\omega_{z,N,\beta}(B)\right|
                         \le K e^{-cm/T}.                              \tag{2}
$$
This holds for the full categorical word algebras on the two arcs, uniformly over $z$ and the sizes. In particular at fixed positive fractions one may take $N$ large at fixed small $\beta$ and then $\beta\downarrow0$.

**⟨1⟩1.** Let $V_w(A)$ be the operator of the inserted $a$-column strip of A52.2 step 3 divided by $\lambda_M^a$, and define $V_w(B)$ with $b$ columns. Their Hilbert–Schmidt norms are uniformly bounded in the mesh limit.

**Proof.** The square of the first norm is $g_w^{2a}(A\otimes A^{\rm r})/\lambda_M^{2a}$. The numerator divided by $Z_M(2a,T)$ has upper limit at most a fixed constant by [A53.2 ⟨1⟩3, ⟨2⟩1](arc-heat.md) and A53.1 step 1. Use (1) at $2a$. The same argument applies at $2b$. The limit in $M$ is taken for each fixed grid circumference and insertion. The bounds after this limit depend on neither.

**⟨1⟩2.** With $x_M(A)=\operatorname{Tr}(P_M V_1(A))$ and the corresponding $x_M(B)$,
$$
 \limsup_{M\to\infty}
 \left|g_w^N(AB)/\lambda_M^N-
          \mathbf1_{\{w=1\}} x_M(A)x_M(B)\right|
                           \le K_3 e^{-cm/T}.                          \tag{3}
$$

**Proof.** The normalised trace is $\operatorname{Tr}(V_w(A) S_w^k V_w(B) S_w^j)$, naming the gaps in the resulting cyclic order. This is the band composition of A52.2, with a turned seam away from the insertions. Use (1) to replace each intervening power by $P_{w,M}$ in trace norm. The other factors have bounded operator norms in the upper limit by step 1 and (1). The rank-one product gives (3). The same estimate with an identity coupon in one or both strips uses $V_w(1)=S_w^a$ or $S_w^b$ and $x_M(1)=1$.

**⟨1⟩3.** In the original direction the four traces, divided by $\lambda_M^N$, differ from
$$
          (d_z/\mathcal D)\big(x_M(A)x_M(B),x_M(A),x_M(B),1\big)
$$
by at most $K_4 e^{-cm/T}$ in upper limit in each entry.

**Proof.** Apply $C^{-1}$ of A52.1 to step 2, using its unit column. The four traces use the insertions $AB,A,B,1$ on the same ring.

**⟨1⟩QED.** The fourth entry is bounded away from zero at sufficiently large $L_0$. Divide the first three by the fourth and subtract the product. The leading terms cancel and $x_M(A),x_M(B)$ are bounded by step 1. The original trace ratios converge at fixed $N,T$ by A53.2 step 1, so no limit for the individual $x_M$ is required. The resulting bound is independent of the contractions. Take their supremum last.

**Scope.** This is a high-temperature estimate in scaled units. The microscopic imaginary-time length $N\beta$ must still be large. It gives no rate in the mesh count and uses no spacetime rotation symmetry of a limiting theory.
