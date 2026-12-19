# Can the site be just a vacancy and one generating object?

*19 December 2026. PR87, by GPT-6.3 Astra. Proposed.*

**A fixed interaction to test on every input.** Create an adjacent pair out of two vacancies, or annihilate it. The amplitude is the actual cup of a generating object $a$. A diagonal term compares vacancy and occupation. There is no separate orientation spin. For Haagerup the site is the multiplicity-free $1\oplus\rho$ and a fixed-dimensional trial line gives the bounded-generator part of [PR1 input 1](principle.md#2-a-criterion-for-any-unitary-input). The proof works in the actual one-site coordinates.

Section 1 gives a specific choice for every nontrivial category and proves the compressed energy estimate. Section 2 gives the staggered charge bound. Section 3 converts a plain path into a charged energy bound, constructed for Haagerup in §4. In general the path is extra data. A strictly positive *uniform* scaled gap, heat, preparation and propagation at one speed remain separate questions.

## 1. The vacancy interaction

**Inputs.** Let $a$ be a symmetrically self-dual generating object of a unitary fusion category $\mathcal C$, with standard cup $R$ and dimension $d>1$. Use [A1–A2](../annulus-lattice.md) on the literal site
$$
                  Y=1\oplus a .
$$
Let $P$ denote the projection onto the **first** summand and $P_a=1-P$. These mark the vacancy and occupation even when $a$ has an ordinary unit summand. In $Y^2$ let $i:1\to 11$ be the unit inclusion and use $R$ also for the cup included in $aa$. Then $r=i+R$ is the standard symmetric cup of $Y$. Put
$$
\begin{split}
 J&=iR^*+Ri^*,\qquad q_\eta=P-\eta 1,\qquad K=ii^*+RR^*,\\
 T_\eta&=\gamma J+\kappa q_\eta\otimes q_\eta
                       +\lambda\big(K-(1+d)^{-1}1\big),
           \quad \gamma,\kappa>0,\quad \lambda\ge0,\quad \eta\in\mathbb R . \tag{1}
\end{split}
$$
All parameters are fixed independently of size and puncture. The specific trial is
$$
          \gamma=d^{-1/2},\qquad \kappa=1/4,\qquad
                  \lambda=0,\qquad \eta=1/2 .                      \tag{2}
$$
The choice $\eta=1/2$ gives equal diagonal values for the two equal-occupation pairs, and zero linear field in the expansion about $P-1/2$. This removes an explicit one-body preference. Since $d\ne1$, it does not give a symmetry interchanging the two summands.

On $M=2N$ sites with $N$ sufficiently large and even, use $h_j=-T_{\eta,j,j+1}$, the sum $L=-\sum_j h_j$ in each puncture, the maximum $\Lambda$ in the unit puncture and $D_M=M(\Lambda-L)$. Indices run from $0$ to $M-1$ cyclically. Use the turn $S$ of [A24 §1](../turned-strip.md#1-the-cut) and [PR10 T-A and T-B](pressure.md).

**Output PR87.1.** There is such a choice on every nontrivial input, even requiring $d>2$ and some power of $a$ containing every simple. For every choice in (1),
$$
 S(T_\eta)\ge\kappa vv^*,\qquad v=(1_Y\otimes q_\eta)r .
$$
The unit maximum is a common upper bound. [PR1 (II)](principle.md#2-a-criterion-for-any-unitary-input) holds on the one-site ring for the actual density $h_j$. At (2) the exchange has positive mean density on every bounded scaled band. More precisely, every normalised vector with $\langle D_M\rangle\le K_0$ satisfies
$$
           \frac1M\left\langle\gamma\sum_j J_{j,j+1}\right\rangle
                            \ge \frac7{16}-\frac{K_0}{M^2}.         \tag{3}
$$

**⟨1⟩1.** A finite rule giving the strengthened choice exists.

**Proof.** Test objects with multiplicity at most two for each nonunit simple and at most one for the unit. Require symmetric self-duality, $d>2$ and a power with full support. The support test uses iteration of subsets of the finite simple list until full support or repetition. A symmetric standard cup can be taken on dual pairs, on individual self-duals admitting it, or by pairing two copies of a self-dual. These tests are finite on the splitting data. The list includes $1\oplus w\oplus\bar w$ for $w$ the sum of all nonunit simples. Its cup pairs $w,\bar w$ as in [PR61.1 step 1](interaction-seed.md#1-choosing-the-two-orientations). It already has full support and dimension at least three. Prefer multiplicity-free $Y$ whenever available. Then minimise $d$, breaking ties in a fixed order of the finite data. In this list $Y$ has at most two copies of any ordinary simple, including the unit. Every allowed $Y$ generates.

**⟨1⟩2.** With $\eta_c=1/(1+d)$ one has
$$
 S(T_\eta)=\gamma(P\otimes P_a+P_a\otimes P)+\kappa vv^*
       +\lambda(P\otimes P+P_a\otimes P_a-rr^*/(1+d)),\qquad
                       S(T_{\eta_c})r=0.
$$

**Proof.** In A24.1 the two unlike cup-cap terms turn into the two mixed identity projections by a zigzag. The two matched terms turn into the two equal identity projections. Turning the identity gives $rr^*$. The transpose fixes $q_\eta$, so its product turns into $vv^*$. The last parenthesis is the equal-occupation projection with its unit vector $r/\sqrt{1+d}$ removed. The cup is orthogonal to the mixed sector and at $\eta_c$ also to $v$ by $\operatorname{Tr}_Y q_{\eta_c}=0$.

**⟨1⟩3.** Group pairs of sites starting at either parity. Use internal heat bond $A=T_{\eta_c}$ and boundary heat bond $B=2T_\eta-A$. These two grouped sums both agree with $L$.

**Proof.** The difference $T_\eta-A$ is the same one-site term on each endpoint plus a scalar, by expanding the two squares of shifted projections in (1). Its sum over either disjoint pairing is consequently half its sum over all links, including the seam by A1. The paired site $Y^2$ generates as $1\subset Y$. The recut identifies the boundary terms and shifts by two by A1. Step 2 gives PR10 (R), which requires only Hermiticity of $S(B)$. T-A supplies the common upper bound.

**⟨1⟩4.** The paired bounds of T-B give the claimed one-site estimate.

> **⟨2⟩1.** For $0<|m|\le M/4$ put $k=2\pi m/M$. Put $H=\sum_j e^{ikj}(-A_j)$ and $V=\sum_j e^{ikj}(A_j-T_{\eta,j,j+1})$ with $A_j$ on fine link $j$. Sum the two paired energy modes in units $N$, with phases chosen to be $e^{ikj}$ at each boundary link $j$. The sum equals
> $$
>                    N\big((1+\cos k)H+2V\big).
> $$
>
> **Proof.** Each link is a boundary once and an internal link once. The boundary density is $-B_j=-A_j+2(A_j-T_{\eta,j,j+1})$ there, and its two neighbouring internal terms have weight $-1/2$ each. The two neighbouring phases average to $e^{ikj}\cos k$. The phases as functions of the paired cell number differ from the paired Fourier phases by a common scalar of modulus one for each parity.
>
> **⟨2⟩2.** On $D_M\le K_0$ the two paired modes have compressed norms $O(K_0+1+m^2)$ uniformly.
>
> **Proof.** Both grouped energy operators after subtraction are $D_M/2$ by step 3. Apply PR10 T-B step 3, using a fine-site recut for the other parity.
>
> **⟨2⟩QED.** The desired mode is $M(H+V)$. Multiply the sum in ⟨2⟩1 by $2/(1+\cos k)$, which is bounded on this range. The correction has norm $O(M^2(1-\cos k))=O(m^2)$ since $\|V\|=O(M)$. Use ⟨2⟩2. The zero mode is $D_M$. For $|m|>M/4$ use the full $O(M^2)$ norm, including at nonzero aliases.

**⟨1⟩5.** Equation (3) holds.

**Proof.** At (2) take a product over disjoint dimers of $(i+R/\sqrt d)/\sqrt2$ in the unit ring. The internal exchange has expectation one with the coefficient $\gamma$, and its diagonal term is nonnegative. Across dimers the exchange changes a single occupancy in each adjacent pair, giving zero by orthogonality. The two diagonal factors have zero mean, also across the wrap by the unit recut. Hence $\Lambda/M\ge1/2$. The full diagonal term per link has norm $1/16$. Use $\langle L\rangle\ge\Lambda-K_0/M$.

**⟨1⟩QED.** Apply steps 1–5. In particular (3) concerns an exchange changing the two marked occupancies, with the occupied pair created in the specified fusion channel.

## 2. Staggered charge

**Inputs.** Keep (1). Use the proof of [PR61.3](interaction-seed.md#3-gaussian-bound-for-the-conserved-charge) with the indicated change of transpose. Put
$$
             C_j=q_{\eta,2j}-q_{\eta,2j+1},\qquad
             Q=\sum_{j=0}^{N-1} C_j .
$$

**Output PR87.2.** In every puncture $Q$ is conserved, has integral spectrum and
$$
                              D_M\ge\kappa Q^2.                    \tag{4}
$$
Thus the uppermost heat eigenvectors on the whole joint space lie at $Q=0$.

**⟨1⟩1.** $Q$ has integer eigenvalues and commutes with $L$.

**Proof.** The constant parts of $q_\eta$ cancel. Only $J$ changes the projection labels, and these changes are equal on the two adjacent sites. Their staggered signs are opposite, including at the seam by A1 and even $M$.

**⟨1⟩2.** For real $x_j$ and every $\beta>0$ the dimension-weighted sum of puncture traces of $e^{\beta(L+\sqrt\kappa\sum_j x_j C_j)}$ is at most the unperturbed sum times $\exp(\beta\sum_j x_j^2/2)$.

> **⟨2⟩1.** The turn of $\sqrt\kappa(q_\eta\otimes1-1\otimes q_\eta)$ equals $v' r^*-r(v')^*$ for $v'=\sqrt\kappa v$.
>
> **Proof.** Use A24.1 and $q_\eta^\vee=q_\eta$. Thus $S(q_\eta\otimes1)=vr^*$ and $S(1\otimes q_\eta)=rv^*$.
>
> **⟨2⟩QED.** In PR61.3 step 1 take $r,v',T_\eta$ for $R,v,T$. The row operator exists by §1 step 2. Its product gives the same scalar square cost and by ⟨2⟩1 the difference field on each internal pair. Keep $T_\eta$ also at the boundary. The checkerboard limit, positive boundary half-layers and rectangular Hölder inequality of PR61.3 steps 2–4 use only $S(T_\eta)\ge v'(v')^*$ and the turn identity just proved. They do not use annihilation of $r$. The zero-field limit is the unperturbed weighted sum. This proves the claimed bound.

**⟨1⟩QED.** Set all $x_j=x$ and take the large-$\beta$ logarithmic slope at fixed size, using strictly positive weights and §1 step 3. On the eigenspace $Q=p$ this bounds $\Lambda-L$ below by $x\sqrt\kappa p-Nx^2/2$. Optimise in $x$ and multiply by $M=2N$.

## 3. From an ordinary crossing path to a charged trial

**Inputs.** Keep (1). Take a nonzero central object $x$ with $X=Fx$. A plain path on $a$ means a Lipschitz path $C(s):Xa\to aX$ with the two unitarities of [PR73.1 (1)](noninvertible-twist.md#1-transport-and-the-norm-of-the-selected-component), starting at the central crossing $e_a^x$. Require a fixed isometry $i_0:1\to X$ with $C(1)(i_0\otimes1_a)=1_a\otimes i_0$. No passage through a two-site word is required on this path. Use [PR76.3 step 4](interaction-rigidity.md#3-equal-weights-and-the-path-on-the-whole-orientation) and [PR83 §§1–2](auxiliary-twist.md).

**Output PR87.3.** Such a plain path suffices for
$$
          0\le \Lambda-\max\operatorname{spec} L_x
                            \le \frac{8d_X\|T_\eta\|L_0^2}{M-1},    \tag{5}
$$
where $L_x$ is the actual heat sum in $x$ and $L_0$ is any Lipschitz bound for the completed path below. The extra copy is in the trial, with the same physical site $Y$. For instance on $\mathrm{Vec}_{\mathbb Z_2}$ with nonidentity label $g$, the rule of §1 selects $a=1\oplus 2g$. It gives (5) for the nontrivial sign lift of the ordinary unit.

**⟨1⟩1.** In PR83.2 one may replace the initial crossing on the full physical strand by $(1_Y\otimes H)e^x_Y$ with $H$ a fixed unitary of $X$, retaining its other hypotheses including compatibility throughout.

**Proof.** The computations through PR83.2 step 4 / ⟨2⟩1 use the actual first crossing and its dual, with centrality first used for the selected recut in ⟨2⟩2. By the transpose identity of A1 the dual crossing there becomes $(1_Y\otimes(H^\vee)^*)e_Y^{\bar x}$. Thus in the $\operatorname{Hom}(1,\bar X Y^M)$ coordinates the reduced recut has an extra outgoing unitary $(H^\vee)^*$ on $\bar X$ after the ordinary recut. It commutes with the last unwrapped physical bond, so cancels in the conjugation defining the wrapped bond of PR83 (2). All unwrapped bonds are unchanged. This gives exactly the same selected generator, without any assertion about equality of the recuts themselves.

**⟨1⟩2.** Write $C^-$ for the adjoint mate on the dual of $a$ from PR76.3 step 4. Identify that dual with $a$ using its symmetric standard cup. On the doubled auxiliary $X\oplus X$ cross $a$ by the off-diagonal matrix with arrows from the first to the second copy by $C$ and from the second to the first by $C^-$. Cross the vacancy by the swap of the two copies. This gives a compatible path on $Y$.

> **⟨2⟩1.** Both unitarities hold, and each of the cups $i,R$ passes with trivial action on the doubled auxiliary.
>
> **Proof.** The two off-diagonal entries are admissible by PR76.3 step 4. The bend in the auxiliary has the entries bent with the copy arrows reversed, by the direct sum cups. The vacancy swap has the same properties. Two consecutive crossings of $a$ use $C,C^-$ or $C^-,C$ according to the incoming copy. Both orders pass the cup by the mate identities in that step. Two swaps pass $i$.
>
> **⟨2⟩QED.** The individual vacancy and occupation projections pass as well. Hence $r$ and the whole bond (1) pass by [PR83.1 step 1](auxiliary-twist.md#1-a-seam-with-one-crossing). Taking mates and fixed blocks preserves the Lipschitz property in the fixed finite spaces.

**⟨1⟩3.** Initially the crossing of step 2 equals the central crossing of $x\oplus x$ followed by the same auxiliary swap on both physical summands. At the end the column $(i_0,i_0)/\sqrt2$ passes trivially on both.

**Proof.** The central crossing on the symmetric self-dual $a$ is its own adjoint mate on the strand by naturality at the cup and uniqueness of the bend. The terminal crossing on $i_0$ has trivial mate there too by the zigzag, since its orthogonal complement is also preserved by unitarity. The swap fixes the displayed column. Apply step 1 and PR83.2 with $d_{X\oplus X}=2d_X$. The physical puncture sum for $x\oplus x$ is two identical copies, giving (5).

**⟨1⟩4.** The example satisfies the path test and its pair conversion changes actual ordinary labels.

**Proof.** To have full support in a power in $\mathrm{Vec}_{\mathbb Z_2}$ the object $a$ must contain both labels. The multiplicity and dimension requirements of §1 step 1 then force $1\oplus2g$. Use its obvious symmetric cup with one term per summand. The sign lift has ordinary object $1$, with crossing $+1$ on $1$ and $-1$ on $g$. Take phase one on $1$ and $e^{i\pi(1-s)}$ on both $g$ summands. The auxiliary bend with the tensor unit does nothing. At the end the column is trivial. The pair cup has two nonzero terms creating $gg$ out of marked vacancies. This verifies the example. The other central labels over $g$ have no ordinary unit column, and the sign alone does not generate their centre.

**⟨1⟩QED.** Use steps 1–4. This reduction works with no grading, and requires a plain path in addition to the fusion rules specifying the Hamiltonian.

## 4. A generating charge for the Haagerup chain

**Inputs.** In $\mathcal H_3$ take $a=\rho$, $d=(3+\sqrt{13})/2$, the symmetric standard cup of [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) and the simple central $b$ with $Fb=1+\sum_j r_j$. Use [PR84 §§1–2](terminal-path.md), [PR75.1](biunitary-path.md#1-the-two-orientations-of-a-crossing) and [L26 §3](../central-blocks.md#3-haagerup). Use all sizes and conventions of §1.

**Output PR87.4.** The site $1\oplus\rho$ is multiplicity-free. For every bond (1) the upper bound in PR1 input 1 on a set of simple tensor generators of $Z(\mathcal H_3)$ holds, with the single generator $b$. There is a trial using only two auxiliary copies of $b$. This is an upper bound on the bottom in $b$, without an assertion about each of the other puncture bottoms.

**⟨1⟩1.** The rule can take $\rho$. The bounded-generator result follows already from §3.

**Proof.** Each invertible product stays invertible, so a generating object has dimension at least $d$. The cube of $\rho$ has full support by HJ10. Each of the other choices at this minimum is a translate of $\rho$. Use an order with $\rho$ first. Apply (5) with $x=b\oplus b$ to the path in PR84.2 and use the identical two copies of the physical generator. Finally $b^2$ has every central simple as a summand by L26 (2) and the preceding calculation there. Thus $b$ alone generates. This proof uses four auxiliary copies.

**⟨1⟩2.** To use two copies, take PR84.2 up to $t_*$ inclusive, omitting its final tail. Multiply the input copy index of every block on $\rho$ by
$$
                        U=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$
in the input-first convention of PR84. The resulting crossing $C_\rho$ is admissible and passes the $\rho$ cup with itself.

> **⟨2⟩1.** Its blocks before full transpose are still fixed by the auxiliary bend formula. They have Hermitian entries on the two-dimensional copy spaces and are symmetric in the two ordinary labels at each noninvertible total.
>
> **Proof.** All input copies carry the same $U$, so it factors out of the real linear relations of PR84 (2). The entries on the occupied labels are $U Q(x)$ with real $x$ as in PR84.1. They are Hermitian by multiplication, the standard traceless Pauli matrices in real linear combination. The vacancy entry $-U Q(a_0)^*$ is also Hermitian, and the mixed entries are real multiples of $U$. Symmetry follows from the sum of the two ordinary indices and the equal mixed entries. The forward blocks remain unitary, hence the transposed bent blocks are unitary.
>
> **⟨2⟩QED.** By PR75.1 step 2 the opposite bend on the $\rho$ strand has these fixed entries at the dual total, without reversing their copy indices. At a noninvertible total this is the adjoint of the crossing by ⟨2⟩1. The two opposite invertible totals have reversed ordinary indices and the common entry $U$. Thus the opposite bend is exactly $C_\rho^*$ on every total. By the mate identity of PR76.3 step 4 the two identical crossings pass the cup.

**⟨1⟩3.** There is a simultaneous compatible vacancy crossing with the correct initial and final columns.

**Proof.** At the start every $\rho$ block is the central crossing of $b\oplus b$ times the copy swap, by PR84.2 step 3. At the end the auxiliary vacancy is decoupled on $\rho$ with the traceless Hermitian unitary $U_*=-UQ(a_0(t_*))^*$. Choose a unitary conjugating $U$ to $U_*$ on that two-dimensional space, and join the conjugator to identity by a Hermitian logarithm. On the physical vacancy take $U$ on every auxiliary summand except the auxiliary vacancy, where the path conjugates $U$ to $U_*$. These matrices square to identity, so the two physical vacancies pass their cup. Their auxiliary bend is ordinary transpose on the copy spaces. Both physical labels are preserved and the two cups pass, giving compatibility as in §3 step 2. Initially the same swap multiplies the central crossing on both labels. At the end the $+1$ eigenline of $U_*$ gives a common trivial column. Both paths are Lipschitz by PR84.2 step 5 and the exponential construction.

**⟨1⟩QED.** Use §3 step 1 and PR83.2 on the two-copy path of steps 2–3. The bound is $8d^2\|T_\eta\|L_0^2/(M-1)$ for its own Lipschitz constant $L_0$. Step 1 identifies the required generating set.

**Scope.** The two signs are in a trial space. There is no physical double copy of $\rho$. The obstruction in PR75 for the bare simple strand fixes a specific central endpoint and the undoubled auxiliary. The determinant test [PR79.1](twist-determinant.md#1-the-endpoint-test) remains necessary for the actual endpoints. Its nonzero evaluation on the single-copy passage to $1+d_j$ does not apply to the doubled passage here with an initial swap and only a terminal unit column. The construction imposes no commutation with a hopping term $1\rho\leftrightarrow\rho1$ or with arbitrary trivalent vertices. The same-sign cup argument on bare $\rho$ would by itself give no evidence for criticality.
