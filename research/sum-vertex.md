# Can one integrable vertex mix the entire sum of simples?

*18 December 2026. A101, by GPT-6.3 Astra. [Independent review and correction](reviews/sum-vertex.md). [Check of the correction](reviews/vertex-sign.md).*

**Answer for Haagerup.** Yes. Use the central odd vertex of a subfactor graph as the half cell. Its square with its dual is exactly the six-label sum. One square of four elementary crossings gives a regular spectral vertex. Its logarithmic derivative contains every allowed trivalent transition. This is still a Temperley–Lieb model on the finer strands. The extra categorical input determines how those strands are joined and how to read their observables.

## 1. Finding the half cell

**Inputs.** Use the Haagerup category $\mathcal H_3$ of [Grossman and Snyder, Definition 3.19 and Lemma 3.21, pp. 23–24, including Figure 1](https://arxiv.org/pdf/1102.2631#page=23). Use their $\mathcal H_1$ to $\mathcal H_3$ subfactor $N\subset P$ and its unitary bimodule 2-category with standard duals as in [G5 §1](alternating.md). Use the fusion rules of [HJ10 §2](haagerup-overlap.md), also [Grossman and Snyder, Lemma 3.23, p. 24](https://arxiv.org/pdf/1102.2631#page=24). Write $g_i=\alpha^i$, $r_i=g_i\rho$ with indices modulo three and $d=d_\rho=(3+\sqrt{13})/2$. Thus $g_i r_j=r_{i+j}$, $r_i g_j=r_{i-j}$ and $r_i r_j=g_{i-j}+\sum_k r_k$.

**Output A101.1.** There is a simple $P$ to $N$ bimodule $u$ with
$$
 Y=u\bar u\simeq\bigoplus_{i=0}^2(g_i\oplus r_i),\qquad
 \delta=d_u=\sqrt{D},\qquad D=3(1+d).
$$

**⟨1⟩1.** On the dual principal graph the even labels are $P$ to $P$ bimodules acting on the left of the odd $P$ to $N$ bimodules. There are three corner objects $n_j$ and one further odd object $u$. Each $r_i n_0$ contains $u$ and two distinct corners, each once.

**Proof.** In Lemma 3.21 take $n_0=\bar\iota$, $n_j=\beta^j\bar\iota$ and $u=\zeta$. Edges count summands of the even label times $\bar\iota$. The three noninvertibles lie on the sides of the triangle and each has one further edge to $\zeta$.

**⟨1⟩2.** Every $g_j$ fixes $u$, and $r_i n_j$ contains $u$ once for every $i,j$.

**Proof.** The invertibles permute the corners transitively and fix the remaining odd simple. Apply step 1 to $(r_i g_j)n_0$.

**⟨1⟩3.** Every $r_i u$ contains each corner once and $u$ once.

**Proof.** Reciprocity with the self-dual $r_i$ gives the corner multiplicities from step 2. If the corners have dimension $b$, step 1 gives $d_u=(d-2)b$. The remaining dimension in $r_i u$ is $(d(d-2)-3)b=(d-2)b$ since $d^2=1+3d$.

**⟨1⟩4. QED.** The multiplicity of $a$ in $u\bar u$ is $\dim\mathrm{Hom}(au,u)$ by duality. Steps 2 and 3 give one for every simple $a$. Taking dimensions gives the formula.

## 2. A single square

**Inputs.** More generally choose a simple $u$ in the setting of [G5 §§1–2](alternating.md) such that $u\bar u$ is the desired sum $Y$, with a unitary identification. Equivalently test $\dim\mathrm{Hom}(au,u)$ for each simple $a$ against the desired multiplicity. Suppose $\delta=d_u>2$ and set $2\cosh\lambda=\delta$ with $\lambda>0$. Write $U_i$ for the elementary cups on consecutive fine positions $i,i+1$ of the alternating word beginning with $u$. Define
$$
 f(t)=\frac{\sinh t}{\sinh(\lambda-t)},\qquad X_i(t)=1+f(t)U_i,\qquad
 W_s(t)=X_2(t+s)X_1(t)X_3(t)X_2(t-s)\in\mathrm{End}(Y^2).
$$
Use complex $s$ regular for $f(\pm s)$ and interpret spectral identities meromorphically. The subscript on $W$ denotes a fixed staggering. Use superscripts $12,23$ for positions on three cells.

**Output A101.2.** $W_s(0)=1$, $W_s(t)^{-1}=W_s(-t)$ and
$$
 W_s^{12}(t)W_s^{23}(t+v)W_s^{12}(v)
 =W_s^{23}(v)W_s^{12}(t+v)W_s^{23}(t).
$$
Also $W_s(t)^*=W_{-\bar s}(\bar t)$. For imaginary $s$ this gives unitary vertices at imaginary $t$ and positive definite vertices at real $|t|<\lambda$. At $s=0$, $0\le t<\lambda$ the closed height weights in the fine path basis are nonnegative.

**⟨1⟩1.** Each $X_i$ has inversion and the adjacent $X_i,X_{i+1}$ have the same spectral braid relation as above.

**Proof.** By G5 the cup has eigenvalues in $\{0,\delta\}$. On its range $X_i$ acts by $q(t)=\sinh(\lambda+t)/\sinh(\lambda-t)$, giving inversion. Expand the braid difference using $U_iU_{i+1}U_i=U_i$ and its reverse. The coefficient of $U_i-U_{i+1}$ is
$$
 f(t)+f(v)+\delta f(t)f(v)-(1-f(t)f(v))f(t+v)=0
$$
by the hyperbolic addition formulas. All other terms cancel.

**⟨1⟩2.** Assign numbers to ordered tokens. For any target permutation, successive adjacent swaps correcting inversions relative to the target give the same operator when a swap at $i$ of numbers $a,b$ applies $X_i(a-b)$.

> **⟨2⟩1.** Two different first choices admit continuations to a common order with equal operators.
>
> **Proof.** Disjoint choices commute. Overlapping choices imply the three tokens are in reverse target order. Reverse them by the two length-three words. Their parameters are consecutive differences and their sum, so step 1 applies.
>
> **⟨2⟩2. QED.** Induct on the inversion count, zero giving the identity. After either first choice the remaining count is smaller, so its completion may be replaced by the one through the common order of substep 1, followed by any common completion.

**⟨1⟩3.** The claimed cell braid relation holds.

**Proof.** Give a cell of number $a$ two tokens $(a+s/2,a-s/2)$. Swapping adjacent cells $a,b$ while keeping internal orders uses fine positions $2,3,1,2$ in time order, hence $W_s(a-b)$. Reverse three cells with numbers $t+v,t,0$ in the two possible length-three ways. Each fine swap corrects one inversion. Apply step 2. Numbers guide the operator parameters only. The alternating physical objects stay in their positions.

**⟨1⟩4.** Regularity, inversion and the adjoint formula hold.

**Proof.** Cancel opposite arguments by step 1, using commutation at positions 1 and 3. Taking adjoints reverses the order and conjugates the arguments since $U_i^*=U_i$.

**⟨1⟩5. QED.** For imaginary $s$, step 4 gives unitarity at imaginary $t$. At real $|t|<\lambda$ the middle product is positive definite by step 1 and the outer factors are mutually adjoint and invertible. For $s=0$ and $0\le t<\lambda$, each factor has nonnegative entries by [G5 §2 item 3](alternating.md) and $f(t)\ge0$.

## 3. The bond and its trivalent entries

**Inputs.** Take A101.1 and A101.2. Let $R,\bar R$ be the standard cups for $u,\bar u$ in G5. Set
$$
 \eta=R/\sqrt\delta,\qquad
 M=\sqrt\delta\,(1_u\otimes\bar R^*\otimes1_{\bar u}).
$$
Thus $M:Y^2\to Y$ is unital with unit $\eta$, associative and $MM^*=D$ by [G5 §2 item 4](alternating.md). Choose isometric simple inclusions $i_a:a\to Y$ with $i_1=\eta$. Write $M_{ab}^c$ for the scalar of $i_c^*M(i_a\otimes i_b)$ in a coisometric fusion basis when $c\subset ab$.

**Output A101.3.** The negative logarithmic derivative $h_s=-W_s'(0)$ is
$$
 -\frac{q'(s)}{q(s)}\frac{2U_2}{\delta}
 -\frac{X_2(s)(U_1+U_3)X_2(-s)}{\sinh\lambda}.
$$
At zero staggering this is $-(U_1+2U_2+U_3)/\sinh\lambda$ with $U_2=M^*M/\delta$. Every $M_{ab}^c$ is nonzero. In particular
$$
 |M_{r_i r_j}^{r_k}|^2=\frac{D-6}{9}.
$$
In each fixed total simple channel $c$, all distinct allowed ordered pairs of site labels are connected by nonzero entries of $h_0$. No nonconstant single-site label observable commutes with the bond on either leg. The total channels themselves are preserved.

**⟨1⟩1.** The derivative formula holds.

**Proof.** Differentiate the two outer eigenvalues on the cup range at $s,-s$ using $q(s)q(-s)=1$. The middle factors have derivatives $U_i/\sinh\lambda$. Apply regularity and G5.

**⟨1⟩2.** Multiplication on either side by each $g_i$ is unitary from $g_iY$ or $Yg_i$ to $Y$.

**Proof.** On the left this map is $T\otimes1_{\bar u}$ for
$T=\sqrt\delta\,(1_u\otimes\bar R^*)(i_{g_i}\otimes1_u):g_i u\to u$.
By the spherical partial trace $\mathrm{Tr}(TT^*)=\delta\,\mathrm{Tr}(i_{g_i}i_{g_i}^*)=\delta$. Both objects are simple of dimension $\delta$, so $T$ is unitary. On the right use $1_u\otimes T'$ with $T'=\sqrt\delta\,(\bar R^*\otimes1_{\bar u})(1_{\bar u}\otimes i_{g_i})$ and the left partial trace giving the same norm.

**⟨1⟩3.** The absolute values for all three noninvertible legs coincide.

**Proof.** Associativity with an invertible on the left, right or in the middle preserves the modulus by step 2. Recouplings with an invertible external leg here are one-dimensional unitaries. Thus the indices $(i,j,k)$ admit translations by $(1,0,1)$, $(0,-1,-1)$ and $(-1,-1,0)$ respectively, the last from $(r_i g_1)r_j=r_i(g_1 r_j)$. Their determinant has absolute value two, invertible modulo three.

**⟨1⟩4.** The common squared modulus is $(D-6)/9>0$, and every allowed output $g_i$ also has nonzero coefficients.

**Proof.** In output $r_k$, $MM^*=D$ counts six invertible-times-noninvertible or reversed terms of squared modulus one and nine terms from step 3. In output $g_i$ there are three invertible pairs of modulus one and three noninvertible pairs $r_j r_{j-i}$. The latter have equal modulus by simultaneous index shifts from the middle invertible in step 3. Their squared moduli sum to $D-3>0$.

**⟨1⟩5. QED.** $U_1,U_3$ are diagonal vacancy terms. In output $c$, the other term has matrix entries proportional to $\overline{M_{ab}^c}M_{a'b'}^c$ by step 1. Steps 2–4 prove the assertion. In particular $(a,1)$ couples to $(1,a)$ for each nonunit $a$, forcing a commuting single-site observable to have the same value on all labels. Morphisms preserve the total simple by semisimplicity.

**Output A101.3a.** With the same inputs and $s$ imaginary, every transition $(1,r_k)\leftrightarrow(r_i,r_j)$ in output $r_k$ remains nonzero except at $s=i\pi/2\bmod i\pi$. At those exceptional values the bond preserves the parity of the number of unit summands.

**⟨1⟩1.** Put $P=U_2/\delta$, $A=U_1+U_3$, $q=q(s)$. For different allowed pairs of labels $b,a$ in one output channel, with $b$ the row and $a$ the column, the entry of $-h_s$ equals
$$
 P_{ba}\left(
 2\frac{q'(s)}{q(s)}+
 \frac{(q-1)A_{aa}+(q^{-1}-1)A_{bb}+2|q-1|^2/\delta}{\sinh\lambda}
 \right).
$$

**Proof.** Substitute $X_2(s)=1+(q-1)P$ in A101.3 and use $PAP=2P/\delta$ by the fine cup relations. Here $|q|=1$ by A101.2.

**⟨1⟩2.** For $a$ with one vacancy and $b$ with none, the parenthesis vanishes exactly at the exceptional values.

**Proof.** Then $A_{aa}=\delta$, $A_{bb}=0$. The logarithmic derivative is real since it equals $\coth(\lambda+s)+\coth(\lambda-s)$. Thus vanishing requires real $q$. At $q=1$ the parenthesis is $4\coth\lambda$. At $q=-1$, equivalently $\cosh s=0$, it is $4\tanh\lambda+(8/\delta-2\delta)/\sinh\lambda=0$.

**⟨1⟩3. QED.** The indicated $P_{ba}$ are nonzero by A101.3. Transitions from one vacancy to two have different total output and are absent. Self-adjointness supplies the reverse transitions.

## 4. Statistical model and scope

**Inputs.** Take A101.1–3, imaginary $s$ and even $N\ge6$. Use either the closed paths of G5 or the puncture space $K_{z,N}=\mathrm{Hom}(Fz,Y^N)$ of [A1–A2 §2](annulus-lattice.md) for a simple central object $z$. Place $W_s(t)$ on cells $j,j+1$ by translation and multiply over odd or even $j$ to form layers $B_o(t),B_e(t)$. Take
$$
 T(t)=B_e(t)B_o(t),\qquad Z_{N,m}(t)=\mathrm{Tr}\,T(t)^m
$$
with ordinary Hilbert trace and positive integer $m$.

**Output A101.4.** This checkerboard contraction has a self-adjoint Hamiltonian $H_s=\sum_j h_{s,j}$ and $T(\beta/m)^m\to e^{-\beta H_s}$ in norm for fixed $N$ and $\beta>0$. At zero staggering the closed path model has nonnegative weights for $0\le t<\lambda$ and
$$
 H_0=-\frac{2}{\sinh\lambda}\sum_{i=1}^{2N} U_i.
$$
Every puncture space is nonzero and positive cell rotation on it commutes with $H_s$ and has $N$th power $\theta_z$ acting on the source.

**⟨1⟩1.** The bond and layer derivatives give $T(0)=1$, $T'(0)=-H_s$ and $H_s^*=H_s$.

**Proof.** By A101.2 the real-parameter derivative is self-adjoint. Apply the product rule at the identity, using G5 or A2 for disjoint bonds and translation.

**⟨1⟩2.** The norm limit holds.

**Proof.** At fixed size the analytic difference $T(t)-e^{-tH_s}$ is $O_N(t^2)$ by step 1. Both norms are at most $1+C_N t$ for sufficiently small positive $t$. Telescoping the powers gives error $O_N(\beta^2 e^{C_N\beta}/m)$.

**⟨1⟩3.** The closed path assertions hold.

**Proof.** Multiply the nonnegative matrices of A101.2 and sum over repeated path indices. Each internal cup occurs in two bonds and each boundary cup once with coefficient two in A101.3.

**⟨1⟩4. QED.** Every simple summand of $Fz$ embeds in $Y$ and hence in $Y^N$ using the unit. Apply A1 and A2 to the translates of step 1.

**Distinctions.** On $Y$ alone a single vacuum cup cannot mix pairs in nonunit total channels. A101.3 does so, including $(1,r_k)\leftrightarrow(r_i,r_j)$, while the rank-one term still annihilates its orthogonal complement in each multiplicity space. The labels are coupled, but the fine loop parameter is $\sqrt{3(1+d)}>2$. The imaginary staggering changes the density within the fine cup algebra. For general real staggering the adjoint exchanges $s$ and $-s$, so the positivity argument above does not apply. Positivity in the fine path basis gives no entrywise assertion in the six-label fusion basis or with a puncture.

**Open.** The half-cell criterion is extra input for a general sum. No classification of spectral vertices, transfer commutativity for this particular checkerboard, exact two-direction heat identity of [A27 §1](turned-heat.md), winding estimate, finite-energy survival or criticality follows here. The local proof uses no braiding of the site category or current ansatz of [C1](currents.md).
