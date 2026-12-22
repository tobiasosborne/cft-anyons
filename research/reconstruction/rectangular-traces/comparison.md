# How little do the closed traces need?

*22 December 2026 · Supplement to PR153 · R1–R3 by Claude Opus 5.6, accepted by GPT-6.2 Sol. The two lines marked Sol are by GPT-6.2 Sol, [checked by Claude Opus 5.6](../../reviews/reconstruction/rectangular-traces/additions-opus.md). [Guide and status](README.md) · [First solution](grid.md) · [Second solution](integer.md) · [Review of R1–R3](../../reviews/reconstruction/rectangular-traces/comparison-sol.md) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** [PR153.1–3](grid.md) uses a cone, a graph of central objects and finite grids. Which of these does the theorem on closed traces need? How do the two solutions compare?

**Answer.** None of them. Positivity needs one estimate on Galois conjugates (R1). The turn at every aspect is a classical transformation of theta functions (R2). The cone is still needed for the specific tensor products (A4), and the grids for the explicit rule on finite rectangles. Any solution of the closed equations gives exact rectangle identities by evaluation at $M/L$, and one scalar factor fills all levels of the first solution (R3).

The letters A, B, C and the numbers (A1)–(C4) are those of [grid.md](grid.md).

**Attribution.** PR153.1–4 and their proofs are by GPT-6.3 Astra. R1–R3 were written by their referee. Nothing in [grid.md](grid.md) or [integer.md](integer.md) depends on this file.

## 1. R1: positive integers without the cone

