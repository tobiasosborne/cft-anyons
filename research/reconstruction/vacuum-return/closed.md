# What do the closed traces of one positive rule decide about its vacuum?

*22 December 2026. PR151, closed part (VR0–VR2), by Claude Opus 5.6. [Guide and status](README.md) · [Doubling](doubling.md) · [Limits](limits.md)*

**Question.** A positive transfer on every puncture has closed traces that the quarter turn exchanges. Which statements about ground states follow from this alone, for an arbitrary unitary fusion category?

**Answer.** The turn puts a top eigenvalue in the unit puncture. An exact return has a scalar $\kappa\ge0$, and $\kappa=0$ only if the generator vanishes. At bounded unit heat the nonzero values of $\kappa$ stay away from zero. One ratio of unit traces measures the weight of the charges. None of this makes the joint ground simple, since a constant record satisfies every condition for every category.

## 1. Families of transfers

**Category.** $\mathcal C$ is a unitary fusion category with more than one simple object, $p$ runs over the simple objects of $Z(\mathcal C)$, $d_p\ge1$ is the dimension, $d_1=1$, and $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2\ge2$. Thus $\sum_pd_p^2=\mathcal D^2$. $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace). By A52.1, [A78.1](../../present-dimensions.md) and the inputs of [PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer)
$$
 C\mathbf d=\mathcal D e_1,\qquad C_{1p}=C_{p1}=\frac{d_p}{\mathcal D},\qquad |C_{pq}|\le\frac{d_pd_q}{\mathcal D}.             \tag{1}
$$

**Data (F).** $\mathcal N\subset\mathbb N$ is nonempty with $2\mathcal N\subset\mathcal N$. For $n\in\mathcal N$ and each $p$ let $T_{p,n}\ge0$ act on a finite-dimensional Hilbert space, possibly zero, with $T_n=\bigoplus_pT_{p,n}\ne0$. Put $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$ for real $m>0$, with $0^m=0$. The number $n$ is the circumference and $m$ the time. Assume
$$
 \textbf{(Turn)}\qquad Z_p(n,m)=\sum_qC_{pq}Z_q(m,n)\qquad(n,m\in\mathcal N).                                                 \tag{2}
$$

**Notation.** $\lambda_n=\|T_n\|$, $\Lambda_n=\log\lambda_n$, $J(n,m)=\sum_pd_pZ_p(n,m)$ and
$$
 Q_n(m)=\lambda_n^{-m}J(n,m),\qquad q_n(m)=\lambda_n^{-m}Z_1(n,m).
$$
$Q_n$ is the *joint* sum and $q_n$ the *unit* sum. Both are nonincreasing in $m$. An eigenvalue of $T_{p,n}$ has *weight* $d_p\ge1$ in $Q_n$.

**Output VR0.** *(i) For $n,m\in\mathcal N$: $Z_p(n,m)\le d_pZ_1(n,m)$ and*
$$
 J(n,m)=\mathcal D\,Z_1(m,n),\qquad Z_1\le J\le\mathcal D^2Z_1 .                                                              \tag{3}
$$
*(ii) $\lambda_n$ is an eigenvalue of $T_{1,n}$. So $q_n\ge1$ and $Q_n\ge1$. Moreover $Q_n(n)=\mathcal D\,q_n(n)\ge\mathcal D$.*

*(iii) $\lambda_{2n}\le\lambda_n^2$.*

*(iv) Every $\mathcal C$ has data (F) from one local rule. Let $u$ be symmetrically self-dual with $uu$ generating and containing $1$, as in PR10 §1. Let $F\in\operatorname{End}(uu)$ satisfy $F\ge0$ and $S(F)=F$. On $K_{p,n}=\operatorname{Hom}(Fp,u^{2n})$ let $A$ and $B$ be the products of the translates of $F$ on the pairs inside the cells and across the cells. Put $T_{p,n}=A^{1/2}BA^{1/2}$. If $T_n\ne0$ for every even $n\ge4$, these $T_{p,n}$ satisfy (F) on the even $n\ge4$. This is so for $F\ge1$, for example $F=1+RR^*$.*

