# Low-rank bonds have common zero vectors on every ring

*14 December 2026. [Independent review and scope](reviews/bond-rank.md).*

**Question.** On the full cyclic path space, how small must a positive bond be, channel by channel, before every ring of such bonds has a common zero vector? And what does such a zero vector do to the Fourier modes of the bond?

## 1. Setting

Let $\mathcal C$ be a nontrivial unitary fusion category, $X=\bigoplus_{b\in\mathrm{Irr}}b$ and $N\ge4$. Let $\mathcal H_N$ be the cyclic path space of [virasoro.md §5](virasoro.md), with the map $T\mapsto T_j$ from $\mathrm{End}_{\mathcal C}(X^{\otimes2})$ to bond $j$, a unital $*$-homomorphism. Write
$$\mathrm{End}_{\mathcal C}(X^{\otimes2})=\bigoplus_b\mathrm{End}\,\mathrm{Hom}(b,X^{\otimes2}),\qquad D_b=\dim\mathrm{Hom}(b,X^{\otimes2}).$$
For each $j\in\mathbb Z/N$ take a self-adjoint $h^{(j)}\in\mathrm{End}_{\mathcal C}(X^{\otimes2})$, possibly different for each $j$, shifted so that its least eigenvalue is $0$. Let $P^{(j)}$ be its support projection with blocks $P^{(j)}_b$, put $e_j=(h^{(j)})_j$ and $P_j=(P^{(j)})_j$. Since $T\mapsto T_j$ is a $*$-homomorphism, $P_j$ is the support of $e_j$. Bonds $j,k$ are **neighbours** if $k=j\pm1$.

**Rank condition (B).** $\operatorname{rank}P^{(j)}_b\le D_b/4$ for every $j$ and every simple $b$.

## 2. Results

**R7.** Under (B), $\ker\sum_je_j=\bigcap_j\ker P_j$ is nonzero. More precisely,
$$\dim\bigcap_{j\in\mathbb Z/N}\ker P_j\ \ge\ 2^{1-N}\dim\mathcal H_N .$$

**R7′.** Condition (B) is equivalent to requiring, simultaneously for every bond $j$ and every pair of simples $a,c$, that $\operatorname{rank}(1_a\otimes P^{(j)})\le\frac14\dim\mathrm{Hom}(c,a\otimes X^{\otimes2})$ on $\mathrm{Hom}(c,a\otimes X^{\otimes2})$.

**R7″.** Let $\ell^s_j=\frac N{2\pi}\big(\alpha e_j+s\beta\,i[e_j,e_{j+1}]\big)$ and $L^s_{m,N}=\sum_j\omega^{smj}\ell^s_j+\delta_{m,0}a^s_N$. Then every ground vector $\psi$ of $\sum_je_j$ has $L^s_{m,N}\psi=0$ for $m\ne0$. If (L), (V), (O), (W) of R1 hold along an infinite set of $N$ and ground vectors $\psi_N$ satisfy $\|J_N\psi_N-\Omega\|\to0$ for a unit $\Omega\in\mathcal D$, then $c^+=c^-=0$.

## 3. Proof

**Step 1. One bond, conditioned.** Fix $j$ and simple $a=a_j$, $c=a_{j+2}$. Iterating the unitary $\Phi$ of [virasoro.md §5](virasoro.md) over the middle label $a_{j+1}$ gives a unitary
$$\mathcal H_N\cong\bigoplus_{a,c}V_{ac}\otimes R_{ac},\qquad V_{ac}=\mathrm{Hom}(c,a\otimes X^{\otimes2}),$$
where $R_{ac}$ collects the other $N-2$ vertex spaces and the labels $a_{j+3},\dots,a_{j-1}$. Here $P_j=\bigoplus(1_a\otimes P^{(j)})\otimes1$. Let $k$ be neither $j$ nor a neighbour of $j$. Since $N\ge4$, bond $k$ uses sites disjoint from $\{j,j+1\}$ and changes only the label at position $k+1\notin\{j,j+1,j+2\}$. So $P_k=\bigoplus1\otimes Q^{ac}_k$ with $Q^{ac}_k$ acting on $R_{ac}$. For a set $T$ of such bonds,
$$K(T):=\bigcap_{k\in T}\ker P_k=\bigoplus_{a,c}V_{ac}\otimes K^{ac}_T ,$$
because $\ker(1\otimes Q)=V\otimes\ker Q$ and $(V\otimes A)\cap(V\otimes B)=V\otimes(A\cap B)$.

Resolve $V_{ac}\cong\bigoplus_b\mathrm{Hom}(c,a\otimes b)\otimes\mathrm{Hom}(b,X^{\otimes2})$ by $g\otimes u\mapsto(1_a\otimes u)g$, a unitary by the argument for $\Phi$. Then $1_a\otimes P^{(j)}$ acts as $\bigoplus_b1\otimes P^{(j)}_b$, so
$$\frac{\operatorname{rank}(1_a\otimes P^{(j)})}{\dim V_{ac}}=\frac{\sum_bN_{ab}^c\operatorname{rank}P^{(j)}_b}{\sum_bN_{ab}^cD_b}\le\frac14\quad\text{under (B)}.$$
Summing over $(a,c)$ gives $\dim P_jK(T)\le\frac14\dim K(T)$. With $a=1$ the ratio is $\operatorname{rank}P^{(j)}_c/D_c$, which proves R7′ in both directions.

