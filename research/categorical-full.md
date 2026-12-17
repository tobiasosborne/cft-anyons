# Full conformal nets from chiral input and a local extension

*17 December 2026. L75, by Gemini 4 Neon. [Conditional review by Fable 5.2, Opus 5.5 and GPT-6.2 Sol](reviews/categorical-full.md).*

**Question.** How much of the [full Haagerup construction](haagerup-vector.md) follows from a general result about local extensions?

**Result under the inputs below.** Choose the chiral nets, specify a local extension by a commutative Q-system $\Theta$ and assume trace-class heat for the sectors that occur. The dimension test
$$
          d_\Theta^2=\mu_L\mu_R
$$
is equivalent to two-interval duality. In that case the existing state and observable refinements yield local lattice Hamiltonians with the prescribed full vacuum, local products and physical time. With equal chiral inputs, the full centre of the tensor unit recovers the diagonal theory. This includes Haagerup under the [chiral hypotheses](haagerup-annulus.md).

An extension that passes the dimension test is maximal. The converse holds when the two chiral sector categories are Witt equivalent, in particular for equal inputs. [L76](rational-time-zero.md) examines a different way of choosing the initial vacuum for nonmaximal extensions. The [Haagerup count](haagerup-extensions.md) and [seam tests](categorical-seams.md) have separate review records.

## 1. Inputs and conclusions

Fix two nontrivial, irreducible, completely rational, diffeomorphism-covariant chiral conformal nets $A_L,A_R$ on $S^1=\mathbb R/\mathbb Z$ acting on separable vacuum Hilbert spaces $H_0^L,H_0^R$, with UMTCs $\mathcal D_L=\mathrm{DHR}(A_L)$, $\mathcal D_R=\mathrm{DHR}(A_R)$ and global dimensions $\mu_L=\dim\mathcal D_L$, $\mu_R=\dim\mathcal D_R$. We also allow the degenerate case $A_R=\mathrm{Vec}$ ($H_0^R=\mathbb C$, $c_R=0$, $\mathcal D_R=\mathrm{Vec}$, $\mu_R=1$), where every formula below holds by dropping the second tensor factor.

As in [L31 §1](net-diagonal.md), place $A_R$ on the opposite light ray via its reflected complex conjugate $A_{R,\mathrm{opp}}(J)=\overline{A_R(-J)}$ on $\overline{H_0^R}$, so the time-zero product net is
$$
  N(I)=A_L(I)\,\bar\otimes\,\overline{A_R(I)},\qquad K=H_0^L\otimes\overline{H_0^R},