**⟨1⟩1.** (i) holds.

**Proof.** The first row of (2) is $Z_1(m,n)=\mathcal D^{-1}\sum_qd_qZ_q(n,m)$. By (1) and $Z_q\ge0$, $Z_p(n,m)\le\sum_q\mathcal D^{-1}d_pd_qZ_q(m,n)=d_pZ_1(n,m)$. Multiply by $d_p$ and sum.

**⟨1⟩2.** (ii) holds.

**Proof.** Take $m$th roots of $Z_p(n,m)\le d_pZ_1(n,m)$ and let $m\to\infty$ in $\mathcal N$. So $\|T_{p,n}\|\le\|T_{1,n}\|$. The last claim is (3) at $m=n$.

**⟨1⟩3.** (iii) holds.

**Proof.** For $m\in\mathcal N$, $Z_1(m,2n)\le Z_1(m,n)^2$, because a sum of squares of nonnegative numbers is at most the square of the sum. By (3), $J(2n,m)/\mathcal D\le(J(n,m)/\mathcal D)^2$. Take $m$th roots and let $m\to\infty$.

**⟨1⟩4.** (iv) holds.

**Proof.** The recut translates of [A1](../../annulus-lattice.md) are unital star homomorphisms and translates on disjoint pairs commute, so $A,B\ge0$. If $F\ge1$ then $T_{p,n}\ge A\ge1$, and $K_{1,n}\ne0$. By cyclicity $Z_p(n,m)$ is the trace of $m$ periods of two layers on $2n$ strands. This is the checkerboard of PR10 T-A ⟨1⟩2 with vertices at $i+j$ even on periods $(2n,2m)$ and coupon $F$ at every vertex. The rotation $(i,j)\mapsto(j,-i)$ preserves the vertex set, exchanges the periods and replaces $F$ by $S(F)=F$. So the turned diagram is the diagram for $(m,n)$, and A52.1 gives (2). For the example, $S(1)=RR^*$ and $S(RR^*)=1$.

**⟨1⟩QED.** Steps 1–4.

(iv) shows that the hypotheses are not empty. It says nothing about the large-size behaviour of any $F$.

## 2. Exact returns

**Data (E).** $B=2^{\mathbb Z}$ or $B=(0,\infty)$. For each $p$, $D_p\ge0$ is self-adjoint on $\mathcal H_p$, possibly zero, with $\operatorname{Tr}e^{-bD_p}<\infty$ for all $b>0$. The least eigenvalue of $D=\bigoplus_pD_p$ is $0$. With a real constant $\kappa$ put $Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}$ and assume $Z(b)=C\,Z(1/b)$ for $b\in B$. Write
$$
 N_p=\dim\ker D_p,\quad |N|=\sum_pd_pN_p,\quad Q(b)=\sum_pd_p\operatorname{Tr}e^{-bD_p},\quad q(b)=\operatorname{Tr}e^{-bD_1}.
$$
The *joint ground is simple* if $N=e_1$, equivalently $|N|=1$ by (i) below. The *unit ground is simple* if $N_1=1$.

**Output VR1.** *(i) $Z_p\le d_pZ_1$, $N_1\ge1$, $N_p\le d_pN_1$, $Q\le\mathcal D^2q$, and*
$$
 Q(b)=\mathcal D\,e^{\kappa(1/b-b)}\,q(1/b)\qquad(b\in B).                                                                     \tag{4}
$$
*(ii) $\kappa\ge0$. One has $\kappa=0$ if and only if $D=0$. Then $\dim\mathcal H_p=N_p<\infty$, $N=CN$ and $|N|=\mathcal DN_1\ge2$. If $\kappa>0$ then $\mathcal H_1$ is infinite dimensional.*

*(iii) Put $\alpha(b)=\log\frac{Z_1(b)}{Z_1(1/b)}=\log\frac{\mathcal D\,Z_1(b)}{\sum_pd_pZ_p(b)}$. Then $|\alpha|\le\log\mathcal D$ and, as $b\to\infty$ in $B$,*
$$
 \alpha(b)\longrightarrow\log\frac{\mathcal D\,N_1}{|N|}.                                                                      \tag{5}