**Step 2. One recursion.** Write $d(S)=\dim K(S)$. Let $j\notin S$ and $T=S\setminus\{j-1,j+1\}$. Then $P_j$ commutes with every $P_k$, $k\in T$, and $K(S)\subseteq K(T)$. Rank–nullity for $P_j$ restricted to $K(S)$ gives
$$d(S\cup\{j\})\ \ge\ d(S)-\dim P_jK(S)\ \ge\ d(S)-\dim P_jK(T)\ \ge\ d(S)-\tfrac14\,d(T). \tag{1}$$

**Step 3. Segments.** A segment is a set of $l\le N-1$ cyclically consecutive bonds. Put $g_l=\frac{l+2}{2(l+1)}$, so $g_1=\frac34$ and $g_l=1-\frac1{4g_{l-1}}$. *Claim:* for a segment $I$ of length $l$ and an end bond $j$ of $I$, $d(I)\ge g_l\,d(I\setminus\{j\})>0$. For $l\le2$, (1) with $T=\varnothing$ and $d(\{k\})\ge\frac34d(\varnothing)$ gives it. For $l\ge3$, the outer neighbour of $j$ lies outside $I$, as $l\le N-1$, so $T$ is $I\setminus\{j\}$ minus its end bond next to $j$. By induction $d(I\setminus\{j\})\ge g_{l-1}d(T)$, and (1) gives $d(I)\ge(1-\frac1{4g_{l-1}})d(I\setminus\{j\})=g_l\,d(I\setminus\{j\})$. Telescoping along $\{1\},\{1,2\},\dots$,
$$d(\{1,\dots,l\})\ \ge\ d(\varnothing)\prod_{k=1}^lg_k=\frac{l+2}{2^{l+1}}\,d(\varnothing).$$

**Step 4. Closing the ring.** Let $I=\{1,\dots,N-1\}$ and add bond $N$. Its $T$ is $\{2,\dots,N-2\}$. By Step 3, applied first to the end $N-1$ of $I$ and then to the end $1$ of $\{1,\dots,N-2\}$, $d(I)\ge g_{N-1}g_{N-2}\,d(T)=\frac{N+1}{4(N-1)}d(T)$. So (1) gives
$$d(\mathbb Z/N)\ \ge\ \Big(1-\frac{N-1}{N+1}\Big)d(I)\ \ge\ \frac2{N+1}\cdot\frac{N+1}{2^N}\,d(\varnothing)=2^{1-N}\dim\mathcal H_N ,$$
and $\dim\mathcal H_N>0$ because the all-unit path is nonzero. This proves R7. Every $e_j\ge0$, so a ground vector has $\sum\|e_j^{1/2}\psi\|^2=0$ and $e_j\psi=0$ for every $j$.

**Step 5. Modes.** Each term of $\ell^s_j$ ends in some $e_k$ acting on $\psi$, so $\ell^s_j\psi=0$ and $L^s_{m,N}\psi=0$ for $m\ne0$. The rest of R7″ is §3 of [the colouring argument](vacuum-bond.md) verbatim, which uses only this annihilation and no hypothesis on $N$ modulo $4$. $\square$

**Remark.** For rank fractions $p$ the same recursion gives $d(\mathbb Z/N)\ge Z_{C_N}(-p)\,d(\varnothing)$, with $Z$ the independence polynomial, provided $Z_{P_l}(-p)>0$ for $l\le N-1$, as in Shearer's bound [SMLM]. At $p=\frac14$, $Z_{C_N}=2^{1-N}$.

## 4. Half-$E_8$ and scope

For half-$E_8$ ([half-e8.md](half-e8.md), H1, H9(3)) $D=(4,9,14,6)$ on $(1,x,y,t)$, so (B) allows ranks up to $(1,2,3,1)$. That is rank in **every** channel, total $7$ of $33$. The cup projector $p=vv^*$ of [virasoro.md §5](virasoro.md) passes. The negative seed $-p$ fails, since after the shift it becomes $1-p$ of rank $3$ in the unit block. The test is inconclusive if any one block exceeds its corresponding cap. Since $\dim\mathcal H_4=11519$, R7 leaves at least $1440$ zero vectors at $N=4$.

The [colouring argument R6](vacuum-bond.md) allows full rank $4$ but only in the unit block, and exhibits zero sectors combinatorially. R7 counts dimension, allows every block and is uniform in $N\ge4$. Neither contains the other.

The rank condition is sufficient only. Other signs, sectors, site objects and mode-dependent regulators require separate arguments. The last step requires a vector limit of exact ground vectors.

## References

- [AKS] A. Ambainis, J. Kempe, O. Sattath, *A quantum Lovász local lemma*, J. ACM 59 (2012) 24, [arXiv:0911.1696v1](https://arxiv.org/pdf/0911.1696v1#page=8). Used: Theorem 14, p. 8, and Lemma 15, p. 9, whose induction Step 2 follows; Lemma 11, p. 7, where independence comes from disjoint qubits; p. 8, that only R-independence is needed.
- [SMLM] O. Sattath, S. C. Morampudi, C. R. Laumann, R. Moessner, *When a local Hamiltonian must be frustration-free*, PNAS 113 (2016) 6433, [arXiv:1509.07766v2](https://arxiv.org/pdf/1509.07766v2#page=2). Used: Theorem 1, p. 2, the quantum Shearer bound $R(\ker H)\ge Z(G,-p)$ for projectors on qudits.
- Both papers derive independence from a tensor product of site spaces. Here the path space is not one. Step 1 replaces that with a direct sum over the two outer labels, which gives only the inequality $\dim P_jK(T)\le\frac14\dim K(T)$. Step 2 needs no more than that. No novelty is claimed for the recursion.
- [virasoro.md](virasoro.md) §5 for $\Phi$ and locality, and R1. [vacuum-bond.md](vacuum-bond.md) §3 and R6.
