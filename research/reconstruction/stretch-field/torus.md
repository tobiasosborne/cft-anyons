# What do the pressure and the torus say about the stretch?

*PR179, pressure and torus part (SF5–SF6) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Plane](plane.md) · [Scaling](scaling.md)*

**Question.** [DP9 of PR166](../diagonal-propagation/stretch.md#1-dp9-gaussian-domination-at-finite-size) bounds the modes of a local stretch on the torus by the deficit $\Delta_n(\kappa)$ of its finite-size symbol. Whether $\Delta_n(\kappa)$ stays bounded in $n$ is left open there. What does a normalised bound on uniform closed traces contribute, and what is missing between the plane bound of [SF2](plane.md#3-sf2-the-deficit-on-the-plane) and the torus?

**Answer.** A bound relative to an arbitrary function of $\theta$ contributes nothing, since every path has one. A bound relative to the actual bulk pressure controls values of the logarithm of the trace and not its second derivative. The plane bound comes from a second set of reflections. On the square torus these reflections have connected complements, and a half rotation enters the trace. The sign that SF2 uses is then not available. The question of PR166 stays open.

## 1. SF5. The bulk pressure and envelopes

**Input.** $F_\theta$, $|\theta|\le\theta_0$, is as in [SF1](plane.md#1-sf1-the-two-signs). As in DP9 put $F_\theta$ on the $A$ faces and $F$ on the $B$ faces. $T_n(\theta)=B^{1/2}A_\theta B^{1/2}$ is the transfer on $n$ cells in the $t$ reading, in all punctures. $w_p=d_p/\mathcal D$, $\Lambda_n(\theta)=\log\|T_n(\theta)\|$, and $Z_{m,n}(\theta)=\sum_pw_p\operatorname{Tr}_pT_n(\theta)^m$ is the torus with $mn$ stretched faces. All sizes are even and at least $4$. No heat bound is assumed.

By [A60.1 (1)](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) and $S(F_\theta)=F_{-\theta}$, as in DP9 ⟨1⟩1,
$$
 Z_{m,n}(\theta)=\operatorname{Tr}_1T_m(-\theta)^n .                                                                      \tag{9}
$$

**Definition.** A function $\phi:[-\theta_0,\theta_0]\to\mathbb R$ is an *upper envelope* with constant $Q$ if $Z_{m,m}(\theta)\le Q\,e^{m^2\phi(\theta)}$ for all even $m\ge4$ and all $\theta$.

**Output SF5.** *(i) $\Lambda_n(\theta)/n$ is nonincreasing in $n$ and has a finite limit $\mathfrak f(\theta)$, the bulk pressure per stretched face. $\mathfrak f(-\theta)=\mathfrak f(\theta)$, and $Z_{m,n}(\theta)\ge e^{mn\,\mathfrak f(\theta)}$ for all $m,n$.*

*(ii) Every upper envelope satisfies $\phi\ge\mathfrak f$. Every path has a constant upper envelope with $Q=1$.*

*(iii) There are $C$, $\theta_1>0$ and $\mathfrak m\ge0$ with $\mathfrak f(\theta)\ge\mathfrak f(0)+\mathfrak m|\theta|-C\theta^2$ for $|\theta|\le\theta_1$. If some upper envelope $\phi\in C^2$ has $\phi(0)=\mathfrak f(0)$, then $\mathfrak m=0$, $\phi'(0)=0$ and*
$$
 -C\theta^2\le\mathfrak f(\theta)-\mathfrak f(0)\le\tfrac12\phi''(0)\theta^2+o(\theta^2)\qquad(\theta\to0).
$$

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** $\|T_m(\theta)\|$ is attained in the unit puncture.
>
> **Proof.** By [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) $\operatorname{Tr}_pT_m(\theta)^n=\sum_qC_{pq}\operatorname{Tr}_qT_n(-\theta)^m$. By (1) of [PR151 §1](../vacuum-return/closed.md#1-families-of-transfers) $|C_{pq}|\le d_pd_q/\mathcal D$. So $\operatorname{Tr}_pT_m(\theta)^n\le d_pZ_{m,n}(-\theta)=d_p\operatorname{Tr}_1T_m(\theta)^n$ by (9). Take $n$th roots and let $n\to\infty$.
>
> **⟨2⟩2.** $\Lambda_n(\theta)/n$ is nonincreasing in $n$. With $\mathfrak f(\theta)$ its limit in $[-\infty,\infty)$, $\Lambda_n(\theta)/n\ge\mathfrak f(-\theta)$.
>
> **Proof.** By (9) $\frac1n\log Z_{m,n}(\theta)$ is the logarithm of the $\ell^n$ norm of the eigenvalues of $T_m(-\theta)$ in the unit puncture. So it is nonincreasing in $n$, and by ⟨2⟩1 it is at least $\Lambda_m(-\theta)$. Divide by $m$ and let $m\to\infty$ at fixed $n$. The left side tends to $\Lambda_n(\theta)/n$, by the definition of $Z_{m,n}$. The right side tends to $\mathfrak f(-\theta)$.
>
> **⟨2⟩3.** $\mathfrak f>-\infty$.
>
> **Proof.** If $F_\theta\ge\delta$ and $F\ge\delta$ with $0<\delta\le1$, then $T_n(\theta)\ge\delta^{2n}$ on nonzero spaces.
>
> **⟨2⟩QED.** Let $n\to\infty$ in ⟨2⟩2 for both signs of $\theta$. This gives $\mathfrak f(\theta)=\mathfrak f(-\theta)$. By (9) and ⟨2⟩1 $Z_{m,n}(\theta)\ge e^{n\Lambda_m(-\theta)}\ge e^{mn\,\mathfrak f(-\theta)}$.

**⟨1⟩2.** (ii) holds.

**Proof.** By (i) $m^2\mathfrak f(\theta)\le\log Q+m^2\phi(\theta)$. Divide by $m^2$. For the second claim let $1\le b$ bound $\|F_\theta\|$, $|\theta|\le\theta_0$. Then $\|T_m(\theta)\|\le b^{2m}$, and $\dim\operatorname{Hom}(Fp,u^{2m})\le d_pd_u^{2m}$. So $Z_{m,m}(\theta)\le\big(\sum_pw_pd_p\big)d_u^{2m}b^{2m^2}\le e^{C'm^2}$ for all $m\ge4$ with one $C'$.

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** Let $\mathsf K=F^{-1/2}\dot FF^{-1/2}$. There are $C,\theta_1>0$ with $F_\theta\ge F^{1/2}e^{\theta\mathsf K-C\theta^2}F^{1/2}$ for $|\theta|\le\theta_1$.
>
> **Proof.** $F^{-1/2}F_\theta F^{-1/2}=1+\theta\mathsf K+O(\theta^2)$ and $e^{\theta\mathsf K}=1+\theta\mathsf K+O(\theta^2)$ in norm. So $F^{-1/2}F_\theta F^{-1/2}-e^{-C\theta^2}e^{\theta\mathsf K}=C\theta^2+O(\theta^2)+O_C(|\theta|^3)$, where the constant in $O(\theta^2)$ does not depend on $C$. Choose $C$ large and then $\theta_1$ small.
>
> **⟨2⟩2.** $\Lambda_n(\theta)\ge\Lambda_n(0)+n\theta\,\mathfrak m_n-Cn\theta^2$ for $|\theta|\le\theta_1$, with $|\mathfrak m_n|\le\|\mathsf K\|$.
>
> **Proof.** Operators on different cells commute, so ⟨2⟩1 multiplies over the row: $A_\theta\ge e^{-Cn\theta^2}A^{1/2}e^{\theta\sum_x\mathsf K_x}A^{1/2}$. Let $\Omega$ be a unit vector with $T_n(0)\Omega=\|T_n(0)\|\Omega$ and $\chi=A^{1/2}B^{1/2}\Omega$, so $\|\chi\|^2=\|T_n(0)\|$. Then $\|T_n(\theta)\|\ge\langle\Omega,T_n(\theta)\Omega\rangle\ge e^{-Cn\theta^2}\langle\chi,e^{\theta\sum\mathsf K_x}\chi\rangle$. Apply Jensen's inequality to the spectral measure of $\sum_x\mathsf K_x$ at $\chi/\|\chi\|$, and put $n\mathfrak m_n\|\chi\|^2=\langle\chi,\sum_x\mathsf K_x\chi\rangle$.
>
> **⟨2⟩QED.** Divide by $n$ and pass to a subsequence with $\mathfrak m_n\to\mathfrak m'$. So $\mathfrak f(\theta)\ge\mathfrak f(0)+\theta\mathfrak m'-C\theta^2$. By (i) the same holds with $-\theta$ on the right. Put $\mathfrak m=|\mathfrak m'|$. If $\phi$ touches, then by (ii) $\mathfrak m|\theta|-C\theta^2\le\phi(\theta)-\phi(0)=\phi'(0)\theta+\frac12\phi''(0)\theta^2+o(\theta^2)$ for both signs. This forces $\mathfrak m\le\pm\phi'(0)$, hence $\mathfrak m=0=\phi'(0)$.

**⟨1⟩QED.** Steps 1–3.

**Consequences.**

- *An arbitrary upper envelope is no hypothesis.* By (ii) a statement that assumes only the existence of some upper envelope, however smooth, is a statement about every path.
- *The normalisation that carries information is $\phi=\mathfrak f$.* Suppose $Z_{n,n}(\theta)\le Q\,e^{n^2\mathfrak f(\theta)}$ for $|\theta|\le\theta_0$ along some sizes. Then $L_n(\theta)=\log Z_{n,n}(\theta)-n^2\mathfrak f(\theta)$ lies in $[0,\log Q]$. This is an additional assumption at every $\theta$. The heat bound of PR151 at $\theta=0$ is not shown to imply it.
- *Values are not second derivatives.* In DP9 $(\log Z_{n,n})''(0)=n^2v(0,0)$. A bound on the values of $L_n$ does not bound $L_n''(0)$, not even when $\mathfrak f$ is smooth. For functions, $0\le\sin^2(n\theta)\le1$ has second derivative $2n^2$ at $0$.
- *Stationarity.* On the plane $\langle X\rangle=0$ follows from the two kinds of reflection (SF1). For the pressure, (iii) leaves a corner $\mathfrak m|\theta|$ possible, and $\mathfrak m=0$ is **not** shown without a touching envelope.
- *What replaces a curvature.* On the plane the pair part of the uniform second variation of the stretched blocks is $V(0)$, with $|V(0)|\le12c_1$ if $c$ is summable. This is a property of the plane functional. It is not a bound on $\mathfrak f''$, whose existence is not shown either.

## 2. SF6. Which tori give the signs

**Input.** $F$, blocks, $X$ and $\mathsf L$ are those of [SF1](plane.md#1-sf1-the-two-signs), and $M\ge4$ is even. In block coordinates $(\xi,\eta)$ put
$$
 \mathbb T^{\rm d}_M=\mathbb Z^2/\langle(M,0),(0,M)\rangle,\qquad \mathbb T^{\rm a}_M=\mathbb Z^2/\langle(M,M),(M,-M)\rangle .
$$
In $(t,x)$ the second is the square torus with both periods $M$. All vertices carry $F$. $\langle\cdot\rangle^{\rm d}_M$ is the normalised trace $\sum_qw_q\operatorname{Tr}_q$ in the $\xi$ reading of $\mathbb T_M^{\rm d}$, and $\langle\cdot\rangle_M^{\rm a}$ the normalised trace $\sum_pw_p\operatorname{Tr}_p$ in the $t$ reading of $\mathbb T_M^{\rm a}$.

**Imported.** For the $\xi$ and $\eta$ readings use [Lemma R(a), (b) of PR166](../diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size). Their proofs use A52.1 and A1 and no heat bound. In particular adding the ring cycle to the closing cycle multiplies the trace on puncture $q$ by the twist $\theta_q^{\pm1}$.

**Output SF6.** *(i) $\langle\cdot\rangle_M^{\rm d}$ is reflection positive for $\theta_\xi$ and $\theta_\eta$, and $\langle\cdot\rangle_M^{\rm a}$ for $\theta_t$ and $\theta_x$, for marks in one of the two halves into which the fixed lines cut the torus. For $z\ne0$ on the torus, $|\langle X_0X_z\rangle^{\rm a}_M|\le\|\mathsf K_X\|^2$. Here $X=\mathsf F^{1/2}\mathsf K_X\mathsf F^{1/2}$, and $\mathsf F>0$ is the block without stretch as an operator in the $t$ reading.*

*(ii) Suppose that along one sequence of sizes $\langle X_0X_z\rangle^{\rm d}_M$ and $\langle X_0X_z\rangle^{\rm a}_M$ converge for each $z\ne0$ to **the same** limit. Then the real part $c$ of the limit obeys (C), with $c_1\le\|\mathsf K_X\|^2$. So SF2–SF4 hold for it, and no functional on the plane need be supplied.*

*(iii) On $\mathbb T_M^{\rm a}$ the fixed set of a reflection $\theta_\xi$ is one circle with connected complement. In the $\xi$ reading let $R\ge0$ be the row of $2M$ blocks, $\dot R$ the sum over its places of the row with one $X$, and $h$ the rotation by half a turn. $h$ is unitary and commutes with $R$ and $\dot R$, $\dot R^*=-\dot R$, and $h^2=\vartheta_q^2$ on the space $K_q$ of puncture $q$ for a number $\vartheta_q$ of modulus one, $\vartheta_1=1$. Let $K_q^\pm=\ker(h\mp\vartheta_q)$. For a suitable sense of rotation and $1\le\xi\le M-1$, with $Z=\sum_qw_q\operatorname{Tr}_q(hR^M)>0$,*
$$
 -\sum_{\eta\in\mathbb Z/2M}\langle X_0X_{(\xi,\eta)}\rangle_M^{\rm a}=\frac1{2MZ}\sum_qw_q\vartheta_q\big(a_q^+(\xi)-a_q^-(\xi)\big),\qquad a_q^\pm(\xi)=\operatorname{Tr}_{K_q^\pm}\big(R^{M-\xi-1}\dot R^*R^{\xi-1}\dot R\big)\ge0 .                         \tag{10}
$$

**⟨1⟩1.** The weighted trace $\sum_qw_q\operatorname{Tr}_q$ of a reading with ring cycle $\alpha$ and closing cycle $\gamma$ equals the trace on the unit puncture of a reading with ring cycle $\gamma$, and does not change if a multiple of $\gamma$ is added to $\alpha$.

**Proof.** The first claim is A60.1 (1) after the turn, for arbitrary coupons. In the unit trace on the ring $\gamma$ adding $\gamma$ to the closing cycle $\alpha$ multiplies by $\theta_1^{\pm1}=1$, by Lemma R(a) ⟨2⟩1.

**⟨1⟩2.** (i) holds.

> **⟨2⟩1.** Reflection positivity on $\mathbb T_M^{\rm d}$.
>
> **Proof.** The reflection $\xi\mapsto\epsilon-\xi$ fixes the two bond lines $\xi^\circ=\epsilon+\frac12$ and $\xi^\circ=\epsilon+\frac12+M$. Cut there. By Lemma R(b) the operator of the reflected half is the adjoint, so $\langle\theta_\xi(A)A\rangle_M^{\rm d}$ is a positive multiple of $\sum_qw_q\operatorname{Tr}_q(Y_A^*Y_A)$. By ⟨1⟩1 the functional is also the normalised unit trace in the $\eta$ reading, and the same argument applies to $\theta_\eta$. The normalisation is $\sum_qw_q\|R_0^M\|_{2,q}^2$ with $R_0=R_0^*$ the row of vertices on the ring of $M$ blocks. It is positive if $R_0\ne0$. The torus $\mathbb T^{\rm a}_{M/2}$ contains this ring, since $(\frac M2,\frac M2)-(\frac M2,-\frac M2)=(0,M)$. Its $t$ reading is a trace of powers of a positive invertible operator, so it is positive. In the $\xi$ reading it is a combination of traces with the factor $R_0^M$. So $R_0\ne0$.
>
> **⟨2⟩2.** Reflection positivity on $\mathbb T_M^{\rm a}$.
>
> **Proof.** $\theta_t$ fixes two vertex lines, at distance half the period. Write $F=F^{1/2}F^{1/2}$ at their vertices and cut between the factors. The value is a positive multiple of $\sum_pw_p\operatorname{Tr}_p(Y_A^*Y_A)$. For $\theta_x$ use the unit trace in the $x$ reading and $S(F)=F$.
>
> **⟨2⟩QED.** In the $t$ reading a block is $\mathsf F=(1\otimes F\otimes1)(F\otimes F)(1\otimes F\otimes1)>0$ on $u^4$. The blocks form a checkerboard with $2M$ alternating rows $\mathsf A,\mathsf B>0$. In puncture $p$ the trace without marks is that of a cyclic product of $2M$ factors $\mathsf A^{1/2}\mathsf B^{1/2}$ and $\mathsf B^{1/2}\mathsf A^{1/2}$, with value $\|\mathsf A^{1/2}\mathsf B^{1/2}\|_{2M}^{2M}$ in the Schatten norm. A mark $X$ inserts $\mathsf K_X$ between two factors. Hölder's inequality in each puncture gives the bound.

**⟨1⟩3.** (ii) holds.

**Proof.** The proof of SF1 uses the functional only through $\langle\theta(A)B\rangle$ with $A,B$ in the span of $1$, the $X_z$ and the products $X_zX_{z'}$ on one side of a line. For finitely many blocks and large $M$ they lie in one half of the torus. So (C1) for $r_\xi,r_\eta$ and (C2) pass to the limit from $\langle\cdot\rangle^{\rm d}_M$, and (C1) for $r_t,r_x$ and (C3) from $\langle\cdot\rangle_M^{\rm a}$. The limits agree. SF2–SF4 use only (C).

**⟨1⟩4.** (iii) holds.

> **⟨2⟩1.** The geometric claim.
>
> **Proof.** The point $(\epsilon-\xi,\eta)$ equals $(\xi,\eta)$ on $\mathbb T_M^{\rm a}$ if and only if $(2\xi-\epsilon,0)\in\langle(M,M),(M,-M)\rangle$, that is, $2\xi-\epsilon\in2M\mathbb Z$. The lines $\xi=\frac\epsilon2$ and $\xi=\frac\epsilon2+M$ differ by the period $(M,M)$. So the fixed set is one circle, of length $2M$ in $\eta$. Its complement is the strip of the remaining $\xi$, which is connected.
>
> **⟨2⟩2.** $Z=\sum_qw_q\operatorname{Tr}_q(hR^M)$ is the trace of $\mathbb T_M^{\rm a}$, and it is positive.
>
> **Proof.** In the $t$ reading the closing cycle is $(M,M)$. The ring cycle $(M,-M)$ minus the closing cycle is $(0,-2M)$, the ring of the $\xi$ reading. By ⟨1⟩1 the weights are the same. The period $(M,M)$ consists of $M$ rows followed by a shift of $M$ among $2M$ places. In the $t$ reading the trace is one of powers of a positive operator.
>
> **⟨2⟩3.** $R\ge0$, $\dot R^*=-\dot R$, and the statements on $h$.
>
> **Proof.** A row of blocks consists of two equal rows $R_0$ of vertices, and $R_0^*=R_0$ by Lemma R(b). So $R=R_0^2$. The reflection $\theta_\xi$ in the line between the two rows keeps the places and sends $X$ to $-X$ by (1). $h$ is a translation by $2M$ of the $4M$ strands. By [A1](../../annulus-lattice.md#2-results) it is unitary, and its square is a full turn, a scalar of modulus one on $K_q$ and $1$ on $K_1$. $R$ and $\dot R$ are invariant under translation by one block.
>
> **⟨2⟩QED.** Insert $X$ at one place of row $0$ and sum over the places of row $\xi$. Averaging over the first place gives $-\frac1{2MZ}\sum_qw_q\operatorname{Tr}_q(hR^{M-\xi-1}\dot RR^{\xi-1}\dot R)$. Use $\dot R^*=-\dot R$ and split $K_q=K_q^+\oplus K_q^-$, which all operators preserve. $a_q^\pm\ge0$ as the trace of $Y^*Y$ with $Y=R^{(\xi-1)/2}\dot RR^{(M-\xi-1)/2}$.

**⟨1⟩QED.** Steps 2–4.

**Reading.** SF2 ⟨1⟩1 needs the left side of (10) to be a sequence of moments of a positive measure. On $\mathbb T_M^{\rm a}$ the terms $a_1^-$ enter with the opposite sign, and other punctures with phases. So the proof of SF2 does not apply there. (10) does not say that the left side is negative, and it is not a counterexample to a bound.

## 3. What is missing between the plane and the torus

1. **One functional with all four reflections.** $\langle\cdot\rangle_M^{\rm a}$ has the reflections along the axes and $\langle\cdot\rangle_M^{\rm d}$ those along the diagonals. That their pair functions have a common limit is an assumption in SF6(ii). It is not derived from a bound on closed traces.
2. **Order of limits.** In SF2–SF4 the size of the system is infinite first, and only then the scale $n$ of the profile grows. $\Delta_n(\kappa)$ in DP9 has a profile of wavelength $n/|\kappa|$ on a torus of size $n$. Convergence of the pair function at each fixed distance says nothing about distances of order $n$, which contribute to $\Delta_n(\kappa)$ at leading order.
3. **Sign at finite size.** By (10) the sign is lost on the square torus through the half rotation.
4. **Faces and blocks.** DP9 stretches single faces and SF2 blocks of four.

**Open.** Let $D_M^{\rm a}$ be the deficit of $X$ formed with $\operatorname{Re}\langle X_0X_z\rangle_M^{\rm a}$ over $z\in\mathsf L$ modulo the periods. Is $M^2D_M^{\rm a}(k)$ bounded in $M$ for the momenta $K=\frac{2\pi}M(\kappa,\kappa)$ with fixed $\kappa\in\mathbb Z$, under the heat bound of PR151? Neither SF2 nor SF5 decides this.
