# Can removing one point create a new intertwiner?

*18 December 2026. A82, by GPT-6.3 Astra. [Review record](reviews/line-arrows.md).*

**Question.** On the circle [A72](charged-simplicity.md) separates the surviving charges. What if we test against only intervals avoiding one point and admit **all** bounded intertwiners?

**Idea.** A bounded transition concentrated at one point has finite vacuum norm. The time integral of its exchange relation is supported in an interval of width proportional to the integration time. Its height is little-oh of that time. Positivity detects each positive energy at exactly the excluded order. To compare two charged inputs, bring up a conjugate charge from one side. The resulting vacuum transition is independent of where on that side we put it.

## 1. No bounded vacuum transitions at a point

**Inputs.** Take [A68 §§1–3](charge-support.md), [A70 §§1–3](charged-spectators.md) and [A71](charged-fusion.md) on their common extraction with the uniform cups, buffered crossing input and $\mathcal D>1$. Use one copy per simple puncture as there. Write $G=PH_1$, $G_p=\pi_p(P)H_p$, $M_P(I)=P M(I)$ and let $\Omega\in G$ be the unit ground. Use the joint translations $V(s)$ of [A58.2](spatial-lift.md), with $s$ in turns, on a common further subsequence. Use $D_p$ for the physical energy on $G_p$. Fix a point $o$ **inside** the cut chart of A70. Denote by $\mathcal L_o(p,r)$ the bounded $X:G_p\to G_r$ satisfying
$$
          X\pi_p(A)=\pi_r(A)X\qquad(A\in M_P(J))
$$
for every open arc $J$ whose closure avoids $o$. These testing arcs may run through the cut of A70.

**Output A82.1.** For present simple $p$, $\mathcal L_o(1,p)$ is zero unless $p=1$, when it is the scalars.

**⟨1⟩1.** For $B\in\mathcal L_o(1,p)$ its zero extension is an endpoint in every sufficiently small neighbourhood of $o$, with the same conjugate $C=B^\sharp$ on each.

**Proof.** The joint lift of $P$ reduces every testing algebra by A68.1–2. In a prescribed small neighbourhood $I$ use A68.3 step 2 with $J$ containing $\overline{I^c}$ and avoiding $o$ with clearance. Apply A70.2 in $I$. Any two implementations extend into a fixed common chart by A70.1 step 3. Uniqueness in A70.2 gives the same family. A71.1 step 1 applies to support the conjugate on the vacuum components, since $B^*B$ is supported on $P$.

**⟨1⟩2.** There are $\epsilon,v>0$ such that, writing $V_p(s)$ for the restriction of $V(s)$ to $G_p$ divided by its vacuum character and $u=B\Omega$, $w=C\Omega$, one has
$$
 \langle u,e^{itD_p}V_p(s)u\rangle
   = \omega_{\bar p}\langle w,e^{-itD_{\bar p}}V_{\bar p}(-s)w\rangle
                  \qquad(v|t|<s<\epsilon).                            \tag{1}
$$
Inner products here are linear in the second variable.

> **⟨2⟩1.** The simultaneous pair translated by $s,t$ is implemented inside any interval in the chart containing the closed $v|t|$ neighbourhood of $o+s$ with clearance, for small $s,t$.
>
> **Proof.** Use step 1 with arbitrarily small initial radius. Take the implementing shifts of A58.2, staying within the chart. The bend extension identity in A70.1 step 3 and the conjugate extension in [A54.2 step 4](arc-fields.md) translate both coupons by the same integers. Apply the product rule of [L78.3 step 1](local-reconstruction.md) on the full joint space. The common lift of $P$ is invariant by [A74.3 step 1](charged-angles.md), and division by the same character on source and target cancels. For time translation use A70.2 step 2, substep 1 with the velocity of [L83 §§2–3](local-time-limit.md), increasing it if necessary. The error vanishes at fixed positive clearance. For the translated endpoint the conjugate is therefore the corresponding translate of $C$.
>
> **⟨2⟩QED.** For each strict inequality in (1) choose disjoint supporting intervals in the indicated order. Apply [A57.1 (1)](endpoint-exchange.md) to the original and translated pairs and take the vacuum expectation. The energy annihilates $\Omega$ by [A48 §§2–3](charged-heat.md). The ground line is invariant under the spatial action since it is simple. Removing its character makes $\Omega$ fixed.

