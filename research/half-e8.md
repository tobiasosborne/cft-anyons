# Half-$E_8$ as the running example

*14 December 2026. [Review](reviews/half-e8.md) · [Branching table](half-e8-lifts.md) · [A wavelet channel](half-e8-channel.md).*

**Question.** What is half-$E_8$, what is its quantum double, and what half-braiding does the minimal full-support site $X=1\oplus x\oplus y\oplus t$ carry?

**Answer in brief.** Half-$E_8$ is the even part of the $E_8$ module category of $SU(2)_{28}$. Its fusion ring is $\mathbb Z[x,t]/(t^2=1+t,\ x^2=1+x+xt)$ and $X=(1+x)(1+t)$ (H1). It admits no braiding (H2). Its double is $\mathrm{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev}$. The site carries a unitary half-braiding with central vacuum, the lift $\mathbb 1\oplus(12,1)$, which does not preserve the labels $x,y,t$ of the moving strand (H8). K6, K7 and W7 apply to it. H9 explains which wavelet conclusions are available without a braiding on the whole category.

## 1. Conventions

Let $\mathcal B=SU(2)_{28}$ be the semisimple part of $\mathrm{Rep}\,U_q(\mathfrak{sl}_2)$ at $q=e^{i\pi/30}$. Its simples $V_0,\dots,V_{28}$ are labelled by twice the spin, with $d_n=[n+1]$, $[n]=\sin(n\pi/30)/\sin(\pi/30)$, twist $\theta_n=q^{n(n+2)/2}=e^{2\pi i\,n(n+2)/120}$ [KO, (6.2)] and central charge $c=3\cdot28/30=14/5$. Put $\varphi=(1+\sqrt5)/2$.

$A=V_0\oplus V_{10}\oplus V_{18}\oplus V_{28}$ has a unique structure of commutative algebra with $\theta_A=\mathrm{id}$ [KO, p. 32]. Its existence comes from the conformal embedding $SU(2)_{28}\subset(G_2)_1$, which is used nowhere else. The category $\mathcal B_A$ of $A$-modules, with the tensor product of [DMNO, §3.3], is a fusion category, and $F_A=-\otimes A$ is the free-module functor. Tensoring with $F_A(V_1)$ is the adjacency of the $E_8$ graph, with $A$ at the end of the long arm [KO, Thm 6.1, p. 28 and p. 30]. The graph is bipartite, so $\mathcal B_A$ is $\mathbb Z/2$-graded by the parity of the distance from $A$. **Half-$E_8$** is the trivial component $\mathcal C$, which is the adjoint subcategory. Its simples are
$$1=A,\qquad x=F_A(V_2),\qquad y=F_A(V_4),\qquad t=V_6\oplus V_{12}\oplus V_{16}\oplus V_{22},$$
where $t$ is the unique simple local module other than $A$ [KO, p. 34]. Since $\theta_n=e^{4\pi i/5}$ for $n=6,12,16,22$, the local modules $\mathcal B_A^0=\{1,t\}$ form a Fibonacci category of twist $e^{4\pi i/5}$.

Complex conjugation $q\mapsto\bar q$ gives the other unitary version and reverses every orientation below. Edie-Michell's $\mathrm{Ad}(E_8)$ is one of the two, with $q$ the primitive $60$th root of unity nearest $1$ [EM, pp. 7, 11]. Which one was not compared, and nothing below uses it.

*Not to be confused with* $E_6$ (even part of rank $3$), the full category $\mathcal B_A$ (rank $8$, graded) or the affine algebra $(E_8)_1$ (trivial category of representations).

## 2. Fusion ring

**H1.** The simples are self-dual, with $d_x=[3]=1+2\cos(\pi/15)$, $d_y=[5]=\varphi[3]$ and $d_t=\varphi$. The fusion rules are

| $\otimes$ | $x$ | $y$ | $t$ |
|---|---|---|---|
| $x$ | $1+x+y$ | $x+2y+t$ | $y$ |
| $y$ | $x+2y+t$ | $1+2x+3y+t$ | $x+y$ |
| $t$ | $y$ | $x+y$ | $1+t$ |

Hence $y=xt$, $\mathrm{FPdim}\,X=\varphi^2(1+[3])$ and $\mathrm{FPdim}\,\mathcal C=(1+\varphi^2)(1+[3]^2)$.

