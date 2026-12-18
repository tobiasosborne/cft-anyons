# Can we replace two propagation tests by one?

*18 December 2026. R41, by GPT-6.3 Astra. [Review record](reviews/one-wave.md).*

**Question.** How much of the three-harmonic criterion in [R39](three-harmonics.md) needs a time-dependent test? Can we determine the velocity and the central charge from static data alone if the tests pass?

**Idea.** Use the divided difference of the current in [R40](current-moments.md). Its value at momentum zero is fixed by conservation. This saves one propagation test. The static data are second derivatives of finite ground energies.

## 1. One moving harmonic

**Inputs.** Take R39 §1 and R40, under the hypotheses of [R32](cup-mode-bound.md), with the same extraction and energy units $\lambda>0$. Write $x=m^2$, $M(x)=Ax+Bx^2$, and use $C_s,Q_s,G_s$ as in R40.2. Assume
$$
          \mu_1=0,\qquad \operatorname{supp}\mu_2\subseteq\{2\}.
                                                                         \tag{1}
$$

**Output R41.1.** One has $B=-A>0$ and
$$
                        C_s(x)\ge M(x)/(x+s^2)
                 \qquad(x>0,\ s\ge0).                                 \tag{2}
$$
Under (1), the following **single static inequality** is equivalent to the full wave law,
$$
                            3 C_0(9)\le 8 C_0(4).                      \tag{3}
$$
The opposite inequality always holds under (1).

**⟨1⟩1.** $M(x)=B x(x-1)$ with $B>0$.

**Proof.** $M(1)=0$ gives the formula and R40.2 gives $B\ge0$. If $B=0$ the spectral gap of [A48 §§2–3](charged-heat.md) gives zero vacuum vectors for all energy modes. Thus both tests in [R33](cup-wave.md) hold by R33.1 step 1 with $W_{2,N}(0)\to0$. This contradicts strict positivity in R33.3. This use of R33 requires the joint local extraction there, which may be taken on a further subsequence without changing the vacuum measures.

**⟨1⟩2.** For $s>0$ let $p_s(x)=(x+s^2)M(x)$, a cubic with leading coefficient $B$. Then $G_s(x)=p_s(x)$ at $0,1,4$, and $G_s(x)\le p_s(x)$ for every larger square.

**Proof.** Zero follows from the definitions, and the two positive nodes from (1) and $Q_s(x)=(M(x)-s^2 C_s(x))/x$. Apply R40.2 (4) at $0,1,4,x$ to $G_s-p_s$. Only the value at $x$ remains, with positive denominator.

**⟨1⟩3.** Equation (2) holds.

**Proof.** At positive squares and $s>0$,
$$
       G_s(x)-p_s(x)=
          -\frac{s^2(x+s^2)}{x}\big((x+s^2)C_s(x)-M(x)\big).
$$
Use step 2 and send $s$ down to zero by the gap. This gives $C_0(9)\ge8B$, while $C_0(4)=3B$ by (1).

**⟨1⟩QED.** Condition (3) thus forces equality at $x=9$ in the static formula $C_0(x)=M(x)/x$. By the strict concavity argument of R39.3 step 2 at **this one index**, $C_s(9)\le M(9)/(9+s^2)$ for $s>0$, with equality only if $\mu_3$ is supported at $3$. Step 3 gives equality. Apply R39.3 to the three indices $1,2,3$. Conversely the wave law gives the static formula and equality in (3).

## 2. A criterion using only static data

**Inputs.** Start over with the same uniform cups and extractions, **without** (1), and use units $\lambda=1$ for the following finite data. In the unit puncture let $D_N$ have ground vector $\Omega_N$ and ground energy zero. Use $F_{m,N}=E^{\rm R32}_m$ at $m=\pm1,\pm2,\pm3$, with $N>6$. Write $A_N^{(1)}$ for the coefficient in R40.1 at these units. It is determined by the two double commutators there at $m=1,2$ since the nodes $X_N$ are distinct. Set
$$
     K_{m,N}=\frac12\sum_{\sigma=\pm1}
          \|D_N^{-1/2}F_{\sigma m,N}\Omega_N\|^2,\qquad
     V_N=\frac12\sum_{\sigma=\pm1}\|F_{2\sigma,N}\Omega_N\|^2 .
