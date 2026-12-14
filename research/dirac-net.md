# The even Dirac net on the cylinder

*14 December 2026. [Source-check log and reading brief](reviews/dirac-net.md). Label W24. Statement and proofs by Opus 5.5. W24 is a **proposed** result until a different model has read it. It assumes the output of W23 exactly as stated in §1 and uses nothing else from W23.*

**Question.** Two complex chiral massless fermions on the spatial circle, Neveu–Schwarz, one moving right and one left, with opposite Hardy polarisations, act on the global even Fock subspace. Which local conformal net in $1+1$ dimensions do they define on double cones, which axioms hold, on which cover does the symmetry act, and does the net agree at time zero with the even CAR algebras of W23?

**Answer in brief.** Put each branch on a copy of the free fermion conformal net on the circle, the right-movers on the reflected circle. On a double cone take the even part of the graded tensor product of the two chiral algebras and restrict it to the global even subspace. This is a local net on the Einstein cylinder $E=\mathbb R\times S^1$ with positive energy, a unique vacuum that is cyclic and separating for every double cone, covariance under both chiral Möbius groups and projective covariance under both chiral diffeomorphism groups, with central charges $(1,1)$. At time zero it is the W23 algebra of the arc. Its odd–odd part has both chiral weights in $\mathbb Z+\tfrac12$. So the symmetry acts through $(\mathrm{M\ddot ob}^{(2)}\times\mathrm{M\ddot ob}^{(2)})/\langle(-1,-1)\rangle$, which is periodic in time with period $2\pi$, and not through $\mathrm{M\ddot ob}\times\mathrm{M\ddot ob}$. This is the bosonic part of the free Dirac fermion. Nothing here is a new CFT.

## 1. Input assumed from W23

- $K$ is the space of antiperiodic functions, $f(x+2\pi)=-f(x)$, with $\langle f,g\rangle=\frac1{2\pi}\int_0^{2\pi}\bar fg\,dx$ and orthonormal basis $e_k=e^{ikx}$, $k\in\mathbb Z+\tfrac12$. Let $Q_\pm$ project onto $\pm k>0$.
- For $\sigma\in\{R,L\}$ a Fock representation $\psi_\sigma$ of $\mathrm{CAR}(K)$, complex linear in $f$, on $F_\sigma$ with vacuum $\Omega_\sigma$ and creation projection $Q_\sigma\in\{Q_+,Q_-\}$, $Q_R\ne Q_L$. That is, $\psi_\sigma(f)\Omega_\sigma=0$ for $f\perp Q_\sigma K$ and $\psi_\sigma(f)^*\Omega_\sigma=0$ for $f\in Q_\sigma K$. Let $\Gamma_\sigma$ be the grading unitary.
- Heisenberg evolution $\mathrm{Ad}\,e^{itH_\sigma}$ with $H_\sigma\Omega_\sigma=0$ acts by $\psi_\sigma(f)\mapsto\psi_\sigma(f^\sigma_t)$, $f^\sigma_t(x)=f(x-s_\sigma t)$, $s_R=-1$, $s_L=+1$. So $\psi_R(t,x)=\psi_R(0,x-t)$ moves right.
- The branches anticommute through $\psi_R(f)\otimes1$ and $\Gamma_R\otimes\psi_L(g)$ on $F_R\otimes F_L$. The global even subspace is $H_0=F_R^0\otimes F_L^0\oplus F_R^1\otimes F_L^1$.
- For a proper open arc $I$ of the spatial circle, $B(I)$ is the fixed-point algebra of $\mathrm{Ad}(\Gamma_R\otimes\Gamma_L)$ in $\{\psi_R(f)\otimes1,\Gamma_R\otimes\psi_L(g)\mid f,g\text{ vanish outside }I\}''$, restricted to $H_0$.

Antilinear smearing, the opposite order of the branches or another normalisation of $K$ only relabel what follows. The reader should check that W23 matches one of these.

## 2. Source inputs

Page numbers are those of the PDFs, which equal the printed ones. The log records what was read.