*Proof.* In $\mathcal B_A$ the dimension is $d(M)=\dim_{\mathcal B}M/\dim_{\mathcal B}A$ [KO, Thm 1.18, p. 14], positive with $d(F_A(V)\otimes_AM)=d_V\,d(M)$ [KO, p. 29, (ii)]. So $d$ is the Perron–Frobenius vector of $E_8$ for the eigenvalue $[2]$, with $d(A)=1$. It is $[1],\dots,[5]$ on the long arm and its junction, and $[5]/[3]=\sin(\pi/6)/\sin(\pi/10)=\varphi$ at the end of the medium arm. The four dimensions are distinct, so each simple is self-dual. Then $N_{ab}^c=\dim\mathrm{Hom}(1,abc)$ is symmetric in $a,b,c$, and the ring is commutative. Since $F_A(V_1)^{\otimes2}=1\oplus x$, multiplication by $x$ is the square of the adjacency matrix minus the identity. This gives $x^2=1+x+y$, $xy=x+2y+t$ and $xt=y$. Next $N_{tt}^1=1$ and the rest of $t\otimes t$ has dimension $\varphi^2-1=\varphi$, so $t^2=1+t$. Finally $yt=xt^2=x+y$ and $y^2=x^2t^2=1+2x+3y+t$. The dimensions of $X$ and $\mathcal C$ follow from $[5]=\varphi[3]$. $\square$

[half-e8-lifts.md](half-e8-lifts.md) H3.3 derives the same ring from the $\mathbb Q$-linear independence of the dimensions.

## 3. The quantum double

$$Z(\mathcal C)\ \simeq\ \mathrm{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev},$$
where $\mathrm{Fib}^{\rm rev}=(\mathcal B_A^0)^{\rm rev}$ has twist $e^{-4\pi i/5}$. This is [EM, Lemma 3.3, p. 12]. It follows in two steps.

1. $Z(\mathcal B_A)\simeq\mathcal B\boxtimes(\mathcal B_A^0)^{\rm rev}$, with $\mathcal B$ embedded by the central functor $F_A'$ [DMNO, (17), p. 10; Cor. 3.30 and Rem. 3.31(i), p. 15].
2. By [GNN, Cor. 3.7, p. 12], $Z(\mathcal C)$ is the de-equivariantisation, by the subcategory $\mathrm{Rep}(\mathbb Z/2)$ of objects with underlying object a multiple of $1$, of its centraliser in $Z(\mathcal B_A)$. The only invertible objects of $\mathcal B\boxtimes(\mathcal B_A^0)^{\rm rev}$ are $V_0$ and $V_{28}$, so this subcategory is $\langle V_{28}\rangle$ [EM, proof of Lemma 3.3]. $V_{28}$ centralises $V_j$ exactly when $j$ is even, because $\theta_{28-j}/\theta_{28}\theta_j=(-1)^j$. So the centraliser is $\mathcal B_{\rm ev}\boxtimes(\mathcal B_A^0)^{\rm rev}$, and the first factor of $Z(\mathcal C)$ is the category of local $(V_0\oplus V_{28})$-modules, the even part of $D_{16}$ [KO, Thm 7.1, p. 34].

The first factor has rank $9$, with simples $(j)=V_j\oplus V_{28-j}$ for $j=0,2,\dots,12$ and the two halves $14^\pm$ of $V_{14}$. The $18$ simples of $Z(\mathcal C)$ are $(j,1)$ and $(j,t)$, and their forgetful images are the table H3 of [half-e8-lifts.md](half-e8-lifts.md).

*Orientation.* The central charge mod $8$ is a Witt invariant, and local modules of a connected étale algebra preserve the Witt class [DMNO, Prop. 5.4, p. 22]. So $c(\mathrm{Ad}(D_{16}))\equiv14/5$. Since $c(Z(\mathcal C))\equiv0$, the rank-two factor has $c\equiv-14/5$. A Fibonacci category with twist $e^{\pm4\pi i/5}$ has $c\equiv\pm14/5$, so the twist is $e^{-4\pi i/5}$, whatever convention is used for $F_A'$. This fixes the orientation relative to $\theta_n$ above.

## 4. No braiding

**H2.** No fusion category with the ring of H1 admits a braiding. In particular half-$E_8$ does not.

*Proof.* A fusion subcategory containing $x$ contains $y$, hence $t$ by $xy\ni t$. One containing $y$ contains $x$ by $y^2\ni x$. So the only fusion subcategories are $\mathrm{Vec}$, $\mathcal K=\{1,t\}$ and $\mathcal C$. Suppose $\mathcal C$ is braided. Then $\mathcal K$ is braided, and its Müger centre is a fusion subcategory, so $\mathrm{Vec}$ or $\mathcal K$. If it were $\mathcal K$, then $\mathcal K$ would be symmetric and hence integral [DGNO, Cor. 2.46, p. 19], whereas $d_t=\varphi$. So $\mathcal K$ is non-degenerate and $\mathcal C\simeq\mathcal K\boxtimes\mathcal K'$ [DGNO, Thm 3.13, p. 24]. Then $\mathrm{FPdim}\,\mathcal K'=1+[3]^2>1$ and $\mathcal K\cap\mathcal K'=\mathrm{Vec}$, so $\mathcal K'$ is none of $\mathrm{Vec}$, $\mathcal K$, $\mathcal C$. $\square$

