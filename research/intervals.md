# Interval refinements that preserve sharp charge

*Working study, 14 December 2026. K3 and K4 were proposed by the coordinator and refereed by Claude Opus 5.5 with a line-by-line check by Sonnet 5.5. K5 was proposed by the Astra prover and the coordinator and refereed by Opus 5.5 and Sonnet 5.5. Verdicts, objections and scope are in [reviews/intervals.md](reviews/intervals.md). The setting and Propositions A, A′ and Theorem B are those of [kinematics.md](kinematics.md).*

**Question.** If every interval algebra must carry its charge exactly through refinement, condition (Q) of kinematics, what can a mesh of full-support sites look like? This note is a contrasting test of sharp charge preservation. The growing-site net K4 is not proposed as the preferred or simplest realisation, and nothing here says that any realisation is forced.

**Setting.** $\mathcal C$ is a unitary fusion category with simple classes $\mathrm{Irr}$, $r=|\mathrm{Irr}|$, fusion numbers $N_{xy}^z$ and Frobenius–Perron dimensions $d_x$. A *full-support* object contains every simple. By kinematics Proposition A, an exact local refinement satisfying (L) and (Q) of a full-support site $X$ into a block $F$ exists iff $[F]=k[X]$ with $k\in\mathbb Z_{\ge1}$, and one choice is $\alpha=\mathrm{Ad}\,W(\cdot\otimes1_K)$ for a unitary $W\colon X\otimes K\to F$, $\dim K=k$. Unitary associators are suppressed.

## K3 (result). No one-type-per-scale tower when $\mathcal C$ is non-integral

**Statement.** Suppose some $d_x\notin\mathbb Z$. There is no infinite sequence of full-support objects $X_0,X_1,\dots$ with $[X_{j+1}]^{s_j}=k_j[X_j]$ in $\mathrm{Gr}(\mathcal C)$ for integers $s_j\ge2$, $k_j\ge1$. By Proposition A, equivalently, no infinite tower of exact (L),(Q) refinements with one site object per scale exists.

*Proof.* Each $d_x$ is an algebraic integer, so some $d_x$ is irrational. Let $L\subset\mathbb C$ be a finite Galois extension of $\mathbb Q$ containing all $d_x$ and $\sigma\in\mathrm{Gal}(L/\mathbb Q)$ with $\sigma(d_y)\ne d_y$ for some $y$.

1. Applying $\sigma$ to $d_xd_z=\sum_wN_{xz}^wd_w$ shows that $\sigma(d_x)$ is an eigenvalue of the nonnegative matrix $(N_{xz}^w)$, whose Perron–Frobenius eigenvalue is $d_x$ with positive eigenvector $(d_z)$. So $|\sigma(d_x)|\le d_x$.
2. Put $\rho_j=\sigma(d(X_j))/d(X_j)\in L$. Equality in $|\sigma(d(X_j))|\le\sum_xm_x|\sigma(d_x)|\le d(X_j)$ forces $|\sigma(d_x)|=d_x$ and a common phase, whose angle is zero since $m_1\ge1$ and $\sigma(d_1)=1$, contradicting $m_y\ge1$. Injectivity of $\sigma$ gives $0<|\rho_j|<1$.
3. Applying $d$ and $\sigma\circ d$ to the tower relation ($\sigma$ fixes $k_j$) gives $\rho_{j+1}^{s_j}=\rho_j$, so $\rho_j^{D_j}=\rho_0$ with $D_j=s_0\cdots s_{j-1}$, and $|\rho_j|=|\rho_{j+1}|^{s_j}<|\rho_{j+1}|$. The $\rho_j$ are pairwise distinct.
4. Pick $A\in\mathbb Z_{>0}$ with $A\rho_0$ integral. Then $(A\rho_j)^{D_j}=A^{D_j-1}(A\rho_0)$, so $A\rho_j$ is an algebraic integer in $L$. For every embedding $\tau$ of $L$, $|\tau(A\rho_j)|=A|\tau(\rho_0)|^{1/D_j}\le B:=A\max(1,\max_\tau|\tau(\rho_0)|)$. The characteristic polynomials of $A\rho_j$ over $\mathbb Q$ have degree $[L:\mathbb Q]$ and bounded integer coefficients, so there are finitely many, and $\{\rho_j\}$ is finite. This contradicts 3. $\square$