- **S1** [Tener, *Geometric realization of algebraic CFTs*, arXiv:1611.01176v2](https://arxiv.org/pdf/1611.01176v2#page=8), p. 8. $F$ is the Fock space of $L^2(S^1)$ for the Hardy projection $p$ onto $\overline{\mathrm{span}}\{z^n\mid n\ge0\}$. $\mathrm{Diff}^{NS}_+(S^1)=\{(\psi,\gamma)\mid\psi^2=(\gamma^{-1})'\}$ acts by $u_{NS}(\psi,\gamma)f=\psi\cdot(f\circ\gamma^{-1})$ with even projective implementers $U_{NS}$. Eq. (2.4) gives $U_{NS}(e^{-i\theta/2},r_\theta)=e^{i\theta L_0}$. The vectors $a(e_J)a(e_I)^*\Omega$ with $J\subset\mathbb Z_{<0}$, $I\subset\mathbb Z_{\ge0}$ form an eigenbasis with $L_0=\sum_{I}(i+\frac12)-\sum_J(j+\frac12)$, so $\mathrm{spec}\,L_0=\frac12\mathbb Z_{\ge0}$.
- **S2** [Tener, Def. 2.27, Thm 2.28, Example 2.31](https://arxiv.org/pdf/1611.01176v2#page=20), pp. 20–21. $M(J)=\{a(f),a(f)^*\mid\mathrm{supp}\,f\subset J\}''$ with $U_{NS}$ is a Fermi conformal net. This means grading, isotony, graded locality, covariance under $\mathrm{Diff}^{NS}_+$ with localisation, an honest representation of $\mathrm{M\ddot ob}^{NS}$, a unique invariant vacuum that is cyclic, and $L_0\ge0$. Moreover $\Gamma U=U\Gamma$, $U(-1,\mathrm{id})=e^{2\pi iL_0}=\Gamma$ and Reeh–Schlieder hold. Example 2.31 calls the verification straightforward and points to [Wassermann §15](https://arxiv.org/pdf/math/9806031#page=21) for cyclicity.
- **S3** [Tener, Example 2.22, Prop. 2.23, Prop. 2.26](https://arxiv.org/pdf/1611.01176v2#page=17), pp. 17 and 19. The charged free fermion vertex superalgebra on the finite-energy vectors of $F$ has $c=1$, and the representation integrated from its Virasoro algebra is $U_{NS}$. Cross-check [Carpi–Gaudio–Hillier, arXiv:2304.14263v3, Example 7.2 and Remark 7.4](https://arxiv.org/pdf/2304.14263v3#page=67), p. 67. The complex free fermion net is an irreducible graded-local conformal net with $c=d/2=1$, and the Segal and vertex-algebra constructions give the same net.
- **S4** [Carpi–Kawahigashi–Longo, arXiv:0705.3609v2](https://arxiv.org/pdf/0705.3609v2#page=6), p. 6 graded locality and the local Bose subnet, p. 8 Prop. 8 $U(2\pi)=\Gamma$, p. 13 the graded tensor product with Bose part $A_{1b}\otimes A_{2b}+\Gamma_1A_{1f}\otimes A_{2f}$.
- **S5** [Kawahigashi–Longo, arXiv:math-ph/0304022](https://arxiv.org/pdf/math-ph/0304022v1#page=6), p. 6. A local Möbius covariant net on Minkowski space $M$ has isotony, spacelike locality, a unitary representation of $\widetilde{PSL}(2,\mathbb R)\times\widetilde{PSL}(2,\mathbb R)$ with local covariance, a cyclic invariant vacuum and positive time translations. Prop. 2.1 says it factors through $G$, the quotient by spatial $2\pi$ rotation, so the net extends to $E$ with $M\cong O_M=\{|t\pm x|<\pi\}$. P. 8 defines a local conformal net by a projective representation of $\mathrm{Conf}(E)$ with local diffeomorphisms acting trivially. P. 7, Prop. 2.2(ii), gives Haag duality on $E$.

## 3. Geometry and the net

Use light-cone coordinates $a_L=t+x$, $a_R=t-x$ on the cover $\mathbb R^2$ of $E$. Then $E=\mathbb R^2/\langle\delta\rangle$ with $\delta(a_L,a_R)=(a_L+2\pi,a_R-2\pi)$. A **double cone** $O$ is the image of $\tilde I_L\times\tilde I_R$ for open intervals of length less than $2\pi$. The image is injective, since $|\Delta a_L|<2\pi$. Its **chiral arcs** are $J_\sigma(O)=\exp(i\tilde I_\sigma)$. Put
$$C(O)=\{a(f)\otimes1,\ \Gamma\otimes a(g)\mid\mathrm{supp}\,f\subset J_R(O),\ \mathrm{supp}\,g\subset J_L(O)\}''\subset B(F\otimes F),$$
$$A(O)=C(O)^{\gamma}\big|_{H_0},\qquad\gamma=\mathrm{Ad}(\Gamma\otimes\Gamma),\qquad H_0=F^0\otimes F^0\oplus F^1\otimes F^1.$$
By S4, p. 13, $A(O)$ is generated on $H_0$ by the same-branch even operators $x_0\otimes1$ and $1\otimes y_0$ and the mixed odd–odd operators $x_1\Gamma\otimes y_1$, with $x_i\in M(J_R(O))$ and $y_i\in M(J_L(O))$ of degree $i$. Thus $\psi_R^*\psi_L$ and $\psi_R\psi_L$ lie in $A(O)$, and $A(O)$ strictly contains $M^0(J_R)\otimes M^0(J_L)$, whose vacuum vectors span only $F^0\otimes F^0$.

## 4. Statement

For $\sigma\in\{R,L\}$ let $(W_\sigma f)(e^{ia})=e^{-ia/2}f(s_\sigma a)$. Let $\rho_R=(\tilde r_{2\pi},1)$ and $\rho_L=(1,\tilde r_{2\pi})$ be the central full turns in $\mathrm{M\ddot ob}^{(\infty)}\times\mathrm{M\ddot ob}^{(\infty)}$, with the first factor acting on $a_R$.

**W24 (proposed).** Assume §1.

1. *Polarisation.* $H_R,H_L\ge0$ iff $Q_R=Q_+$ and $Q_L=Q_-$. Then there are unitaries $V_\sigma\colon F_\sigma\to F$ with $V_\sigma\Omega_\sigma=\Omega$, $V_\sigma\psi_\sigma(f)V_\sigma^*=a(W_\sigma f)$, $V_\sigma\Gamma_\sigma V_\sigma^*=\Gamma$ and $V_\sigma H_\sigma V_\sigma^*=L_0$. The map $W_\sigma$ is unitary and carries functions vanishing outside $I$ onto functions vanishing outside $\exp(is_\sigma I)$.
2. *Axioms on $E$.* $O\mapsto A(O)$ is isotone and local, indeed $A(O_1)$ and $A(O_2)$ commute whenever both pairs of chiral arcs are disjoint, which holds for spacelike $O_1,O_2$. $U=U_{NS}\otimes U_{NS}$ restricts to $H_0$ and gives Möbius covariance and projective $\mathrm{Diff}^{NS}_+\times\mathrm{Diff}^{NS}_+$ covariance with localisation. The energy $L_0\otimes1+1\otimes L_0$ has spectrum in $\mathbb Z_{\ge0}$ on $H_0$, and the Minkowski time translations have positive generator. $\Omega\otimes\Omega$ is the only invariant vector, even for rotations alone, and it is cyclic and separating for every $A(O)$. The net is irreducible on $H_0$. Both central charges equal $1$.
3. *Time zero.* $(V_R\otimes V_L)B(I)(V_R\otimes V_L)^*=A(O_I)$, where $O_I$, the causal completion of $\{0\}\times I$, has $J_L=\exp(iI)$ and the reflected arc $J_R=\exp(-iI)$.
4. *Weights.* Both chiral weights lie in $\mathbb Z$ on $F^0\otimes F^0$ and in $\mathbb Z+\frac12$ on $F^1\otimes F^1$. Energy and momentum $1\otimes L_0-L_0\otimes1$ are integers on $H_0$.
5. *Descent.* On the centre, $U(\rho_R^m\rho_L^n)=1$ on $H_0$ iff $m+n$ is even. So $U$ factors through $G$ and further through $(\mathrm{M\ddot ob}^{(2)}\times\mathrm{M\ddot ob}^{(2)})/\langle(-1,-1)\rangle$, which acts on the time-periodic cylinder $E/\langle t\mapsto t+2\pi\rangle$. $U(\rho_R)$ is not a scalar on $H_0$, so no projective representation of $\mathrm{M\ddot ob}\times\mathrm{M\ddot ob}$ lifts to $U$.
6. *Minkowski patch.* Restricted to double cones in $O_M$, $A$ is a local conformal net in the sense of S5 with central charges $(1,1)$, subject to the identification of $\mathrm{Conf}(E)$ noted in §6. Haag duality on $E$ then follows from S5, Prop. 2.2(ii).

**Not claimed.** No novel CFT, no scaling theorem for any lattice model or category, no identification with a bosonic tensor product of two chiral even nets, which item 5 and §3 exclude, and no interaction. Split property, strong additivity, sectors and modular invariance are not checked.

## 5. Proofs

**Item 1.** Since $\mathrm{Ad}\,e^{itH_\sigma}\psi_\sigma(e_k)=e^{-is_\sigma kt}\psi_\sigma(e_k)$ and $H_\sigma\Omega_\sigma=0$, the vector $\psi_\sigma(e_k)\Omega_\sigma$ has energy $-s_\sigma k$ and $\psi_\sigma(e_k)^*\Omega_\sigma$ has energy $s_\sigma k$. Exactly one of them is nonzero, the first iff $e_k\in Q_\sigma K$. Positivity therefore forces $-s_\sigma k>0$ on $Q_\sigma K$, so $Q_R=Q_+$, $Q_L=Q_-$. Conversely, $W_\sigma e_k=z^{n}$ with $n=s_\sigma k-\frac12\in\mathbb Z$, a bijection of labels, so $W_\sigma$ is unitary, and $e_k\in Q_\sigma K$ iff $n\le-1$. By S1, $a(z^n)\Omega\ne0$ iff $n<0$, so $f\mapsto a(W_\sigma f)$ is a Fock representation of $\mathrm{CAR}(K)$ with the same creation projection $Q_\sigma$. Two such representations have the same vacuum state, computed by moving annihilators to the right, and their vacua are cyclic. Uniqueness of the GNS representation gives $V_\sigma$. A direct computation gives
$$W_\sigma f^\sigma_t=u_{NS}(e^{-it/2},r_t)\,W_\sigma f,$$
since $(W_\sigma f^\sigma_t)(e^{ia})=e^{-it/2}e^{-i(a-t)/2}f(s_\sigma(a-t))$ and $(e^{-it/2})^2=(r_t^{-1})'$. Both $V_\sigma e^{itH_\sigma}V_\sigma^*$ and $e^{itL_0}=U_{NS}(e^{-it/2},r_t)$ implement this Bogoliubov map and fix $\Omega$ (S1, S2). Two implementers that fix a cyclic vector of an irreducible representation coincide. The same argument with $f\mapsto-f$ gives $\Gamma$. Hence $H_\sigma\cong L_0\ge0$. Supports move as stated because $W_\sigma$ multiplies by a unimodular function after $a\mapsto s_\sigma a$. □

**Spacelike implies chirally disjoint.** If $J_L(O_1)\cap J_L(O_2)\ne\emptyset$, pick $p\in O_1$, $q\in O_2$ with $a_L(q)-a_L(p)\in2\pi\mathbb Z$ and replace $q$ by its translate under a power of $\delta$ so that $\Delta a_L=0$. Then $p,q$ are lightlike or equal, not spacelike. The same holds for $a_R$. □

**Item 2.** Isotony is clear. For locality let the arcs be disjoint. Each generator of $C(O_1)$ anticommutes with each generator of $C(O_2)$ and its adjoint, by the CAR for orthogonal supports and by $\Gamma a=-a\Gamma$. So even polynomials in the generators of $C(O_1)$ commute with $C(O_2)$. They are weakly dense in $C(O_1)^\gamma$ by the normal expectation $\frac12(1+\gamma)$, so $A(O_1)$ and $A(O_2)$ commute.

A lift $g=(g_R,g_L)$ acts on $\mathbb R^2$ factorwise and commutes with $\delta$, since lifts commute with the $2\pi$ shift. It maps double cones to double cones with $J_\sigma(gO)=\dot g_\sigma J_\sigma(O)$. As $U_{NS}$ commutes with $\Gamma$ (S2), $U(g)$ commutes with $\Gamma\otimes1$ and $1\otimes\Gamma$. It maps $a(f)\otimes1$ into $C(gO)$ and $\Gamma\otimes a(g)$ to $\Gamma\otimes U_{NS}a(g)U_{NS}^*$. Hence $U(g)A(O)U(g)^*=A(gO)$. The same argument with S2 gives projective diffeomorphism covariance, and an element localised in $J_R(O)'\times J_L(O)'$ commutes with $C(O)$, hence with $A(O)$.

Time translation by $s$ is $(\tilde r_s,\tilde r_s)$, with generator $L_0\otimes1+1\otimes L_0\ge0$. By S1 a basis vector of parity $|I|+|J|$ has $L_0$ equal to a sum of $|I|+|J|$ elements of $\mathbb Z_{\ge0}+\frac12$, which gives item 4 and integrality on $H_0$. Minkowski positivity is the Lemma below applied to each factor.

If $\xi\in H_0$ is invariant then $(L_0\otimes1)\xi=0$, so $\xi\in\mathbb C\Omega\otimes F$ by S1, and then $\xi\in\mathbb C\,\Omega\otimes\Omega$. For cyclicity, $\frac12(1\pm\Gamma)M(J)\Omega$ is dense in $F^{0}$, respectively $F^1$, by Reeh–Schlieder (S2) and $\Gamma M(J)\Gamma=M(J)$. Now $(x_1\Gamma\otimes y_1)(\Omega\otimes\Omega)=x_1\Omega\otimes y_1\Omega$, so $A(O)\Omega\otimes\Omega$ is dense in both summands of $H_0$. The double cone with arcs $J_\sigma(O)'$ is disjoint from $O$ in both arcs, so its algebra commutes with $A(O)$ and $\Omega\otimes\Omega$ is separating. For irreducibility split every test function into pieces on arcs shorter than $\pi$. Any two such arcs lie in one proper arc, so every even monomial in these generators is a product of pairs, each in some $C(O)^\gamma$. Hence $\bigvee_OA(O)$ contains the even part of the irreducible CAR algebra of $F\otimes F$, which restricts to $B(H_0)$. The central charges are S3. □

**Lemma.** *In a unitary representation of $\mathrm{M\ddot ob}^{(\infty)}$ with $L_0\ge0$, the translation generator $P$ is positive.*

*Proof.* In $\mathfrak{sl}(2,\mathbb R)$ acting on $\mathbb R\cup\{\infty\}$, the rotation generator is $\frac12(\mathsf p+\mathsf k)$ with $\mathsf k=\mathrm{Ad}(R_\pi)\mathsf p$, and the dilation $\mathsf d$ satisfies $\mathrm{Ad}(e^{s\mathsf d})\mathsf p=e^{s}\mathsf p$, $\mathrm{Ad}(e^{s\mathsf d})\mathsf k=e^{-s}\mathsf k$. On the Gårding domain $L_0=\frac12(P+K)$ with $K$ unitarily equivalent to $P$. For $\xi$ in that domain and $\xi_s=U(e^{-s\mathsf d})\xi$,
$$0\le2\langle\xi_s,L_0\xi_s\rangle=e^{s}\langle\xi,P\xi\rangle+e^{-s}\langle\xi,K\xi\rangle.$$
Divide by $e^s$ and let $s\to\infty$. The Gårding domain is a core for $P$. □

**Item 3.** $V_R\otimes V_L$ carries $\psi_R(f)\otimes1$ to $a(W_Rf)\otimes1$, $\Gamma_R\otimes\psi_L(g)$ to $\Gamma\otimes a(W_Lg)$ and $\Gamma_R\otimes\Gamma_L$ to $\Gamma\otimes\Gamma$. By item 1, $f$ vanishing outside $I$ gives $W_Rf$ supported in $\exp(-iI)$ and $W_Lg$ in $\exp(iI)$. At $t=0$ these are $a_R=-x$ and $a_L=x$, the arcs of $O_I$. Closed support in the open arc or vanishing outside it give the same algebra, as $\|a(f)\|=\|f\|$. Fixed points and $H_0$ correspond. □

**Item 5.** By S2, $U_{NS}(-1,\mathrm{id})=\Gamma$, and $(-1,\mathrm{id})$ is the image of $\tilde r_{2\pi}$ since $(e^{-it/2},r_t)$ reaches it at $t=2\pi$. So $U(\rho_R)=\Gamma\otimes1$ and $U(\rho_L)=1\otimes\Gamma$. On $H_0$ both equal $+1$ on $F^0\otimes F^0$ and $-1$ on $F^1\otimes F^1$, and both summands are nonzero. Hence $U(\rho_R^m\rho_L^n)=(\pm1)^{m+n}$ there. In particular $\delta=\rho_L\rho_R^{-1}$ and time translation by $2\pi$, which is $\rho_L\rho_R$, act trivially. A projective representation of $\mathrm{M\ddot ob}\times\mathrm{M\ddot ob}$ lifting to $U$ would make $U(\rho_R)$ a scalar. □

Geometrically $\rho_R$ is $\tau(t,x)=(t+\pi,x+\pi)$ on $E$, the deck transformation of $E/\langle t\mapsto t+2\pi\rangle$ over the light-ray torus $S^1\times S^1$. Then $A(\tau O)=A(O)$ because the arcs agree, while $\mathrm{Ad}\,U(\rho_R)$ is $+1$ on same-branch even operators and $-1$ on mixed odd–odd ones. The half-integer chiral weights of the mixed sector are exactly the obstruction.

**Item 6.** Items 2 and 5 give the axioms of S5 on $O_M$. The diffeomorphism condition of S5 uses $\mathrm{Conf}(E)$, generated by $\mathrm{Diff}(\mathbb R)\times\mathrm{Diff}(\mathbb R)$, space rotations and time translations (S5, p. 8). Each lies in the image of $\mathrm{Diff}^{(\infty)}\times\mathrm{Diff}^{(\infty)}$, on which $U$ is defined. □

## 6. Doubts and unchecked points

- S2 states the Fermi conformal net axioms for $M$ without writing out the diffeomorphism part. It rests on $u_{NS}\in U_{\rm res}$, attributed to Tener's 2017 paper, §2.1, which I did not read. S3 from Carpi–Gaudio–Hillier is an independent route to the same net.
- I did not find in a source that $\mathrm{Conf}(E)$ is the quotient of $\mathrm{Diff}^{(\infty)}(S^1)^2$ by $\delta$. Item 6 uses only that every element of $\mathrm{Conf}(E)$ is such an image.
- Haag duality on $E$ is taken from S5, Prop. 2.2(ii), whose proof cites Brunetti–Guido–Longo, which I did not read.
- The match with W23 conventions in §1 is assumed, not checked.

## 7. Diagnostics

None. No numerics were run. The identification of energies in item 1 was checked by hand on single modes, for example $\psi_R(e_{1/2})\Omega_R\mapsto a(z^{-1})\Omega$ with energy $\frac12$ on both sides.