$$
*The limit is $\log\mathcal D$ if and only if $N=N_1e_1$. One has $\alpha(b)=0$ for every $b\in B$ if and only if every eigenvalue $E$ of $D$ satisfies $\sum_pd_p\dim\ker(D_p-E)=\mathcal D\dim\ker(D_1-E)$.*

*(iv) If $Q(b)<2$ for one $b>0$, then $N=e_1$. Conversely $N=e_1$ gives $Q(b)\to1$ as $b\to\infty$.*

**⟨1⟩1.** (i) holds.

**Proof.** The bounds on $Z_p$ and (4) are VR0 ⟨1⟩1 with $(n,m)$ replaced by $b$. Multiply $Z_p(b)\le d_pZ_1(b)$ by $e^{-\kappa b}$ and let $b\to\infty$ in $B$ for $N_p\le d_pN_1$. Since $N\ne0$ also $N_1\ge1$.

**⟨1⟩2.** $\kappa\ge0$.

**Proof.** Suppose $\kappa<0$. As $b\downarrow0$ in $B$, $q(1/b)\to N_1<\infty$ and $e^{\kappa(1/b-b)}\to0$, so $Q(b)\to0$ by (4). But $Q\ge|N|\ge1$.

**⟨1⟩3.** The statements on $\kappa=0$ hold.

> **⟨2⟩1.** If $\kappa=0$ then $D=0$.
>
> **Proof.** $Q(b)=\mathcal Dq(1/b)$ is nonincreasing on the left and nondecreasing on the right, so it is constant on $B$. Then $\sum_iw_i(e^{-E_i}-e^{-2E_i})=0$ with all weights $w_i\ge1$, which forces every $E_i=0$.
>
> **⟨2⟩2.** If $D=0$ then $\kappa=0$, $N=CN$ and $|N|=\mathcal DN_1$.
>
> **Proof.** (4) reads $|N|=\mathcal De^{\kappa(1/b-b)}N_1$ for all $b\in B$, so $\kappa=0$. The turn becomes $N=CN$.
>
> **⟨2⟩QED.** The dimensions are finite because $\operatorname{Tr}e^{-bD_p}<\infty$ with $D_p=0$.

**⟨1⟩4.** If $\kappa>0$ then $\dim\mathcal H_1=\infty$.

**Proof.** (4) at $1/b$ gives $q(b)=\mathcal D^{-1}e^{\kappa(1/b-b)}Q(1/b)\ge\mathcal D^{-1}e^{\kappa(1/b-b)}\to\infty$ as $b\downarrow0$.

**⟨1⟩5.** (iii) holds.

> **⟨2⟩1.** The bound and (5) hold, with the stated case of equality.
>
> **Proof.** The two forms of $\alpha$ agree by the first row of the turn. By (i) the ratio $\sum d_pZ_p/Z_1$ lies in $[1,\mathcal D^2]$. Divide both traces by $e^{\kappa b}$ and let $b\to\infty$. $|N|=N_1$ holds exactly when $N_p=0$ for $p\ne1$.
>
> **⟨2⟩2.** The condition for $\alpha=0$ holds.
>
> **Proof.** $\alpha=0$ on $B$ means $\sum_Ea_Ee^{-bE}=0$ on $B$ with $a_E=\sum_pd_p\dim\ker(D_p-E)-\mathcal D\dim\ker(D_1-E)$. If some $a_E\ne0$ take the least such $E$. Its term dominates the absolutely convergent sum as $b\to\infty$, a contradiction. The converse is immediate.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–⟨2⟩2.

**⟨1⟩6.** (iv) holds.

**Proof.** $Q(b)\ge|N|=N_1+\sum_{p\ne1}d_pN_p$ with $N_1\ge1$ and $d_p\ge1$. A value below $2$ leaves only $N=e_1$. The converse is dominated convergence.

**⟨1⟩QED.** Steps 1–6.