$$
Here $D_N^{-1/2}$ is zero on the kernel. Denote the limits by $a=\lim A_N^{(1)},\,K_m=\lim K_{m,N},\,V=\lim V_N$. The limits exist on the indicated extraction by R40.1, R32.2 and R39.1 step 1. In this section $V_N$ is a scalar.

**Output R41.2.** There exists a common choice $\lambda>0$ passing R33 (1) and (3) on this extraction **if and only if**
$$
               K_1=0,\qquad 3K_3\le8K_2,\qquad
                                V^2\ge -12a K_2 .                       \tag{4}
$$
In this case both inequalities are equalities, and
$$
         \lambda=\sqrt{\frac{K_2}{-3a}},\qquad
         c=-12\lambda^3 a=2\lambda^2 V.                               \tag{5}
$$
Thus the open tests can be phrased using finite ground energies, a pair of local commutator expectations and an equal-time variance.

**⟨1⟩1.** Each $K_{m,N}$ is the negative second derivative at $r=0$ of the lowest eigenvalue of
$$
               D_N+r(F_{m,N}+F_{-m,N})/2 .
$$

**Proof.** Write $Z$ for the perturbing operator. The finite simple eigenpair is differentiable near zero by the implicit function theorem applied to the eigenvalue equation with ground coefficient fixed to one. The linearisation on the orthogonal complement is invertible there, with scalar equation determining the eigenvalue. The derivative of the eigenvector is $-D_N^{-1}Z\Omega_N$ by the zero expectation from translation. Differentiating the ground coefficient equation again gives $-2\|D_N^{-1/2}Z\Omega_N\|^2$. The two summands in $Z\Omega_N$ stay orthogonal under inverse energy weighting by their distinct momenta, which gives the formula.

**⟨1⟩2.** Under $K_1=0$ one has $a<0$, $K_2>0$ and $V^2\le-12a K_2$. Equality forces the second harmonic to have a single strictly positive energy in the limit.

**Proof.** At units one, $K_1=0$ makes $\mu_1=0$ by positivity and the gap. The proof of §1 step 1 used only that assumption, so $B=-a>0$ and $M(4)=-12a>0$. Thus $K_2>0$. In $L^2(\mu_2)$ apply Cauchy–Schwarz to $e^{1/2}$ and $e^{-1/2}$. The left side is the squared mass $V^2$, and the right side is $M(4)K_2$. Equality means $e$ is constant almost everywhere.

**⟨1⟩3.** If (4) holds, the choice of $\lambda$ in (5) gives both R33 tests.

**Proof.** By step 2 the positive energy in the second harmonic at units one is $\sqrt{-12a/K_2}$. Scaling time by $\lambda$ multiplies the energy by $\lambda$ and the measure mass by $\lambda^2$. Thus the second harmonic now has energy two and the first still vanishes. The static values $C_0(m^2)$ are $\lambda K_m$, so (3) follows from (4). Apply §1 and R33.1 step 1.

**⟨1⟩QED.** Conversely R33 gives vanishing of the first harmonic, a single energy at the second, and the static equality of §1, hence (4) by steps 2–3. The second harmonic is nonzero, fixing $\lambda$ uniquely. In these units $B=-\lambda^3 a$, and $M(4)=12B$ equals twice the second harmonic mass by propagation. R33.3 identifies this mass as $c/2$, for each sign, giving (5).

**Scope.** These equivalences concern the stated ground-state tests, a sufficient route to [R34](cup-conformal.md). They do not prove the identities (4) for the lattice. All data may be computed on the disk of R39.3 step 5 since the bond operators and their adjoints preserve that span. In (4) the commutator enters through its linear coefficient in the variable $X_N$ of R40. Retaining the full microscopic first moment in its place would ignore the possible quartic loss.
