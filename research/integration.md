# Integrating the two chiral Virasoro actions to $D\times D$

*14 December 2026. [Review](reviews/integration.md). R11 is conditional on [the chiral energy bounds](chiral-energy.md) of R10.*

**Question.** Under (A), (V), (H), (B) of R10, do the smeared fields $T^\pm(f)$ integrate to a projective unitary representation of a group of circle diffeomorphisms? What lies between this and $\mathrm{Diff}^+(S^1)\times\mathrm{Diff}^+(S^1)$?

## 1. Setting

Let $D$ be the group of diffeomorphisms $\varphi$ of $\mathbb R$ with $\varphi(x+2\pi)=\varphi(x)+2\pi$. Writing $\varphi=\mathrm{id}+u$ with $u$ periodic and $1+u'>0$ makes $D$ a Lie group in Milnor's sense, modelled on $C^\infty(S^1)$. It is contractible, since the open set of admissible $u$ is convex. It is the universal cover of $\mathrm{Diff}^+(S^1)$, with Lie algebra $\mathrm{Vect}(S^1)$ and bracket $[f\partial_\theta,g\partial_\theta]=(f'g-fg')\partial_\theta$ [TL, §6.1, (6.1.1), p. 15]. Put $G=D\times D$ and $\mathfrak g=\mathrm{Vect}(S^1)^2$. For real $f=\sum_mf_me^{im\theta}$ let $T^s(f)=\sum_mf_mL^s_m$ on $\mathcal E$, and for $X=(f,g)\in\mathfrak g$ set
$$\pi(X)=i\big(T^+(f)+T^-(g)\big).$$
The vector field $-ie^{im\theta}\partial_\theta$ satisfies $[L_m,L_n]=(m-n)L_{m+n}$ under this bracket, in agreement with (V).

## 2. Theorem R11

**I1 (Lie algebra).** Under R10, $\pi$ is real-linear, maps $\mathcal E$ to $\mathcal E$, is skew-symmetric, and on $\mathcal E$
$$[\pi(X),\pi(Y)]=\pi([X,Y])+iB(X,Y),\qquad B(X,Y)=c^+\omega(f,u)+c^-\omega(g,v),$$
for $Y=(u,v)$ and $\omega(f,h)=\frac1{12}\int_0^{2\pi}(f''+f)h'\,\frac{d\theta}{2\pi}=\frac i{12}\sum_m(m^3-m)f_mh_{-m}$, the cocycle (6.1.2) of [TL, p. 16]. This $B$ is real and bilinear, with $|B(X,Y)|\le\frac{\max c^\pm}{12}\sum_m(1+|m|)^3\big(|f_m||u_{-m}|+|g_m||v_{-m}|\big)$, hence continuous. There is no mixed term.

**I2 (estimates).** Take $A=\mathbf 1+H\ge\mathbf 1$ and $\kappa=2(1+\max_\pm\frac{c^\pm}{12})^{1/2}$. Then $\mathcal E=\bigcap_nD(A^n)$ and, for $\xi\in\mathcal E$,
$$\|\pi(X)\xi\|_n\le|X|_{n+1}\|\xi\|_{n+1},\qquad\|[A,\pi(X)]\xi\|_n\le|X|_{A,n+1}\|\xi\|_{n+1},$$
with $\|\xi\|_n=\|A^n\xi\|$, $|X|_{n+1}=\kappa\sum_m(1+|m|)^{n+3/2}(|f_m|+|g_m|)$ and $|X|_{A,n+1}=\kappa\sum_m|m|(1+|m|)^{n+3/2}(|f_m|+|g_m|)$. These are continuous seminorms on $\mathfrak g$ and increase with $n$.

**I3 (integration).** Under R10 there is a strongly continuous homomorphism $\rho\colon D\times D\to PU(\mathcal H)$ such that every $D(A^n)$ is invariant and acted on continuously, $\rho(\exp tX)=[e^{t\overline{\pi(X)}}]$, and $\overline{\pi(X)}$ is skew-adjoint. It is the unique exponentiation of $\pi$ in the sense of [TL, §5.1, p. 10]. The pulled-back central extension of $D\times D$ by $\mathbb T$ is smooth, with Lie algebra cocycle cohomologous to $B$ [TL, Prop. 5.3.1].

