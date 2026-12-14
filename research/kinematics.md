# Kinematics on a subdivided interval

*Working study, 14 December 2026. **(O)** marks original statements. The Opus draft was refereed independently by Sonnet 5.5, with verdicts in [reviews/kinematics.md](reviews/kinematics.md). **(R)** marks material added or restated by the referee, including Proposition A′, checked during integration. Everything else is standard or cited with a location.*

**Question.** What kinematics does a unitary fusion category give on a subdivided interval, and when does a unital refinement of sites exist that preserves the charge of every interval exactly?

## Setting and the extra choices

Let $\mathcal C$ be a unitary fusion category with simple classes $\mathrm{Irr}$, fusion numbers $N_{xy}^w$ and Frobenius–Perron dimensions $d_x$. Three standard facts are used.

- $d$ is the unique character of the fusion ring that is non-negative on simples, and it is then strictly positive ([EGNO, Prop. 3.3.6(3)](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=70)).
- Each $d_x$ is an algebraic integer and every algebraic conjugate satisfies $|\sigma(d_x)|\le d_x$ ([EGNO, Prop. 3.3.4(1)](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=70)). Hence $d_x\in\mathbb Q$ iff $d_x\in\mathbb Z$, so $\mathcal C$ is *integral* ([EGNO, Def. 3.5.5](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=76)) iff every $d_x\in\mathbb Q$.
- The unitary structure is unique up to unitary monoidal equivalence ([Reutter, Theorem 1](https://arxiv.org/pdf/1906.09710#page=1)). Bracketings of $X^{\otimes n}$ are identified by unique composites of associators ([EGNO, Thm 2.9.2](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=57)), which are unitary. So every algebra below is defined up to canonical isomorphism, with no choice of $F$-symbols.

The construction uses exactly the following choices.

1. A **site object** $X=\bigoplus_x m_x\,x$. Variable anyon number means $m_1\ge1$, so a site may be empty. *Full support* means $m_x\ge1$ for every $x$.
2. **Sector boundaries** $\ell,r\in\mathrm{Irr}$ at the two ends of the interval.
3. A **branching number** $s\ge2$ and, for refinement, a unitary $W$ described below.
4. **Reference data** for states, such as a unit vector $\xi$.

## Hilbert spaces and local algebras

On $N$ sites set $\mathcal H_N^{\ell,r}=\mathrm{Hom}_{\mathcal C}(r,\ell\otimes X^{\otimes N})$ with $\langle f,g\rangle\,1_r=f^*g$. For an interval $I$ of $n$ consecutive sites put $\mathcal A(I)=\mathrm{End}_{\mathcal C}(X^{\otimes n})$, acting by $\pi(T)f=(1_\ell\otimes 1\otimes T\otimes 1)\circ f$. These are the anyon-chain kinematics of the golden chain ([Feiguin et al., p. 1](https://arxiv.org/pdf/cond-mat/0612341#page=1)) written without bases.

**Checks.**
- *Representation.* $\langle f,\pi(T)g\rangle 1_r=f^*(1\otimes T)g=\langle\pi(T^*)f,g\rangle 1_r$, so $\pi$ is a $*$-representation.
- *Locality and isotony.* Disjoint intervals act on disjoint tensor factors and commute by the interchange law. For $I\subset J$ the inclusion is $T\mapsto 1\otimes T\otimes 1$.
- *Unitary fusion paths.* For $f\in\mathrm{Hom}(x_1,x_0\otimes X)$ and $g\in\mathrm{Hom}(x_2,x_1\otimes X)$ Schur's lemma gives $\langle (f\otimes1)g,(f'\otimes1)g'\rangle=\delta_{x_1x_1'}\langle f,f'\rangle\langle g,g'\rangle$. Hence $\bigoplus_{x_1}\mathrm{Hom}(x_1,x_0\otimes X)\otimes\mathrm{Hom}(x_2,x_1\otimes X)\to\mathrm{Hom}(x_2,x_0\otimes X^{\otimes2})$ is unitary with no $\sqrt d$ factors.
- *Norms.* $\mathrm{End}(X^{\otimes n})$ is a finite-dimensional C\*-algebra and $\bigoplus_r\pi$ is faithful because $\ell\otimes-$ is faithful. At fixed mesh every space is finite-dimensional.
- *Nontriviality.* For Fibonacci with $X=1\oplus\tau$ we get $X^{\otimes2}\cong 2\cdot1\oplus3\cdot\tau$, so $\mathrm{End}(X^{\otimes2})\cong M_2\oplus M_3$ has dimension $13$, while $\mathrm{End}(X)^{\otimes2}\cong\mathbb C^4$. The excess contains the fusion-channel projectors (the golden-chain interaction) and the partial isometry from $1\otimes1$ to the vacuum channel of $\tau\otimes\tau$. That partial isometry changes the anyon number $\sum_i(1-p_1^{(i)})$.

**Remark.** No symmetrised Fock space is used. A bare fusion category gives only ordered positions, so vacuum-padded sites are the variable-number kinematics here.

**Circle (O, sketch).** Put $\mathcal H^{\circ}_N=\bigoplus_{x\in\mathrm{Irr}^{\mathbb Z_N}}\bigotimes_{i\in\mathbb Z_N}\mathrm{Hom}(x_{i+1},x_i\otimes X)$. Translation is the cyclic permutation of factors. For an arc $I$ of $n<N$ consecutive sites the unitary composition above gives $\mathrm{Hom}(x_{i+n},x_i\otimes X^{\otimes n})$ on the factors in $I$, so $\mathrm{End}(X^{\otimes n})$ acts without reference to a cut, and arcs that are disjoint commute. Cutting at $x_0$ gives $\bigoplus_a\mathrm{Hom}(a,a\otimes X^{\otimes N})$, in which an arc through the cut is not of the form $1\otimes T$. This is only a description of the arc net. **Not analysed.** The commutant of the arc algebras (the tube algebra of [Müger II, §5.1, p. 30](https://arxiv.org/pdf/math/0111205#page=30), which identifies its minimal central idempotents with simple $B$–$B$ morphisms in his setting, and the further identification with simple objects of the double was not checked here) and the compatibility of refinement with the circle are both open.

## Refinement and unital embeddings

Refine each coarse site into a fine block $F=X_1\otimes\dots\otimes X_s\neq0$. An isometry $V\colon X\to F$ gives $T\mapsto V^{\otimes n}TV^{\otimes n*}$, a $*$-homomorphism onto a corner whose unit $(VV^*)^{\otimes n}$ is not $1$ unless $V$ is unitary. We ask instead for a **local refinement**, meaning unital $*$-homomorphisms $\alpha_n\colon\mathrm{End}(X^{\otimes n})\to\mathrm{End}(F^{\otimes n})$ for all $n$ with

- **(L)** $\alpha_{p+q}(S\otimes T)=\alpha_p(S)\otimes\alpha_q(T)$,
- **(Q)** $\alpha_n(z_w)=z^F_w$ for every $n$ and every $w$, where $z_w$ is the central projection onto the $w$-isotypic part.

**(Q) is a strong condition.** It says that for every interval of $n$ coarse sites the central projection onto each charge $w$ is carried exactly to the corresponding fine central projection. This is a statement about every interval algebra. It is not the weaker symmetry that only the total charge $r$ of the whole chain is conserved. The results below assume (Q) on all intervals, and nothing is claimed under total-charge conservation alone.

**Proposition A (O, referee verdict K1).** Let $X$ have full support and let $F\ne0$. A local refinement exists iff $[F]=k[X]$ in the Grothendieck ring for some integer $k\ge1$. Then $F$ has full support. In that case $\alpha_n(T)=W^{\otimes n}(T\otimes1_{K^{\otimes n}})W^{\otimes n*}$ for a unitary $W\colon X\otimes K\to F$ with $\dim K=k$ is a local refinement, implemented on Hilbert spaces by the unitary
$$U_N\colon\mathcal H_N^{\ell,r}\otimes K^{\otimes N}\to\mathrm{Hom}(r,\ell\otimes F^{\otimes N}),\qquad f\otimes\kappa\mapsto(1_\ell\otimes W^{\otimes N})(f\otimes\kappa),$$
where $X^{\otimes N}\otimes K^{\otimes N}$ is identified with $(X\otimes K)^{\otimes N}$ by reordering the factors of $K$, which carry trivial charge. For $F=X^{\otimes s}$ the target is $\mathcal H_{sN}^{\ell,r}$. The necessity proof uses only (L) for $p=q=1$ and (Q) for $n=1,2$.

*Proof.* (If) $[F]=k[X]$ gives an isomorphism $X\otimes\mathbb C^k\cong F$, unitary after polar decomposition. Then $\alpha_n$ is a unital $*$-homomorphism, (L) holds by the interchange law and (Q) holds because a unitary conjugation carries isotypic projections to isotypic projections. The intertwining $\pi(\alpha_N(T))U_N=U_N(\pi(T)\otimes1)$ is immediate, and $U_N$ is onto because $\mathrm{Hom}(r,\ell\otimes X^{\otimes N}\otimes K^{\otimes N})=\mathrm{Hom}(r,\ell\otimes X^{\otimes N})\otimes K^{\otimes N}$.

(Only if) Write $\mathrm{End}(X)=\bigoplus_xM_{m_x}$ and $F\cong\bigoplus_xf_xx$. By (Q) for $n=1$ the map $\alpha_1$ sends block $x$ unitally into block $x$ of $\mathrm{End}(F)$, so $f_x=k_xm_x$ with $k_x\in\mathbb Z_{\ge0}$, and a minimal projection $q_x$ of block $x$ goes to a projection onto $x\otimes\mathbb C^{k_x}$.

For $n=2$ the same argument gives an integer $r_w\ge0$, defined for each $w\subset X\otimes X$, such that $\alpha_2$ sends block $w$ of $\mathrm{End}(X^{\otimes2})$ unitally into block $w$ of $\mathrm{End}(F^{\otimes2})$ and multiplies ranks by $r_w$. The projection $z_w(q_x\otimes q_y)$ has rank $N_{xy}^w$ in block $w$, so $\alpha_2(z_w(q_x\otimes q_y))$ has $w$-multiplicity $r_wN_{xy}^w$. By (L) it is also the $w$-part of $(x\otimes\mathbb C^{k_x})\otimes(y\otimes\mathbb C^{k_y})$, of multiplicity $N_{xy}^wk_xk_y$. Hence
$$k_xk_y=r_w\quad\text{whenever }N_{xy}^w>0.\tag{*}$$
Taking $y=1$ gives $r_w=k_wk_1$ and taking $x=y=1$ gives $r_1=k_1^2$. Because $F\ne0$ some $k_x>0$, and $(*)$ for any $w\subset x\otimes x$ gives $k_x^2=k_wk_1$, so $k_1>0$. For a dual pair $N_{x\bar x}^1=1$ gives $k_xk_{\bar x}=r_1=k_1^2>0$, so **every** $k_x>0$. Put $\kappa_x=k_x/k_1>0$. Then $(*)$ reads $\kappa_x\kappa_y=\kappa_w$ whenever $N_{xy}^w>0$, so if $K$ is their maximum, choosing $x=y$ attaining it gives $K^2\le K$. Thus every $\kappa_x\le 1$. Since $\kappa_x\kappa_{\bar x}=1$, all are one. Hence $k_x=k_1=:k$ for all $x$ and $[F]=k[X]$, which has full support because $m_x\ge1$. $\square$

The corner problem therefore has a sharp answer inside this class. The isometry $V=W(\,\cdot\otimes\xi)$ is the restriction of a unitary, and the unital embedding keeps the **detail register** $K^{\otimes N}$ as part of the fine kinematics. This is an analogue of a Haar wavelet step. The scaling part stays anyonic and the detail part has trivial charge. Within the class (L), (Q) the obstruction to a unital embedding is the identity $[F]=k[X]$.

**What (Q) does and does not give.** Under $\alpha$ the vacuum block of $\mathrm{End}(X)$ lands in the trivial-charge block of $\mathrm{End}(F)$. That block contains states built from pairs $x\otimes\bar x$, so (Q) *allows* pair content in the image of an empty coarse site. It does not create it. For the explicit form of $\alpha$ the empty coarse site maps into $W(\iota_1\otimes K)$ and which vectors there look like pairs depends on $W$.

## Typed schemes and the integrality dichotomy

A **typed scheme** is a finite set of types $t$ with full-support site objects $X_t$ and a substitution $t\mapsto(t_1,\dots,t_s)$, $s\ge2$. Put $F_t=X_{t_1}\otimes\dots\otimes X_{t_s}$. A **refinement of the scheme** consists of local refinements, in the sense of (L) and (Q), on **all words** $u=(u_1,\dots,u_n)$ of types, $\alpha_u\colon\mathrm{End}(X_{u_1}\otimes\dots\otimes X_{u_n})\to\mathrm{End}(F_{u_1}\otimes\dots\otimes F_{u_n})$.

**Proposition A′ (R).** A refinement of the scheme exists iff for each $t$ there is an integer $k_t\ge1$ with $[X_{t_1}]\cdots[X_{t_s}]=k_t[X_t]$.

*Proof.* (If) Choose unitaries $W_t\colon X_t\otimes\mathbb C^{k_t}\to F_t$ and put $\alpha_u(T)=(\otimes_iW_{u_i})(T\otimes1)(\otimes_iW_{u_i})^*$. (Only if) Require the refinement on all words, in particular on the words $t$ and $tt$ for each type $t$. The proof of Proposition A, which uses only these, applies to each $t$ separately and gives $[F_t]=k_t[X_t]$. $\square$

Because all words are required, the mixed words $tu$ play no role in necessity. If only some words were required, for instance those occurring in one fixed seed word, then $tt$ need not occur and the necessity argument would have to be redone with mixed words. That case is not claimed here.

**Theorem B (O, referee verdict K2).** (i) If $\mathcal C$ is integral, then $X=\bigoplus_xd_x\,x$ refines stationarily, meaning the one-type scheme with $F=X^{\otimes s}$ and $[X]^s=D^{2(s-1)}[X]$, where $D^2=\sum_xd_x^2$. (ii) If some $d_x\notin\mathbb Q$, no typed scheme has a refinement. Hence a full-support typed scheme with a refinement exists iff $\mathcal C$ is integral.

*Proof.* (i) $[X]\cdot y=\sum_x d_x\,xy$ has $w$-coefficient $\sum_xd_xN_{xy}^w=\sum_xd_xN_{w\bar y}^x=d_wd_y$ by Frobenius reciprocity. So $[X][X]=\sum_yd_y[X]\,y=\sum_yd_y^2[X]=D^2[X]$, and iterating gives $[X]^s=D^{2(s-1)}[X]$ with $D^{2(s-1)}\in\mathbb Z_{\ge1}$. Proposition A applies.

(ii) By Proposition A′ we have $[X_{t_1}]\cdots[X_{t_s}]=k_t[X_t]$ with $k_t\ge1$. Choose a Galois automorphism $\sigma$ with $\sigma(d_x)\ne d_x$ for some $x$, which exists since $d_x\notin\mathbb Q$. Then $\sigma\circ d$ is a character other than $d$. For $X_t$ of full support
$$|\sigma(d(X_t))|\le\sum_xm_x|\sigma(d_x)|\le\sum_xm_xd_x=d(X_t),$$
and equality would force $|\sigma(d_x)|=d_x$ and a common phase for all $x$. Since $m_1\ge1$ and $\sigma(d_1)=1$ the phase is $1$, so $\sigma(d_x)=d_x$ for all $x$, a contradiction. Hence $\rho_t=\sigma(d(X_t))/d(X_t)$ satisfies $0<|\rho_t|<1$, with nonvanishing because $\sigma$ is injective. Applying $d$ and $\sigma\circ d$ to the scheme identity, and using that $\sigma$ fixes $k_t$, gives $\rho_t=\rho_{t_1}\cdots\rho_{t_s}$. Let $\rho^*=\max_t|\rho_t|\in(0,1)$, attained at $t$ since there are finitely many types. Then $\rho^*\le(\rho^*)^s$ with $s\ge2$, so $1\le(\rho^*)^{s-1}<1$, a contradiction. The last sentence of the theorem follows because $d_x$ is an algebraic integer, so $\mathcal C$ is non-integral iff some $d_x\notin\mathbb Q$. $\square$

**Exact scope.** Theorem B concerns exact local refinements satisfying (L) and (Q) on all intervals, for finite typed schemes whose site objects all have full support. It does not cover approximate refinements, refinements violating (Q), refinements that are not of the product form (L), schemes with infinitely many types, or sites without full support. It also makes no claim that every local refinement has the form $\mathrm{Ad}\,W^{\otimes n}(\cdot\otimes1)$.

**Checks.**
- $\mathrm{Rep}(S_3)$ with $X=1\oplus\varepsilon\oplus2\rho$ gives $[X]^2=6+6\varepsilon+12\rho=6[X]$.
- $\mathrm{Vec}_G$ with $X=\bigoplus_gg$ gives $[X]^2=|G|[X]$.
- Fibonacci ($d_\tau=\varphi$) and Ising ($d_\sigma=\sqrt2$) are non-integral, so by (ii) they have no full-support typed scheme with a refinement.
- Without full support, Ising with the types $A=\sigma$ and $B=1\oplus\psi$ and the substitutions $A\mapsto AB$, $B\mapsto BB$ satisfies $[\sigma][1+\psi]=2[\sigma]$ and $[1+\psi]^2=2[1+\psi]$. Proposition A′ and its sufficiency part (which did not use full support) give a refinement. Each coarse $A$ site contains exactly one $A$ site of the fine block, so the number of $A$ sites is preserved by this substitution. Here $|\rho_A|=|\rho_B|=1$, which is the equality case in the proof. Nothing general is claimed from this example.

## Related note

[intervals.md](intervals.md) is being written separately and is expected to treat impossibility for homogeneous schemes by algebraic-integer arguments and an inhomogeneous construction. Its claims are not assumed here. The precise distinction is that Theorem B above is a statement about exact refinements satisfying (L) and (Q), for finite typed schemes of full-support sites, and says nothing about other notions of refinement or about inhomogeneous constructions outside that class.

## What is what

- *Split/fuse amplitudes* are $W$ and $\xi$. Replacing $W$ by $W(u\otimes v)$ with $u$ unitary in $\mathrm{End}(X)$ and $v$ unitary on $K$ gives $\alpha\circ\mathrm{Ad}(u^{\otimes n})$, which changes $\alpha$ only by an inner automorphism of the coarse algebra. A general unitary $W'$ gives $\mathrm{Ad}(Y^{\otimes n})\circ\alpha$ with $Y=W'W^*$ block-local. Both are automorphisms of the nets, and whether they matter depends on the reference state.
- *Kinematics* is $(\mathcal H,\mathcal A(I),\alpha)$. The inductive limit of the algebras $\mathrm{End}(X^{\otimes N_j})$ along the injective maps $\alpha$ is an AF algebra. The maps $V_N=U_N(\cdot\otimes\xi^{\otimes N})$ are isometric, so Hilbert spaces form an inductive system. Its further structure, for instance as an incomplete infinite tensor product, is not analysed.
- *Added geometric data* consists of $s$, the site positions and the choice of where blocks sit. The category fixes none of these.
- *Scaling states* and *dynamics* are not touched here.

**Two compatible states (O).** The Markov trace $\tau_n(T)=\mathrm{Tr}(T)/(\dim X)^n$, with $\mathrm{Tr}$ the categorical trace of the unitary structure, satisfies $\tau_{\text{fine}}\circ\alpha=\tau$ exactly, because $\mathrm{Tr}(W^{\otimes n}(T\otimes1)W^{\otimes n*})=k^n\,\mathrm{Tr}(T)$ and $\dim F=k\dim X$. If $W(\iota_1\otimes\xi)=\iota_1^{\otimes s}$, where $\iota_1$ embeds the vacuum slot, the all-empty vector is also exactly compatible. These are the infinite-temperature state and a product state. The note makes **no** claim about which other compatible states exist or whether any of them is critical.

## Open and not checked

- Whether every local refinement equals $\mathrm{Ad}\,W^{\otimes n}(\cdot\otimes1)$ on all of $\mathrm{End}(X^{\otimes n})$, rather than only on $\mathrm{End}(X)^{\otimes n}$.
- Refinements that are inhomogeneous, approximate or not charge preserving. None is ruled out by this note.
- Overlapping filters built from local unitary circuits ([Evenbly–White, p. 1](https://arxiv.org/pdf/1605.07312#page=1)), which keep unitality but spread supports.
- The circle, including the commutant of the arc algebras and the compatibility of refinement with it.
- Infinite-dimensional sites (objects of the ind-completion).
