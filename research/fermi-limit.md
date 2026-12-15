# From the lattice to the even Dirac net

*15 December 2026. W25. Argument by GPT-6.3 Astra, checked and written by Sonnet 5.5, with a second reading by Opus 5.5. See the [review](reviews/fermi-limit.md).*

**Question.** [W22](fermi-routing.md) transports vectors and heat and [W23](fermi-net.md) identifies the arc algebras. Do real time and rotation converge on the algebra itself, is the vector limit the whole even Fock space, and what continuum data result? [W24](dirac-net.md) assumes such data, and its §2 reads them off from here.

**Answer in brief.** Under the hypotheses of W23 §7, yes. A general lemma shows that a tower of irreducible representations with intertwining isometries has an irreducible limit. This gives a second proof, free of estimates, of the irreducibility behind W23 Proposition 4 item 4. One-particle real time and rotation converge strongly after embedding, because the carrier of $e_{\varepsilon,j}$ is an eigenvector with eigenphase tending to $e^{it\varepsilon j}$. So evolved finite-level observables converge in norm inside the inductive limit, and the lattice real time converges strongly on one even Fock space to the Fock implementer of $e^{itD}$. The time-$t$ arc algebras are the conjugates of those of W23 by this group. The interpretation as a net on double cones belongs to W24, whose §2 and items 3 and 8 take these data to every double cone, unequal ones included. No proof here uses W24.

## 1. Results

**(H).** W22 items 1, 2(a), 2(b), 4 and 5 hold, so W23 §7 gives H1–H4, (R) and $\sum_s\sqrt{n_s}\,\delta_{n_s}<\infty$. Notation is that of W23. Write $\mathfrak h_m=\mathfrak h_{n_m}$, $\mathfrak A_m=\mathrm{CAR}(\mathfrak h_m)$, $\mathcal F_m=\Lambda^{\rm even}\mathfrak h_m$, $V_m$ for the Fock isometry of W23 §4, $\mathcal H^+$ for the Hilbert limit of $(\mathcal F_m,V_m)$ with canonical isometries $V_{\infty\leftarrow m}$, $W_m=WJ_m\colon\mathfrak h_m\to\mathcal E$, and $\pi_\infty,\Omega_\infty$ as in W23 Proposition 4. Let
$$u_m(t)=\exp\!\Big(\tfrac{it\,n_m}{4\pi}h_{n_m}\Big),\qquad(T_ru)(y)=u(y-r),\qquad De_{\varepsilon,j}=\varepsilon j\,e_{\varepsilon,j},\qquad R_\phi e_{\varepsilon,j}=e^{-ij\phi}e_{\varepsilon,j}.$$
So $e^{itK_m}a^\#(f)e^{-itK_m}=a^\#(u_m(t)f)$ for the rescaled energy $K_m$ of W22. Here $x\in\mathbb T$ is the coordinate of W23, so $e^{-itD}$ moves the branch $\varepsilon$ at velocity $\varepsilon/2\pi$ in $x$ and $R_\phi$ is the rotation by the angle $\phi$, that is by $\phi/2\pi$ in $x$. Let $\tau_t,\rho_\phi$ be the Bogoliubov automorphisms of $\mathrm{CAR}(\mathcal E)$ of $e^{itD}$ and $R_\phi$. For $\phi\in\mathbb R$ put $r_m(\phi)=4\lfloor n_m\phi/8\pi\rfloor$.

**Lemma A (towers).** Let $\iota_s\colon A_s\to A_{s+1}$ be injective unital $*$-homomorphisms of C\*-algebras with limit $A_\infty$. Let $\pi_s$ be irreducible representations on $H_s$ and $V_s\colon H_s\to H_{s+1}$ isometries with $\pi_{s+1}(\iota_sa)V_s=V_s\pi_s(a)$. Then the representation $\pi_\infty$ on the Hilbert limit $H_\infty$, fixed by $\pi_\infty(\iota_{\infty\leftarrow s}a)V_{\infty\leftarrow s}=V_{\infty\leftarrow s}\pi_s(a)$, is irreducible. So every nonzero vector is cyclic.

**Proposition B (one particle).** The contractions $\mathfrak u_m(t)=W_mu_m(t)W_m^*$ and $\mathfrak r_m(\phi)=W_mT_{r_m(\phi)}W_m^*$ converge strongly on $\mathcal E$ to $e^{itD}$ and $R_\phi$, uniformly for $t,\phi$ in compacts.

**Theorem C.** Assume (H).