$$
with braided 2D DHR category $\mathcal Z:=\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$ ([BKLR §4.5, p. 53; §5.2.2, p. 79](https://arxiv.org/pdf/1407.4793#page=53)). Write $D_i^L, D_j^R\ge0$ for the chiral conformal Hamiltonians on the irreducible sectors $H_i^L,H_j^R$, which are positive-energy Möbius covariant by [KLM Corollary 40, p. 27](https://arxiv.org/pdf/math/9903104v2#page=27), with spin–statistics twists $\theta_i^L=e^{2\pi i D_i^L}$ and $\theta_j^R=e^{2\pi i D_j^R}$ ([Guido–Longo Theorem 3.13, p. 17](https://arxiv.org/pdf/hep-th/9505059#page=17)).

Let $\Theta=(\theta,w,x)$ be an **irreducible commutative Q-system** in $\mathcal Z$ ([BKLR §3.2, p. 21; Def. 4.20, p. 54](https://arxiv.org/pdf/1407.4793#page=21)). To keep normalisation transparent, write
$$
  d_\Theta:=\dim(\theta)=[B_\Theta(I):\Pi N(I)]_{\min},\qquad c_\Theta:=\sqrt{d_\Theta}=\dim(\iota),
$$
so $w\in\operatorname{Hom}(\mathbf 1,\theta)$ and $x\in\operatorname{Hom}(\theta,\theta^2)$ satisfy $w^*w=c_\Theta$, $x^*x=c_\Theta 1_\theta$, $w^*x=\theta(w^*)x=1_\theta$, $x^*w=x^*\theta(w)=1_\theta$, $x^*\theta(x)=xx^*$, and commutativity $\varepsilon_{\theta,\theta}x=x$. Put $Z_{ij}:=[\theta:\rho_i^L\boxtimes\overline{\rho_j^R}]\in\mathbb Z_{\ge0}$ (irreducibility gives $Z_{00}=1$). By the Longo–Rehren reconstruction ([BKLR Theorem 3.11 & Remark 3.12, pp. 22–23; §5.2, pp. 77–80](https://arxiv.org/pdf/1407.4793#page=22); [BKL §§6.1–6.3, pp. 32–35](https://arxiv.org/pdf/1410.8848#page=32)), $\Theta$ defines a local irreducible finite-index Möbius-covariant 2D conformal net $B_\Theta\supset N$ on the Minkowski cylinder on
$$
  \mathcal H_\Theta=\bigoplus_{i,j}\mathbb C^{Z_{ij}}\otimes H_i^L\otimes\overline{H_j^R},\qquad
  D_\Theta=\bigoplus_{i,j}1_{Z_{ij}}\otimes(D_i^L+\overline{D_j^R}),\qquad
  P_\Theta=\bigoplus_{i,j}1_{Z_{ij}}\otimes(D_i^L-\overline{D_j^R}),            \tag{1}
$$
with vacuum vector $\Omega_\Theta=\Omega_L\otimes\overline{\Omega_R}$ in $(0,0)$ and representation $\Pi=\bigoplus_{i,j}1_{Z_{ij}}\otimes\pi_i^L\otimes\overline{\pi_j^R}$ of $N$. Rotations $e^{2\pi ixP_\Theta}$ carry the local algebras around the circle. Lemma 2.1 gives $e^{2\pi iP_\Theta}=1$, so $I\mapsto B_\Theta(I)$ is single valued there.

| Layer | Supplied as input | Conclusion, proved in the continuum (first two rows) or for the lattice limit (last two) |
|---|---|---|
| Chiral nets | Completely rational, $\operatorname{Diff}_+(S^1)$-covariant $A_L,A_R$ | Full 2D net $B_\Theta(I)$ & double cones $B_\Theta(O)$ |
| Extension data | Lagrangian Q-system $\Theta\in\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$ (or $Q\in\mathcal D$, or bimodule $\mathcal B$) | 1- & 2-interval Haag duality, $\operatorname{Diff}_+(S^1)$ covariance, $R_\Theta(1)=1$ |
| Thermal data | $\operatorname{Tr}_{\mathcal H_\Theta}(e^{-tD_\Theta})<\infty$ ($t>0$; only sectors with $Z_{ij}>0$) | Trace-norm actual heat, strong represented heat, Gibbs & vacuum correlations |
| Lattice kinematics | Any UFC $\mathcal C$ and central-vacancy site $Y=FD$ with growing unit multiplicity ([L26](central-blocks.md), [L48](universal-site.md)) | Local rings, $O(\log N)$-range Hamiltonians, intertwining isometries, represented real time, unfiltered reducing & averaged OAR products |

*What is **not** required:* No explicit diagonal Q-system formula $(w,x)$, no localisers ([L28](net-localisers.md)), no fusion frames ([L29](net-fusion-computation.md)), no multiplicity-free assumption ($Z_{ij}>1$ allowed), no $c_L=c_R$ equality, no computability or VOA presentation (for existence), and no trace-class heat on sectors with $Z_{ij}=0$.

---

## 2. General theorem for commutative Q-systems and the Lagrangian criterion

**Lemma 2.1 (Trivial twist of a commutative Q-system).** *In any unitary ribbon (braided $C^*$) tensor category, every commutative Q-system $(\theta,w,x)$ normalised as in §1 (automatic up to scale when it is irreducible) satisfies $\kappa_\theta=1_\theta$, where $\kappa_\theta=\mathrm{LTr}_\theta(\varepsilon_{\theta,\theta})$ ([BKLR Def. 4.18, p. 53](https://arxiv.org/pdf/1407.4793#page=53)). In particular, in $\mathcal Z=\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$, $Z_{ij}>0$ implies $\theta_i^L\overline{\theta_j^R}=1$, hence $e^{2\pi i P_\Theta}=1$ on $\mathcal H_\Theta$.*

*Proof.* Set $R_\theta:=xw\in\operatorname{Hom}(\mathbf 1,\theta^2)$. Then $R_\theta^*R_\theta=w^*x^*xw=c_\Theta^2=d_\Theta$, and by Frobenius ($x^*\theta(x)=xx^*$) and the unit axioms,
$$
  R_\theta^*\theta(R_\theta)=w^*x^*\theta(xw)=w^*xx^*\theta(w)=(w^*x)(x^*\theta(w))=1_\theta.
$$
Thus $(R_\theta,R_\theta)$ is a standard self-conjugate solution for $\theta$. Commutativity $\varepsilon_{\theta,\theta}x=x$ gives $\varepsilon_{\theta,\theta}R_\theta=R_\theta$, hence by unitarity $\varepsilon_{\theta,\theta}^*R_\theta=R_\theta$ and $R_\theta^*\varepsilon_{\theta,\theta}=R_\theta^*$. Naturality of $\varepsilon$ on $R_\theta\in\operatorname{Hom}(\mathbf 1,\theta^2)$ and the hexagon identity give
$$
  \theta(\varepsilon_{\theta,\theta})\varepsilon_{\theta,\theta}\theta(R_\theta)=\varepsilon_{\theta,\theta^2}\theta(R_\theta)=R_\theta
  \;\Longrightarrow\;
  \varepsilon_{\theta,\theta}\theta(R_\theta)=\theta(\varepsilon_{\theta,\theta}^*)R_\theta.
$$
Left-multiplying by $R_\theta^*$ yields
$$
  \kappa_\theta^*=R_\theta^*\theta(\varepsilon_{\theta,\theta}^*)R_\theta=R_\theta^*\varepsilon_{\theta,\theta}\theta(R_\theta)=R_\theta^*\theta(R_\theta)=1_\theta,
$$
so $\kappa_\theta=1_\theta$. On each simple summand $\rho_i^L\boxtimes\overline{\rho_j^R}\prec\theta$, naturality of $\kappa$ gives $\theta_i^L\overline{\theta_j^R}=\kappa_{\rho_i^L\boxtimes\overline{\rho_j^R}}=1$, so $e^{2\pi i(D_i^L-\overline{D_j^R})}=1$. $\square$

**Proposition 2.2 (Universal time-zero properties of $B_\Theta$).** *For every irreducible commutative Q-system $\Theta\in\mathcal Z=\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$, the time-zero circle net $B_\Theta$ on $\mathcal H_\Theta$ satisfies:*
1. *Each $B_\Theta(I)$ is a type III factor; $\Omega_\Theta$ is cyclic and separating for every $B_\Theta(I)$; $B_\Theta$ satisfies strong additivity, inner continuity, the split property, 1-interval Haag duality $B_\Theta(I')'=B_\Theta(I)$, and global irreducibility $(\bigvee_I B_\Theta(I))'=\mathbb C 1$.*
2. *For any four-interval partition $E=I_1\cup I_3$, $F=I_2\cup I_4$ of $S^1$ with separated closures,*
$$
  \mu_{2D}(B_\Theta):=[B_\Theta(F)':B_\Theta(E)]_{\min}=\frac{\mu_L\mu_R}{d_\Theta^2}=\dim(\mathcal Z_\Theta^0). \tag{2}
$$
*In particular, two-interval duality ([L38 (1)](net-junction.md)) holds **if and only if** $\Theta$ is Lagrangian ($d_\Theta^2=\mu_L\mu_R$). A Lagrangian $B_\Theta$ is a maximal local irreducible extension. The converse holds if and only if $\mathcal D_L$ and $\mathcal D_R$ are Witt equivalent. Otherwise no Lagrangian $\Theta$ exists.*
3. *$B_\Theta$ carries a strongly continuous projective unitary representation $\Phi_B$ of $\operatorname{Diff}_+(S^1)$ with local implementers $\Pi(U_L(g)\otimes\overline{U_R(g)})\in B_\Theta(\operatorname{int}(I))$ for $g\in\operatorname{Diff}_0(I)$, implementing $\Phi_B(g)B_\Theta(J)\Phi_B(g)^*=B_\Theta(gJ)$, and genuine rotations $R_\Theta(x)=e^{2\pi i x P_\Theta}$ fixing $\Omega_\Theta$ with $R_\Theta(1)=1$.*
4. *$D_\Theta\ge0$ commutes with $R_\Theta$ and has simple zero eigenvalue $\ker D_\Theta=\mathbb C\Omega_\Theta$.*

*Proof.*
**(1) Factorhood, cyclicity, separation, type III, additivity, split, 1-interval duality, irreducibility.**
Fix a proper arc $I$, localise $\theta$ inside a subinterval $J\Subset I$, and let $D:K\to\mathcal H_\Theta$ be the unitary intertwining $\theta(a)$ with $\Pi(a)$ and sending $c_\Theta^{-1/2}w\Omega_K$ to $\Omega_\Theta$ ([BKLR Theorem 3.11 & Remark 3.12, pp. 22–23](https://arxiv.org/pdf/1407.4793#page=22)). Because $Z_{00}=\dim\operatorname{Hom}(\mathbf 1,\theta)=1$, [BKLR Lemma 3.16, p. 24; Cor. 3.40, p. 38](https://arxiv.org/pdf/1407.4793#page=24) give $\Pi N(I)'\cap B_\Theta(I)=\mathbb C1$, so $B_\Theta(I)$ is a factor. The faithful normal conditional expectation $E:B_\Theta(I)\to\Pi N(I)$ ($E(b)=c_\Theta^{-1}D w^*\bar\iota(b)w D^*$ in the conjugate realisation $\bar\iota(\iota(a))= \theta(a)$, $\bar\iota(v_J)=x$) forces $B_\Theta(I)$ to be type III by the trace-summation argument of [L32 §1](net-full-limit.md).

For **cyclicity of $\Omega_\Theta$ for $B_\Theta(J)$** (valid for arbitrary $Z_{ij}$ without explicit fusion frames): in the $\bar\iota$-realisation on $K$, every $a\in N(J)$ satisfies $v_J^*\Pi(a)\in B_\Theta(J)$ and
$$
  D^*\big(v_J^*\Pi(a)\Omega_\Theta\big)=c_\Theta^{-1/2}x^*\theta(a)w\Omega_K=c_\Theta^{-1/2}x^*wa\Omega_K=c_\Theta^{-1/2}a\Omega_K,
$$
using $\theta(a)w=wa$ and $x^*w=1_\theta$. By Reeh–Schlieder on $N(J)$, $N(J)\Omega_K$ is dense in $K$, so $B_\Theta(J)\Omega_\Theta$ is dense in $DK=\mathcal H_\Theta$. Separation follows from locality against cyclicity on $J'$.

For **strong additivity and inner continuity**, the transported Q-system reconstruction ([BKLR §5.2.1, pp. 77–78](https://arxiv.org/pdf/1407.4793#page=77)) gives $B_\Theta(I)=\Pi N(I)\vee\{v_J\}$ for every $J\Subset I$; choosing $J$ inside one piece after deleting a point yields strong additivity from that of $A_L,A_R$, and choosing $J\Subset I$ yields inner continuity.

For the **split property** of $B_\Theta(J)\subset B_\Theta(I)$ ($J\Subset I$): $N(J)\subset N(I)$ is split on $K$, hence on $\mathcal H_\Theta$ by local normal faithfulness of $\Pi|_{N(I)}$, so multiplication extends to a normal homomorphism $\mu$ of $N(J)\bar\otimes B_\Theta(I)'$. With $C(m):=c_\Theta E(mv_J^*)$ we have $C(m)v_J=m$ for all $m\in B_\Theta(J)=\Pi N(J)v_J$, so $z\mapsto\mu((C\otimes\mathrm{id})(z))v_J$ extends multiplication normally and faithfully (as $B_\Theta(J)$ and $B_\Theta(I)'$ are factors) to $B_\Theta(J)\bar\otimes B_\Theta(I)'\to B_\Theta(J)\vee B_\Theta(I)'$. Standard form with $\Omega_\Theta$ (cyclic on $J$, separating via a third interval in $I\setminus\overline J$) makes this isomorphism spatial, supplying the intermediate type I factor (matching [L32 §1](net-full-limit.md) and [KLM Prop. 25, pp. 20–21](https://arxiv.org/pdf/math/9903104v2#page=20)).

For **1-interval Haag duality and global irreducibility** (without assuming global irreducibility first!): in the chain of factors $\Pi N(I)\subset B_\Theta(I)\subset B_\Theta(I')'\subset(\Pi N(I'))'$, localising $\theta$ in $I$ puts $\Pi N(I')=N(I')$ and $\Pi N(I)=\theta(N(I))$, so $[(\Pi N(I'))':\Pi N(I)]_{\min}=[N(I):\theta(N(I))]_{\min}=d_\Theta^2$ by chiral Haag duality on both legs and the index–statistics formula ([BKLR §2.1, pp. 9–10](https://arxiv.org/pdf/1407.4793#page=9)). Meanwhile $[B_\Theta(I):\Pi N(I)]_{\min}=d_\Theta$ and $[(\Pi N(I'))':B_\Theta(I')']_{\min}=d_\Theta$ by commutant invariance of minimal index ([KLM Lemmas 41–42, p. 28](https://arxiv.org/pdf/math/9903104v2#page=28)). Minimal-index multiplicativity for infinite factors forces $[B_\Theta(I')':B_\Theta(I)]_{\min}=1$, i.e., $B_\Theta(I')'=B_\Theta(I)$. Global irreducibility follows immediately: $(\bigvee_J B_\Theta(J))'\subset B_\Theta(I)'\cap B_\Theta(I')'=B_\Theta(I')\cap B_\Theta(I)=B_\Theta(I)'\cap B_\Theta(I)=\mathbb C1$.

**(2) Exact 2-interval index (2).**
For $E=I_1\cup I_3$ and $F=I_2\cup I_4$, split of $N$ and $B_\Theta$ makes all four algebras in
$$
  \Pi N(E)\subset B_\Theta(E)\subset B_\Theta(F)'\subset(\Pi N(F))'
$$
type III factors. On $K$, $[N(F)':N(E)]_{\min}=\mu_L\mu_R$ by [KLM Theorem 33, p. 24](https://arxiv.org/pdf/math/9903104v2#page=24) on each chiral leg (both inclusions are irreducible by strong additivity, so tensoring standard conjugate solutions multiplies minimal indices). Localising $\theta$ inside $I_1$ makes $\Pi N(F)=N(F)$ and $\Pi N(E)=\theta(N(I_1))\vee N(I_3)\cong\theta(N(I_1))\bar\otimes N(I_3)$ by split, so $[N(E):\theta(N(E))]_{\min}=d_\Theta^2$ and minimal-index multiplicativity gives $[(\Pi N(F))':\Pi N(E)]_{\min}=\mu_L\mu_R d_\Theta^2$. By split on $E$ and $F$ and commutant invariance, $[B_\Theta(E):\Pi N(E)]_{\min}=[(\Pi N(F))':B_\Theta(F)']_{\min}=d_\Theta^2$. Dividing by $d_\Theta^4$ proves (2) (agreeing with [KLM Prop. 24, pp. 19–20](https://arxiv.org/pdf/math/9903104v2#page=19) and [DMNO Cor. 3.32, p. 15](https://arxiv.org/pdf/1009.2117v2#page=15)).

*Maximality.* The correction is by Fable 5.2 and was checked by Opus 5.5, who numbered it and added step ⟨1⟩3. GPT-6.2 Sol checked the additional step.

**Inputs.** The categories $\mathcal D_L,\mathcal D_R,\mathcal Z$ of §1, irreducible commutative Q-systems $\Theta\in\mathcal Z$ and formula (2). Such Q-systems are connected étale algebras, uniquely up to isomorphism ([CGGH Theorems 3.2 and 3.9, pp. 11–16](https://arxiv.org/pdf/2211.12790#page=11)). Witt classes are those of [DMNO Definition 5.1, p. 22](https://arxiv.org/pdf/1009.2117v2#page=22).

**Output.** (a) A Lagrangian $\Theta$ is maximal. (b) Every maximal $\Theta$ is Lagrangian if and only if $\mathcal D_L$ and $\mathcal D_R$ are Witt equivalent. (c) If they are not, $\mathcal Z$ contains no Lagrangian $\Theta$.

**⟨1⟩1.** $B_\Theta$ is maximal if and only if the only connected étale algebra in $\mathcal Z_\Theta^0$ is $\mathbf 1$, that is, $\mathcal Z_\Theta^0$ is completely anisotropic.

**Proof.** Local irreducible extensions of $B_\Theta$ correspond to connected étale algebras in $\mathcal Z$ over $\Theta$, hence to connected étale algebras in $\mathcal Z_\Theta^0$, by [DNO13 Lemma 3.1, p. 11](https://arxiv.org/pdf/1109.5558#page=11) and [DMNO Proposition 3.16, p. 12](https://arxiv.org/pdf/1009.2117v2#page=12).

**⟨1⟩2.** Output (a) holds.

**Proof.** If $d_\Theta^2=\mu_L\mu_R$, then $\dim\mathcal Z_\Theta^0=1$ by (2). So $\mathcal Z_\Theta^0=\mathrm{Vec}$ is completely anisotropic, and ⟨1⟩1 applies.

**⟨1⟩3.** $\mathcal Z$ contains a maximal $\Theta$.

**Proof.** The dimensions of connected étale algebras in $\mathcal Z$ are bounded, and a maximal one exists, by the remark before [DMNO Theorem 5.13, p. 23](https://arxiv.org/pdf/1009.2117v2#page=23).

**⟨1⟩4.** A maximal $\Theta$ is Lagrangian if and only if $[\mathcal Z]=[\mathrm{Vec}]$ in the Witt group.

**Proof.** One has $[\mathcal Z_\Theta^0]=[\mathcal Z]$ by [DMNO Proposition 5.4, p. 22](https://arxiv.org/pdf/1009.2117v2#page=22). If $[\mathcal Z]=[\mathrm{Vec}]$, then $\mathcal Z_\Theta^0$ (by ⟨1⟩1) and $\mathrm{Vec}$ are completely anisotropic in one class, so they are equivalent by [DMNO Theorem 5.13, p. 23](https://arxiv.org/pdf/1009.2117v2#page=23), and (2) gives $d_\Theta^2=\mu_L\mu_R$. Conversely, if $\Theta$ is Lagrangian then $\mathcal Z_\Theta^0=\mathrm{Vec}$ by (2).

**⟨1⟩5.** $[\mathcal Z]=[\mathrm{Vec}]$ if and only if $\mathcal D_L$ and $\mathcal D_R$ are Witt equivalent.

**Proof.** $[\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}]=[\mathcal D_L][\mathcal D_R]^{-1}$ by [DMNO Lemma 5.3, p. 22](https://arxiv.org/pdf/1009.2117v2#page=22).

**⟨1⟩6.** Output (c) holds.

**Proof.** A Lagrangian $\Theta$ is maximal by ⟨1⟩2. Then ⟨1⟩4 and ⟨1⟩5 make $\mathcal D_L$ and $\mathcal D_R$ Witt equivalent.

**⟨1⟩QED.** Only (b) remains. If $\mathcal D_L,\mathcal D_R$ are Witt equivalent, every maximal $\Theta$ is Lagrangian by ⟨1⟩4 and ⟨1⟩5. If they are not, ⟨1⟩3 supplies a maximal $\Theta$, which is not Lagrangian by ⟨1⟩6.

For equal nets this is [BKL Prop. 6.6, pp. 34–35](https://arxiv.org/pdf/1410.8848#page=34). For $A_L=\mathcal A_{SU(2)_1}$ and $A_R=\mathrm{Vec}$ the only nontrivial sector has twist $i$. By Lemma 2.1 the net $N$ is already maximal, yet $\mu_{2D}=2$.

**(3) Projective $\operatorname{Diff}_+(S^1)$ covariance and genuine rotations for arbitrary $(c_L,c_R,Z_{ij})$.**
For each closed proper interval $I\subset S^1$ and $g\in\operatorname{Diff}_0(I)$ (tangent to infinite order at $\partial I$), $g$ fixes $I'$ pointwise; inner continuity and Haag duality of $A_L,A_R$ place $U_L(g)\in A_L(\operatorname{int}(I))$ and $U_R(g)\in A_R(\operatorname{int}(I))$. Define
$$
  \phi_I:\operatorname{Diff}_0(I)\longrightarrow PU(\mathcal H_\Theta),\qquad
  \phi_I(g):=\big[\Pi\big(U_L(g)\otimes\overline{U_R(g)}\big)\big].
$$
Because $U_L(g_1)U_L(g_2)=\omega_L(g_1,g_2)U_L(g_1g_2)$ and $\overline{U_R(g_1)}\,\overline{U_R(g_2)}=\overline{\omega_R(g_1,g_2)}\,\overline{U_R(g_1g_2)}$ hold with **scalar** multipliers in the vacuum algebra $N(\operatorname{int}(I))$, $\phi_I$ is a group homomorphism independent of $(i,j)$ and multiplicities $Z_{ij}$. Strong projective continuity of $U_L,U_R$ provides phases $\lambda_n,\mu_n\in\mathbb T$ with $\lambda_n U_L(g_n)\to U_L(g)$ and $\mu_n U_R(g_n)\to U_R(g)$ strongly in $A_L(\operatorname{int}(I)),A_R(\operatorname{int}(I))$; normality of $\Pi|_{N(\operatorname{int}(I))}$ sends bounded ultraweakly convergent unitaries to strongly convergent unitaries, so $\phi_I$ is continuous in the $C^\infty$ Fréchet topology and compatible on inclusions $I_1\subset I_2$.

By [Henriques, Theorem 11, p. 12](https://arxiv.org/pdf/1706.08471#page=12), $\widetilde{\operatorname{Diff}}_+(S^1)\cong\operatorname{colim}_{I\subset S^1}\operatorname{Diff}_0(I)$ as topological groups, yielding a unique continuous homomorphism $\Phi_B:\widetilde{\operatorname{Diff}}_+(S^1)\to PU(\mathcal H_\Theta)$ extending all $\phi_I$. Every generator $\phi_I(g)$ preserves each block $\mathbb C^{Z_{ij}}\otimes H_i^L\otimes\overline{H_j^R}$ and acts as $1_{Z_{ij}}$ on $\mathbb C^{Z_{ij}}$, and implements $\Pi\circ(\alpha_g\otimes\overline{\alpha_g})$ on $\Pi N(K)$ (checked on subintervals of $I$, subintervals of $I'$, and then everywhere by strong additivity and normality, as in [HJ18 §3](haagerup-vector.md)). Since $\widetilde{\operatorname{Diff}}_+(S^1)$ is generated by the $\operatorname{Diff}_0(I)$, $\Phi_B$ inherits both properties globally.

Restrict $\Phi_B$ to $\widetilde{\operatorname{PSU}}(1,1)\subset\widetilde{\operatorname{Diff}}_+(S^1)$. Because $\widetilde{\operatorname{PSU}}(1,1)$ is simply connected and $\mathfrak{sl}_2(\mathbb R)$ is semisimple, $H^2(\mathfrak{sl}_2(\mathbb R),\mathbb R)=0$ and $H^2_{\mathrm{cont}}(\widetilde{\operatorname{PSU}}(1,1),\mathbb T)=0$ (Bargmann's theorem; Varadarajan, *Geometry of Quantum Theory*, Thm. 7.21), so $\Phi_B|_{\widetilde{\operatorname{PSU}}(1,1)}$ lifts to a continuous genuine unitary representation $\widetilde M$ of $\widetilde{\operatorname{PSU}}(1,1)$, still acting as $1_{Z_{ij}}\otimes\widetilde M_{ij}(g)$ on each block. On each irreducible block $H_i^L\otimes\overline{H_j^R}$, $\widetilde M_{ij}(g)(U_i^L(g)\otimes\overline{U_j^R(g)})^*$ commutes with $\pi_i^L(A_L)\otimes\overline{\pi_j^R(A_R)}$, hence is a continuous homomorphism $\widetilde{\operatorname{PSU}}(1,1)\to\mathbb T$, which is trivial because $\widetilde{\operatorname{PSU}}(1,1)$ is perfect. Therefore $\widetilde M(g)=\bigoplus_{i,j}1_{Z_{ij}}\otimes U_i^L(g)\otimes\overline{U_j^R(g)}$. On the rotation subgroup $r_x$, noting $\overline{e^{2\pi i x D_j^R}}=e^{-2\pi i x\overline{D_j^R}}$, this gives $\widetilde M(r_x)=e^{2\pi i x P_\Theta}=R_\Theta(x)$. At the covering generator $r_1$, Lemma 2.1 yields $\widetilde M(r_1)=e^{2\pi i P_\Theta}=1$, so $\Phi_B$ factors through $\operatorname{Diff}_+(S^1)$ with genuine rotations $R_\Theta(x)$ fixing $\Omega_\Theta$ and $R_\Theta(1)=1$.

Finally, covariance $\Phi_B(g)B_\Theta(I)\Phi_B(g)^*=B_\Theta(gI)$ follows exactly as in [HJ18 §3](haagerup-vector.md): if $\operatorname{supp}(g)$ misses $I_0\Subset I$, choose $J_0\Subset I_0$; then $\Phi_B(g)\in\Pi N(J_0')\subset B_\Theta(J_0')$ commutes with $v_{J_0}\in B_\Theta(J_0)$ while moving $\Pi N(I)$ to $\Pi N(gI)$, and $B_\Theta(I)=\Pi N(I)\vee\{v_{J_0}\}$, $B_\Theta(gI)=\Pi N(gI)\vee\{v_{J_0}\}$. Smooth fragmentation along a path keeping $|g_t(I)|$ bounded below completes the proof for arbitrary $g\in\operatorname{Diff}_+(S^1)$.

**(4) Simple vacuum.**
In any completely rational chiral net, every nontrivial irreducible sector $H_i$ satisfies $D_i>0$: a unit vector $\psi\in\ker D_i$ would be Möbius-invariant; localising $\pi_i$ off $K\supset\overline I$ and shrinking $I$ toward $q\in K$ via $\operatorname{PSU}(1,1)$ forces $\langle\psi,\pi_i(a)\psi\rangle=\langle\Omega,a\Omega\rangle$ on every proper interval, hence $\pi_i\cong\pi_0$ (see [HJ18 review](reviews/haagerup-vector.md)). Since $Z_{00}=1$, $\ker D_\Theta=\mathbb C\Omega_\Theta$. $\square$

**Theorem 2.3 (OAR realisation of 2D rational local conformal nets with two-interval duality).**
*Assume the inputs of §1 with $\Theta\in\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$ **Lagrangian** ($d_\Theta^2=\mu_L\mu_R$) and $\operatorname{Tr}_{\mathcal H_\Theta}(e^{-tD_\Theta})<\infty$ for all $t>0$. Let $\mathcal C$ be any unitary fusion category and $Y=FD$ ($D\in Z(\mathcal C)$) any site with a central vacancy and unbounded unit multiplicity in powers of $Y$. Then $(B_\Theta,\mathcal H_\Theta,\Omega_\Theta,D_\Theta,R_\Theta,\Phi_B)$ satisfies every continuum hypothesis of [L38](net-junction.md)–[L42](net-vector-limit.md) and [L57](physical-time.md). Consequently, on the neutral fusion rings $\mathcal K_k=\operatorname{Hom}_{\mathcal C}(1,Y^{\otimes m_N N})$ ($N=n_kR_k$, $n_k=32\cdot2^k$, range $O(\log N)$ sites, period $1/n_k$ of the circumference, polynomial strengths), there exist local Hamiltonians $\mathsf H_k$, unital local embeddings $\alpha_k$, and intertwining state isometries $V_{k+1,k}$ ($\alpha_k(a)_1 V_{k+1,k}=V_{k+1,k}a_1$) such that:*
1. *The direct Hilbert limit $\mathcal G=\varinjlim\mathcal K_k$ is the pulled-back vacuum GNS space $(\mathcal G,\sigma,J\Omega_\Theta)$.*
2. *For every $t>0$, $j_k e^{-t\mathsf H_k}j_k^*\to Je^{-tD_\Theta}J^*$ in trace norm and $\sigma(e^{-t\mathsf H_k})\to Je^{-tD_\Theta}J^*$ strongly.*
3. *On $P=JJ^*$, $J^*\mathcal M(I)J=J^*(\mathcal M(I)\cap\{P\}')J=B_\Theta(I)$ for every proper open arc $I$, and sampled bare block rotations $(U^R)^{q_k}$ ($q_k/n_k\to u$) converge strongly to $JR_\Theta(u)J^*$ on $J\mathcal H_\Theta$.*
4. *Both actual ($j_k e^{it\mathsf H_k}j_k^*$) and represented ($\sigma(e^{it\mathsf H_k})$) real-time evolutions converge strongly on $J\mathcal H_\Theta$ to $Je^{itD_\Theta}J^*$, locally uniformly in $t$. Unfiltered multi-time Heisenberg products of reducing / L42-(2) local representatives (including charged bulk transitions in $B_\Theta(I)\setminus\Pi N(I)$) converge strongly on physical inputs with adjoints; arbitrary bounded OAR observables converge under independent time averaging of width $1/n_k$; and actual finite Gibbs and ground-state real-time correlations converge.*
5. *For $A_R\ne\mathrm{Vec}$, time translates of $B_\Theta(I)$ generate every equal-width spacetime double cone, and for any Minkowski double cone $O=I_+\times I_-$,*
$$
  B_\Theta(O)=\bigvee_{O_\alpha\subset O\text{ equal-width}} B_\Theta(O_\alpha). \tag{3}
$$

*Proof.* Proposition 2.2 verifies every hypothesis of L38–L42 and L57, which directly yield (1)–(4). For (5), choose any equal-width subcone $O_0\subset O$; then $v_{O_0}\in B_\Theta(O_0)$, and for every equal-width subcone $O_\alpha=I_{\alpha,+}\times I_{\alpha,-}\subset O$, $B_\Theta(O_\alpha)$ contains $\Pi(A_L(I_{\alpha,+})\otimes 1)$ and $\Pi(1\otimes\overline{A_R(I_{\alpha,-})})$. Since the projections of equal-width subcones cover $I_+$ and $I_-$, chiral additivity gives $\Pi(A_L(I_+)\bar\otimes\overline{A_R(I_-)})\subset\bigvee_\alpha B_\Theta(O_\alpha)$, and the transported Q-system formula $B_\Theta(O)=\Pi N(O)\vee\{v_{O_0}\}$ ([BKLR §5.2.1, pp. 77–78](https://arxiv.org/pdf/1407.4793#page=77)) proves (3). $\square$

---

## 3. Full centres, module categories and Morita invariance

Combining Theorem 2.3 with the algebraic classification of Lagrangian algebras yields four general corollaries. The classification is stated for connected étale algebras in fusion categories. In a unitary modular category these are the same, up to isomorphism, as irreducible commutative Q-systems, and module categories are unitarisable ([CGGH Theorem 3.2, Corollary 3.8 and Theorem 3.9, pp. 11–15](https://arxiv.org/pdf/2211.12790#page=11)). Braided equivalences between unitary modular categories may be taken unitary ([Reutter Theorem 5, p. 2](https://arxiv.org/pdf/1906.09710#page=2)).

**Corollary 3.1 (Canonical two-step factorisation).** *By [DNO13 Lemma 3.5 and Theorem 3.6, p. 12](https://arxiv.org/pdf/1109.5558#page=12) (for equal inputs also [Prop. 3.7, p. 13](https://arxiv.org/pdf/1109.5558#page=13) and [BKL Prop. 5.7 & 6.7(6), pp. 29, 35](https://arxiv.org/pdf/1410.8848#page=29)), every Lagrangian commutative Q-system $\Theta\in\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$ determines chiral extensions $A_L\subset B_L=(A_L)_{Q_L}$ and $A_R\subset B_R=(A_R)_{Q_R}$ together with a unitary braided equivalence $\varphi:\mathrm{DHR}(B_L)\xrightarrow{\sim}\mathrm{DHR}(B_R)$. Here $Q_L=\Theta\cap(\mathcal D_L\boxtimes1)$, and similarly on the right. The triple $(Q_L,Q_R,\varphi)$ is unique up to isomorphism, and $B_\Theta$ is the $\varphi$-twisted diagonal Longo–Rehren extension of $B_L\otimes\overline{B_R}$. The nets $B_L,B_R$ are the chiral observables of $B_\Theta$. They need not be maximal extensions of $A_L,A_R$, as $\Theta_{\mathrm{diag}}$ shows. Both are diffeomorphism covariant with local implementers by Proposition 2.2(3), applied to the irreducible commutative Q-systems $Q_L$ and $Q_R$ with $\mathrm{Vec}$ as the other leg.*

*Proof of Corollary 3.1.* The argument is in the [Fable 5.2 review](reviews/categorical-full.md), except ⟨1⟩5, written by Opus 5.5 and checked by GPT-6.2 Sol.

**Inputs.** The inputs of §1 and an irreducible commutative Q-system $\Theta\in\mathcal D_L\boxtimes\mathcal D_R^{\mathrm{rev}}$ with $d_\Theta^2=\mu_L\mu_R$.

**Output.** The data $(Q_L,Q_R,\varphi)$ with $\varphi$ defined on all of $\mathrm{DHR}(B_L)$, the identification of $B_L,B_R$ with the chiral observables, and their local diffeomorphism covariance.

**⟨1⟩1.** There are $Q_L,Q_R$ as in the statement, fusion subcategories $\mathcal E_L\subset(\mathcal D_L)^0_{Q_L}$ and $\mathcal E_R\subset(\mathcal D_R)^0_{Q_R}$ and a braided equivalence $\varphi:\mathcal E_L\to\mathcal E_R$ that determine $\Theta$ up to isomorphism, with $d_\Theta=d_{Q_L}d_{Q_R}\dim\mathcal E_L$. These data are unique up to isomorphism.

**Proof.** [DNO13 Lemma 3.5 and Theorem 3.6, p. 12](https://arxiv.org/pdf/1109.5558#page=12) for the pair $\mathcal D_L,\mathcal D_R^{\mathrm{rev}}$. Neither result needs equal legs.

**⟨1⟩2.** $\mathcal E_L=(\mathcal D_L)^0_{Q_L}$ and $\mathcal E_R=(\mathcal D_R)^0_{Q_R}$.

**Proof.** Put $a=\mu_L/d_{Q_L}^2$ and $b=\mu_R/d_{Q_R}^2$, the dimensions of the two local module categories ([DMNO Cor. 3.32, p. 15](https://arxiv.org/pdf/1009.2117v2#page=15)). By ⟨1⟩1, $\dim\mathcal E_L=\dim\mathcal E_R\le\min(a,b)\le\sqrt{ab}$. The hypothesis and ⟨1⟩1 give $\dim\mathcal E_L=\sqrt{\mu_L\mu_R}/(d_{Q_L}d_{Q_R})=\sqrt{ab}$. So all these numbers agree, and a fusion subcategory of full dimension is the whole category.

**⟨1⟩3.** $\mathrm{DHR}(B_L)\simeq(\mathcal D_L)^0_{Q_L}$ and $\mathrm{DHR}(B_R)\simeq(\mathcal D_R)^0_{Q_R}$ as unitary modular categories.

**Proof.** [BKL Proposition 6.4, p. 33](https://arxiv.org/pdf/1410.8848#page=33). The equivalence $\varphi$ may then be taken unitary by [Reutter Theorem 5, p. 2](https://arxiv.org/pdf/1906.09710#page=2).

**⟨1⟩4.** $B_\Theta$ is the $\varphi$-twisted diagonal extension of $B_L\otimes\overline{B_R}$.

**Proof.** In DNO’s construction, p. 12, $\Theta$ is the canonical algebra of $\mathcal E_L\boxtimes\mathcal E_L^{\mathrm{rev}}$, transported by $\varphi$ and regarded as an algebra over $Q_L\boxtimes Q_R$. Use ⟨1⟩2 and ⟨1⟩3.

**⟨1⟩5.** The elements of $B_\Theta(O)$ that commute with the right-moving Möbius representation form the copy of $B_L$ in $B_\Theta(O)$. The same holds with left and right exchanged.

> **⟨2⟩1.** Write $O=I\times J$. Let $F(O)$ be this fixed-point algebra and $f\in F(O)$. Then $f\Omega_\Theta\in\bigoplus_i\mathbb C^{Z_{i0}}\otimes H_i^L\otimes\overline{\Omega_R}=:\mathcal H_L$.
>
> **Proof.** The vector $f\Omega_\Theta$ is invariant under the right-moving Möbius group, so its right-moving energy is zero. By the argument of Proposition 2.2(4) only $j=0$ has a zero-energy vector, and there it is $\overline{\Omega_R}$.
>
> **⟨2⟩2.** $B_L(I)\subset F(O)$, and $B_L(I)\Omega_\Theta$ is dense in $\mathcal H_L$.
>
> **Proof.** $B_L(I)$ is generated by $A_L$ and charged intertwiners for $Q_L=\Theta\cap(\mathcal D_L\boxtimes1)$, which carry trivial right-moving charge and so commute with every $\overline{A_R(J)}$. The right-moving Möbius unitaries are products of local implementers from these algebras, up to a phase (proof of Proposition 2.2(3)). This gives the inclusion. The vacuum space of $B_L$ is $\mathcal H_L$ by the definition of $Q_L$ and Proposition 2.2(1) for $Q_L$ with $\mathrm{Vec}$ as the other leg.
>
> **⟨2⟩3.** There is a vacuum-preserving normal conditional expectation $E_L:F(O)\to B_L(I)$, implemented on $\Omega_\Theta$ by the projection onto $\overline{B_L(I)\Omega_\Theta}$.
>
> **Proof.** By the Bisognano–Wichmann property of Möbius covariant nets, the vacuum modular group of $B_\Theta(O)$ acts by left- and right-moving Möbius transformations fixing $O$. It therefore preserves both $B_L(I)$ and $F(O)$. Use the expectation from $B_\Theta(O)$ onto $B_L(I)$ and restrict it to $F(O)$. See [Rehren, Definition 2.1 and Lemma 2.2, pp. 6–7](https://arxiv.org/pdf/hep-th/9903262#page=7) and [Takesaki’s theorem as stated by Tanimoto, Theorem A.1, p. 23](https://arxiv.org/pdf/1107.2662#page=23).
>
> **⟨2⟩QED.** By ⟨2⟩1–3, $E_L(f)\Omega_\Theta=f\Omega_\Theta$ for $f\in F(O)$. Since $\Omega_\Theta$ is separating, $f=E_L(f)\in B_L(I)$.

**⟨1⟩6.** $B_L$ and $B_R$ are diffeomorphism covariant with local implementers.

**Proof.** Proposition 2.2(3) assumes only an irreducible commutative Q-system. Apply it to $Q_L$ with input nets $(A_L,\mathrm{Vec})$ and to $Q_R$ with input nets $(A_R,\mathrm{Vec})$. Commutativity of $Q_R$ does not depend on the orientation of the braiding, since $\varepsilon x=x$ and unitarity give $\varepsilon^*x=x$.

**⟨1⟩QED.** Combine ⟨1⟩1–6.

**Corollary 3.2 (Full centres, module categories and two levels of Morita invariance).** *Take $A_L=A_R=A$ with $\mathcal D=\mathrm{DHR}(A)$. By [BKLR §4.10, Prop. 4.35–4.37, pp. 61–62](https://arxiv.org/pdf/1407.4793#page=61) and [BKL Prop. 4.19, 5.2, 6.7, pp. 24, 26, 35](https://arxiv.org/pdf/1410.8848#page=24):*
1. *Every irreducible (not necessarily commutative) Q-system $Q\in\mathcal D$ has a Lagrangian full centre $\Theta=Z(Q)\in\mathcal D\boxtimes\mathcal D^{\mathrm{rev}}$ (coinciding with Rehren's $\alpha$-induction construction). It depends only on the Morita class of $Q$, that is on the indecomposable unitary $\mathcal D$-module category $\mathcal M=\mathcal D_Q$, and every maximal 2D local net extending $A\otimes\overline A$ arises this way. Hence Theorem 2.3 applies to every $B_{Z(Q)}$ with $\operatorname{Tr}_{\mathcal H_{Z(Q)}}(e^{-tD_{Z(Q)}})<\infty$.*
2. *Setting $Q=\mathbf 1$ ($\mathcal M=\mathcal D$) yields $Z(\mathbf 1)=\bigoplus_i\rho_i\boxtimes\overline{\rho_i}$ and recovers the general theorem of [HJ18](haagerup-vector.md). There the two multipliers also cancel, so the diffeomorphism representation is genuine.*
3. *(Q-system Morita invariance.) Morita-equivalent Q-systems $Q_1\sim Q_2$ in $\mathcal D$ have isomorphic full centres $Z(Q_1)\cong Z(Q_2)$ ([BKL Prop. 4.19, p. 24](https://arxiv.org/pdf/1410.8848#page=24)), yielding the identical full 2D CFT.*
4. *(Fusion-category Morita invariance.) If $\mathcal D\simeq Z(\mathcal C)$, then any Morita-equivalent unitary fusion category $\mathcal C'\sim\mathcal C$ has unitarily braided-equivalent centre $Z(\mathcal C')\simeq Z(\mathcal C)$ ([ENO Theorem 3.1, p. 9](https://arxiv.org/pdf/0809.3031#page=9); [Reutter Theorem 5, p. 2](https://arxiv.org/pdf/1906.09710#page=2)). By [DMNO Prop. 4.8, p. 17](https://arxiv.org/pdf/1009.2117v2#page=17), Lagrangian algebras in $Z(\mathcal C)\boxtimes Z(\mathcal C)^{\mathrm{rev}}\simeq Z(\mathcal C\boxtimes\mathcal C^{\mathrm{mp}})$, where $\mathcal C^{\mathrm{mp}}$ has the opposite tensor product, are in bijection with equivalence classes of indecomposable unitary $\mathcal C$-$\mathcal C$ bimodule categories $\mathcal B$, depending only on the Morita class of $\mathcal C$.*

**Corollary 3.3 (Holomorphic chiral nets and generalized orbifolds).** *Take $A_R=\mathrm{Vec}$ ($c_R=0$) and $\mathcal D_L\simeq Z(\mathcal C)$. By [DMNO Prop. 4.8, p. 17](https://arxiv.org/pdf/1009.2117v2#page=17), each indecomposable unitary $\mathcal C$-module category $\mathcal M$ gives a Lagrangian algebra $L_{\mathcal M}\in Z(\mathcal C)$ and a holomorphic chiral net $B_{L_{\mathcal M}}\supset A_L$ (with $A_L=(B_{L_{\mathcal M}})^{\mathcal C^*_{\mathcal M}}$ as a generalized orbifold, [Bischoff Theorem 1.7, p. 4 & Theorem 5.16, p. 31](https://arxiv.org/pdf/1608.00253#page=4)). Whenever $\operatorname{Tr}_{H_{B_{L_{\mathcal M}}}}(e^{-tD})<\infty$, Theorem 2.3 applies directly with genuinely projective $\operatorname{Diff}_+(S^1)$ covariance of charge $c_L$ and genuine rotations $R(x)=e^{2\pi i x D}$ ($R(1)=1$).*

**Corollary 3.4 (Twisted finite-group doubles).**

**Inputs.** For every unitary group-theoretical fusion category $\mathcal C\sim\mathrm{Vec}_G^\omega$ ($G$ finite, $\omega\in H^3(G,\mathbb T)$), [L50](chiral-groups.md) (citing Evans–Gannon Theorem 3, KLX Theorem 8.5, and LX Theorem 6.3) supplies a completely rational chiral net $A$ with $\mathrm{DHR}(A)\simeq Z(\mathcal C)$ and trace-class heat in every sector, obtained as a finite-index local irreducible extension $A_0\subset A$ of a permutation orbifold $A_0=(B_0^{\otimes m})^H$ ($B_0=\mathcal A_{E_8^{\oplus3}}$). Use a central-vacancy carrier with unbounded unit multiplicity as in Theorem 2.3.

**Output.** Theorem 2.3 and Corollary 3.2 give a vector-compatible OAR realisation of every maximal local extension of $A\otimes\overline A$, one for each indecomposable $\mathcal C$-$\mathcal C$ bimodule category. For $\mathcal C=\mathrm{Vec}_G^\omega$ these are indexed by subgroups of $G\times G^{\mathrm{op}}$ with a trivialisation of the restricted cocycle, up to equivalence. The inputs are the cited published net theorems and reviewed studies. No finite algorithm for the local operators is claimed.

**⟨1⟩1.** The permutation orbifold has local diffeomorphism implementers.

**Proof.** The diagonal $\operatorname{Diff}_+(S^1)$ implementers of $B_0^{\otimes m}$ commute with $H$ and lie in $A_0(I)$ for $g\in\operatorname{Diff}_0(I)$, so $A_0$ is diffeomorphism covariant.

**⟨1⟩2.** $A$ has the required diffeomorphism covariance.

**Proof.** The extension $A_0\subset A$ is given by an irreducible commutative Q-system in $\mathrm{DHR}(A_0)$. Proposition 2.2(3) for this Q-system, with right leg $\mathrm{Vec}$, gives local diffeomorphism covariance of $A$. Its Möbius part is the given one, because the local algebras and the vacuum determine the Möbius representation through their modular groups.

**⟨1⟩QED.** Apply Theorem 2.3 using ⟨1⟩2 and the sector heat bound of [L50](chiral-groups.md). Corollary 3.2(4) identifies the extensions with the indicated bimodule categories. The [L48 sites](universal-site.md) satisfy the carrier conditions.

**Remark 3.5 (weaker index hypothesis).** The only use of two-interval duality in L38 is to select a vacuum copy of the pasted representation. The KLM result for the Longo–Rehren inclusion alone does not supply modular PCT for an arbitrary extension. [L76](rational-time-zero.md) gives a separate argument via the two light translations and [L62](chiral-cells.md). Theorem 2.3 above uses the original slice, independently of that argument.

## Scope

The construction starts with the chiral nets and the extension. It does not construct an arbitrary completely rational chiral realisation of a fusion category's centre. We keep the heat assumption on occupied summands explicit. Vacuum heat on a larger net need not control a sector absent from its restriction. The vector construction permits sparse sizes, growing coupling strengths and logarithmic range. It gives no uniform microscopic bound on the propagation speed.

## Primary references

- [BKL] M. Bischoff, Y. Kawahigashi, R. Longo, *Characterization of 2D rational local conformal nets and its boundary conditions: the maximal case*, [arXiv:1410.8848v2](https://arxiv.org/pdf/1410.8848) (Prop. 4.19, p. 24; Prop. 5.2, p. 26; Prop. 5.7 & Ex. 5.8, p. 29; Prop. 6.4, p. 33; Prop. 6.6–6.7, pp. 34–35; Prop. 6.11, p. 37).
- [BKLR] M. Bischoff, Y. Kawahigashi, R. Longo, K.-H. Rehren, *Tensor categories and endomorphisms of von Neumann algebras*, [arXiv:1407.4793](https://arxiv.org/pdf/1407.4793) (§2.1, pp. 9–10; §3.2, Thm. 3.11, Rem. 3.12, Lemma 3.16, pp. 21–24; Cor. 3.40, p. 38; Def. 4.18, Prop. 4.21, pp. 53–54; §4.10, Prop. 4.35–4.37, pp. 61–62; Thm. 4.44, p. 66; §§5.2, 5.4, pp. 77–80, 84–85).
- [Bis16] M. Bischoff, *Generalized orbifold construction for conformal nets*, [arXiv:1608.00253](https://arxiv.org/pdf/1608.00253) (Thm. 1.7, p. 4; Thm. 5.16, p. 31).
- [CGGH] S. Carpi, T. Gaudio, L. Giorgetti, R. Hillier, *Haploid algebras in $C^*$-tensor categories and the Schellekens list*, [arXiv:2211.12790v3](https://arxiv.org/pdf/2211.12790) (Thm. 3.2, p. 11; Cor. 3.8 & Thm. 3.9, p. 15).
- [DMNO] A. Davydov, M. Müger, D. Nikshych, V. Ostrik, *The Witt group of non-degenerate braided fusion categories*, [arXiv:1009.2117v2](https://arxiv.org/pdf/1009.2117v2) (Prop. 3.16, p. 12; Cor. 3.32, p. 15; Cor. 4.1, Prop. 4.8 & Rem. 4.9, pp. 16–17; Thm. 4.10, p. 18; Def. 5.1, Lemma 5.3 & Prop. 5.4, p. 22; Thm. 5.13 & Cor. 5.14, pp. 23–24).
- [DNO13] A. Davydov, D. Nikshych, V. Ostrik, *On the structure of the Witt group of braided fusion categories*, [arXiv:1109.5558](https://arxiv.org/pdf/1109.5558) (Lemma 3.1, p. 11; Lemma 3.5, Thm. 3.6, Prop. 3.7, Cor. 3.8, Rem. 3.10, pp. 12–14).
- [ENO10] P. Etingof, D. Nikshych, V. Ostrik, *Fusion categories and homotopy theory*, [arXiv:0909.3140](https://arxiv.org/pdf/0909.3140) (Thm. 1.1, p. 3).
- [EG11] D. E. Evans, T. Gannon, *The exoticness and realisability of twisted Haagerup–Izumi modular data*, [arXiv:1006.1326](https://arxiv.org/pdf/1006.1326) (§§2.2–2.3, eqs. (2.4)–(2.5), pp. 19–20; Table 1, p. 30; Prop. 4, p. 32).
- [GS12] P. Grossman, N. Snyder, *Quantum subgroups of the Haagerup fusion categories*, [arXiv:1102.2631v2](https://arxiv.org/pdf/1102.2631) (Thm. 1.4, p. 4; Thm. 1.5, p. 5).
- [Hen17] A. Henriques, *Loop groups and diffeomorphism groups of the circle as colimits*, [arXiv:1706.08471](https://arxiv.org/pdf/1706.08471) (Thm. 11, p. 12).
- [KLM] Y. Kawahigashi, R. Longo, M. Müger, *Multi-interval subfactors and modularity of representations in conformal field theory*, [arXiv:math/9903104v2](https://arxiv.org/pdf/math/9903104v2) (Prop. 24–25, Cor. 26, Lemma 27, pp. 19–23; Cor. 32, Thm. 33, p. 24; Cor. 39–40, p. 27; Lemmas 41–42, p. 28).