**I4 (cross-chirality).** For real $f,g$ the closures $\overline{T^+(f)}$ and $\overline{T^-(g)}$ are self-adjoint and commute strongly. Hence all unitary lifts of $\rho(D\times1)$ and $\rho(1\times D)$ commute, granted the generation fact in §3.

**I5 (descent).** $\rho$ factors through $\mathrm{Diff}^+(S^1)^2$ if and only if $e^{2\pi i\overline{L^+_0}}$ and $e^{2\pi i\overline{L^-_0}}$ are both scalar, equivalently $\operatorname{spec}\overline{L^s_0}\subset a_s+\mathbb Z$ for some $a_s$. R10 does not give this.

## 3. Proofs

**I1.** For real $f$, $\overline{f_m}=f_{-m}$ and (A) give $\langle\eta,T(f)\xi\rangle=\langle T(f)\eta,\xi\rangle$, so $i T$ is skew-symmetric. By R10 B4, each $L^s_m$ is continuous on $\mathcal E$ in the Fréchet topology of the graph norms $\|\cdot\|_k$ and $T(g)\xi$ is an absolutely convergent series there. Hence
$$T(f)T(g)\xi=\sum_{m,n}f_mg_nL_mL_n\xi,$$
absolutely in every graph norm, since $\|L_mL_n\xi\|_k\le\kappa^2(1+|m|)^{k+3/2}(1+|n|)^{k+5/2}\|\xi\|_{k+2}$ and Fourier coefficients of smooth functions decay faster than any power. Commutators may therefore be taken termwise and regrouped by $m+n=k$. Fourier coefficients of $f'g-fg'$ are $i\sum_{m+n=k}(m-n)f_mg_n$, so $-\sum f_mg_n(m-n)L_{m+n}=iT(f'g-fg')$, which is $\pi([X,Y])$ for each chirality. The central part is $-\frac{c}{12}\sum(m^3-m)f_mg_{-m}=iB$. Conjugation and $m\mapsto-m$ show the sum is purely imaginary, so $B$ is real. As a check, $f=\cos2\theta$ and $g=\sin2\theta$ give $-c/4$ from both formulae. Terms $[L^+,L^-]$ vanish by (V).

**I2.** R10 B4 gives $\|A^kL^s_m\xi\|\le\kappa(1+|m|)^{k+3/2}\|A^{k+1}\xi\|$. Sum over $m$, and use $[H,L_m]=-mL_m$ for the commutator. The step $A\sum=\sum A$ is allowed since $A$ is closed and the series converge in graph norm. For $C^k$ functions $|f_m|\le(1+|m|)^{-k}\cdot$const$\,\|f\|_{C^k}$, so the seminorms are $C^\infty$-continuous.

**I3.** $G$ is a connected, simply connected Milnor Lie group, $A\ge\mathbf 1$ is self-adjoint with $V=\mathcal E$ dense, and (5.2.1)–(5.2.4) of [TL, Thm 5.2.1, p. 11] are I1 and I2. The invariance statement is the theorem's last sentence. The formula for $\rho(\exp tX)$ is [TL, Prop. 5.2.4(i)] and essential skew-adjointness is [TL, Prop. 2.1]. Uniqueness is [TL, Prop. 5.1.1] for exponentiations with $D_\rho\supset\mathcal E$.

