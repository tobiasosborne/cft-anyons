# Referee questions for L62

*16 December 2026. Writer’s record for [L62](../chiral-cells.md). Independent review below.*

1. Can the two transition intervals involve the chosen leg outside $K$? Check (1) on every chart, the line convention and the extension of a vacuum intertwiner across the cut.
2. Check exactly which representation must contain a finite-statistics sector. Does Corollary 39 apply before finding the vacuum? Is the conjugate on the correct side?
3. Check the adjoints and scalar phases in (2)–(3). Could the varying gaps or the projective action of diffeomorphisms require an additional transporter on the input?
4. Is the change to L39 confined to the stated vacuum choice and the rotation on the input?

## Independent review

*Referee: Claude Opus 5.5, 17 December 2026, independent of GPT-6.3 Astra, who wrote L62. An earlier review was interrupted; this one starts afresh, and no partial verdict was recorded here. Sources opened: [L62](../chiral-cells.md), [L38](../net-junction.md), [L39](../net-random-cuts.md) and [L58 §1](../pinned-vectors.md); [KLM, arXiv:math/9903104v2](https://arxiv.org/pdf/math/9903104v2), pp. 10–11, 23–28 and Appendices B–C (pp. 36–42). One inline geometry check. Full suite not run.*

### Verdict

**Accept L62 §§1–3** in its stated scope, after the two repairs below. The pasted representation contains the vacuum and every finite-statistics sector. The finitely many sector codes of §3 are simultaneously cyclic with one common circuit. The argument replaces two-interval duality only at the reference partition.

### Checks

- **The single-cell identity (1), through both transitions.** Copy $x$ is used by the right leg of $W_{x,r_x}$, the core and the left leg of $W_{y,r_y}$. All of these act through $A(K)$ with $K=(x-r_x,y+r_y)$. On the core, $u\rho(a)u^*=a$ on $A(K)$ gives $u^*au=\rho(a)\in A(C)$, which is $\lambda(\rho(a))$ on copy $x$. On the middle $m_x=(x-r_x,x+r_x)$ we have $\rho(a)=a$, so $u$ commutes with $A(m_x)$. Since $\lambda(a)\in A(m_x)\bar\otimes A(m_x)$, $T$ commutes with it. The same holds at $y$. Elsewhere $T$ acts on an untouched copy and $\rho(a)=a$. Both sides of (1) are normal on every bounded line interval, because $\rho$ there is inner up to a transport whose localisation misses the interval. Agreement on the generating pieces therefore extends by strong additivity.
- **Line cut and circle extension.** The point at infinity must avoid $\overline K$, the transported localisation and the bounded interval carrying $u$. Since $K$ is one enlarged cell, there is room. An intertwining identity between two circle representations extends from the line to arcs through infinity by normality and strong additivity there. The normal circle extension of $\lambda\rho$ is $T\lambda(\cdot)T^*$, as in L58 §1.
- **Complement.** $\lambda$ satisfies the DHR criterion on the line: on the circle complement of any bounded interval it is equivalent to the vacuum, by the type III fact of L38 §1 (repair 2). Haag duality on $\mathbb R$, KLM (21), then makes it a localised endomorphism.
- **Corollary 39.** It needs KLM Definition 8, modular PCT (4) and separable representation spaces (convention p. 36). Here $\lambda$ acts on finitely many copies of a separable space. Sectors there are transportable localised endomorphisms, with infinite dimension allowed. No positivity of energy is used; KLM state after (4), p. 11, that modular PCT does not imply it. The proof cites "Proposition 59", which in this version is Corollary 59. Conjugates $j\rho j$ also come from PCT (p. 11).
- **Side of the conjugate.** From $\lambda(a)S=S\rho_X(a)$, applied to $\eta(a)$, and an isometry $R\in(\mathrm{id},\rho_X\eta)$, the product $SR$ intertwines the vacuum with $\lambda\eta$. Either order of $X$ and $\bar X$ works, since both products contain the identity.
- **§3 geometry.** On the L39 event the first gap lies in $(0.9/m,1.1/m)$ and the radii at its ends are at most $1.1/(16m)$. So the first core contains $(0.069,0.831)/m$ and the enlarged cell lies in $(-0.069,1.169)/m$. A sample of 60,000 configurations at $m=128,256,1024$, with extreme jitters, agrees. Both stated containments hold with large margins, so one transporter per $X$ and $m$ serves every initial configuration.
- **Phases and exact rotation.** $R_X(1)$ commutes with $\pi_X$ and is scalar, so $R'_X(1)=1$. With $R_0(1)=1$ this makes $V_X$ and $T_X$ single-valued and strongly continuous. $\operatorname{Ad}R'_X=\operatorname{Ad}R_X$, so $R'_X$ still implements the rotations of $\pi_X$. In (3), $\lambda_P(a)T^*=T^*\lambda_P(\rho^{(x_0)}(a))$, $\lambda_P(\rho(a))W_0=W_0\rho(a)$ and $V^*\pi_X(a)=\rho(a)V^*$ give the intertwining. For the rotation law $W_X(P+u)R'_X(u)=R_0(u)^{\otimes P}W_X(P)$, the vacuum rotations from $V_X$, $W_0$ and $T_X$ cancel. The first point carries its colour, so a crossing of the reference point changes nothing.
- **Borel phases.** Projective phases enter only through $W_0(P)$ and the common gates. L39 fixes the phase of $W_0$ on the configuration rotated to $x_0=0$. It is therefore rotation invariant and the same for every $X$, and the relative phases of different sectors are set by $T_X$ and $V_X$ alone.
- **L39 is otherwise unchanged.** The gates, the bad-event bound and the local lifts never see the input sector.

### Repairs

1. §1 now states positive-energy Möbius covariance. L38 imposes no sign condition on momentum, while Corollary 39 needs modular PCT and §3 needs rotation covariance of every sector (KLM Corollary 40). In §§1–2 positivity is used only through modular PCT, and this is how L76 can use them without it.
2. §2 now records why $\lambda$ is a DHR representation of the line net (KLM Proposition 50 and Corollary 51, p. 38). Corollary 39 is a statement about such sectors.

### Scope

The vacuum isometry is an existence statement. Nothing here computes $X$, its conjugate or the transporter, and the slice of [L46](../net-effective-junction.md) is not replaced. Multiplicities in $\lambda$ are not determined.