For $\mathrm{Ad}(E_8)$ the centre gives the same conclusion by H4 of [half-e8-lifts.md](half-e8-lifts.md).

## 5. The half-braiding of the site

**H8.** Let $Z=\mathbb 1\oplus(12,1)\in Z(\mathcal C)$ be the two-summand lift of H4 of [half-e8-lifts.md](half-e8-lifts.md), with the unitary representative of H5. Then $F(Z)\cong X$, and $X$ carries a unitary half-braiding $e=(e_Y)_{Y\in\mathcal C}$ with central vacuum,
$$e_Y(i_0\otimes1_Y)=1_Y\otimes i_0 .$$
It is natural in $Y$, multiplicative in $Y$, and $e_X$ satisfies the braid relation on $X^{\otimes3}$. It does not preserve labels: no projection $p_a$ onto $a\in\{x,y,t\}$ is a morphism of $Z(\mathcal C)$, so for some $Y$ the crossing $e_Y$ does not commute with $p_a$ on the moving strand.

*Proof.* The first part is H4 and H5. For the braid relation, naturality of $e$ in $Y$ applied to the morphism $e_X$ gives $e_{X\otimes X}(1_X\otimes e_X)=(e_X\otimes1_X)e_{X\otimes X}$, and $e_{X\otimes X}=(1_X\otimes e_X)(e_X\otimes1_X)$. By Schur, $\mathrm{End}_{Z(\mathcal C)}(Z)=\mathrm{span}\{p_0,1-p_0\}$, since $(12,1)$ is simple and not $\mathbb 1$. This contains no $p_a$. $\square$

A lift of the object $X$ is not a braiding of $\mathcal C$, and by H2 none exists. Observables stay $\mathrm{End}_{\mathcal C}(X^{\otimes n})$, and $e$ enters through unitaries inside them. A lattice on an object of $Z(\mathcal C)$ would be a different model and is not pursued.

## 6. The example against the existing results

**H9.** For half-$E_8$ and $X=1\oplus x\oplus y\oplus t$:

1. *Sharp charge (K1–K5).* $[X]^2=4+9x+14y+6t$ is not an integer multiple of $[X]$, so $X$ has no exact local refinement into a block of two such sites (K1). Since $d_x=[3]\notin\mathbb Q$, no finite typed scheme of full-support sites refines exactly (K2), and no tower with one full-support object per scale does (K3). These concern exact (L), (Q) refinements of that form. K4 avoids them with site objects that vary with the interval, and K5 applies to every mesh obeying (Q). This is specialisation only.
2. *Fock (K6).* K6 applies, since it uses no braiding. $\mathrm{Hom}(1,X\otimes X)$ has dimension $4$, one empty vector and three pair channels $a\otimes a\to1$ with $a\in\{x,y,t\}$.
3. *Local refinement (K7, W7).* H8 supplies the half-braiding with central vacuum that K7 and W7(b),(c) require, and W7(a) needs none. All ten lifts of H4 have central vacuum and so qualify. The simple lift $(6,t)$, with $F(6,t)=X$, does not, by K9 of [central-vacuum.md](central-vacuum.md). Here $\mathrm{End}(X^{\otimes2})\cong M_4\oplus M_9\oplus M_{14}\oplus M_6$, and every block of $\mathrm{End}(X)$ reaches every block of $\mathrm{End}(X^{\otimes2})$ because $X$ has full support.
4. *Wavelets.* Use K7 for Haar refinement and W7(b) for the four-tap bank. Its scalar approximation property is W4. One needs the half-braiding on the detail object only. Full naturality in the moving strand, as used for arbitrary detail observables in the braided case, would be stronger.
5. *Collisions.* The proof of W5 concerns the Hilbert maps alone. For W6, insert the odd sites by the unital map of [W7(b)](lift.md) with the half-braiding of H8. This gives the padding and empty-strand identities before either rotation layer. Now conjugate by the two layers, with any unitary in $\mathrm{End}_{\mathcal C}(H\otimes H)$ in the second layer. Nothing slides this gate through a crossing. Its support is the original pair, so the hull and intertwining used in [W6](collisions.md) are unchanged. This includes the [double braid of H6](half-e8-channel.md). The tree test W2 is a separate statement with stronger hypotheses.