**Unit ground against joint ground.** $N_1=1$ does not give $N=e_1$. The constant record of VR2(ii) has $N_1=1$ and $|N|=\mathcal D$. A nonzero $\alpha$ excludes the balanced spectra of (iii) and does not make either ground simple. The limit $\alpha\to\log\mathcal D$ says that every ground vector is neutral, and $N_1$ can still exceed one. The simple joint ground is the condition $Q(b)<2$ in (iv).

## 3. A gap in $\kappa$, and what closed conditions cannot do

**Output VR2.** *(i) For every $R<\infty$ there is $c(\mathcal C,R)>0$ such that each record (E) with $q(1)\le R$ has $\kappa=0$ or $\kappa\ge c(\mathcal C,R)$.*

*(ii) For every $\mathcal C$ the vector $v^0_p=\dim\operatorname{Hom}(Fp,1)$ satisfies $v^0=Cv^0$, $v^0_1=1$, $|v^0|=\mathcal D$. So $T_{p,n}=1$ on $\mathbb C^{v^0_p}$ satisfies (F) for every $\mathcal N$. It is an exact return with a simple unit ground, $D=0$ and $\alpha=0$. Let $w$ be symmetrically self-dual with $u=1\oplus w$ as in VR0(iv), and let $F$ be the projection onto the summand $1\otimes1$ of $uu$. Then $F\ge0$, $S(F)=F$ and the closed record of the rule $F$ is $v^0$.*

*(iii) Let $\Gamma$ be a finite group of permutations of the labels $p$ that fix $1$ and commute with $C$. Then $v^\Gamma=\sum_{\gamma\in\Gamma}\gamma v^0$ is $\Gamma$-fixed, has nonnegative integer entries and satisfies $v^\Gamma=Cv^\Gamma$. The constant record $T_{p,n}=1$ on $\mathbb C^{v^\Gamma_p}$ satisfies (F), is an exact return and is $\Gamma$-invariant, with $v^\Gamma_1=|\Gamma|$.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** Suppose not. There are records $j=1,2,\dots$ with $q_j(1)\le R$ and $0<\kappa_j\to0$. Write $\kappa_j=2^{-k_j}s_j$ with $s_j\in[1,2)$ and $k_j\in\mathbb Z$, so $k_j\to\infty$, and pass to a subsequence with $s_j\to s$. For $l\in\mathbb Z$ put $\theta_l=2^ls$ and use (4) at $b=2^{k_j+l}$. For $j$ large
> $$
>  Q_j(2^{k_j+l})\le\mathcal D^2R,\qquad q_j(2^{-k_j-l})\le\mathcal DR\,e^{2^{l+1}}.                                             \tag{6}
> $$
>
> **Proof.** For $k_j+l\ge0$, $Q_j(b)\le Q_j(1)\le\mathcal D^2q_j(1)$ by VR1(i). Solve (4) for $q_j(1/b)$, whose exponential factor is $e^{\kappa_jb-\kappa_j/b}\le e^{s_j2^l}$.
>
> **⟨2⟩2.** For the eigenvalues $E$ of $D^{(j)}$ with their weights put $x=E/\kappa_j$. After passing to a subsequence there is a finite list $(x_i,w_i)$, $x_i\in[0,\infty)$, $w_i\ge1$, containing an entry with $x_i=0$, such that for every $l$
> $$
>  Q_j(2^{k_j+l})\longrightarrow A(\theta_l),\qquad A(\theta)=\sum_iw_ie^{-\theta x_i}.
> $$
>
> **Proof.** Here $e^{-bE}=e^{-s_j2^lx}$. By (6) the total weight in $x\le X$ is at most $e^{s_j2^lX}\mathcal D^2R$ for each $l$ and all large $j$. Letting $l\to-\infty$ after $j\to\infty$, its upper limit is at most $\mathcal D^2R$ for every $X$. Weights are at least one, so for large $j$ at most $2\mathcal D^2R$ eigenvalues have $x\le X$. Order the $x$ and extract a subsequence along which each of the first $\lfloor2\mathcal D^2R\rfloor+1$ entries, with its label, converges in $[0,\infty]$. The last limit is $\infty$. The entries with $x>X$ contribute at most $e^{-s_j2^{l-1}X}Q_j(2^{k_j+l-1})$, which is small uniformly in large $j$. The eigenvalue $E=0$ gives $x=0$.
>
> **⟨2⟩3.** For the eigenvalues $E$ of $D^{(j)}_1$ put $y=\kappa_jE$. After a further subsequence there are an integer $n_0\ge1$ and a list $0<y_1\le y_2\le\cdots$, finite or tending to $\infty$, with
> $$
>  q_j(2^{-k_j-l})\longrightarrow n_0+r(\theta_l),\qquad r(\theta)=\sum_ie^{-y_i/\theta}<\infty\qquad(l\in\mathbb Z).
> $$
>
> **Proof.** Here $e^{-E/b}=e^{-y/(s_j2^l)}$. By (6) the number of $y\le Y$ is bounded for every $Y$, and the entries $y>Y$ contribute at most $e^{-Y/(2^{l+1}s_j)}q_j(2^{-k_j-l-1})$. Extract a subsequence along which the ordered list converges. The number of zero limits is finite, and at least one because of $E=0$.
>
> **⟨2⟩4.** $e^{\theta}A(\theta)=\mathcal Dn_0+\mathcal Dr(\theta)$ for $\theta=\theta_l$, $l\in\mathbb Z$.
>
> **Proof.** Pass to the limit in (4). The exponent is $\kappa_j2^{-k_j-l}-s_j2^l\to-\theta_l$.
>
> **⟨2⟩5.** $e^\theta A(\theta)=\mathcal Dn_0$ for all real $\theta$.
>
> **Proof.** If the list $y_i$ is not empty and $\theta_l\le\theta_0$, then $r(\theta_l)\le e^{-y_1/(2\theta_l)}\sum_ie^{-y_i/(2\theta_0)}$. So the entire function $e^\theta A(\theta)-\mathcal Dn_0$ is $O(e^{-c/\theta_l})$ along $\theta_l\downarrow0$ with some $c>0$. All its Taylor coefficients at $0$ vanish.
>
> **⟨2⟩QED.** $\sum_iw_ie^{\theta(1-x_i)}$ is constant with positive coefficients. Exponentials with distinct exponents are linearly independent, so every $x_i=1$. This contradicts the entry $x_i=0$ of ⟨2⟩2.