**Scope.** One object per scale, all of full support, exact (L) and (Q). Finite towers, several types per scale (the stationary typed case is Theorem B (ii)), sites without full support, approximate refinements and refinements violating (Q) are not covered. In integral categories $X=\bigoplus_xd_x\,x$ refines stationarily with $k=D^{2(s-1)}$ (Theorem B (i)).

## K4 (result). An interval-indexed refinement net for every unitary fusion category

**Idea.** K3 is evaded by letting the site object depend on the interval and not only on its length.

**Notation.** $R=\mathrm{Gr}(\mathcal C)\otimes\mathbb Q$, $S=\sum_x[x]$ (including $1$), $P(t)=1+tS$. All elements used lie in the commutative subalgebra $\mathbb Q[S]$, so the order of products does not matter. Put $\|v\|=\sum_x|v_x|d_x$, which is submultiplicative because $d_xd_y=\sum_zN_{xy}^zd_z$. Let $M=\|S\|=\sum_xd_x$, $N=3\lceil M\rceil^2$, $T=1/N$.

**Lemma 1.** For rational $a\in[0,T]$, $P(a)$ is invertible in $R$ and $U_a=P(a)^{-1}S$ has every coefficient in $[\tfrac12,\tfrac32]$.

*Proof.* $aM\le\frac13$, so the Neumann series converges, and the inverse is rational since the left-multiplication matrix is rational. From $U_a-S=-aP(a)^{-1}S^2$ we get $\|U_a-S\|\le aM^2/(1-aM)\le\frac13\cdot\frac32=\frac12$. Since $d_x\ge1$, each coefficient satisfies $|u_x-1|\le\|U_a-S\|$. $\square$

**Lemma 2.** For rationals $0\le a<b\le T$, $Y_{ab}:=P(a)^{-1}P(b)=1+(b-a)U_a$ has all coefficients $\ge(b-a)/2$, and $Y_{ab}Y_{bc}=Y_{ac}$.

**Lemma 3.** Let $X_{ab}$ be the object whose class is the primitive integer vector on the ray of $Y_{ab}$. Then $[X_{ab}][X_{bc}]=k[X_{ac}]$ with $k\in\mathbb Z_{\ge1}$.

*Proof.* The left side is a nonzero nonnegative integer vector on the ray of $Y_{ac}$, so it is $\kappa[X_{ac}]$ with $\kappa=u/v>0$ in lowest terms. Then $v\mid uP_x$ for every coordinate $P_x$ of the primitive vector, so $v\mid\gcd_xP_x=1$. $\square$