**⟨1⟩3.** Unless $B=0$, the phase in (1) is one.

**Proof.** Let $s\downarrow0$ with $t=0$ and use strong continuity. This gives $\|u\|^2=\omega_{\bar p}\|w\|^2$. If $u=0$, the local square $B^*B$ vanishes by separation in [A66.3](arc-cyclicity.md). Otherwise both norms are strictly positive.

**⟨1⟩4.** For $B\ne0$, list the simultaneous energy and spatial modes of $u$ and $w$ together, with energies $E_j\ge0$, spatial phases $e^{2\pi i k_j s}$ and squared norms $b_j\ge0$. For $\delta>0$ small, the function
$$
      F_\delta(s)=\sum_j b_j\cos(2\pi k_j s)
                       \frac{1-\cos(\delta E_j)}{E_j}                   \tag{2}
$$
with a zero contribution at $E_j=0$ vanishes for $v\delta<|s|<\epsilon$ and has $\sup_s|F_\delta(s)|=o(\delta)$.

**Proof.** The list exists by A48.3 and A58.2, since spatial translations preserve each finite-dimensional energy space. Its weights sum to $\|u\|^2+\|w\|^2$. Subtract (1) at $-t$ from (1) at $t$, divide by $2i$ and take real parts. By step 3 the sine terms from the two lists add to zero. Integrate from $0$ to $\delta$ and use evenness in $s$. For the bound divide by $\delta$. The resulting multiplier $(1-\cos y)/y$ is bounded and tends to zero at zero. Use dominated convergence on the summable list.

**⟨1⟩5.** Every $j$ with $b_j>0$ has $E_j=0$.

**Proof.** Choose a real smooth function $g$ of nonzero integral supported in $(-\epsilon/3,\epsilon/3)$ and put $h=g*g(-\,\cdot\,)$ on the real line. Its Fourier transform with phase $e^{-2\pi i k s}$ is $|\widehat g(k)|^2$. Fix $j$. By step 4 the integral of $F_\delta(s)h(s)\cos(2\pi k_j s)$ is $o(\delta^2)$, from the height and the length $2v\delta$. By the cosine product formula every summand has nonnegative integral. The $j$-th one alone contributes at least
$$
     \tfrac12 |\widehat g(0)|^2 b_j (1-\cos(\delta E_j))/E_j .
$$
For $E_j>0$ dividing by $\delta^2$ and taking the limit forces $b_j=0$.

**⟨1⟩QED.** The only zero energy is the unit ground by A48.2–3, as detailed in [A71 review S2](reviews/charged-fusion.md). Thus $B\Omega$ vanishes for $p\ne1$, and is a scalar times $\Omega$ for $p=1$. In the latter case subtract that scalar times the identity, which belongs to $\mathcal L_o(1,1)$. Apply the local square argument of step 3.

## 2. Bending arbitrary line intertwiners

**Inputs.** Keep §1. Take present simples $p,r$ and [A69.3](charge-unitaries.md). For a unitary endpoint $U:G\to G_{\bar p}$ write $T^U_q:G_q\to G_{\bar p q}$ for its unitary family from A71.1. Use the unit isometry $v_0=\bar R_{\bar p}/\sqrt{d_p}:1\to\bar p p$ and the precomposition maps $K$ of A70.1, with the coherent dual identifications there.

**Output A82.2.** For any removed point $o$, all bounded line intertwiners are
$$
       \mathcal L_o(p,r)=
       \begin{cases}\mathbb C 1_{G_p}&p=r,\\0&p\ne r.\end{cases}        \tag{3}
$$
On the line of [A75](charged-braiding.md) every bounded intertwiner of its words is local. The fully faithful braided functor there gives precisely the same arrow spaces with this enlarged definition.