**⟨1⟩2.** (ii) holds.

**Proof.** Apply A52.1 to the empty diagram. Its trace in either direction is $\dim\operatorname{Hom}(Fp,1)$, so $v^0=Cv^0$. The first row gives $|v^0|=\mathcal Dv^0_1=\mathcal D$. With $T_{p,n}=1$ every $Z(n,m)=v^0$. The quarter turn bends the four legs with the cups of the summands, so it takes the projection onto $1\otimes1$ to $R_1R_1^*$, which is the same projection. Its translates multiply to the projection of $K_{p,n}$ onto $\operatorname{Hom}(Fp,1)$, where the seam acts by the crossing with $1$, which is trivial. So $T_{p,n}$ is this projection, of rank $v^0_p$.

**⟨1⟩3.** (iii) holds.

**Proof.** $C\gamma v^0=\gamma Cv^0=\gamma v^0$. Sum over $\gamma$. Since $\gamma$ fixes $1$, the first entry is $|\Gamma|$.

**⟨1⟩QED.** Steps 1–3.

**Reading.** These are two separate obstructions. By (ii), positivity, the turn, an exact return and a simple unit ground together do not give a simple joint ground, for any $\mathcal C$. By (iii), positivity, the turn, an exact return and invariance under any relabelling do not give a simple unit ground. The record in (iii) has $N_1=|\Gamma|$, so it does not combine the two. More generally, a nonempty class of records that contains $Z+Z$ with each $Z$ cannot force a simple ground of either kind. A quantitative inequality is needed, and the [limits part](limits.md) shows which one. In (i) the constant is not explicit, and we do not know whether the bound on $q(1)$ can be dropped.