**The net.** Let $Q_j=N2^j$. A *node* is $I=[m/Q_j,(m+1)/Q_j]$ with $0\le m<2^j$, with children cut at the midpoint, and $X_I:=X_{ab}$ for $I=[a,b]$. Fix unitaries $W_I\colon X_I\otimes K_I\to X_{I'}\otimes X_{I''}$, $\dim K_I=k_I$ from Lemma 3. A *partition* $P$ is a finite left-to-right cover of $[0,T]$ by nodes, with $\mathcal A_P=\mathrm{End}(\bigotimes_{I\in P}X_I)$ and $\mathcal H_P^{\ell,r}=\mathrm{Hom}(r,\ell\otimes\bigotimes_{I\in P}X_I)$. For $P'$ finer than $P$ let $W_{P'P}$ be the tensor product over $I\in P$ of the composites of the $W$'s down the tree from $I$ to $P'$, and
$$\alpha_{P'P}(T)=W_{P'P}(T\otimes1_K)W_{P'P}^*,\qquad U_{P'P}(f\otimes\kappa)=(1_\ell\otimes W_{P'P})(f\otimes\kappa).$$

**Proposition.**
1. $\alpha_{P'P}$ is a unital injective $*$-homomorphism and $U_{P'P}\colon\mathcal H_P^{\ell,r}\otimes K\to\mathcal H_{P'}^{\ell,r}$ is unitary with $\pi_{P'}(\alpha(T))U=U(\pi_P(T)\otimes1)$.
2. *(Q).* For every block $J$ of consecutive sites of $P$, $\alpha$ sends each central projection $z_w^J$ of $\mathrm{End}(X_J)$ to $z_w$ of the refined block.
3. *(L).* $\alpha(S\otimes T)=\alpha(S)\otimes\alpha(T)$ for consecutive blocks, and disjoint blocks have commuting images.
4. *Coherence.* $\alpha_{P''P'}\alpha_{P'P}=\alpha_{P''P}$, and likewise for $U$ up to the canonical reordering of the trivial-charge factors $K$.

*Proof.* (1) and (3) are as in Proposition A, node by node. (2) $K$ has trivial charge, so $z_w\otimes1_K$ is the $w$-isotypic projection of $X_J\otimes K$, and conjugation by a unitary morphism preserves isotypic projections. (4) follows by induction on depth from the recursive definition of $W_{P'P}$. $\square$

**Choices.** The classes $X_{ab}$, the integers $k_I$ and $N,T$ depend only on the based fusion ring, so a unitary tensor equivalence transports them. The genuine choices are the unitaries $W_I$ (a torsor under unitary groups), the coordinates $(N,T)$, the dyadic cut points and the choice of $S$. One could also start with another strictly positive invariant rational element, adjusting the bound on $T$. Replacing $W_I$ by $W_I'$ with the same $K_I$ changes $\alpha_n$ to $\mathrm{Ad}(u_n)\alpha_n$ with $u_n$ unitary and node-local, and $\mathrm{Ad}(v_n)$ with $v_{n+1}=u_n\alpha_n(v_n)$ intertwines the two inductive systems. No path independence between different trees is claimed, and there is no translation covariance, since $Y_{ab}$ depends on $a$.

### Size of the sites (result)

At level $j$ write $Q=Q_j$, $a=m/Q$, $b=(m+1)/Q$.

- *Lower bound.* If $\mathcal C\ne\mathrm{Vec}$, take $x\ne1$. The $x$-coefficient of $Y_{ab}$ is $u_x/Q\le\frac3{2Q}$ and must become a positive integer on the primitive vector $\lambda Y_{ab}$, so $\lambda\ge\frac23Q$ and $d(X_{ab})\ge m_1\ge\lambda\ge\frac23N2^j$.
- *Upper bound.* $Y_{ab}=B_m^{-1}B_{m+1}$ with $B_m=Q+mS$. The matrix $L_S=\sum_xN_x$ of left multiplication by $S$ is symmetric (since $N_{\bar x}=N_x^{\mathsf T}$), with eigenvalues in $[-M,M]$, so $L_{B_m}=QI+mL_S$ has eigenvalues in $[\frac23Q,\frac43Q]$ and determinant $\Delta_m\in\mathbb Z$ with $0<\Delta_m\le(4Q/3)^r$. The vector $\Delta_mY_{ab}=\mathrm{adj}(L_{B_m})[B_{m+1}]$ is a positive integer multiple of $[X_{ab}]$, so $d(X_{ab})\le\Delta_m\,d(Y_{ab})\le(\frac43)^{r+1}N^r2^{jr}$, using $d(Y_{ab})\le1+bM\le\frac43$.
- *Composition of the growth.* The nonvacuum multiplicities satisfy $m_x/m_1=O(2^{-j})$, so the growth is in the vacuum multiplicity of each site.
- *Example.* For $\mathrm{Vec}_{\mathbb Z_2}$, $S^2=2S$, $Y_{ab}=1+S/(Q+2m)$, $X_{ab}=(Q+2m+1)\cdot1\oplus g$ and $d(X_{ab})=Q+2m+2$. With $q=Q+2m$ the children are $(2q+1)\cdot1\oplus g$ and $(2q+3)\cdot1\oplus g$, and $k=4(q+1)$. For $\mathrm{Vec}$ everything is trivial, $X_{ab}=\mathbb C$, $k=1$.

**Trace (exact).** With $n_I=1-z_1$ and the categorical trace, $\mathrm{Tr}(n_I)/d(X_{ab})=(b-a)\sum_{x\ne1}d_xu_{a,x}/d(Y_{ab})\le\frac32(M-1)(b-a)$. The normalised trace is compatible with all $\alpha$ (since $\mathrm{Tr}\,\alpha(T)=k\,\mathrm{Tr}\,T$ and $d(X_{I'})d(X_{I''})=k\,d(X_I)$), and in it the expected number of nonvacuum sites at any level is at most $\frac32(M-1)T<\frac12$. Nothing physical is inferred from this.

## K5 (result, a warning). Sharp interval charge obstructs Haag-dual factors

**Hypotheses.** $\mathcal C$ has at least two simples. A mesh of full-support sites on an interval, with unital injective $*$-homomorphisms between levels that satisfy (L) (the image of a patch algebra is supported on the fine sites of the same patch), satisfy (Q) on every *aligned interval* (block of consecutive sites at some level), and compose coherently. K4 and the stationary integral nets of Theorem B (i) are examples. Let $\mathfrak A$ be the inductive-limit C\*-algebra of the algebras of the whole interval, and $\pi$ any unital $*$-representation of $\mathfrak A$ on $\mathcal H\ne0$, for instance $\bigoplus_{\ell,r}\mathcal H^{\ell,r}$ completed along $U$, or the GNS space of a compatible state. Fix an aligned interval $J$, a union of sites at level $j_0$, with at least one site of that level outside $J$. Let $\mathcal M$ be the von Neumann algebra generated by $\pi$ of the *strict interior* patch algebras $\mathrm{End}(X_{K})$, with $K$ a block of consecutive sites at a level $j\ge j_0$ that lies inside $J$ and omits at least one level-$j$ site of $J$. Let $\mathcal N$ be generated in the same way by the patches disjoint from $J$.

**Statement.** For every $a\in\mathrm{Irr}$, $p_a:=\pi(z_a^J)$ is a projection with $p_a\ne0,1$ and $p_a\in(\mathcal M\cup\mathcal N)'$. Hence $\mathcal M\vee\mathcal N\ne B(\mathcal H)$, so $(\mathcal M,\mathcal N)$ is not jointly irreducible. In particular $\mathcal M'=\mathcal N$ with $\mathcal M$ a factor is impossible.

*Proof.* *Survival.* Let $Y$ be any level-$j_0$ site object outside $J$, adjacent for definiteness, and $B=\mathrm{End}(X_J\otimes Y)$, a unital subalgebra of the level-$j_0$ algebra by isotony. $X_J$ and $X_J\otimes Y$ have full support. For a simple $z$, $\ \bar a\otimes z\ne0$, so some simple $y$ satisfies $\mathrm{Hom}(z,a\otimes y)\cong\mathrm{Hom}(\bar a\otimes z,y)\ne0$, and $y\subset Y$. Hence $z_a^J\otimes1_Y$ has nonzero component in every simple summand of $B$ and lies in no proper ideal. The restriction of $\pi$ to the image of $B$ is unital, so its kernel is a proper ideal and $\pi(z_a^J)\ne0$. Choosing a simple $b\ne a$, the same argument gives $1-p_a\ge\pi(z_b^J)\ne0$.

*Commutation.* By coherence and (Q), the image of $z_a^J$ at level $j$ is the central projection $z_a$ of $\mathrm{End}(X_J^{(j)})$, the algebra of all level-$j$ sites in $J$. Every strict interior patch algebra at level $j$ sits in $\mathrm{End}(X_J^{(j)})$ and so commutes with this central projection. Every exterior patch at level $j$ acts on other tensor factors and commutes by the interchange law. Patches at different levels are compared at a common finer level by coherence. So $p_a$ commutes with all generators of $\mathcal M$ and $\mathcal N$. If $\mathcal M'=\mathcal N$ then $p_a\in\mathcal M'\cap\mathcal N'=\mathcal M'\cap\mathcal M''$, the centre of $\mathcal M$. $\square$

**What this does and does not say.**
- $z_a^J$ need not lie in $\mathcal M$, since the strict interior omits $J$ itself. It still lies in the joint commutant. If $J$ is admitted as a patch, then $p_a\in\mathcal M\cap\mathcal M'$ and the interior algebra is never a factor, in any unital representation.
- Haag duality $\mathcal M'=\mathcal N$ alone is not excluded. It only forces $p_a$ into $Z(\mathcal M)=Z(\mathcal N)$.
- The hypotheses matter. Operators straddling the endpoints of $J$, embeddings that spread support across the boundary (violating (L) or (Q) on $J$), or a representation of the interior and exterior algebras alone (or a non-unital compression) that does not extend to a unital representation of $\mathfrak A$ can evade the conclusion. Endpoint-straddling operators are also why $\pi(\mathfrak A)$ itself can be irreducible.
- No entropy-density argument is used, and purity of a state is not Haag duality.
- This is a warning about exact sharp charge on every aligned interval, not a no-go for categorical lattice models or for a continuum CFT.

## Open

- Whether a refinement that relaxes (Q) to approximate or total-charge conservation, or spreads supports by local unitary circuits, avoids both K3 and K5 while staying simpler than K4.
- Whether any state on the K4 net, other than the trace, is compatible with refinement and has a nontrivial continuum limit. No dynamics is defined here.