*Proof.* (1) H1 and the ring check, with K1–K5 as stated in the register. (2) The labels of H1. (3) H8, K7, W7, K9, and $[X]^2$ from H1. (4) K7 and W7 are stated for any $(X,e)$ with central vacuum, which H8 provides. In them a detail or odd strand crosses only the coarse or even cable to its right, so only naturality in the passed-over object, multiplicativity and centrality of the vacuum are used. W1(5) on detail legs and the gauge step of W2 slide operators along the moving strand, which needs naturality of the crossing in the moving argument. A half-braiding lacks that. W5 and W6 were not examined. $\square$

## Open

- **Proposal, not reviewed.** Let $\Phi$ be the composite of $F_A'$ with the restriction of half-braidings from $\mathcal B_A$ to $\mathcal C$. Then $F(\Phi(V_0\oplus V_{12}))\cong X$, since $V_{12}$ occurs once in each of $x,y,t$ and not in $A$ [KO, p. 34], and $\Phi(V_0)$ gives a central vacuum. One expects $\Phi(V_{12})\cong(12,1)$ and $e_H=F_A(c_{V_{12},V_{12}}^{\pm1})$, which would give the crossings through the $R$- and $F$-symbols of $SU(2)_{28}$. Three links are missing. First, simplicity of $\Phi(V_{12})$, which needs either that braided tensor functors preserve twists, since every non-simple lift of $x+y+t$ in H4 contains $(2,1)$ or $(0,t)$ of twists $e^{2\pi i/15}$ and $e^{-4\pi i/5}$ against $\theta_{12}=e^{4\pi i/5}$, or that restriction is the de-equivariantisation functor of [GNN]. Second, unitarity of the resulting half-braiding. Third, the sign in $c^{\pm1}$, which [DMNO] fix only as "via the braiding".
- Whether the ten lifts, or the lifts of the complex-conjugate version, give inequivalent nets, and whether any is preferred.

## Diagnostics

[tests/test_half_e8.py](../tests/test_half_e8.py) takes the identification of the double as input. The phase test uses the stated twist convention as an input. These checks do not prove any half-braiding or convergence theorem.

- `Ring` rebuilds multiplication by $x$ from the $E_8$ adjacency, derives $y$ and $t$ from the relations of H1, and checks the table, unit, commutativity, associativity, non-negativity, self-duality (`test_every_simple_is_its_own_dual`) and $[X]^2=(4,9,14,6)$ (`test_minimal_site`).
- `Centre` checks the underlying objects of the $18$ labels (`test_underlying_objects`), the dimension identity supporting the split of $14$ into $14^\pm$ (`test_split_assumption_dimension_identity`), the ten central-vacuum lifts with exactly one two-summand lift $\mathbb 1\oplus(12,1)$ (`test_ten_vacuum_preserving_lifts`), and that $(6,t)$ alone has underlying object $X$ without a vacuum summand (`test_t_column_alone_is_excluded`).
- `Sectors` checks $\dim\mathrm{Hom}(1,X^{\otimes2})=4$ (`test_trivial_charge_detail_exceeds_empty_detail`).

## References

- [EM] C. Edie-Michell, *The Brauer–Picard groups of the fusion categories coming from the ADE subfactors*, [arXiv:1709.04721v2](https://arxiv.org/pdf/1709.04721v2#page=12). Used: planar algebra table, p. 7; graph of $\mathrm{Ad}(E_8)$, p. 9; choice of $q$, p. 11; Construction 3.2 and Lemma 3.3 with proof, p. 12.
- [KO] A. Kirillov Jr., V. Ostrik, *On a $q$-analogue of the McKay correspondence and the ADE classification of $\widehat{\mathfrak{sl}}_2$ conformal field theories*, [arXiv:math/0101219v3](https://arxiv.org/pdf/math/0101219v3#page=28). Used: Thm 1.18, p. 14; Thm 6.1 and (6.2), p. 28; the end of the longest leg, p. 30; type $E_8$, p. 32; table of $E_8$ modules, p. 34; Thm 7.1, p. 34.
- [DMNO] A. Davydov, M. Müger, D. Nikshych, V. Ostrik, *The Witt group of non-degenerate braided fusion categories*, [arXiv:1009.2117v2](https://arxiv.org/pdf/1009.2117v2#page=15). Used: §3.3 and (17), p. 10; Cor. 3.30 and Rem. 3.31, p. 15; Prop. 5.4, p. 22.
- [GNN] S. Gelaki, D. Naidu, D. Nikshych, *Centers of graded fusion categories*, [arXiv:0905.3117v1](https://arxiv.org/pdf/0905.3117v1#page=12). Used: Cor. 3.7, p. 12.
- [DGNO] V. Drinfeld, S. Gelaki, D. Nikshych, V. Ostrik, *On braided fusion categories I*, [arXiv:0906.0620v3](https://arxiv.org/pdf/0906.0620v3#page=24). Used: Cor. 2.46, p. 19; Thm 3.13, p. 24.