**⟨1⟩1.** For $X\in\mathcal L_o(p,r)$ the operator
$$
                  Y=T^U_r\,X\,T^{U*}_p K(v_0)^*:G\to G_{\bar p r}       \tag{4}
$$
is independent of the unitary endpoint $U$ supported compactly inside a fixed short open interval immediately to the right of $o$, with $o$ an excluded endpoint.

**Proof.** Any two choices $U,U'$ have supports in a common compact subinterval away from $o$. By polarisation of A70.2, $A=U^*U'$ is a local neutral unitary there with arbitrarily small additional clearance, and $T^{U*}_q T^{U'}_q=\pi_q(A)$. Unitarity gives $T^{U'}_q=T^U_q\pi_q(A)$. The defining relation of $X$ cancels these extra factors in (4).

**⟨1⟩2.** Each coordinate $K(v)Y$ for a basis isometry $v:w'\to\bar p r$ belongs to $\mathcal L_o(1,w')$.

**Proof.** For each testing arc choose $U$ still nearer to $o$ with support separated from that arc by A69.3. All its family members and their adjoints intertwine exterior words by A70.1 step 3 and A70.2, hence the joint local algebras there by inner generation and normality. The coordinates $K(v)$ and $K(v_0)^*$ intertwine neutral actions. Pass the test through (4) using the relation for $X$ and step 1.

**⟨1⟩3.** The map $X\mapsto Y$ is injective.

> **⟨2⟩1.** If $Y=0$ then $XU^\sharp=0$ for every allowed $U$.
>
> **Proof.** Use step 1 and multiply by $T^{U*}_r$. The unit-channel adjoint in A70.1 (1) gives $T^{U*}_p K(v_0)^*=U^\sharp/\sqrt{d_p}$ as in A71.1 step 4.
>
> **⟨2⟩2.** The conjugates of the allowed unitaries span a space containing a unitary $G\to G_p$.
>
> **Proof.** Choose a unitary endpoint $L:G\to G_p$ and one allowed $U$ on a compactly contained subinterval by A69.3. The conjugate $L^\sharp$ is a supported endpoint by A70.2 and A71.1 step 1. Thus $A=U^*L^\sharp$ is in the restricted neutral algebra of a slightly larger subinterval by polarisation. It is a linear combination of unitaries in that algebra. Indeed split into real and imaginary parts, rescale to self-adjoint contractions $a$, and write $a$ as the real part of $a+i(1-a^2)^{1/2}$. Each product of $U$ with one of these unitaries is an allowed unitary endpoint by [A72.1 step 2](charged-simplicity.md), with clearance still inside the fixed interval. Thus $L^\sharp=UA$ lies in their span. Use conjugate linearity and double conjugation of A70.2.
>
> **⟨2⟩QED.** Apply ⟨2⟩1 to the span in ⟨2⟩2. Its unitary has full range, so $X=0$.

**⟨1⟩4.** Equation (3) holds.

**Proof.** Steps 2–3 and §1 bound the dimension by the multiplicity of the unit in $\bar p r$, which is $\delta_{pr}$ by rigidity. The identity attains the bound for $p=r$. This argument used $o$ interior to the auxiliary chart. For any other removed point, conjugate the testing representations by the common rotation taking $o$ to that point. A58.2 and A74.3 step 1 give precisely the same testing algebras after rotation.

**⟨1⟩QED.** Take the removed point to be the original cut. Conjugate a bounded arrow between the endomorphisms of A71.2 by their endpoint unitaries. This gives exactly the relation of §1 on each testing interval. Apply step 4. On words use the local isometries of A71.2 (3) repeatedly, including changes of localisation, to reduce to the simple case. Reassembling the finite scalar matrices gives local arrows by A75.1. The exchange of A75.2 is unchanged.

**Scope.** This proves irreducibility on the punctured circle and separates the present labels there. There is no assumption of conformal covariance. It leaves open strong additivity inside an interval, the existence of further sectors and exhaustion of the heat spaces.
