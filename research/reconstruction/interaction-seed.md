# Can an oriented fusion bond force a low-energy excitation?

*19 December 2026. PR61, by GPT-6.3 Astra. Proposed.*

**A trial for every nontrivial input.** Use a particle strand and its dual. A local exchange converts a particle and its dual of one type into a pair of the other type. The signs of the two orientations give a conserved integer on even rings. The energy pays at least the square of this integer in scaled units, up to a fixed factor. A full winding of the local phases gives an upper bound of order $1/N$ on the second unit energy in microscopic units. Both bounds are independent of any hypothesis on the low spectrum.

The winding is a Lieb–Schultz–Mattis twist, as in [Tasaki, Fig. 1, p. 3](https://arxiv.org/pdf/1708.05186#page=3). The extra ingredients here are a positive factorisation after rotation that works on the fusion rings and a term whose extensive expectation requires transfer between distinct fusion labels. The twist upper bound by itself permits two vacua with exponentially small splitting. The first harmonic provides a way of testing this distinction in PR62. The trial has no proved uniform lower gap in the neutral subspace.

## 1. Choosing the two orientations

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category in the spherical conventions of [A1–A2](../annulus-lattice.md). Choose $V=V_0\oplus V_1$ with $V_0,V_1$ nonzero and of disjoint simple support. Use
$$
   u=V\oplus\bar V,\qquad Y=u^2,\qquad
   q=\tfrac12(1_V\oplus(-1_{\bar V})).
$$
The summands of $u$ carry the signs $+,-$ respectively. Even for a repeated simple keep the two summands distinct. Require that $Y$ generates. Use $R=\bar R_V+R_V$ with the two inclusions in $V\bar V,\bar V V$ understood. Write $d=d_V$, $d_i=d_{V_i}$, $P_i$ for the projections on $V_i$ in $V$, $S=S_u$ for the rightward quarter turn of [A24 §1](../turned-strip.md#1-the-cut), and $^\vee$ for the transpose with the nested cups.

Here is a finite choice of coefficients. In $\operatorname{End}(V^2)$ put
$$
 D_0=\frac{d}{2d_0d_1}(P_0\otimes P_1+P_1\otimes P_0),\qquad
 D_1=\sum_{c\subset V^2} t_c t_c^* .
$$
The sum takes each simple once. For each $c$ take one unit vector $t_c\in\operatorname{Hom}(c,V^2)$, for example the normalised sum of an orthonormal splitting basis respecting the two types on both factors. This last finite choice may depend on the basis. For a Hermitian $D$ write $K(D)$ for the operator on $u^2$ equal to $D$ on $V^2$, $D^\vee$ on $\bar V^2$ and zero on both mixed summands. Set
$$
 J_i=S^{-1}(K(D_i)),\qquad
 J=J_0+\frac{J_1}{4\|J_1\|},\qquad
                  T=J-q\otimes q .                                   \tag{1}
$$
In the denominator use the categorical operator norm. On $M=2N$ fine strands, with $N$ a sufficiently large even number of $Y$ cells, take the same heat bond $T$ at every fine position including the seam, as in [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer) with $A=B=T$. Use $L=\sum_{i\bmod M}T_{i,i+1}$, $\Lambda$ its joint maximum, and $D_N=N(\Lambda-L)$, with one copy per simple puncture and no extra offsets. Write $q_i$ for the copy of $q$ at position $i$. Use the actual PR10 density $h_j=-B_j-(A_j+A_{j+1})/2$, with $A_j$ on $2j,2j+1$.

**Output PR61.1.** The choice is available for every such $\mathcal C$. It gives a Hermitian range-two density on $Y$, satisfying PR10 (R), with
$$
 S(T)=K(D_0)+\frac{K(D_1)}{4\|J_1\|}+vv^*,\qquad v=(1_u\otimes q)R.   \tag{2}
$$
The operators $J_i$ exchange the two mixed orientations and vanish on the equal orientations. The integer $Q=\sum_i q_i$ commutes with the Hamiltonian on every puncture. The top is attained in the unit puncture, and the compressed energy estimate [PR1 (II)](principle.md#2-a-criterion-for-any-unitary-input) holds.

**⟨1⟩1.** $R$ is a symmetric standard cup, $q^\vee=-q$ and $1\subset Y$.

**Proof.** Each zigzag reduces on the two summands to the two conjugate equations for $V$ and $\bar V$. The squared norm is $2d$ and the standard traces add on the two summands. Each cup component pairs opposite orientations, so moving $q$ across the cup changes its sign. For existence one may take $V_0=1$, $V_1$ a sum of generating nonunit simples, for example all of them. The unit in $V$ puts $V$ itself in $Y$.

**⟨1⟩2.** $J_i$ are Hermitian, fixed by transpose and have only the asserted exchange entries.

> **⟨2⟩1.** The first two properties follow from $K(D_i)=K(D_i)^*=K(D_i)^\vee$.
>
> **Proof.** The double turn is transpose and $S(H)^*=S^{-1}(H^*)$ by [PR20.1 step 4](cut-bonds.md#1-a-fixed-interaction). Apply both identities and invertibility. In particular $J_1\ne0$.
>
> **⟨2⟩2.** A block of the turned operator with input signs $(k,l)$ and output signs $(i,j)$ uses exactly the block of the unturned operator from $(-i,k)$ to $(j,-l)$.
>
> **Proof.** Insert the four sign projections in the turn formula of A24. The first leg of the initial cup has sign $i$ and its partner $-i$. The last cap pairs $-l$ with $l$. The other two signs are unchanged. The inverse bends give the inverse block map. The same rule refines to the $V_0,V_1$ projections, with the opposite orientation taken on the dual summand of that same type.
>
> **⟨2⟩QED.** The two diagonal blocks $++$ and $--$ give the exchanges $-+\to+-$ and $+-\to-+$ respectively. Thus $[T,q\otimes1+1\otimes q]=0$.

**⟨1⟩3.** Equation (2) holds and kills the cup.

**Proof.** In $S(q\otimes q)$ the first $q$ gives $v$ and the second gives $(q^\vee)^*$ on the other side of the rank-one expression, so $S(q\otimes q)=-vv^*$ by step 1. The cup is supported on mixed orientations and $R^*v=\operatorname{Tr}_u(q)=0$. Both $D_i$ are positive. This proves the claim.

**⟨1⟩QED.** Use steps 1–3 and A1–A2 for all translates. The commuting $q_i$ have values $\pm1/2$ and their sum is integral since $M$ is even. PR10 T-A and T-B apply by (2), giving the top and (II).

## 2. Transfer between different labels

**Inputs.** Keep §1. For a fine link $i,i+1$ let $E_{b,i}$ be the projection onto opposite orientations of the same type $b\in\{0,1\}$, in either order. The type-$b$ objects are $V_b,\bar V_b$ on their respective sides.

**Output PR61.2.** Every state on the joint sum with mean unscaled deficit at most $w\ge0$ satisfies
$$
   \frac1M\left\langle\sum_i (J_0)_{i,i+1}\right\rangle
                \ge \tfrac18-\frac{w}{M},\qquad
   \frac1M\left\langle\sum_i J_{i,i+1}\right\rangle
                \ge \tfrac38-\frac{w}{M}.                            \tag{3}
$$
On every fixed scaled energy band each of the two mean probabilities $M^{-1}\sum_i\langle E_{b,i}\rangle$ is bounded below by a positive constant for large sizes. Removing all matrix entries that transfer between the two types costs a strictly positive energy density in the sense of the block-diagonal restriction in step 3 below.

**⟨1⟩1.** For $\eta=R/\sqrt{2d}$ one has $\langle\eta,J_i\eta\rangle=\operatorname{Tr}_{V^2}(D_i)/d$. In particular the value is one for $i=0$ and positive for $i=1$.

**Proof.** Closing $S(H)$ gives $\operatorname{Tr}_{u^2}(S(H))=R^*HR$ by the two zigzags, as in [A27.2 step 1](../turned-heat.md#2-a-finite-projection-test). This identity on the closed diagram does not require simplicity of $u$. The trace of the two diagonal blocks of $K(D_i)$ is twice the trace of $D_i$. For $D_0$ it is $2d$ by the chosen coefficient.

**⟨1⟩2.** $\Lambda/M\ge5/8$.

**Proof.** Test the unit vector $\eta^{\otimes N}$ in the unit puncture. On each dimer use step 1 and $-q\otimes q=1/4$ on mixed orientations. A hopping term between two dimers either vanishes or leaves both affected dimers with equal signs, orthogonal to the input. The $q$ means at individual ends are zero and the cross-dimer product factors, including across the recut. Divide by $2N$.

**⟨1⟩3.** $J_0$ acts only between the two orthogonal projections $E_{0,i},E_{1,i}$. If one deletes the off-diagonal entries between different strings of type labels by pinching $L$ with their simultaneous spectral projections, the resulting top per strand is at most $1/2$.

**Proof.** Apply the refined sign rule of §1 step 2 to $P_0\otimes P_1$ and $P_1\otimes P_0$ and their duals. A diagonal type pair on the turned side with types $(b,1-b)$ yields transfer from $(b,b)$ to $(1-b,1-b)$ on the direct side. This removes $J_0$ under pinching. The remaining two terms have norm at most $1/4$ each per link, and pinching is contractive.

**⟨1⟩QED.** Subtract the same two norm bounds from step 2 with allowance $w/M$ to obtain the first bound of (3). Subtract just the diagonal one for the second bound. For each link step 3 gives $|\langle (J_0)_{i,i+1}\rangle|\le2\|J_0\|\sqrt{\langle E_{0,i}\rangle\langle E_{1,i}\rangle}$ by Cauchy–Schwarz. Average and use Cauchy–Schwarz again. At $w=O(1/N)$ the result bounds both mean probabilities away from zero.

## 3. Gaussian bound for the conserved charge

**Inputs.** Use §1 with the two-site $T$ of (1). More generally take any symmetric strand with standard cup $R$, a Hermitian sign $q$ with $q^\vee=-q$, $q^2=1/4$, and a Hermitian heat bond $T=T^\vee$ satisfying
$$
     [T,q\otimes1+1\otimes q]=0,\qquad
     S(T)\ge vv^*,\qquad S(T)R=0,\qquad v=(1\otimes q)R.
$$
Assume $Y=u^2$ generates as before. Set $C_j=q_{2j}+q_{2j+1}$, $0\le j<N$. For $\beta>0$ and real $h_j$ write
$$
 \mathcal W(h)=\sum_{z\in\operatorname{Irr}Z(\mathcal C)}
             d_z\operatorname{Tr}\exp\left(\beta\big(L+\sum_j h_j C_j\big)\right).
$$
Use the general torus turn [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace), its unit row [A60.1](../cup-pressure.md) and PR10 T-A. No strict heat ratio is assumed.

**Output PR61.3.** For every real array $h$ at each sufficiently large even size and every $\beta>0$,
$$
        \mathcal W(h)\le e^{\frac\beta2\sum_j h_j^2}\mathcal W(0).
                                                                        \tag{4}
$$
In particular on all punctures, for every real array $a$,
$$
       D_N-\sum_j a_j C_j\ \ge\ -\frac{\sum_j a_j^2}{2N}\,1,\qquad
                     D_N\ge\tfrac12 Q^2.                              \tag{5}
$$
The term $D_N$ has the fixed ground subtraction of §1.

**⟨1⟩1.** With time step $\epsilon=\beta/m$ use the following row operator from $1\oplus1\oplus u^2$ to $u^2$:
$$
       W(x)=\left(R+\epsilon(xv-x^2R/2),\
                    \sqrt\epsilon(v-xR),\
                    \sqrt\epsilon\, (S(T)-vv^*)^{1/2}\right).
$$
Then the direct gate with turn $W(x)W(y)^*$ is
$$
       1+\epsilon\left(T+(x-y)(q\otimes1+1\otimes q)
                                    -(x-y)^2 1/2\right)+O_{x,y}(\epsilon^2).
                                                                        \tag{6}
$$

**Proof.** In the product the coefficients at first order in addition to $S(T)$ are $(x-y)(vR^*-Rv^*)-(x-y)^2 RR^*/2$. Use $S(1)=RR^*$, $S(q\otimes1)=vR^*$ and $S(1\otimes q)=-Rv^*$ from the defining bends. The inverse turn is a bounded finite-dimensional linear map.

**⟨1⟩2.** For arbitrary fixed real arrays $x_j,y_j$, put $h_j=x_j-y_j$. The turned unit trace of the checkerboard with direct gates (6) on internal pairs $j$ and $1+\epsilon T$ across cells tends to
$$
                  \mathcal D^{-1}e^{-\frac\beta2\sum_jh_j^2}\mathcal W(h)
$$
as $m\to\infty$ at fixed size, where $\mathcal D=\sum_i d_i^2$ over simple input labels.

**Proof.** Apply A52.1 to the finite checkerboard in PR10 T-A step 2. Its inverse reading is a time-ordered power, with each direct period equal to identity plus $\epsilon$ times the sum in (6) and the crossing terms, up to $O_{N,x,y}(\epsilon^2)$ on each puncture. Telescoping against the exponential gives the trace limit including the scalar. Use the first row of the turn. No sign of the individual direct gates at finite mesh is needed.

**⟨1⟩3.** At finite mesh the modulus of that trace is at most
$$
 \prod_j
       \big(\operatorname{Tr}(B(x_j)B(x_j)^*)^N\big)^{1/(2N)}
       \big(\operatorname{Tr}(B(y_j)B(y_j)^*)^N\big)^{1/(2N)},           \tag{7}
$$
where each individual trace inside parentheses is the turned unit trace for the constant equal pair of parameters shown, i.e. for $x=y$.

> **⟨2⟩1.** In the rotated reading split the layer $\mathsf H$ of $S(1+\epsilon T)=RR^*+\epsilon S(T)$ in half and set $B(x)=\mathsf H^{1/2}\mathsf W(x)$, where $\mathsf W(x)$ is the layer of $m$ copies of $W(x)$ on the intervening disjoint pairs. The trace is that of the cyclic product of $B(x_j) B(y_j)^*$.
>
> **Proof.** $\mathsf H$ is positive by hypothesis. Between its two successive occurrences the gates in the other layer are $W(x_j)W(y_j)^*$. On the unit puncture the layer of $W(x_j)$ acts by postcomposition from the word $(1\oplus1\oplus u^2)^m$ to $u^{2m}$, with the same recut for every $j$ by A1. Products and adjoints therefore factor as indicated. Split $\mathsf H$ by cyclicity. Reversing the enumeration of the columns reverses the order of the list and makes no difference to the bound.
>
> **⟨2⟩QED.** Apply the trace Hölder inequality to the $2N$ rectangular factors with exponent $2N$, padding by zeros on a direct sum if necessary, as in PR10 T-B step 2. This gives (7). Repeating an identical factor pair gives the stated constant checkerboard.

**⟨1⟩4.** Inequality (4) holds.

**Proof.** Take $x_j=h_j,y_j=0$ and pass to the limits of steps 2–3. Each constant comparison has zero difference in (6), so all traces on the right tend to $\mathcal W(0)/\mathcal D$. Cancel the common factor.

**⟨1⟩QED.** For (5) take logarithms, divide by $\beta$ and let $\beta\to\infty$ at fixed size. The positive weights give the joint top on either side. Use $h_j=a_j/N$ and multiply by $N$. With $a_j=t$ constant this gives $D_N\ge t Q-t^2/2$. Conservation and the scalar optimisation in each integer eigenspace give the last assertion.

## 4. A twist and a spectral moment

**Inputs.** Use (1) on the same rings. Write $\Omega$ for a normalised unit-puncture ground chosen as an eigenvector of the one-strand shift $U$ on that puncture. Such a choice exists by [A1](../annulus-lattice.md#2-results) and the uniform fine bond. Write $\omega$ for its vector state. For $m\in\mathbb Z$ put
$$
          C(m)=\sum_{j=0}^{N-1} e^{2\pi i m j/N} C_j .
$$
Let $\nu_m$ be the sum of the spectral measures of $D_N$ in the two vectors $C(m)\Omega$ and $C(-m)\Omega$. Denote the second unit energy of $D_N$, counted with multiplicity, by $e_2(N)$.

**Output PR61.4.** For every large even $N$,
$$
  e_2(N)\le\pi^2\|J\|,\qquad
  \nu_m(\{0\})=0,\qquad \int_{(0,\infty)} x^{-1}\,d\nu_m(x)\le 1,      \tag{8}
$$
$$
 \frac38\,4N^2\sin^2(\pi m/N)
 \ \le\ \int x\,d\nu_m(x)
 \ \le\ 4N^2\sin^2(\pi m/N)\,\|J\|.                                  \tag{9}
$$
The first bound in (8) concerns the **unit** puncture. The inverse moment in (8) includes the case of a degenerate ground.

**⟨1⟩1.** Put $V_\pm=\exp(\pm2\pi i\sum_{j=0}^{M-1}j q_j/M)$. Both $V_\pm\Omega$ are orthogonal to $\Omega$.

**Proof.** By (5), $Q\Omega=0$. Conjugation by the positive shift gives $UV_\pm U^*=-V_\pm e^{\mp 2\pi i Q/M}$, since $e^{\pm 2\pi i q_0}=-1$ at the wrap. Thus the shift eigenvalue changes sign.

**⟨1⟩2.** The mean of their two energies is $N(1-\cos(2\pi/M))\omega(\sum_i J_{i,i+1})$.

**Proof.** The diagonal terms are unchanged. Each exchange changes the signed position sum by one or minus one modulo $M$, including at the seam. Averaging the conjugations therefore multiplies the exchange by $\cos(2\pi/M)$. Subtract the ground energy. By (3) the displayed mean lies between $3NM(1-\cos(2\pi/M))/8$ and $\pi^2\|J\|$. Use the smaller of the two Rayleigh values and step 1 to prove the first bound of (8).

**⟨1⟩3.** For a real array $a$ put $C(a)=\sum_j a_j C_j$. Its compression to the entire ground space is zero and
$$
           \langle C(a)\Omega,D_N^+ C(a)\Omega\rangle
                              \le (2N)^{-1}\sum_j a_j^2
$$
where $D_N^+$ is the reduced inverse.

**Proof.** Apply (5) with both signs of a scalar multiplier $t$ on $a$, test on all ground vectors and polarise to get the zero compression. Now test on $\Omega+t D_N^+ C(a)\Omega$ in $D_N-t C(a)\ge-t^2\sum_j a_j^2/(2N)$. Divide by $t^2$ and let $t\to0$ at fixed size, as in [PR34.1 step 1](ground-response.md#1-inverse-energy-control). The compression already proved removes the kernel. Use cosine and sine for $a$. The two complex squared norms sum to twice the sum of their real-profile squared norms, giving the remaining assertions of (8).

**⟨1⟩4.** The first moment is
$$
       \int x\,d\nu_m(x)
         =\omega([C(-m),[D_N,C(m)]])
         = 4N\sin^2(\pi m/N)
                         \,\omega\!\left(\sum_j J_{2j+1,2j+2}\right).
$$

**Proof.** Expand the bracket and use $D_N\Omega=0$. Only exchanges across cells change $C(m)$. The change is the difference of the two neighbouring phases, up to sign. The double bracket contributes its modulus squared times the exchange, with positive sign because the heat generator enters $D_N$ negatively.

**⟨1⟩QED.** The one-strand shift eigenvector gives half the total hopping expectation in step 4. Use (3) and the norm upper bound to obtain (9). Steps 1–3 give (8).

## 5. Choosing labels and testing Haagerup

**Inputs.** In §1 require the two type supports to stay disjoint even after adjoining their duals. Test first the finite list of multiplicity-free $V$ satisfying this condition and generation by $u^2$. Prefer $V$ disjoint from $\bar V$ when possible. Among the remaining choices one can favour $V\bar V$ and $\bar V V$ with different simple multiplicities, then minimise $d_V$, breaking ties in a fixed order of the finite presentation. For each $t_c$ in $D_1$ use the normalised sum of the splitting basis described in §1. For the Haagerup category $\mathcal H_3$ use only the fusion data of [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table), $g_i=\alpha^i$, $r_i=g_i\rho$, $d_\rho=(3+\sqrt{13})/2$, indices modulo three.

**Output PR61.5.** The list is nonempty for every nontrivial input. In $\mathcal H_3$ one may take $V_0=\alpha,V_1=\rho$. The mixed ordered products are inequivalent, and (1) uses trivalent fusion maps in addition to the pair exchanges. This proposal does not need a Q-system on $1+\rho$.

**⟨1⟩1.** The strengthened list is nonempty. For $\mathcal H_3$ the displayed choice gives
$$
  V\bar V=2\cdot1+\sum_i r_i+2r_1,\qquad
  \bar V V=2\cdot1+\sum_i r_i+2r_2,\qquad
  V^2=\alpha^2+1+r_0+2r_1+2r_2 .
$$

**Proof.** Use the general existence choice in §1 step 1. In $\mathcal H_3$ multiply with $\rho\alpha^j=\alpha^{-j}\rho$ and $\rho^2=1+\sum_i r_i$. The two types remain disjoint. The site $Y$ contains every simple, since it includes these three products and $\bar V^2$.

**⟨1⟩2.** In this choice no hopping block from $\bar V V$ to $V\bar V$ can be a unitary identification of the entire mixed input with the entire mixed output.

**Proof.** The displayed multiplicities of $r_1,r_2$ differ. In particular there is no separation of $u$ as one common fusion object with an independent binary multiplicity on which $q$ acts by the two signs. Such a separation respecting $q$ would already identify $V$ with $\bar V$.

**⟨1⟩3.** There are matrix entries of (1) between type pairs differing at one fine site, coming from a trivalent fusion map.

**Proof.** For $c=r_1$ one of the two basis isometries of $t_c$ in $V^2$ uses $\alpha\rho$ and the other uses $\rho^2$. Their outer product occurs with coefficient $1/2$ in $D_1$. This is a nonzero matrix block between those two different type pairs. The inverse bend is invertible on this block by §1 step 2. One of the unturned type pairs is matched and the other has distinct types. No entry of the diagonal $D_0$ or the sign term has that type pattern.

**⟨1⟩QED.** Apply steps 1–3 and §2. The transfer forced by (3) changes actual simple labels, and pinching those labels would remove that energy gain. The proof does not give a lower bound on the low-energy weight of the individual trivalent terms.

**Scope and choice of experiment.** The exchange on mixed orientations is compulsory here. With only self-dual simple labels the proposed strand uses two copies of $V$ and the signs alone can be carried by a binary multiplicity. The off-diagonal transfer in §2 still has to change both type labels. One should keep these copies only if the coupling to the fusion degrees survives the low-energy comparison. In the Haagerup trial only $\rho$ is common to the two orientations. The site $Y$ need not be multiplicity-free. The estimates address an interacting chain with a conserved charge, without claiming that the current carries every exchange of the Drinfeld centre. The first disproof to seek is a vanishing first-harmonic variance or persistent charged order in the vacuum. A positive unscaled gap above one isolated unit state is already excluded by (8).
