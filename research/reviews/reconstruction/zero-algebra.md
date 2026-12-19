# Independent referee report on PR71

19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [zero-algebra.md](../../reconstruction/zero-algebra.md), proof by Sol, at SHA-256 `9ed1b8bf4743606d4260bddb8062cd8e4da0ddcebc1fc71b343ae91bd14b1d92`, base `1f56f0f`. The verdict covers those bytes only.

**Verdict.** Pass. PR71.1, PR71.2 and PR71.3 hold on their stated hypotheses. I re-derived every numbered step and could not falsify the construction. No step uses the joint gap, V5 or survival of a charge. There is no blocking finding. One citation should be completed (finding 1). No new proof was needed, and none is proposed here.

**Independence.** The study credits Opus 5.5 with the idea of multiplying zero endpoints. [PR51 §6](../../reconstruction/charged-order.md#6-open-claims-and-the-next-test), also by Opus, conjectured a related role for algebra dimensions. The numbered proof is Sol's, so the rule on a different model is met for the proof. It is not met for the idea. I checked the written argument only and used no earlier suggestion as evidence.

## Inputs

| input | SHA-256 | status |
|---|---|---|
| [PR47](../../reconstruction/neutral-pair.md) | `d139b9c7c14a7f22f3526eb92d32a9dd9bd32964b4714bbc0f9427f5ff5af6ec` | reviewed |
| [PR58](../../reconstruction/order-gap.md) | `fb706bc46fee5797bac2ced4926f4c7cf7c0b653fedc8c383f5357d2bcf73fff` | reviewed |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` | reviewed, V3–V4 only |
| [A70](../../charged-spectators.md) | `58795f4a0d54894137d4ad0672cf6eb09f995f86e55fef8156d15bc5f049278d` | reviewed |
| [A1](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` | reviewed |
| [HJ29](../../haagerup-extensions.md) | `f5e6f014186b0d49f439ea844146b2142fd5dafe97d2e3596007849af5cde019` | reviewed, categorical part of Proposition 4.1(1) |
| [L75](../../categorical-full.md) | `54ffeea0ba179d6e72421b00ecdc93aa713556307070837f8a313d6adaa1ed1b` | reviewed, normalisation only |
| [PR48](../../reconstruction/neutral-tests.md), [PR51](../../reconstruction/charged-order.md), [PR59](../../reconstruction/order-quantization.md) | `5ecf204e…4556b`, `b86e2e83…43cec`, `f98d6df4…aa5b7` | reviewed, used only in the §2 application remarks |

I opened the external statements at the cited pages: [DMNO](https://arxiv.org/pdf/1009.2117v2) Remark 3.4, Corollary 3.32, Definition 4.6, Proposition 4.8 and Remark 4.9(ii), and [CGGH](https://arxiv.org/pdf/2211.12790) Definition 2.14, Remark 2.24 and Theorem 3.2.

## PR71.1. The algebra

Conventions: $K(v)f=f\,Fv$, so $K(v)K(v')=K(v'v)$ and $K(v)^*=K(v^*)$.

- **⟨1⟩1 / ⟨2⟩1.** Passes. The rule $b\Omega\mapsto\pi_p(b)\xi$ of PR47.1 step 2 is linear in $\xi$. It is isometric for every unit vector of $E_p$, so polarisation gives $(U_1^\xi)^*U_1^{\xi'}=\langle\xi,\xi'\rangle1$. The first identity of A70.1 carries this to every input $q$.
- **⟨1⟩1 / ⟨2⟩2.** Passes. The translated family has unit output $e^{itD_p}\xi=\xi$ on $\Omega$, and $e^{-itD_1}\Omega=\Omega$. V4 step 5 substep 3 determines the whole family from this one vector after padding into a common chart. Separation of the **unit** vacuum for local words is what is used. Simplicity of the joint ground is not. The identity for $|t|<t_0$ extends to all $t$ by the group law.
- **⟨1⟩1 / ⟨2⟩QED.** Passes. The conjugate family has vacuum output $J_p\xi\in E_{\bar p}$ by PR58.2 step 2, so uniqueness identifies it with $U^{J_p\xi}$.
- **⟨1⟩2 / ⟨2⟩1.** Passes. $U_q^\xi\zeta\in\ker D_{pq}$ for $\zeta\in E_q$, and the inner product is $\langle\xi,\xi'\rangle\langle\zeta,\zeta'\rangle$. The map on $E_p\otimes E_q$ is isometric. It need not be onto, and the study does not claim that.
- **⟨1⟩2 / ⟨2⟩2.** Passes. The family of $K(v)\mu_{p,q}(\xi,\zeta)$ is $K(v\otimes1_r)U^\xi_{qr}U^\zeta_r$, since both have the same vacuum output in $E_w$. Resolving $pq$ gives $U^{\mu(\xi,\zeta)}_r=U^\xi_{qr}U^\zeta_r$, which is associativity. No ordering of the supports is needed for this composite.
- **⟨1⟩2 / ⟨2⟩QED.** Passes. A70.3 (3) with $p$ on the left and unit input reads $U^\zeta_pU^\xi_1=K(c_{q,p})U^\xi_qU^\zeta_1$, with $c_{q,p}:qp\to pq$. This is (2). Independence of placement in PR47.1 lets one product be read in both orders. Placing $p$ on the right gives the same law with the inverse crossing, so the algebra is commutative for either convention of the centre.
- **⟨1⟩3.** Passes. $x\mapsto E_x$ is an additive contravariant functor, hence represented by $A=\bigoplus_pm_pp$. With (3), $\Lambda_x$ is unitary for the trace form $\operatorname{Tr}_x(f^*g)$ on $\operatorname{Hom}(x,A)$, as for the A1 norm on the puncture spaces. Evaluation on $j\otimes i$ gives $mc_{A,A}=m$. Connectedness is exactly $m_1=1$, which is an input through $\ker D_1=\mathbb C\Omega$.
- **⟨1⟩4 / ⟨2⟩1.** Passes. Expanding $m(i\otimes j)v$ over the $k$ gives $\sqrt{d_pd_q/d_w}\,a$. In A70.1 (1), $\widetilde v=\sqrt{d_q/d_w}\,h_v$ has prefactor $\sqrt{d_w/d_q}$. The factors cancel, so $(K(v)U_q^{\xi_i})^*=K(h_v)U_w^{J_p\xi_i}$. The second scalar is then $\sqrt{d_pd_w/d_q}\,\overline a$.
- **⟨1⟩4 / ⟨2⟩2.** Passes. The zigzag gives $v^*=(\bar R_p^*\otimes1_w)(1_p\otimes h_v)$. The right side of (4) is the left partial trace over $\bar p$ of $h_vB$, with trace $\operatorname{Tr}_q(Bh_v)$. Its scalar on $w$ is $(d_q/d_w)\sqrt{d_pd_w/d_q}\,\overline a=\sqrt{d_pd_q/d_w}\,\overline a$, which is the left side.
- **The factor in (3) is forced.** Replace $\sqrt{d_p}$ by $c_p>0$ with $c_1=1$. Then (4) requires $(c_q/c_w)^2=d_q/d_w$ whenever $a\ne0$. At $q=1$, $w=p$ one has $a=1$, so $c_p=\sqrt{d_p}$. Omitting the factor would break the dagger Frobenius law.
- **⟨1⟩5 / ⟨2⟩1.** Passes. Associativity and (4) give $L_i^*m=(1_p\otimes m)(L_i^*\otimes1_A)$. Since $L_i^*=(i^*\otimes1_A)m^*$, summation gives $m^*m=(1_A\otimes m)(m^*\otimes1_A)$, which is right linearity of $m^*$. The adjoint equation is left linearity.
- **⟨1⟩5 / ⟨2⟩2.** Passes. $mm^*$ is right $A$-linear and $mm^*\eta\in\operatorname{Hom}(1,A)=\mathbb C\eta$, so $mm^*=\|m^*\eta\|^21_A$. The component of $m^*\eta$ at $i$ is $(1_p\otimes i^\sharp)\bar R_p$. Here $i^\sharp$ is isometric because $J_p$ is antiunitary and $d_{\bar p}=d_p$. The sum is $\sum_pd_pm_p=d_A$.
- **⟨1⟩QED.** Passes. With $w=d_A^{1/4}\eta$ and $x=d_A^{-1/4}m^*$ one finds $w^*w=x^*x=\sqrt{d_A}$ and $w^*x=1$, the L75 convention. Trivial twist also follows from commutativity by L75 Lemma 2.1, which agrees with PR58.2.

**Attempts to falsify.**

1. *Product vacuum.* [PR51.6](../../reconstruction/charged-order.md#5-what-this-number-sees-and-what-it-misses) is an actual interaction with a simple gapped unit ground, (I), (II) and charged zeros. There $E_p=\operatorname{Hom}(Fp,1)$ and $\mu(\xi,\zeta)=\xi\otimes\zeta$. Naturality of the half-braiding at $\xi$ gives (2) directly. The result is the algebra induced from the unit, with $d_A=\mathcal D$. The construction meets a nontrivial algebra exactly where the gap fails.
2. *Haagerup coefficient.* For $A=1\oplus b$ the isometry and (5) of PR58.2 give squared coefficient $1-1/d_b$ in channel $b$. After the normalisations it becomes $(d_b-1)/\sqrt{1+d_b}\approx2.871$. This equals HJ29 (4b), which was derived independently.
3. *Quaternionic labels.* A self-dual $p$ with negative Frobenius–Schur indicator could make $J_p^2=-1$ after identifying $p$ with $\bar p$. The proof never makes that identification. Then $m_p$ must be even, as in the function algebra of the quaternion group.
4. *Counting alone.* The isometry gives $\sum_wN_{pq}^wm_w\ge m_pm_q$. I checked this on the Lagrangian algebra of the Fibonacci centre and on several algebras in $Z(\mathrm{Vec}_{S_3})$. It is weaker than PR71.1, so the algebra structure carries real information.

**Circularity.** The chain is PR2 V3–V4, then PR47.1, PR58.2 steps 1–2, then PR71.1. All of it allows extra joint zeros and empty punctures. Under the joint gap the conclusion is simply $A=1$. PR51.5 and PR59.3 enter only the closing remark of §2, after the gap is proved.

## PR71.2. The threshold and the bottom energies

- **⟨1⟩1.** Passes with finding 1. The algebra induced from the unit is nonunit with $d^2=\dim\mathcal Z$, so $d=\dim\mathcal C>1$ (DMNO Definition 4.6). Corollary 3.32 and $\dim\mathcal Z_A^0\ge1$ give $d_A\le\dim\mathcal C$. Unitarity identifies the two notions of dimension. The minimum is over a nonempty finite set.
- **⟨1⟩2.** Passes. The unit gap puts a vanishing second energy in one nonunit label on a subsequence, and $D_n\ge0$ makes its limit a zero vector. The algebra is then nonunit, so PR58.2 (2) gives $\liminf_nf_n(I)\ge\log d_A\ge\log a_{\mathcal C}$ on that extraction for every fixed separated pair. The pair is fixed before $n\to\infty$, and one passing pair suffices.
- **⟨1⟩3 and ⟨1⟩QED.** Pass. A label $p\in P$ with $m_p>0$ has $e_{p,n}\to0$ along the extraction, against $\liminf_ne_{p,n}>0$ on the schedule. The converse is immediate from a uniform joint gap, with $+\infty$ for an empty puncture. $P$ cannot be empty.
- **Comparison with PR58.2.** A nonunit $A$ contains a twist-one $p\ne1$ and its dual. Hence $L_{\mathcal C}\le a_{\mathcal C}\le\dim\mathcal C$, so the new threshold is never worse. The two agree for Fibonacci and $\mathcal H_3$ and differ for $\mathrm{Vec}_{\mathbb Z_5}$.
- **What $P$ saves.** It reduces the punctures in which a lower energy bound is tested. Joint nonnegativity, joint heat and joint preparation are still needed in **all** punctures, unless the reflection route of PR48 supplies them.

## PR71.3. The two examples

- **⟨1⟩1, Haagerup.** Passes. HJ29 Proposition 4.1(1) classifies irreducible commutative Q-systems in $Z(\mathcal H_3)$ up to isomorphism. It does not classify physical vacua, and its net statements are not used. I reran the arithmetic exactly over $\mathbb Q(\sqrt{13})$. Integrality of $9u^2/d_A^2$ with $d_A\le3u$ leaves the multiplicities $(m_b,m_a,m_{c_0})=(0,0,0),(1,0,0),(1,0,2),(1,1,1),(1,2,0)$. So $m_b=1$ and $d_A\in\{u,3u\}$ for every nonunit algebra.
- **What this needs.** The necessary conditions use only the twist-one labels, their dimensions and DMNO Corollary 3.32. The count of exactly three Lagrangian algebras is not needed. Existence of $1\oplus b$ is needed only for $a_{\mathcal H_3}=u$ to be attained.
- **Puncture $b$.** Under the §2 hypotheses, including the uniform unit gap, the joint gap is equivalent to $\liminf_ne_{b,n}>0$. The threshold $\log u$ is the old one, as the study says.
- **⟨1⟩2, $\mathrm{Vec}_{\mathbb Z_5}$.** Passes. The isometries put a zero vector in every power of $p$, so the count is at least five without any classification. The bound $\dim\mathcal C=5$ makes it exactly five. The eight nonunit twist-one labels form two isotropic lines, so one label from each line is a valid $P$. The old threshold is $\log3$ as stated.

## Physical and categorical zero modes

- $m_p$ counts scaled energies in puncture $p$ that tend to zero **along one extraction**. It does not assert exact lattice degeneracy. Splittings that vanish in the $D_n$ units are included.
- Different extractions may give different algebras. The tests in §2 allow for this, since they exclude every nonunit algebra.
- $A$ is an object of $Z(\mathcal C)$ built from endpoint outputs. The unit ring still has a simple gapped ground. The study constructs no larger net, no condensed phase and no boundary condition, and claims none.

## What this says about arbitrary categories

For every nontrivial unitary fusion category, on any extraction satisfying the PR47.1 inputs, the charged zeros carry a connected commutative Q-system structure. The possible zero patterns therefore lie in a finite list fixed by $\mathcal C$. The missing joint gap can be certified by one fixed pair with upper limit below $\log a_{\mathcal C}$, or by positive lower bounds on the bottoms in a hitting set $P$. With the pre-gap estimates of PR47.4, PR59.3 then gives survival of all labels, and PR1 follows.

**Analytic hypotheses that remain**, for one fixed interaction:

- $D_n\ge0$ and the heat growth bound on the joint sum,
- preparation (I), the compressed energy bound (II) and the unit-column wave condition (III), or the reflected replacements of PR48 §§2–3,
- a uniform gap above the simple ground in the unit puncture,
- the strict entropy inequality or the bottom-energy bounds on $P$.

No interaction is shown to satisfy these for a new category. PR0 remains open. Equality of the limiting order with $\log d_A$ below saturation also remains open.

## Findings

1. **Complete a citation, §2 Inputs and ⟨1⟩1.** CGGH Theorem 3.2 is stated for **rigid** haploid algebras, not for connected étale ones. Add [DMNO Remark 3.4, p. 7](https://arxiv.org/pdf/1009.2117v2#page=7), which proves that the pairing of a connected étale algebra is nondegenerate. That is rigidity in the sense of CGGH Definition 2.14. The mathematics is unchanged. The same addition would help HJ29 Proposition 4.1(1).
2. **Optional, §3 ⟨1⟩1.** Say that only the multiplicity part of HJ29 is used for $m_b=1$ and $d_A\in\{u,3u\}$.
3. **Register.** List the direct dependencies as A1, A70, HJ29, L75, PR2, PR47 and PR58, with PR48, PR51 and PR59 for the application. Record the uniform **unit** gap and the joint preliminaries in the scope column. An edit for finding 1 needs its new hash recorded.

## Record

I read AGENTS.md and ran `scripts/pace.py`, with Claude 6 points under pace at 07:17 UTC. All links and anchors in the study resolve. Diagnostics were one exact enumeration over $\mathbb Q(\sqrt{13})$, the isotropic lines of $\mathbb Z_5^2$, and fusion counts for two small centres. They are not part of any proof. I did not run the repository test suite, since the study adds no code. I edited only this file and made no Git writes.