1. $\mathcal H^+$ is irreducible for $\pi_\infty(\mathrm{CAR}_+)$. So $\Omega_\infty$ is cyclic, the unitary of W23 Proposition 4 maps $\mathcal H^+$ onto $\mathcal H_+$, and the vacuum representation and the dynamics below live on one space.
2. For $a\in\mathfrak A_s$ and $m\ge s$ put $\Theta_{m,t}(a)=\alpha_{\infty\leftarrow m}\big(\theta^m_t\,\alpha_{m\leftarrow s}(a)\big)$, with $\theta^m_t$ the Bogoliubov automorphism of $u_m(t)$. Then $\Theta_{m,t}(a)\to\tau_t(\alpha_{\infty\leftarrow s}a)$ in norm, uniformly for $t$ in compacts. The same holds for rotation with $\rho_\phi$, for odd and even $a$ alike.
3. $R_m(t)=V_{\infty\leftarrow m}e^{itK_m}V^*_{\infty\leftarrow m}$ converges strongly on $\mathcal H^+$, uniformly for $t$ in compacts, to a unitary group $\mathcal U(t)$ with $\mathcal U(t)\pi_\infty(A)\mathcal U(t)^*=\pi_\infty(\tau_tA)$ and $\mathcal U(t)\Omega_\infty=\Omega_\infty$. The generator is the Fock implementer of $D$, which is $\ge0$ with kernel $\mathbb C\Omega_\infty$. Rotations behave alike and fix $\Omega_\infty$.
4. For a proper arc $I$ and $t\in\mathbb R$ the norm closure of the limits of item 2 applied to $\alpha_{\infty\leftarrow s}\mathrm{CAR}_+(E_s(I))$, over all $s$, is $\mathrm{CAR}_+(e^{itD}L^2(I;\mathbb C^2))$. Its weak closure on $\mathcal H_+$ is $\mathcal U(t)\mathcal M(I)\mathcal U(t)^*$, with $\mathcal M(I)$ of W23 Theorem 3.

## 2. Proofs

**Lemma A.** Let $T$ commute with $\pi_\infty(A_\infty)$ and put $T_s=V^*_{\infty\leftarrow s}TV_{\infty\leftarrow s}$. The adjoint of the intertwining relation gives $V^*\pi_\infty(\iota a)=\pi_s(a)V^*$. So $T_s$ commutes with $\pi_s(A_s)$ and is a scalar $\lambda_s$. Since $V_{\infty\leftarrow s}=V_{\infty\leftarrow s+1}V_s$ one has $T_s=V_s^*T_{s+1}V_s$, so $\lambda_s=\lambda_{s+1}$. Hence $\langle V_{\infty\leftarrow s}u,TV_{\infty\leftarrow s}v\rangle=\lambda\langle V_{\infty\leftarrow s}u,V_{\infty\leftarrow s}v\rangle$. The ranges have dense union, so $T=\lambda$. A nonzero closed invariant subspace has its projection in the commutant, so it is everything. $\square$

**Application.** $\mathrm{CAR}_+(\mathfrak h_m)=B(\Lambda^{\rm even})\oplus B(\Lambda^{\rm odd})$ acts irreducibly on $\mathcal F_m$. The maps $\alpha_m$ are injective, unital and even. $V_m$ preserves parity and $\alpha_m(A)V_m=V_mA$ by W23 §4. The quotient $B(K_{1,m})$ alone is not an algebra of the tower and is not used. Lemma A gives item 1 of Theorem C. Since $\Omega_\infty\in\mathcal H^+$ is a unit vector, W23 Proposition 4 item 3 now identifies $\mathcal H^+$ with $\mathcal H_+$. $\square$ W23 Proposition 4 item 4 reaches the same conclusion with rank-one operators and the vacuum estimate. Lemma A needs no estimate for irreducibility, only for the existence of $\Omega_\infty$.

**Proposition B.** Fix $(\varepsilon,j)$ and let $\psi_m=\psi^{n_m}_{\varepsilon\pi/2+2\pi j/n_m}$. W23 Theorem 1 gives $\|W_m\psi_m-e_{\varepsilon,j}\|\le\Delta_m\to0$, since $W^0_m\psi_m=e_{\varepsilon,j}$ for large $m$. Hence $W_m^*e_{\varepsilon,j}-\psi_m=W_m^*(e_{\varepsilon,j}-W_m\psi_m)\to0$. Because $-2\cos(\varepsilon\pi/2+q)=2\varepsilon\sin q$, the vector $\psi_m$ is an eigenvector of $u_m(t)$ with eigenphase $e^{it\lambda_m}$, where $\lambda_m=\varepsilon\frac{n_m}{2\pi}\sin\frac{2\pi j}{n_m}\to\varepsilon j$. So $\mathfrak u_m(t)e_{\varepsilon,j}\to e^{it\varepsilon j}e_{\varepsilon,j}$, uniformly for $|t|\le T$. For the shift, $T_r\psi^n_\kappa=e^{-i\kappa r}\psi^n_\kappa$ and $4\mid r$ gives $e^{-i\varepsilon\pi r/2}=1$, so the eigenphase is $e^{-2\pi ijr/n_m}$, and $0\le\phi-2\pi r_m(\phi)/n_m<8\pi/n_m$. This passes to finite combinations. A general $v$ is within $\eta$ of such a combination $v_0$ and both operators are contractions, so the error is at most $2\eta+o(1)$. $\square$

