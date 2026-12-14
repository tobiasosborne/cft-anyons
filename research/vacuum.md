# Scale-invariant product states and the Reeh–Schlieder test

*14 December 2026. V1 and V2 passed [independent review](reviews/vacuum.md).*

**Question.** The wavelet maps give exact local unital embeddings $\alpha_{m,n}$ between dyadic levels. Which bare states are compatible with them? And what must a family of bare states satisfy if its limit is to have the Reeh–Schlieder property of a vacuum?

**Answer in brief.** Every unitary fusion category $\mathcal C$ has a one-parameter family $\omega_\lambda$ of product states, given by the categorical trace weighted by occupation. Every occupancy-preserving wavelet embedding pulls this family back to itself exactly, at the same $\lambda$. The states are exact fixed points, but they factorise across every gap, so no local algebra has a cyclic vacuum (V1). Conversely, suppose bare states converge to a limit with a cyclic vacuum for one bounded region. Then their lattice correlation length must grow at least like $2^m/m$, and a finite-depth circuit acting on a product state cannot prepare them (V2).

## 1. Setting

$\mathcal C$ is a nontrivial unitary fusion category, taken strict. Its site is $X=1\oplus H$ with $H=\bigoplus_{a\ne1}a$. The site carries the empty projection $p_0=i_0i_0^*$ and the occupied projection $q=1-p_0$. Write $d_H=\sum_{a\ne1}d_a>0$. On $N$ sites put $\hat N=\sum_jq_j$. A morphism is **occupancy-preserving** if it commutes with $\hat N$. These all are: the rotation gate $G_\theta$, the collision gates $G'$ with any unitary $U\in\mathrm{End}(H\otimes H)$ ([collisions.md](collisions.md)), the Haar rotation $W$ ([fock.md](fock.md)), and the block lifts $T_u$ and the shift ([lift.md](lift.md), Lemma B and W7(a)).

**Embeddings (E).** $\alpha_{m,n}$ is a composite of maps of the form
$$\alpha(T)=\Gamma\,U^*(T\otimes1_{\rm det})\,U\,\Gamma^*,$$
followed by padding. Here $\Gamma$ is a product of occupancy-preserving gates. $U$ is a composite of crossings that move detail strands past blocks. Each crossing is either a unitary braiding $c$, as in [four-tap.md](four-tap.md) §4–5, or a unitary half-braiding $e$ with central vacancy, $e_Y(i_0\otimes1_Y)=1_Y\otimes i_0$, as in K7 and W7(b). The supports obey the hull identity of [collisions.md](collisions.md) §3. For an open set $O$, $\mathfrak A_{\rm loc}(O)$ is the union over $n$ of the level-$n$ operators whose hull lies in $O$, and $\mathfrak A(O)$ is its norm closure in the inductive limit $\mathfrak A_\infty$.

