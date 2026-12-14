# Rank of compatible restrictions on full stage algebras

*14 December 2026. [Review and scope](reviews/rank.md).*

**Question.** If the restrictions of one locally cyclic scaling state to the full stage algebras $\mathrm{End}(X^{N})$ of an interval are exactly compatible, how small can their ranks be?

## 1. Setting

Let $\mathcal C$ be a unitary fusion category with simples $\mathrm{Irr}\,\mathcal C$, put $X=\bigoplus_{a}a$ with each simple once, $d=d_X=\sum_ad_a$, $d_{\max}=\max_ad_a$ and $D_z(n)=\dim\mathrm{Hom}(z,X^{n})$. Then
$$A_N=\mathrm{End}(X^{N})\cong\bigoplus_z M_{D_z(N)}\qquad\text{acting on}\qquad\bigoplus_z\mathrm{Hom}(z,X^{N}).$$
The first $m$ cells give $B_m=\mathrm{End}(X^{m})\otimes1_{X^{N-m}}\subset A_N$.

- **(E)** Unital injective $*$-homomorphisms $\iota_N\colon A_N\to\mathfrak A$ into one C$^*$-algebra, compatible along the refinements, with locality controlled up to a bounded lattice collar.
- **(Ω)** A unital representation $\pi$ of $\mathfrak A$ with unit vector $\Omega$ and $\rho_N(y)=\langle\Omega,\pi\iota_N(y)\Omega\rangle$. So the $\rho_N$ are exactly compatible restrictions of one state, not raw states of separate models.
- **(S$_k$)** For a fixed $k\ge1$ and all large $N$ there is a set $\mathcal S_N\subset B(\mathcal H)$ with $\mathcal S_N\Omega$ total and $\pi\iota_N(B_{N-k})\subset\mathcal S_N'$.

(S$_k$) is the use made of a nonempty open patch of the complement, possibly shrinking with $N$, on which $\Omega$ is cyclic. In a fixed interval it needs the last $k$ cells to hold the collar and one open gap. No open-chain seam with this property has been built.

Let $r_N=\sum_z\mathrm{rank}\,\sigma_z$, where $\rho_N=\bigoplus_z\mathrm{Tr}(\sigma_z\,\cdot)$ is the block density matrix.

## 2. Result

**V3 [R, accepted].** Under (E), (Ω) and (S$_k$), for all large $N$,
$$r_N\,\max_zD_z(k)\;\ge\;D_{1}(N-k),\qquad\text{hence}\qquad \frac{d^{\,N-2k-1}}{d_{\max}}\le r_N\le d^{N}\quad\text{and}\quad\lim_{N\to\infty}\frac{\log r_N}{N}=\log d .$$
For $k=1$ this reads $r_N\ge D_1(N-1)\ge d^{N-2}/d_{\max}$. The rate $\log d$ persists for $k=k_N=o(N)$ if (S$_{k_N}$) holds. In particular, if $\mathcal C$ is nontrivial then no pure or subexponential-rank family $\rho_N$ satisfies (E), (Ω) and (S$_k$).

**Proof.** Put $m=N-k$.

*Survival.* Let $b$ be a simple and $p\in\mathrm{End}(X^{m})$ a minimal projection in the $b$-block, with image $\cong b$. The image of $p\otimes1_{X^k}$ is $\cong b\otimes X^{k}$. For each simple $z$ choose a simple $c\subset\bar b\otimes z$. Then $\mathrm{Hom}(z,b\otimes c)\cong\mathrm{Hom}(\bar b\otimes z,c)\ne0$, and $c\subset X$, so $z\subset b\otimes X\subset b\otimes X^{k}$. Hence $p\otimes1$ has a nonzero component in every block of $A_N$. The kernel of $\pi\iota_N$ on $A_N$ is a sum of blocks and is not everything, since $\pi\iota_N$ is unital. So $P=\pi\iota_N(p\otimes1)\ne0$.

*Faithfulness.* If $\rho_N(p\otimes1)=\|P\Omega\|^2=0$ then $PS\Omega=SP\Omega=0$ for all $S\in\mathcal S_N$, so $P=0$. Thus $\rho_N(p\otimes1)>0$ for every minimal $p$ in every block of $\mathrm{End}(X^m)$. In particular $\rho_N$ restricted to the vacuum block $M_{D_1(m)}\otimes1$ has a density matrix of full rank $D_1(m)$.

*Schmidt.* Write $\rho_N=\sum_{i=1}^{r_N}\mu_i\langle\psi_i,\cdot\,\psi_i\rangle$ with $\psi_i\in\mathrm{Hom}(z_i,X^{N})$. Decomposing $X^m$ gives
$$\mathrm{Hom}(z,X^{m}\otimes X^{k})\cong\bigoplus_b\mathrm{Hom}(b,X^{m})\otimes\mathrm{Hom}(z,b\otimes X^{k}),$$
with $\mathrm{End}(X^m)\otimes1$ acting on the first factors. The vacuum summand is $\mathrm{Hom}(1,X^m)\otimes\mathrm{Hom}(z,X^k)$, so each $\psi_i$ restricts on the vacuum block to rank at most $D_{z_i}(k)$. Ranks are subadditive, so $D_1(m)\le r_N\max_zD_z(k)$.