**Theorem C, item 2.** For $f\in\mathfrak h_s$ one has $W_mS_{m\leftarrow s}=W_s$ and $W_m^*W_m=1$. So
$$\alpha_{\infty\leftarrow m}\theta^m_t\alpha_{m\leftarrow s}\big(a^\#(f)\big)=a^\#\big(W_mu_m(t)S_{m\leftarrow s}f\big)=a^\#\big(\mathfrak u_m(t)W_sf\big)\to a^\#(e^{itD}W_sf)$$
in norm, by $\|a^\#(g)\|=\|g\|$ and Proposition B. Monomials follow by telescoping, and $\mathfrak A_s$ is spanned by monomials. The finite-stage dynamics is not compatible with $\alpha_{m+1\leftarrow m}$. The passage is therefore taken for the fixed vector $W_sf$ with $m\to\infty$ and not formally. For a general $A$ in the inductive limit and $a_m\in\mathfrak A_m$ with $\alpha_{\infty\leftarrow m}a_m\to A$, all maps are isometric, so $\alpha_{\infty\leftarrow m}\theta^m_ta_m\to\tau_tA$ by an $\eta/3$ argument. $\square$

**Theorem C, item 3.** Let $A=\alpha_{\infty\leftarrow s}a$ with $a$ even, and let $\zeta_m=V_{\infty\leftarrow m}c_m\Omega_{n_m}$. The intertwining of W23 Proposition 4 and $V^*V=1$ give, for $\zeta'\in\mathrm{ran}\,V_{\infty\leftarrow m}$,
$$\pi_\infty(\Theta_{m,t}a)\,\zeta'=R_m(t)\,\pi_\infty(A)\,R_m(-t)\,\zeta'.$$
Since $K_m\Omega_{n_m}=0$ one has $R_m(\pm t)\zeta_m=\zeta_m$ and $\zeta_m\to\Omega_\infty$. Item 2 and $\|R_m\|\le1$ then give $R_m(t)\pi_\infty(A)\Omega_\infty\to\pi_\infty(\tau_tA)\Omega_\infty$, uniformly on compacts. By item 1 the vectors $\pi_\infty(A)\Omega_\infty$ are dense in $\mathcal H^+$. Uniform boundedness extends the strong limit to all of $\mathcal H^+$. The limit $\mathcal U(t)\pi_\infty(A)\Omega_\infty=\pi_\infty(\tau_tA)\Omega_\infty$ is isometric with dense range, because $\tau_{-t}$ inverts it. It is a strongly continuous group, fixes $\Omega_\infty$ and implements $\tau_t$. The Fock implementer $\Gamma(e^{itD})$ fixes $\Omega$, because $e^{itD}$ commutes with $\Pi$, and it obeys the same formula on the same dense set. So the two agree. Its generator has eigenvectors with eigenvalues $\sum|\varepsilon j|$ over the excited modes. The proof for rotation is identical, since $T_r$ preserves the sea and the occupied modes $k$ and $-k$ are paired. So $\Gamma(T_r)\Omega_n=\Omega_n$ with phase $1$. This is the categorical rotation by W11 item 2 with $\lambda=1$ and $\gamma=-1$, which is $\Lambda(s_{-1})^r$ on $K_{1,n}$. $\square$

This argument does not use W22 items 6 and 7. W23 §7 identifies $V_m$ with the circuit tower $\Gamma(G_N)J$ of W22 item 7(d), so it gives an independent proof of item 7(c) for that tower, and the two limit groups coincide.

**Theorem C, item 4.** By W23 Theorem 3 item 3, item 2 and the isometry of $\tau_t$, the closed union is $\tau_t\mathrm{CAR}_+(L^2(I;\mathbb C^2))=\mathrm{CAR}_+(e^{itD}L^2(I;\mathbb C^2))$. Here $e^{itD}f(x)=f(x+\varepsilon t/2\pi)$, so the branch $\varepsilon=+1$ lives on $I-t/2\pi$ and $\varepsilon=-1$ on $I+t/2\pi$. By item 3, $\pi(\tau_tA)=\mathcal U(t)\pi(A)\mathcal U(t)^*$ on $\mathcal H_+$, and conjugation by a unitary is weakly bicontinuous. $\square$

## 3. Reading in W24

This section is a dictionary. No proof above uses it, and the interpretation it points to is proved in W24. Take $\theta=2\pi x$ and $(\mathsf Xf)(\theta)=f(\theta/2\pi)$, which is unitary onto W24's $K$ with $e_{\varepsilon,j}\mapsto e_k$ and $k=j$.

| W24 §1 | Supplied here |
|---|---|
| $\psi_\sigma(f)$, complex linear | $a^*(\mathsf X^{-1}f)$ in the component $\varepsilon=+1$ for $R$ and $-1$ for $L$ |
| Creation projection $Q_\sigma$ | $1-\Pi_\sigma$. As $\Pi$ occupies $\varepsilon j<0$, $Q_R=Q_+$ and $Q_L=Q_-$ |
| $f^\sigma_t=f(\cdot-s_\sigma t)$, $s_R=-1$, $s_L=1$ | $e^{itD}f(\theta)=f(\theta+\varepsilon t)$, Theorem C item 4 |
| $H_\sigma\Omega_\sigma=0$, $H_\sigma\ge0$ | Theorem C item 3 |
| $H_0$ and $B(I)$ | $\mathcal H_+$ and $\mathcal M(I)$ of W23 |

Orientation, three ways. The group velocity $2\sin\kappa$ is $+2$ at $\kappa=\pi/2$, so $\varepsilon=+1$ moves right. Under the Schrödinger evolution $e^{-itK}$ a packet $a^*(f)\Omega$ becomes $a^*(e^{-itD}f)\Omega$, which on $\varepsilon=+1$ is $f(\theta-t)$ and moves right at unit speed. In angle, $R_\phi f(\theta)=f(\theta-\phi)$ is $e^{-i\phi D}$ on $\varepsilon=+1$ and $e^{i\phi D}$ on $\varepsilon=-1$, hence $e^{i\phi(H_L-H_R)}$ on Fock space, which is W24's $e^{i\phi P}$ with $P=1\otimes L_0-L_0\otimes1$ after its item 1.

**Where the double cones are.** W24 §2 performs this reading. W24 item 3 identifies $\mathcal M(I)$ with the time-zero diamond algebra $A(O_I)$, and its covariance turns $\mathcal U(t)\mathcal M(I)\mathcal U(t)^*$ into $A(O_I+t)$, whose chiral arcs are $J_L=I+t$ and $J_R=-I+t$ in $\theta$. W24 item 8 then generates every double cone algebra, unequal arc lengths included, from these time translates. These are claims of W24 with their own status.

## 4. Scope and open points

- **Conditional.** Everything rests on (H). The circuit in W23 §7 meets these hypotheses by W22 and the block lemma of W19.
- **Even sector, free model.** The vectors, heat and rotation are those of hopping on $\mathrm{Vec}_{\mathbb Z_2}$ with the fermion lift. Nothing about interactions, anyons or other categories. No central charge or Möbius claim beyond W24.
- **Strong, not norm.** Real time converges strongly on $\mathcal H^+$ and in norm only on the algebra.
- **Rotations.** Only $4\mid r_m$ is treated. The branch phase is $i^{-\varepsilon r}$. For $r\equiv2\pmod4$ it is $-1$ on both branches, the grading, which acts trivially on the even algebra. For odd $r$ it depends on the chirality. Neither case is used.
- **Not claimed.** Nothing on lost heat, odd sectors of $\mathcal H_\infty$ or the periodic punctures $e$ and $m$. Double cones are left to W24.

## 5. Diagnostics

Not evidence for the proofs. A scratch script built $h_n$ and $T_r$ with antiperiodic seam for $(n,r)=(16,4),(32,8),(64,12),(64,64)$. The sea was invariant, $\det T_r|_{\rm sea}=1$, and the eigenphase of $T_r$ at $\varepsilon\pi/2+2\pi j/n$ agreed with $e^{-2\pi ijr/n}$ at the five decimals printed. The values $\frac n{4\pi}(-2\cos\kappa)$ for $j=-\tfrac32,\tfrac12,\tfrac52$ at $n=64$ were $-1.4946$, $0.4998$ and $2.4750$. The class `TestLimitConventions` of `tests/test_fermi_bank.py` now repeats these checks, adds $r=-20,2,7$, the $O(n^{-2})$ approach of the eigenvalues to $\varepsilon j$, and a Gaussian packet of $n=512$ sites whose centre moves $\varepsilon n t/2\pi$ sites under $e^{-itK_n}$ to one per cent. No test of Lemma A, H4 or any lattice bank was run.

## 6. References

[W11](hopping.md) item 2, [W22](fermi-routing.md) items 1, 2, 4, 5 and 7, [W23](fermi-net.md) Theorems 1 to 3, §§4 and 7 and Proposition 4, [W24](dirac-net.md) §§1 and 2 and items 1, 3 and 8, as pointers only. No external source is used.