**I4.** Fix $f,g$ real. Let $S=\overline{T^+(f)}$, $S'=\overline{T^-(g)}$, $U_t=e^{itS}$, $V_s=e^{isS'}$, as in I3. These commute in $PU(\mathcal H)$ because $\exp t(f,0)$ and $\exp s(0,g)$ commute in $G$. So $U_tV_s=z(t,s)V_sU_t$ for a scalar $z$. It is strongly continuous, and multiplicative in each variable since $z$ is a commutator with central values. A continuous bicharacter of $\mathbb R^2$ is $z=e^{i\kappa ts}$ with $\kappa$ real. For $\xi\in\mathcal E$ the curves $U_t\xi$, $V_s\xi$ are $C^1$ into each $D(A^n)$ [TL, Cor. 2.2, p. 4] and both groups preserve $\mathcal E$. Differentiating $U_t(V_s\xi)=e^{i\kappa ts}V_sU_t\xi$ at $t=0$ gives $SV_s\xi-V_sS\xi=\kappa sV_s\xi$. Differentiating this at $s=0$ gives $i[S,S']\xi=\kappa\xi$. But $[S,S']\xi=\sum f_mg_n[L^+_m,L^-_n]\xi=0$ by the absolute convergence of I1, so $\kappa=0$. For fixed $t$, $U_t$ commutes with every spectral projection of the opposite generator by uniqueness of the Fourier transforms of the scalar spectral measures. Applying the same argument to each of those projections and the first group gives strong commutation. For lifts $\hat\rho$ the commutator $z(g,h)=[\hat\rho(g,1),\hat\rho(1,h)]$ is lift-independent and a homomorphism in each variable. It is trivial on exponentials by the above. The subgroup generated by exponentials is normal, whose image in $\mathrm{Diff}^+(S^1)$ is non-trivial and so everything, as that group is perfect and has no proper normal subgroups [TL, §5.1, footnote 2, p. 10, citing Thurston and Epstein]. The deck group is generated by $\exp(2\pi\partial_\theta)$.

**I5.** The kernel of $D^2\to\mathrm{Diff}^+(S^1)^2$ is $\mathbb Z^2$, generated by translations $\exp(2\pi\partial_\theta)$ in each factor. By I3 these map to $[e^{2\pi i\overline{L^\pm_0}}]$, as in [TL, (6.1.10), p. 16]. The group $\rho$ factors if and only if both are trivial in $PU(\mathcal H)$, and the spectral calculus gives the equivalent form. Not automatic. [TL] verifies it from highest-weight structure, spectrum in $h+\mathbb N$, which R10 does not assume.

## 4. Calibration (diagnostic)

In the comparator of [half-e8-channel.md](half-e8-channel.md) (H6, H7), the centre has twists $\theta_{(12,1)}=e^{4\pi i/5}$, i.e. $h\equiv\frac25\pmod 1$ from $h_{12}=\frac75$, and $\theta_{(0,t)}=e^{-4\pi i/5}$. A Hilbert space satisfying R10 and containing a chiral sector of weight $0$ beside one of weight $\frac75+\mathbb N$ has $e^{2\pi i\overline{L^+_0}}$ with eigenvalues $1$ and $e^{4\pi i/5}$, so it is not scalar. The projective action of $D\times D$ then fails to descend to the product of circle diffeomorphism groups. If instead left and right weights agreed modulo $1$ on each sector, $\rho(\exp2\pi\partial_\theta,\exp(-2\pi\partial_\theta))=[e^{2\pi i(\overline{L^+_0}-\overline{L^-_0})}]$ would be trivial. That is an extra hypothesis, not a consequence. That a half-$E_8$ lattice model has such data is not shown.

## 5. References

- **[TL]** V. Toledano Laredo, *Integrating unitary representations of infinite-dimensional Lie groups*, J. Funct. Anal. 161 (1999) 478–508, [arXiv:math/0106195](https://arxiv.org/pdf/math/0106195#page=11): Prop. 2.1 (p. 3), Cor. 2.2 (p. 4), Thm 3.2.1 (p. 6), Prop. 5.1.1 (p. 10), Thm 5.2.1 (p. 11), Prop. 5.2.4 (p. 12), Prop. 5.3.1 (p. 13), §6.1 (pp. 15–16). Read in the arXiv text.

## 6. Not claimed and open

- No specific categorical lattice family has yet been shown to satisfy the hypotheses of R10.
- No local conformal net, Haag duality, sector recovery, OAR state or realisation of the categorical input.
- Scalarity of $e^{2\pi iL^\pm_0}$, i.e. descent to $\mathrm{Diff}^+(S^1)^2$, and the spin condition on $e^{2\pi i(L^+_0-L^-_0)}$.
- Uniqueness is only within exponentiations in the sense of [TL, §5.1]. The generation of $D$ by exponentials rests on the literature cited there.