**Trace (std).** $\mathrm{Tr}_{\mathcal C}(f)=\sum_wd_w\,\mathrm{tr}\big(f\circ-\,|\,\mathrm{Hom}(w,Y)\big)$ is the spherical trace on $\mathrm{End}(Y)$, with $d_w>0$. It is tracial and multiplicative, $\mathrm{Tr}(f\otimes g)=\mathrm{Tr}f\,\mathrm{Tr}\,g$. See [EGNO, §4.7](https://doi.org/10.1090/surv/205). Pages not checked.

## 2. V1: the occupation family

For $\lambda\in[0,\infty)$ put $D_\lambda=p_0+\lambda q$ and $Z_\lambda=\mathrm{Tr}\,D_\lambda=1+\lambda d_H$. Note that $D_\lambda^{\otimes N}=\lambda^{\hat N}$. Define
$$\omega_\lambda(T)=\frac{\mathrm{Tr}_{\mathcal C}\big(D_\lambda^{\otimes N}T\big)}{Z_\lambda^N},\qquad \omega_\infty(T)=\frac{\mathrm{Tr}_{\mathcal C}\big(q^{\otimes N}T\big)}{d_H^N},\qquad T\in\mathrm{End}(X^{\otimes N}).$$

**Lemma 1 (central weight).** Let $e$ be a unitary half-braiding with central vacancy. Then $e_Y(D\otimes f)=(f\otimes D)\,e_Y$ for every $f\in\mathrm{End}(Y)$ and every $D\in\mathrm{span}\{p_0,q\}$.

*Proof.* Take the adjoint of the vacancy condition and use $e_Y^*=e_Y^{-1}$. This gives $i_0^*\otimes1_Y=(1_Y\otimes i_0^*)e_Y$. Therefore $e_Y(p_0\otimes1)=(1\otimes i_0)(1\otimes i_0^*)e_Y=(1\otimes p_0)e_Y$, and $q=1-p_0$ commutes in the same way. Naturality in $Y$ moves $f$. $\square$

For a braiding the same identity is naturality in both variables, and no centrality is needed.

**Proposition V1 (reviewed).** Let $\lambda\in[0,\infty]$.

1. $\omega_\lambda$ is a state. It is faithful for $0<\lambda<\infty$.
2. $\omega_\lambda(1\otimes T\otimes1)=\omega_\lambda(T)$. So the states on intervals of $\mathbb Z$ define one state on the chain algebra without an infinite trace.
3. $\omega_\lambda(T_1\otimes1\otimes T_2)=\omega_\lambda(T_1)\,\omega_\lambda(T_2)$ for every gap, including the empty gap.
4. $\omega_\lambda\circ\alpha=\omega_\lambda$ for every embedding of type (E), with the same $\lambda$.
5. Fix nontrivial $\mathcal C$ and let $\omega_m=\omega_{\lambda_m}$ at level $m$. Then $\omega_m\circ\alpha_{m,n}$ converges on every $\mathfrak A_n$ if and only if $\lambda_m$ converges in $[0,\infty]$. The limit is then $\omega_{\lim\lambda_m}$.

*Proof.* (1) $\omega_\lambda(T^*T)=\mathrm{Tr}\big((T(D^{\otimes N})^{1/2})^*(T(D^{\otimes N})^{1/2})\big)/Z^N\ge0$, because $D^{\otimes N}\ge0$ has a square root in $\mathrm{End}(X^{\otimes N})$ and the trace is a positive combination of matrix traces. If $D$ is invertible the trace is faithful.

(2), (3) These follow from multiplicativity and $\mathrm{Tr}\,D=Z$.

(4) $\Gamma$ commutes with $\lambda^{\hat N}$. By Lemma 1, or by naturality for a braiding, each crossing carries $D^{\otimes}$ to $D^{\otimes}$ with the strands reordered. So $UD^{\otimes(n+r)}U^*=D^{\otimes n}\otimes D^{\otimes r}$. By cyclicity,
$$\mathrm{Tr}\big(D^{\otimes(n+r)}\alpha(T)\big)=\mathrm{Tr}\big((D^{\otimes n}T)\otimes D^{\otimes r}\big)=Z^r\,\mathrm{Tr}(D^{\otimes n}T).$$
Padding is handled by (2). For $\lambda=\infty$ replace $D$ by $q$.

(5) By (4), $\omega_m(\alpha_{m,n}T)=\omega_{\lambda_m}(T)$. This is a ratio of polynomials in $\lambda$ that extends continuously to $[0,\infty]$, which gives the "if" direction. For the converse, the one-cell occupancy $\omega_\lambda(q)=\lambda d_H/(1+\lambda d_H)$ is a homeomorphism from $[0,\infty]$ onto $[0,1]$. $\square$

**Lemma R (cyclicity forbids product correlations).** Let $\pi$ be a representation, $\Omega$ a unit vector and $\omega=\langle\Omega,\pi(\cdot)\Omega\rangle$. Let $\mathfrak B_1,\mathfrak B_2$ be $*$-algebras with $[\pi(\mathfrak B_1),\pi(\mathfrak B_2)]=0$, and let $\pi(\mathfrak B_1)\Omega$ be dense. If $\omega(AB)=\omega(A)\omega(B)$ for all $A\in\mathfrak B_1$ and $B\in\mathfrak B_2$, then $\pi(B)=\omega(B)1$.

*Proof.* Put $\eta=(\pi(B)-\omega(B))\Omega$. Then $\langle\pi(A^*)\Omega,\eta\rangle=\omega(AB)-\omega(A)\omega(B)=0$ on a dense set, so $\eta=0$. By commutation, $(\pi(B)-\omega(B))\pi(A)\Omega=\pi(A)\eta=0$ on a dense set as well. $\square$

**Corollary V1′ (reviewed).** Fix $\lambda\in[0,\infty]$, a bounded open $O_1$ and any representation in which $\omega_\lambda$ is a vector state. Then the vector is not cyclic for $\pi(\mathfrak A(O_1))$.

*Proof.* If it were cyclic, the space would be the GNS space of $\omega_\lambda$. Take $O_2$ bounded and at positive distance from $O_1$. Two level-$n$ operators with disjoint hulls sit on disjoint cell intervals at a common level, so they commute and, by (3) and (4), factorise. The algebra $\mathfrak A_\infty$ is simple. Each level is simple by the argument of K7′, Steps 2–3, which uses only full support, and injective limits of simple algebras are simple (std). So $\pi$ is faithful and $\pi(\mathfrak A_{\rm loc}(O_2))\not\subset\mathbb C1$, which contradicts Lemma R. $\square$

Neither Haag duality nor an entropy law is assumed. Only locality and the factorisation are used.

## 3. V2: a lower bound on the correlation length

**Hypotheses.** (H1) The embeddings form a local inductive system with the hull identity, as in (E). Of the categorical structure only locality is used. (H2) States $\omega_m$ on $\mathfrak A_m$ satisfy $\omega_m\circ\alpha_{m,n}\to\omega$ on each $\mathfrak A_n$. (H3) In the GNS representation of $\omega$ the vector $\Omega$ is cyclic for $\pi(\mathfrak A(O_1))''$, with $O_1$ bounded. (H4) There is a bounded $O_2$ with $\mathrm{dist}(O_1,O_2)\ge\delta>0$ and $\pi(\mathfrak A(O_2))\not\subset\mathbb C1$. Condition (H4) is automatic when $\mathfrak A_\infty$ is simple. (H5) Along a subsequence $\mathcal M$, for contractions $S,S'\in\mathfrak A_m$ on $a$ and $b$ sites at site distance $r$,
$$|\omega_m(SS')-\omega_m(S)\omega_m(S')|\le C\,(1+a+b)^d\,e^{-r/\xi_m},$$
with $C$ and $d$ independent of $m$.

**Theorem V2 (reviewed).** Under (H1)–(H5) there are constants $c_0$ and $m_0$ such that
$$\xi_m\ \ge\ \frac{\delta\,2^m-1}{c_0+d\,m\log2}\qquad(m\in\mathcal M,\ m\ge m_0).$$
Hence $\xi_m=o(2^m/m)$ is impossible along any subsequence on which (H5) holds. Equivalently, if (H5) holds with $\xi_m=o(2^m/m)$, then every pair at positive hull distance has zero limiting covariance, and no bounded region satisfies (H3) and (H4).

*Proof.* **A fixed pair.** The unital $*$-algebra $\pi(\mathfrak A_{\rm loc}(O_1))$ is strongly dense in $\pi(\mathfrak A(O_1))''$ by the bicommutant theorem, so $\pi(\mathfrak A_{\rm loc}(O_1))\Omega$ is dense. Operators at disjoint hulls commute. If every pair in $\mathfrak A_{\rm loc}(O_1)\times\mathfrak A_{\rm loc}(O_2)$ had zero covariance, Lemma R would make $\pi$ scalar on $\mathfrak A_{\rm loc}(O_2)$, and so on its closure, against (H4). So there exist $n$ and contractions $A,B\in\mathfrak A_n$, with hulls of lengths $\ell_A,\ell_B$ inside $O_1,O_2$, such that $c=\omega(AB)-\omega(A)\omega(B)\ne0$.

**Transport.** Put $A_m=\alpha_{m,n}A$ and $B_m=\alpha_{m,n}B$. They are contractions, because $\alpha$ is isometric. By the hull identity their supports lie in the same hulls. So $1+a+b\le K2^m$ with $K=1+\ell_A+\ell_B$, and $r\ge\delta2^m-1$. Since $\alpha$ is a homomorphism and $AB$ is a fixed-patch operator, (H2) gives $c_m\to c$. Hence $|c_m|\ge|c|/2$ for large $m$.

**Bound.** By (H5), $|c|/2\le CK^d2^{dm}e^{-(\delta2^m-1)/\xi_m}$. Take logarithms with $c_0=\log(2CK^d/|c|)$. Once $\delta2^m>1$ the left side of $(\delta2^m-1)/\xi_m\le c_0+dm\log2$ is positive, and so is the right side. $\square$

In physical units the correlation length $\xi_m2^{-m}$ may shrink at most like $1/m$.

**Scope.** The estimate is needed for supports of size of order $2^m$, because $\alpha_{m,n}A$ spreads over about $2^{m-n}$ sites. A clustering bound for supports of bounded size does not suffice. *(Diagnostic.)* Take $\mathrm{Vec}_{\mathbb Z_2}$ and two blocks of $2^m$ sites, $\delta2^m$ apart. Let the state be uniform on configurations in which the two blocks have equal parity, and product elsewhere. Every observable that misses one site of the two blocks sees the uniform product state. Yet the two block parities, which are contractions, have covariance $1$.

**Corollary V2′ (finite depth).** Let $\omega_m=\varpi_m\circ\mathrm{Ad}\,W_m^*$, where $\varpi_m$ factorises on disjoint intervals, as $\omega_\lambda$ does, and $W_m$ is a circuit of $D_m$ layers of gates of range at most $\rho$. The light cone enlarges supports by $\rho D_m$ on each side, so covariances vanish whenever $r>2\rho D_m$. Under (H1)–(H4), the transport step therefore forces
$$D_m\ \ge\ \frac{\delta\,2^m-1}{2\rho}.$$
Bounded depth, or depth $o(2^m)$, cannot work.

**Remark V2″ (exact fixed points).** Let one state $\omega_*$ on the chain algebra satisfy $\omega_*\circ\alpha=\omega_*$ and (H5) with a fixed $\xi$. Then $c_m=c$ for all $m$, and the bound forces $c=0$. Such a state is therefore exactly product for every pair at positive hull distance. V1 is the simplest instance.

## 4. Running example: half-$E_8$

Take $X=1+x+y+t$ with the lift $1\oplus(12,1)$ of [half-e8-lifts.md](half-e8-lifts.md) (H4, H5). The category has no braiding, so the crossings are the half-braiding of this lift. Its unit inclusion is central, so Lemma 1 applies. The occupied weight is $d_H=d_x+d_y+d_t=\dim(12,1)=[13]\approx9.358$, where $[j]=\sin(j\pi/30)/\sin(\pi/30)$. So $Z_\lambda=1+\lambda[13]$ and the one-cell occupancy is $\lambda[13]/(1+\lambda[13])$.

Since $(12,1)$ is simple in $Z(\mathcal C)$, $\mathrm{End}_{Z(\mathcal C)}(X)=\mathbb Cp_0\oplus\mathbb Cq$. So the central weights are exactly the $D_\lambda$, up to scale. A separate weight on the Fibonacci label $t$ is not central for this lift, and the proof of (4) does not carry it. That is not shown to fail; the argument simply does not apply. The state $\omega_\infty$ is the normalised trace weighted by $q$, supported on fully occupied configurations. All of these fail Corollary V1′.

## 5. What the wavelets leave open

The wavelet results fix the kinematics: [K6](fock.md), [W4](four-tap.md), [W5–W6](collisions.md) and [W7](lift.md). By [W8](local-net.md) the kinematic local algebras are of type I, so a CFT vacuum must be a state that is not normal there. V1 shows that the most natural non-normal states compatible with every occupancy-preserving embedding, filling cells at a fixed density, are exact fixed points of the embeddings and yet trivial ones. V2 makes the requirement quantitative and independent of the category. Bare states must have lattice correlation length of order $2^m$ up to a factor $m$, and they cannot come from a finite-depth circuit acting on a product state. Compatibility with $\alpha$ is therefore not a selection principle for the vacuum. The prescription must supply an additional entangling ingredient, a dynamics or a hierarchical circuit whose coarse gates span of order $2^k$ sites. What that ingredient is remains **open**.

## 6. Next test

For half-$E_8$, begin with the occupation projections of two coarse cells whose padded hulls are separated. Transport them to finer meshes with $\alpha_{m,n}$. A nonzero limiting covariance would distinguish a candidate from every state in V1. Zero covariance for this one pair does not exclude it. Lemma R needs factorisation for the full algebras of two separated regions. The necessary test is the existence of *some* correlated pair.

## 7. Not claimed

- No classification of $\alpha$-invariant states. V1 covers one family, and V2″ covers only clustering states.
- Lemma 1 is sufficient for (4), not shown necessary. Gates that create pairs, and weights that are not central, are not treated.
- No lattice model is shown to satisfy (H2)–(H5). Nothing is inferred about any particular CFT.
- The standard facts marked (std) are not located to a page.

## References

- [fock.md](fock.md) K7 and K7′, [four-tap.md](four-tap.md) Proposition 4, [collisions.md](collisions.md) §1 and §3, [lift.md](lift.md) Lemma B and W7, [local-net.md](local-net.md) W8, [half-e8-lifts.md](half-e8-lifts.md) H3–H5.
- [EGNO] P. Etingof, S. Gelaki, D. Nikshych, V. Ostrik, *Tensor Categories*, AMS Surveys 205 (2015), <https://doi.org/10.1090/surv/205>, §4.7, pivotal and spherical traces. Not page-checked.