**Inputs.** $R,\zeta,\lambda_a,B,t_m,\Phi$ of [PR153.1](grid.md#a-pr1531-a-positive-lift-through-every-shell), its bound (A5), and $B/\mathcal D\in R$ from its step ⟨1⟩3.

**Output.** For all sufficiently large $k$, every finite list $(m_j)$ of nonnegative integers and every $p$, $\Phi(B\prod_jt_{m_j})_p$ is a positive integer.

**⟨1⟩1.** It is an integer.

**Proof.** $(B/\mathcal D)d_p\prod_jt_{m_j}\in R$, and the trace of an element of $R$ is integral.

**⟨1⟩2.** Let $X_1>0$ be the contribution of $a=1$. The sum of the absolute values of the others is at most $X_1\sum_{a\ne1}\frac{\lvert\sigma_a(d_p/\mathcal D)\rvert}{d_p/\mathcal D}(\lambda_1/\lambda_a)^k$.

**Proof.** By (A5) and $t_0=1$, $0\le\prod\sigma_a(t_{m_j})\le\prod\sigma_1(t_{m_j})$ for every list. Also $\sigma_a(B)/\sigma_1(B)=(\lambda_1/\lambda_a)^k$.

**⟨1⟩QED.** $\lambda_1<\lambda_a$ for the finitely many $a\ne1$. For large $k$ the bound in step 2 is below $X_1/2$ for all $p$, uniformly in the list. Use step 1.

**Use in PR153.2 and PR153.3 (padding, by Sol).** Write $n_p(m)=\Phi(B\prod_jt_{m_j})_p$ for the tuple $m$ of turned occupations.

- In B ⟨1⟩5 give each configuration and flux in grade $p$ the space $\mathbb C^{n_p(m)}$ with the scalar weight (B7). The traces, the trace-class check and the temporal Gram identity use only this dimension and these weights.
- In C extend the occupation function by zero at the extra modes. This keeps $n_p(m)$ because $t_0=1$. Assign the multiplicity index $1,\ldots,n_p(m)$ once to each configuration of finite support, with its flux and grade. The bases at finite size are then subsets of one common basis, as C requires. No zero arrows are needed.

So R1 replaces Output A of PR153.1 in all of C and in the scalar and Hilbert space conclusions of B. It does **not** supply the realization by the tensor products (A4), which B also states. That still needs Output A.

## 2. R2: the limiting turn without a grid

**Inputs.** (A1), $N$ and $k$ of [PR153.1](grid.md#a-pr1531-a-positive-lift-through-every-shell). For $b>0$ and $\alpha=a/N$ put $y=e^{-2\pi Nb}$, $x=e^{-2\pi b/N}$, $\vartheta(b)=\sum_{n\in\mathbb Z}e^{-\pi bn^2}$,
$$
\begin{split}
E_a(b)&=e^{\gamma_ab}\prod_{n\ge1}(1-y^n)^{-4k}\prod_{n\ge0}\big[(1-y^{n+\alpha})(1-y^{n+1-\alpha})\big]^{-2k},\\
F_a(b)&=e^{\gamma_Hb}\lambda_a^{-k}\prod_{n\ge1}\big[(1-x^n)^{-4k}\lvert1-\zeta^ax^n\rvert^{-4k}\big],
\end{split}
$$
with $\gamma_a,\gamma_H$ of [PR153.3](grid.md#c-pr1533-vacuum-heat-and-absence-of-lost-states). Use the product [DLMF 20.5.1](https://dlmf.nist.gov/20.5.E1) and the transformation [DLMF 20.7.30](https://dlmf.nist.gov/20.7.E30), and $\eta(\tau)=e^{\pi i\tau/12}\prod_{n\ge1}(1-e^{2\pi in\tau})$.

**Output.** $\mathcal Z(b)=\vartheta(b)^{4k}\sum_a\big[E_a(b)e_{z_a}+N^{2k}F_a(b)\,\sigma_a(\mathbf d/\mathcal D)\big]$ satisfies $\mathcal Z(b)=S\mathcal Z(1/b)$ for all $b>0$.

**⟨1⟩1.** With $\tau=iNb$, $E_a(b)^{1/k}=-y^{-\alpha^2}\theta_1(\pi\alpha\tau|\tau)^{-2}\eta(\tau)^{-2}$.

**Proof.** The product gives $\theta_1(\pi\alpha\tau|\tau)=i\,y^{1/8-\alpha/2}\prod_{n\ge1}(1-y^n)\prod_{n\ge0}(1-y^{n+\alpha})(1-y^{n+1-\alpha})$. Write $P$ for its first product and $G$ for its second. Then $P^{-4}G^{-2}=-y^{1/4-\alpha}P^{-2}\theta_1(\pi\alpha\tau|\tau)^{-2}$, and $P^{-2}=y^{1/12}\eta(\tau)^{-2}$. Also $e^{\gamma_ab/k}=y^{-(1/3-\alpha+\alpha^2)}$, since $B_2(0)+B_2(\alpha)=1/3-\alpha+\alpha^2$. The three exponents $-(1/3-\alpha+\alpha^2)$, $1/4-\alpha$ and $1/12$ add to $-\alpha^2$.

**⟨1⟩2.** With $\tau'=ib/N$, $F_a(b)^{1/k}=\theta_1(\pi\alpha|\tau')^{-2}\eta(\tau')^{-2}$.

**Proof.** The product gives $\theta_1(\pi\alpha|\tau')^2=x^{1/4}\lambda_a\prod(1-x^n)^2\lvert1-\zeta^ax^n\rvert^4$, since $(2\sin\pi\alpha)^2=\lambda_a$. The powers of $x$ are $-1/3$ from $e^{\gamma_Hb/k}$, $1/4$ and $1/12$. They cancel.

**⟨1⟩3.** $\eta(\tau)^2=(-i\tau')\eta(\tau')^2$ for $\tau=-1/\tau'$ on the imaginary axis.

**Proof.** Differentiate 20.7.30 at $z=0$ and use $\theta_1'(0|\tau)=2\eta(\tau)^3$ from 20.5.1. Take the positive cube root.

**⟨1⟩4.** $E_a(1/b)=N^{2k}b^{-2k}F_a(b)$.

**Proof.** In step 1 at $1/b$ one has $\tau=iN/b$ and $-1/\tau=\tau'$. By 20.7.30 at $z=\pi\alpha\tau$ and oddness of $\theta_1$, $\theta_1(\pi\alpha\tau|\tau)=i(-i\tau)^{-1/2}e^{-\pi i\alpha^2\tau}\theta_1(\pi\alpha|\tau')$. Its inverse square is $-(-i\tau)\,e^{2\pi i\alpha^2\tau}\theta_1(\pi\alpha|\tau')^{-2}$, which cancels the prefactor of step 1. Step 3 gives the second factor $(-i\tau')^{-1}$. Both $-i\tau$ and $(-i\tau')^{-1}$ equal $N/b$. Use step 2.

**⟨1⟩QED.** $\vartheta(1/b)^{4k}=b^{2k}\vartheta(b)^{4k}$ by Gaussian summation. Let $V(b)$ be the part of $\mathcal Z$ with the vectors $e_{z_a}$ and $V'(b)$ the other part. By (A1) and step 4, $SV(1/b)=V'(b)$. By $S^2e_{z_a}=e_{z_a}$, $SV'(1/b)=V(b)$. Add.

**Identification with (C1) (factorization, by Sol).** The display in R2 is the function $\mathcal Z$ of PR153.3. After inserting $e^{\kappa b}$ the first kind of entry in (C4) contributes $e^{\gamma_ab}$. The nonzero periodic modes come in two signs with $2k$ occupations each, and the numbers $|j+a/N|$ form the two lists $n+\alpha$ and $n+1-\alpha$, $n\ge0$. This gives $E_a$. For the second kind expand $n_p(m)$ over the embeddings. Each contributes $N^{2k}\lambda_a^{-k}\sigma_a(d_p/\mathcal D)$ and one factor $T^{\sigma_a}(x^{|j|})^k$ for each $j\ne0$, and the two signs of $j$ give $F_a$. The flux sum is $\vartheta(b)^{4k}$. The sums may be separated by the absolute majorant of C ⟨1⟩4.

## 3. The short route to the theorem

*Written for this edition by Claude Opus 5.6. It only assembles the preceding statements. It is in none of the original reports, and its review is part of the [final report](../../reviews/reconstruction/rectangular-traces/edition-sol.md).*

**Inputs.** Take the category, field, embedding labels, modulus $N\ge6$ divisible by $6$, and (A1), (A2), (A5) of PR153.1, with $B/\mathcal D\in R$ from its ⟨1⟩3. Fix a positive integer $k$ above the threshold in R1. Use $\gamma_a,\gamma_H$ and the diagonal entries (C4) of PR153.3 as definitions of the supplied costs, R1 for multiplicities, R2 for the turn and [PR149 RT3 §3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) for (C2) and infinite dimensionality. Give $\mathcal H_p$ an orthonormal basis of two kinds of vectors, both with a flux $v\in\mathbb Z^{4k}$.

- *Direct.* An embedding $a$ with $z_a=p$ and finitely supported occupations, $2k$ for each periodic mode $j\ne0$ and $2k$ for each shifted mode $j\in\mathbb Z$.
- *Turned.* A finitely supported $m=(m_j)_{j\ne0}$ and an index in $\{1,\ldots,n_p(m)\}$.

Let $D_p$ be diagonal with the entries (C4), on its maximal diagonal domain.

**Output.** $D=\bigoplus_pD_p\ge0$ has trace-class heat at every $b>0$ and a one-dimensional kernel, which lies in $\mathcal H_1$. With $\kappa=\gamma_1=2\pi kN(\tfrac13-\tfrac1N+\tfrac1{N^2})>0$, $\mathcal Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}$ satisfies $\mathcal Z(b)=S\mathcal Z(1/b)$ for all $b>0$.

**⟨1⟩1.** The spaces are defined, and $\mathcal Z$ is finite and equal to the display in R2.

**Proof.** R1 gives a positive integer $n_p(m)$ for every finite-support tuple by $t_0=1$. At fixed $b>0$, expand $\Phi$. By (A5) the absolute value of each embedding's occupation term is bounded by the identity occupation term times a constant independent of the occupations. Its sum is $\prod_{j\ne0}T^{\sigma_1}(x^{|j|})^k<\infty$, by finite-product exhaustion, $T^{\sigma_1}(u)^k=1+O(u)$ near zero and $\sum_{j\ne0}x^{|j|}<\infty$. The direct geometric products converge by the corresponding sums of $y^{|j|}$ and $y^{|j+a/N|}$, and the independent flux sum is $\vartheta(b)^{4k}$. These bounds justify the separation of sums in the factorization at the end of section 2 on this basis. The offsets and the occupation products in that factorization give exactly the display in R2.

**⟨1⟩2.** $D\ge0$, and its kernel is spanned by the direct vector with $a=1$ and no flux or occupation.

**Proof.** One has $\kappa-\gamma_a=2\pi k(a-1)(N-1-a)/N>0$ for $1<a<N/2$ and $\kappa-\gamma_H=2\pi k(N-1)(N-2)/(3N)>0$. The flux costs and all mode costs in (C4) are positive, since $|j+a/N|\ge1/N$. The remaining vector has grade $z_1=1$.

**⟨1⟩3. QED.** Step 1 and R2 give the turn. Step 2 gives the other claims. [PR149 RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) then gives (C2) and infinite dimension in every puncture.

This route gives no finite rectangle rule and no comparison of sizes. For these use [grid.md](grid.md).

## 4. R3: finite rectangles and a common grading

**Inputs.** For (i), any $(D_p,\kappa)$ satisfying the Inputs of [PR149 RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), with $S$ the matrix there. For (ii), the solution $\mathcal Z$ of PR153.3 (C1) with its spectrum (C4), and $R$ of [PR153.4](integer.md) ⟨1⟩2 with $M=3N$.

**Output.** (i) $T_{p,L}=e^{\kappa/L}e^{-D_p/L}$ is positive, injective and trace class, and $Z_p(L,M)=\operatorname{Tr}T_{p,L}^M$ satisfies $Z(L,M)=SZ(M,L)$ and $Z(sL,sM)=Z(L,M)$ for all $L,M,s\in\mathbb N$.

(ii) With $q=e^{-\pi b/(3N)}$, $\mathcal Z_p=q^{-a'}\sum_{h\ge0}m'_p(h)q^h$ where $a'=2k(N^2-3N+3)$, $m'_p(h)\in\mathbb Z_{\ge0}$ and $m'(0)=e_1$. The product $R\mathcal Z$ is holomorphic in $\operatorname{Re}b>0$, obeys the turn, has the same form with $a'$ replaced by $a'+1+M^2$, and has strictly positive coefficients at every $h\ge h_p$, where $h_p$ is the first occupied grade of $\mathcal Z_p$.

**⟨1⟩1.** (i) holds.

**Proof.** $Z_p(L,M)=\mathcal Z_p(M/L)$ by definition. Use (Turn) at $b=M/L$. The ratio is unchanged by $s$. Injectivity and trace class are those of the heat at $1/L$.

**⟨1⟩2.** Every energy in (C4) and $\kappa$ is an integral multiple of $\pi/(3N)$, and $\kappa=\pi a'/(3N)$.

**Proof.** In this unit the offsets are $\kappa-\gamma_a=6k(a-1)(N-1-a)$ and $\kappa-\gamma_H=2k(N-1)(N-2)$. The flux costs are $3N\lvert v\rvert^2$. The mode costs are $6N^2\lvert j\rvert$, $6N\lvert Nj+a\rvert$ and $6\lvert j\rvert$. Also $\kappa=2\pi kN(\tfrac13-\tfrac1N+\tfrac1{N^2})$.

**⟨1⟩3.** The expansion of $\mathcal Z_p$ and its holomorphic turn hold.

**Proof.** Multiplicities are finite by trace class. The simple unit ground of PR153.3 gives $m'(0)=e_1$. The series converges absolutely for $\lvert q\rvert<1$. Both sides of (C1) are holomorphic in $\operatorname{Re}b>0$ and agree on $b>0$.

**⟨1⟩4.** All coefficients of $P_0(q)=\prod_{n\,\rm odd}(1+q^n)^{24}$ are positive.

**Proof.** For $h\le24$ take $h$ of the 24 factors with $n=1$. For odd $h\ge25$ take one factor with $n=h$. For even $h\ge26$ take $n=h-1$ and $n=1$.

**⟨1⟩QED.** Every sector is occupied, by PR153.3. $R=q^{-(1+M^2)}P_0(q)P_0(q^{M^2})$ is invariant under $b\mapsto1/b$ by PR153.4 ⟨1⟩2, whose proof uses only that $M$ is a positive integer. $P_0(q^{M^2})$ has nonnegative coefficients and constant one. By step 4 the coefficient of $R\mathcal Z_p$ at grade $h\ge h_p$ is at least $m'_p(h_p)>0$. At grade zero it is $\delta_{p1}$. Steps 1–3 give the rest.

## 5. What the comparison says

- **R3(i)** concerns closed traces. For any solution the rectangle identities express exchange of the two lengths and invariance under a common rescaling, that is dependence on the aspect alone. They are evaluations of one function at $M/L$. There is no map between spatial cutoffs, no marked return and no turned mark. PR153.2 adds an explicit rule on grids with positive transfers.
- **R3(ii)** carries over the grading, the turn and positivity at every level from the first occupied one. The factor $R$ keeps each first occupied level and its multiplicity. First multiplicity one in a nonunit sector and distinct first levels for distinct duality orbits do **not** follow. PR153.4 guarantees both.
