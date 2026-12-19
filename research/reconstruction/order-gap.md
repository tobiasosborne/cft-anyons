# Can the order of two windows exclude a charged zero?

*19 December 2026. PR58, proposed.*

Two separated endpoints can prepare the same charged zero-energy vector. Their product in the neutral ring then has vacuum expectation one. The conditional expectation onto the separate word algebras deletes that product. This yields a strict gap test at one fixed pair of windows. The bound can also retain the categorical dimensions and multiplicities of the charged zeros.

## 1. One fixed pair of windows

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category and $\mathcal Z=Z(\mathcal C)$, with the rings, common subtraction $D_n\ge0$, word dynamics and chosen unit ground $\Omega_n$ of [PR1 §1](principle.md#1-the-underlying-data). Assume a uniform positive gap above the simple ground in the unit puncture. Suppose every sequence of sizes has a further extraction meeting the hypotheses of [PR47.1](neutral-pair.md#1-comparing-the-unit-vacuum-with-a-charged-zero), including ordered heat, joint preparation and the stress actions. [PR47.4](neutral-pair.md#4-a-criterion-beyond-reflected-bonds) supplies such extractions from the pre-gap estimates there, including (I), (II) and (III). The sufficient direction only needs the consequences of PR47.1 for nonunit zero vectors, so those consequences may also be supplied directly.

Fix **one** pair of nonempty open arcs $I_1,I_2$ with disjoint closures and two complementary gaps of positive length. At each size use the corresponding four segments, rounded to whole cells, satisfying (F) from [PR51.1](charged-order.md#1-two-windows-and-the-charge-between-them) eventually. Let $N_n$ be the join of the two window word algebras on the unit ring and let $M_n$ be the commutant of the two gap algebras there. Use the categorical trace preserving expectation $E_n:M_n\to N_n$ of PR51.1 (3). Write $\omega_n$ for the unit vector state and $f_n(I)=S_{M_n}(\omega_n\|\omega_n\circ E_n)$, with natural logarithms. Fix the arcs before taking the size limit.

**Output PR58.1.** If the joint gap fails, some sequence of sizes has a further extraction on which $\liminf_n f_n(I)\ge\log 2$. The conclusion holds on any such extraction with a nonunit limiting zero for **every** fixed pair of separated windows, each pair tested in the size limit. Consequently a single pair satisfying
$$
                         \limsup_n f_n(I)<\log 2                       \tag{1}
$$
certifies a uniform joint gap above the unit ground. The proof uses only the finite expectation formula of PR51 and its charge deletion identity, and is independent of its shrinking-window converse or the stronger bound in §2.

**⟨1⟩1.** On an extraction with a unit zero vector $\xi\in H_p$ for a nonunit simple $p$, there are endpoint contractions $B_{r,n}:K_{1,n}\to K_{p,n}$ with supports inside $I_r$, $r=1,2$, implementing the same isometry $U:H_1\to H_p$ with $U\Omega=\xi$.

> **⟨2⟩1.** Choose bounded finite coupons $t_{r,n}:Fp X_{r,n}\to X_{r,n}$ implementing the endpoint in each window and the entire family with its conjugate.
>
> **Proof.** Apply PR47.1 using the joint preparation and stress inputs. Use an inner subarc of each $I_r$ and the simultaneous replacements of PR2 V4 step 5 inside the given window. Use a single proper chart with both supports compactly contained and its cut in an intervening gap. In the following formulas extend coupons to the window word $X_{r,n}$ as in [A54.2 step 4](../arc-fields.md#2-a-local-coupon-and-its-conjugate).
>
> **⟨2⟩2.** Set $P_{r,n}=t_{r,n}^\sharp t_{r,n}^{\sharp *}\in\operatorname{End}(X_{r,n})$ and $c_{r,n}=\max(1,P_{r,n})^{-1/2}$. Replacing $t_{r,n}$ by $t_{r,n}(1_{Fp}\otimes c_{r,n})$ preserves its limiting unit column and yields a finite contraction on that column.
>
> **Proof.** The joint action of $P_{r,n}$ is the family of first squares by [A70.1 (1)](../charged-spectators.md#1-the-finite-family). These converge strongly on all physical inputs to identities by PR47.1 and full-output convergence with adjoints. Uniform polynomial approximation on a fixed bounded spectrum gives the same strong limit for $c_{r,n}$. The conjugate coupon after replacement is $c_{r,n}t_{r,n}^\sharp$ by A54.2. Its square is $c_{r,n}P_{r,n}c_{r,n}\le1$, so A70.1 bounds the finite first squares by one. The change to the original endpoint on the unit input is right multiplication by the unit action of $c_{r,n}$, which tends strongly to the identity there.
>
> **⟨2⟩QED.** The clipped column converges in the full output norm by ⟨2⟩1–2 and the uniform coupon bounds. The clipped family and its conjugate still converge on physical inputs with adjoints: on every incoming sector the changes are multiplication by the word action of $c_{r,n}$ on the input or output, as in A70.1. Use the same common cut for the two windows.

**⟨1⟩2.** For these windows $\liminf_n f_n(I)\ge\log2$ on the extraction.

**Proof.** First take a subsequence realising the lower limit of $f_n(I)$ and retain the ordered energies and spaces. Apply step 1 on a further extraction there. The product $x_n=B_{1,n}^*B_{2,n}$ is a contraction in $M_n$ by exterior intertwining. [PR51.4](charged-order.md#3-the-charges-carried-by-an-operation) gives $E_n(x_n)=0$ for the nonunit $p$. Step 1 gives $\omega_n(x_n)=\langle B_{1,n}\Omega_n,B_{2,n}\Omega_n\rangle\to1$. Use the effect $(1+\operatorname{Re}x_n)/2$ on $M_n$. Its probabilities in $\omega_n$ and $\omega_n\circ E_n$ tend to one and $1/2$, respectively. Monotonicity of relative entropy under this binary measurement, as in PR51.2 step 2, gives the lower bound. This uses no charge expectation from the thermal state.

**⟨1⟩QED.** If the joint gap fails, a sequence of second energies tends to zero, with the second eigenvalue counted with multiplicity. The uniform unit gap and the finite label set give a nonunit $p$ with lowest energies tending to zero on a further sequence. Ordered extraction gives $\xi$ as in step 1. Steps 1–2 contradict (1) at the chosen fixed geometry. For any other fixed pair the same argument applies, with support-dependent representatives. The proof takes size first and does not give a rate for windows shrinking with $n$.

## 2. The weighted count of zero vectors

**Inputs.** Use §1 on a common extraction, with $H_p$ and $D_p$ the ordered physical spaces and energies. Write $m_p=\dim\ker D_p$, so $m_1=1$. The positive-time heat bound makes every $m_p$ finite. Retain the finite notation of PR51.1 and the [PR6 G1](puncture.md#1-cutting-the-commutant-at-two-gaps) common cut. Write $d_p=d_{Fp}$ and let $\omega_{\bar p}$ be the twist phase in G1 (2).

**Output PR58.2.** On the extraction and for each fixed separated pair,
$$
                         \liminf_n f_n(I)\ \ge\ \log\left(\sum_p d_p m_p\right).  \tag{2}
$$
A nonunit zero label has twist one, and its dual zero space has the same dimension. In particular let
$$
             L_{\mathcal C}=
               \min_{p\ne1:\ \theta_p=1}
                           \big(1+(1+\mathbf1_{p\not\simeq\bar p})d_p\big).        \tag{3}
$$
The test $\limsup_n f_n(I)<\log L_{\mathcal C}$ suffices for the joint gap under §1. One may use the weaker threshold $\log(1+\min_{p\ne1}d_p)$ without twist and dual data. The set in (3) is nonempty for the centre of a nontrivial $\mathcal C$ by [L3.1](../tube-paths.md#2-results) at seam and word equal to the unit, and [A1](../annulus-lattice.md) at the empty word.

**⟨1⟩1.** At finite size, take any two pairs of coupons on the two windows, with labels $p,q$. Write $x_p=B_p(t_p)^*B_p(u_p)$ and $x_q=B_q(t_q)^*B_q(u_q)$ with $t$ on the left window and $u$ on the right. Then
$$
 E_n(x_p^*x_q)=
  \begin{cases}
     0,&p\ne q,\\[2pt]
     d_p^{-1}(t_p t_q^*)\otimes\operatorname{ptr}_{Fp}^{L}(u_p^*u_q),&p=q.
  \end{cases}                                                       \tag{4}
$$
In the second line $p=q$ refers to the labels, and the two pairs of coupons can differ. The tensor is the element of the separate word algebras of the windows.

> **⟨2⟩1.** Write $X,Y$ for the two window words, $a$ for a simple in the first gap, $L_p=e_X^p t_p^*:X\to X Fp$ and $R_p=u_p:Fp Y\to Y$. On the block $a$ of [PR51.3(b) step 2](charged-order.md#2-what-is-fixed-before-any-dynamics-is-chosen), the product $x_p$ acts by
> $$
>   y^p_a=\omega_{\bar p}(1_{Xa}\otimes R_p)(1_X\otimes e_a^p\otimes1_Y)
>                                     (L_p\otimes1_{aY}) .
> $$
>
> **Proof.** Expand the half-braiding $e^p_{X a}$ in G1 (2).
>
> **⟨2⟩2.** For $m=m_1\otimes m_2$ in $N_n$, put $Q=\operatorname{ptr}_{Y}^{R}(R_p^*R_q(1_{Fq}\otimes m_2)):Fq\to Fp$. Then
> $$
> \tau_{M_n}(x_p^*x_qm)=\overline{\omega_{\bar p}}\omega_{\bar q}
> \operatorname{Tr}_X\left(L_p^*\left(1_X\otimes
>     \sum_a d_a\operatorname{ptr}_a^R((e_a^p)^*(1_a\otimes Q)e_a^q)\right)L_qm_1\right).
> $$
>
> **Proof.** Multiply the block expressions of ⟨2⟩1 and use the categorical trace formula PR51.3(b) (5). Trace first over the rightmost word $Y$ by A1 (P). The $X$ and $a$ legs then give the displayed trace over $a$ and over $X$.
>
> **⟨2⟩QED.** The sum over $a$ equals zero for $p\ne q$ by [L6 (E)](../tube-product.md#1-setting), and equals $\mathcal D\operatorname{Tr}_{Fp}(Q)1_{Fp}/d_p$ for equal labels. In that case the phases cancel, $L_p^*L_q=t_p t_q^*$ and $\operatorname{Tr}_{Fp}(Q)=\operatorname{Tr}_Y(\operatorname{ptr}^L_{Fp}(u_p^*u_q)m_2)$ by A1 (P). The trace on $M_n$ restricts to $\mathcal D$ times the product of the two categorical traces on $N_n$ by PR51.1 step 3. Compare trace pairings against all $m$ and use faithfulness. This proves (4).

**⟨1⟩2.** For a unit vector $\xi\in\ker D_p$ let $T$ add $p$ with $T_1=U$ from PR47.1, and let $S$ be its conjugate. Then $S_1^*S_1=1$, and $S_1\Omega\in\ker D_{\bar p}$.

> **⟨2⟩1.** For $v=R_p/\sqrt{d_p}:1\to\bar p p$ and $w=\bar R_p/\sqrt{d_p}:1\to p\bar p$, the vacuum channels obey
> $$
>                K(v) S_p U=1_{H_1}/\sqrt{d_p},\qquad
>                K(w) T_{\bar p} S_1=S_1^*S_1/\sqrt{d_p} .             \tag{5}
> $$
>
> **Proof.** Use the rotated adjoint in A70.1 (1) for the corresponding product with output $1$. The standard dual conventions make each rotated unit vertex the identity by the conjugate equations. On the first product its adjoint formula gives $U^*U=1$, and on the second it gives $S_1^*S_1$.
>
> **⟨2⟩2.** The two right sides of (5) differ only by a unit-modulus phase. Positivity gives $S_1^*S_1=1$.
>
> **Proof.** Implement $T$ in either of two separated supports; its conjugate $S$ is the same family in the common chart by V4 step 5. Place $T$ on the left and $S$ on the right. In A70.3 (3), take $T$ to add $p$, $S$ to add $\bar p$ and the input to be the unit, obtaining $S_p U=K(c_{\bar p,p})T_{\bar p} S_1$. Precompose the channel by $v$. The line $\operatorname{Hom}(1,p\bar p)$ is one-dimensional and $c_{\bar p,p}v=\lambda w$ with $|\lambda|=1$. By contravariance the first channel equals $\lambda$ times the second. Since both are positive and the first is nonzero, $\lambda=1$ and the square is the identity.
>
> **⟨2⟩3.** For small time translates within a slightly larger common chart, the two entire families are unchanged.
>
> **Proof.** The translated unit column applied to $\Omega$ is $e^{itD_p}\xi$, equal to $\xi$ since $\xi\in\ker D_p$. The actual translates and their conjugates are implemented there by PR2 V3–V4. V4 step 5 substep 3 identifies the simultaneous tuple and its conjugate by the unit vacuum output.
>
> **⟨2⟩QED.** The isometry of $S_1$ follows from ⟨2⟩2. Its vacuum output is time invariant by ⟨2⟩3 and the vacuum invariance, hence belongs to $\ker D_{\bar p}$ by Stone's theorem. For the twist apply [A57.1](../endpoint-exchange.md) to the same $T$ endpoints in two separated supports. Their product on the unit space is $U^*U$ and the reversed conjugate product is $S_1^*S_1$, both the identity. The intervening phase $\omega_{\bar p}$ is therefore one. This is equivalent to trivial twist of $p$ by the ribbon dual identity. The map $\xi\mapsto S_1\Omega$ is conjugate-linear by the construction of $U$ and the conjugate coupon. Its square is the identity by A54.2 and the uniqueness in V4, so it is an antiunitary between the zero spaces.

**⟨1⟩3.** There are contractions $x_{i,n}$ in $M_n$, indexed by orthonormal bases $\xi_i$ of all nonunit zero spaces with label $p_i$, such that $x_{i,n}\Omega_n-\Omega_n\to0$, $E_n(x_{i,n})=0$, and
$$
                   \omega_n(E_n(x_{i,n}^*x_{j,n}))
                                 \longrightarrow\frac{\delta_{ij}}{d_{p_i}} .  \tag{6}
$$

**Proof.** First select a subsequence realising the lower limit of $f_n(I)$, which preserves the limiting ordered energies. Apply §1 to the finitely many $\xi_i$ on common representatives in both windows and let $x_{i,n}$ be the resulting pair product. For fixed label, the isometries $U_i$ for distinct basis vectors have $U_i^*U_j=0$: polarise the construction $b\Omega\mapsto\pi_p(b)\xi_i$ of PR47.1 step 2, using its equality of states for every unit vector in $\ker D_p$. This gives $U_i^*U_j=\delta_{ij}1$ including the diagonal. In (4) the right factor then tends strongly on physical unit inputs to $\delta_{ij}1$ by A70.1 and full output convergence. For $i=j$ the left factor tends strongly to $1$ by the conjugate square in A70.1 and step 2. For $i\ne j$ it remains uniformly bounded, which suffices since the right factor tends to zero. This proves (6). The first two assertions use §1 steps 1–2 with adjoint convergence. (4) with one coupon pair equal to the unit also gives the zero expectation.

**⟨1⟩QED.** Put $L=1+\sum_i d_{p_i}$ and $Y_n=1+\sum_i d_{p_i}x_{i,n}$. Step 3 gives $\|Y_n\|\le L$ and $Y_n\Omega_n-L\Omega_n\to0$. The effect $Y_n^*Y_n/L^2$ therefore has $\omega_n$ probability tending to one. Its $\omega_n\circ E_n$ probability tends to $L^{-2}(1+\sum_i d_{p_i})=L^{-1}$ by (6) and the zero means. Binary relative entropy gives (2). Step 2 gives the lower bound $L\ge L_{\mathcal C}$ if a nonunit zero occurs. Use the same bad sequence as in PR58.1 to prove sufficiency of the strict threshold. The test only uses the dimensions, duals and twists of the finite category data.

## 3. Use in the reconstruction criterion

**Inputs.** Use §1 either with the general pre-gap estimates of PR47.4, or by the unit purity (U), unit window or half-turn test and vacuum wave of [PR48 §§2–3](neutral-tests.md#2-a-criterion-in-the-reflection-setting) under its finite reflection hypotheses. Assume the joint heat growth of PR1 §2 for the necessity direction. Use the shrinking-window implication [PR51.5](charged-order.md#4-tests-1-and-2-remove-charged-order) on their stated hypotheses.

**Output PR58.3.** Under these preliminaries the joint gap is equivalent to finding a single fixed pair of windows with $\limsup_n f_n(I)<\log2$, or with the threshold of PR58.2. Either test can replace the missing gap estimate. To recover PR1 one still needs uniformly bounded lowest energy for simple generators, or any separate test implying it.

**⟨1⟩1.** A passing pair implies the joint gap, and the joint gap implies that some fixed pair passes the strict test.

**Proof.** The pre-gap hypotheses are verified in PR47.4 in general and PR48.2 steps 1–2 under reflection. The sufficient implication is PR58.1 or PR58.2. For the necessary implication, the joint gap, the joint heat growth and preparation imply the uniform small-window bound of PR51.5. Choose a separation strictly less than half a turn and fix two such windows small enough for its bound to be strictly below $\log2$. These are positive angular lengths held fixed during the size limit. Since $L_{\mathcal C}\ge2$, the same pair meets the other threshold.

**⟨1⟩QED.** With this joint gap, PR2 V5 gives the full physical charge list once a generator set has uniformly bounded lowest energies. For a neutral-ring test of that remaining input, one may impose $\liminf_n R^{\mathrm{loc}}_{p,n}(\tau)>0$ at one fixed short $\tau$ for each simple generator in a fixed list. By PR48.1 and (5) of PR47.3, the exact response vanishes uniformly if that label's lowest energy diverges, since the multiplier above $E$ has norm at most $2/(\tau E)$. Conversely PR1 implies these positive lower limits at sufficiently small fixed $\tau$ by PR47.3 (8). This generator test is separate from the order gap.

**Controls.** The order loss sees the vacuum only. In [PR15](coexistence.md) its asymptotic small-window value is identical to that of the original Fibonacci ground by PR51.7–8. The hidden finite-energy component violates joint preparation and the unit shrinking-window comparison, while the strict order test can pass. In the unequal-speed layers of [PR14](families.md), the joint gap, heat bound and local preparation imply the small-window loss by PR51.5. A fixed sufficiently small pair passes, while the second-harmonic vacuum response detects the failure of one speed in PR14 §1 step 4.

## 4. A finite list of weighted counts

**Inputs.** Use §2 on an extraction from a translation-invariant ring with a simple unit ground. Choose the fixed windows centred one half turn apart and small enough for a quarter turn to place both closures in the two gaps with positive clearance. Use the pure-vector certainty relation and cut monotonicity of PR51.1 and PR51.3(b).

**Output PR58.4.** For these windows $f_n(I)\le\log\mathcal D$ for all large sizes, including sizes indivisible by four. In particular $\sum_p d_p m_p\le\mathcal D$, so the weighted zero count in (2) has a finite list of possible values for each input category. If $\sum_p d_p m_p=\mathcal D$, then $f_n(I)\to\log\mathcal D$ along this extraction at each such fixed pair. For the Fibonacci centre this saturation holds whenever a nonunit zero occurs.

**⟨1⟩1.** Translation and monotonicity give $f_n(I)\le f'_n(J)$ for the complementary gaps $J=(J_1,J_2)$.

**Proof.** Shift the two window segments by the nearest integer to a quarter turn. Their translates lie strictly inside the two respective gaps for all large sizes by the fixed clearance. The ground line is shift invariant, so the shifted order equals $f_n(I)$ by A2 and the trace formula of PR51.1. Enlarge the shifted windows to the two gaps and apply PR51.3(b). The order for those gaps is $f'_n(J)$ by complementary recutting and the two trace formulas in PR51.1. The generating site and positive angular lengths ensure (F) here.

**⟨1⟩2.** On this extraction the integers $m_p$ have $\sum_p d_p m_p\le\mathcal D$, and equality implies the stated limit.

**Proof.** In the vector state $f_n(I)+f'_n(J)=2\log\mathcal D$. Step 1 gives the upper bound by $\log\mathcal D$. Use (2) for the other bound. Each $m_p$ is now an integer in $[0,\mathcal D/d_p]$.

**⟨1⟩QED.** The two assertions follow from step 2. In the Fibonacci centre the twists in [L3 §4](../tube-paths.md#4-fibonacci-and-the-scripts) leave just the nonunit twist-one label $(\tau,\tau)$ with dimension $\varphi^2$, besides the unit. By §2 any nonunit zero then contributes at least $\varphi^2$ to the weighted count, and $1+\varphi^2=\mathcal D$. Apply step 2.

**Open.** Formula (2) is a lower bound. An equality below saturation for windows shrinking after size would need an upper bound on the loss from arbitrary uniformly bounded operators in the two-gap commutant. The proof uses finitely many implementing pairs.