*Counting.* From $X=\bigoplus_aa$ and $\{\bar a\}=\{a\}$ one gets $D_1(n)=\sum_aD_a(n-1)$. From $\sum_aD_a(n)\,d_a=d^{\,n}$ one gets $\sum_aD_a(n)\ge d^{\,n}/d_{\max}$ and $D_z(n)\le d^{\,n}$. So $r_N\ge d^{\,m-1}/(d_{\max}d^{\,k})$ and $r_N\le\sum_zD_z(N)\le d^{N}$. For $k=1$ use $D_z(1)=1$. $\square$

*Remarks [R].* (i) The faithfulness step holds on all of $\mathrm{End}(X^{N-k})\otimes1$, not only its vacuum block. (ii) If the complement of the whole interval is available, so that (S$_0$) holds with $B_N=A_N$, then $\rho_N$ is faithful on $\pi\iota_N(A_N)$. Every surviving block then has full rank, and every $a\otimes X$ contains $z$ by the survival argument. Thus $D_z(N)\ge\sum_aD_a(N-1)=D_1(N)$ gives $r_N\ge D_1(N)$ directly. The padding by $k\ge1$ cells is what an interval without exterior needs.

## 3. Half-$E_8$

For the four simples $1,x,y,t$ of H1 in [half-e8.md](half-e8.md), $d_x=[3]$, $d_y=[5]$, $d_t=\varphi=[5]/[3]$ with $[j]=\sin(j\pi/30)/\sin(\pi/30)$, and $[3]+[5]+\varphi=[13]$, by the row labelled $12$ of the [branching table](half-e8-lifts.md). Hence
$$d=1+[13]\approx10.358,\qquad d_{\max}=[5]\approx4.783 .$$
**[D]** Iterating the fusion matrix of $X$ gives

| $n$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $(D_1,D_x,D_y,D_t)(n)$ | $(1,1,1,1)$ | $(4,9,14,6)$ | $(33,93,150,53)$ | $(329,965,1561,532)$ | $(3387,10000,16180,5480)$ |

in agreement with $D_1(n)=\sum_aD_a(n-1)$. With $k=1$ V3 gives $r_N\ge D_1(N-1)$, for instance $r_6\ge3387$ against $\sum_zD_z(6)=362948$. With $k=2$ it gives $r_N\ge D_1(N-2)/14$.

## 4. Ring refinement

**V3′ [R, accepted under stated assumptions].** Let $H_N=\bigoplus_a\mathrm{Hom}(a,a\otimes X^{N})$, with $\mathrm{End}(X^{m'})$ acting on an arc of $m'<N$ consecutive cells by padding. Assume the arc algebras for $m'\le N-1$ satisfy (E) and (Ω), isotonically under $x\mapsto x\otimes1_X$, and that the arc of $m=N-k$ cells satisfies (S$_k$) with $k\ge2$. If a density matrix $\tau_N$ on $H_N$ reproduces $\rho$ on that arc, then
$$\mathrm{rank}\,\tau_N\;\ge\;\frac{D_1(N-k)}{\dim H_k}.$$
**Proof.** Survival uses the proper arc of $m+1$ cells in place of $A_N$, which is why $k\ge2$. Faithfulness is as before. For the arc after $j$ cells, $\mathrm{Hom}(a,a\otimes X^{j}\otimes X^{m}\otimes X^{k-j})$ has vacuum summand $\mathrm{Hom}(1,X^m)\otimes\mathrm{Hom}(a,a\otimes X^{j}\otimes X^{k-j})$, so the vacuum block of the arc has multiplicity $\dim H_k$ on $H_N$. Schmidt finishes as before. $\square$

**[D]** For half-$E_8$, $\dim H_1=13$, $\dim H_2=111$ and $\dim H_3=1117$.

## 5. Scope

- V3 bounds the rank, whose logarithm is the Rényi entropy of order $0$, of exactly compatible restrictions. It gives no lower bound on von Neumann entropy, entropy density or any eigenvalue. A full-rank state may have arbitrarily small trace distance from a pure state.
- It says nothing about raw finite-stage states. Pure bare ground states whose restrictions approach the compatible ones only after further refinement are not excluded. That question is D4 of [concentration.md](concentration.md), which this note neither uses nor extends.
- It needs the full stage algebras $\mathrm{End}(X^N)$, or for V3′ the arc algebras on $H_N$. With smaller stage algebras the multiplicities change and nothing is claimed.
- **[P]** (S$_k$) is not verified for any lattice family. The fugacity states of V1 in [vacuum.md](vacuum.md) are compatible but fail local cyclicity, so V3 does not apply to them.
