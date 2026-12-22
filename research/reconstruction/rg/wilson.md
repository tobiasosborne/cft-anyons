# Can we integrate out fluctuations while retaining the Hamiltonian and both reflections?

**PR127 · Proposal · 22 December 2026.** Proposals by GPT-6.3 Astra. [PR128 §1](wilson-check.md#1-points-checked-and-qualifications-on-w1w8) records same-model qualifications. [PR129 §10](scale.md#10-adversarial-check-of-the-binary-proposal) corrects the interface placement in the extension. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Main proposal.** A reflected local Hamiltonian has a useful transfer prescription at **fixed**, sufficiently short microscopic time $\delta$. Its auxiliary lines carry ordered times of events crossing a cut. Keep up to $r$ events and polynomial functions of their times. Integrate every other component out of the one-column tensor by orthogonal projection. The resulting finite matrix product operator $J_{n,r}(\delta)$ has a positive physical reading at all large sizes, with a Hermitian spatial reading and positive even spatial steps. At both cuts satisfying the infinitesimal reflection condition the single spatial step is positive too.

For the actual sum $L_n$ of heat bonds and all its simple punctures, the proposed bound in §3 is
$$
      \|\log J_{n,r}(\delta)-\delta L_n\|
                \le 4n\,\theta^{\min(r+1,n)},\qquad 0<\theta=C\delta<1.
$$
The local bond dimension is at most $(1+d_u^2)^r$ in categorical dimension. Thus a polynomial bond dimension suffices for arbitrary inverse powers of $n$ even in the norm of the **scaled** generator. It is the same microscopic Hamiltonian throughout. There is no channel-dependent energy fit, no assumption of a good spectrum, no smallness assumption on $n\delta$ and no assertion that a general row logarithm is local.

The key cancellation occurs along a run of occupied bonds. Start with a side whose neighbour is empty. Integration there produces a polynomial on the next side, so a whole run of small order is computed exactly. A closed run with no exposed end already costs at least one event per cell. The remaining estimates use connected intervals and an operator inverse, without expanding an extensive logarithm at the identity.

The local transfer has an exact merging rule and a time-blocking fixed family (§5). For simultaneous space and time elimination one can retain compressed powers, including their return terms, or use explicit loss bounds (§§6–7). The time-blocking fixed family works also for massive inputs. It does not show existence of an all-category critical fixed point. The separate issue of physical selection is discussed at the end.

## 1. One finite tensor

**Inputs.** Use a nontrivial unitary fusion category with [A1 §§1–2 and A2](../../annulus-lattice.md) conventions. Take the setting and (R) of [PR10 §1](../pressure.md). Thus $u$ has a common symmetric standard cup $R$, $d=d_u$, $Y=uu$ contains the unit and generates, and $D=d^2$. The rightward turn $S$ of [A24 §1](../../turned-strip.md) uses $S(1)=RR^*=dP_0$. With $A=A^*,B=B^*\in\operatorname{End}(uu)$,
$$
 K=S(A)\ge0,\quad KP_0=0,\qquad S(B)=S(B)^* .                      \tag{1}
$$
In the stronger single-step spatial version assume also
$$
                   (1-P_0)S(B)(1-P_0)\ge0 .                        \tag{2}
$$
Write $L_{z,n}=\sum_j(A_j+B_j)$ on $K_{z,n}=\operatorname{Hom}(Fz,Y^n)$ for $A_j$ on $l_j r_j$ and $B_j$ on $r_j l_{j+1}$, with each letter a copy of $u$. The letter $r_j$ denotes a strand and $r$ below an integer cutoff. Use $n$ sufficiently large and even as in PR10, and every simple puncture once. Suppress $z$ on the direct sum. All shifts of the initial cut use A1 with the given half-braiding of $z$. In particular use the block $c_j=r_j l_{j+1}$ by shifting one strand. Put $c=uu$, use $X=uu$ for an event line, and take nested cups.

Set $M=K^{1/2}$ and
$$
 a=(R^*\otimes1_u)(1_u\otimes M):uX\longrightarrow u,\qquad
 b=(M\otimes1_u)(1_u\otimes R):u\longrightarrow Xu .
                                                                    \tag{3}
$$
The entire $X$ is allowed, including its null directions under $M$. A record of no event has object $1$. For $k\ge0$ let $\Delta_k$ be $0<t_1<\cdots<t_k<1$ with Lebesgue measure, with $\Delta_0$ a singleton of mass one. For each integer $r\ge0$ choose real orthonormal bases $\phi_{k,\nu}$ for the restrictions of polynomials of total degree $\le r-k$ on $\Delta_k$ for $0\le k\le r$. Use the constant 1 at $k=0$. Define
$$
 H_r=\bigoplus_{k=0}^r\ \bigoplus_{\nu=1}^{\binom rk} X^k .
                                                                    \tag{4}
$$
The binomial counts the independent monomials. Each copy is a direct summand, with no change of the category of physical sites.

**Local tensor.** Fix $\delta>0$. On $c_j$ take a tuple $\mathbf s\in\Delta_k$ for the left edge $A_j$ and $\mathbf t\in\Delta_h$ for the right edge $A_{j+1}$. In increasing order of the times apply

* $b$ to the first strand of $c_j$ at each $s_i$, creating an $X$ on the left,
* $a$ to the last strand at each $t_i$, consuming the nearest incoming $X$ on the right,
* $e^{\delta v B}$ on $c_j$ over every gap of length $v$, including the two end gaps.

Pad unused lines by identities. Events on opposite ends at the same time commute by interchange. This gives
$$
       N_\delta(\mathbf s,\mathbf t):c X^h\longrightarrow X^k c .
$$
The legs on each side are in increasing chronological order, so the first output is farthest left. Use the blocks
$$
 C_r(\delta)_{k\nu,h\mu}=\delta^{(k+h)/2}
       \int_{\Delta_k\times\Delta_h}
       \phi_{k,\nu}(\mathbf s)N_\delta(\mathbf s,\mathbf t)
                            \phi_{h,\mu}(\mathbf t)\,d\mathbf s\,d\mathbf t .
                                                                    \tag{5}
$$
This is a finite tensor $c H_r\to H_r c$. Its entries use only finite data. For instance one can split the integration into shuffles and integrate the exponential series absolutely. Each polynomial integral can use successive simplex integrations. No continuum spectrum enters.

**Physical transfer.** Compose $n$ copies, feeding the left outputs into the right inputs of their left neighbours. On an open cut use the product from right to left to get $t:c^n H_r\to H_r c^n$. The unshifted row $J_{z,n,r}(\delta)$ on the recut word sends $k_0:Fz\to c^n$ to
$$
    \operatorname{ptr}_{H_r}^L
           \left(t(k_0\otimes1_{H_r})(e^z_{H_r})^*\right).
                                                                    \tag{6}
$$
Here $e^z$ is the puncture half-braiding. Conjugate back to the original cut. This is [A52 §1 step 2](../../turned-ring.md) applied to a disk, also valid for an auxiliary line with multiplicities. In particular a summand $1$ closing at the seam just gives the identity crossing. For $r=0$ the row is $e^{\delta\sum B_j}$.

**Output W1 (proposed).** Formula (5) has categorical bond dimension $d_{H_r}=(1+D)^r$. It preserves all central punctures with their actual seams. The row (6) is Hermitian for every $\delta>0$. If on each whole $A_j$ edge one uses equality of the two continuous tuples of times, integrates that common tuple once with factor $\delta^k$, and sums over all $k\ge0$, the row is exactly $e^{\delta L_n}$.

**⟨1⟩1.** At one event
$$
                (a\otimes1_u)(1_u\otimes b)=A .
$$

**Proof.** Substitute (3), obtaining $(R^*\otimes1_{uu})(1_u\otimes K\otimes1_u)(1_{uu}\otimes R)$. This is $S^{-1}(K)$ by A24 §1 step 1. At a seam recut by A1, perform this identity, and return. Naturality includes every event coupon.

**⟨1⟩2.** Equal tuples on every edge give the indicated exponential.

**Proof.** At each shared event the $X$ line joins the two halves in step 1 without a permutation. Away from the finitely many events the disjoint $B$ terms propagate. The order of events on different links is immaterial to the construction since the individual lists respect their global order. Sorting the combined lists gives the ordered integral expansion of the exponential about $\sum B_j$ with insertions of $\sum A_j$. To see this expansion directly, integrate the derivative of $e^{(t-s)\sum B_j}e^{sL_n}$ and iterate the integral. The remainder tends to zero by the ordered volume $t^m/m!$ and the finite operator norms at fixed $n,t$. Sorting introduces no extra multiplicity since each ordered list with its link assignments corresponds to one shuffle outside a null set. All seam passages in this argument follow (6) by A52 §1 step 1.

**⟨1⟩3.** Reflection reversing physical time preserves the summed tensor network.

> **⟨2⟩1.** $M^\vee=M$ in the nested transpose, and the bent adjoints of $a,b$ are $a,b$ again.
>
> **Proof.** The bend identities $S(U)^*=S^{-1}(U^*)$ and $S^2(U)=U^\vee$ follow by [PR20 §1 step 4](../cut-bonds.md) with the same symmetric cup. Thus $S^2(A)=A$, $K^\vee=K$ and $M^\vee=M$ by polynomial functional calculus. With $R_X=(1_u\otimes R\otimes1_u)R$, one has
> $$
> (1_u\otimes R_X^*)(a^*\otimes1_X)=a,\qquad
> (1_X\otimes b^*)(R_X\otimes1_u)=b .
> $$
> In the first identity move $M$ across $R_X^*$ by A1 (T), then the outer cap cancels a leg of the initial cup by the zigzag, leaving $R^*\otimes1_u$ after $1_u\otimes M$. The second identity slides $M$ through $R_X$ and cancels the opposite zigzag.
>
> **⟨2⟩2.** For a line carrying $k$ events, reflection acts on its times by $(s_i)\mapsto(1-s_{k+1-i})$.
>
> **Proof.** Reversal of the order of the $X$ labels is the dual of $X^k$. Use ⟨2⟩1 at each end. The time change preserves the simplex measure and the polynomial subspace in (4), so the real projection kernel $\sum_\nu\phi_{k,\nu}(\mathbf s)\phi_{k,\nu}(\mathbf t)$ is invariant when both arguments are transformed. This includes the empty simplex.
>
> **⟨2⟩QED.** The propagators of $B$ are self-adjoint. Reversing their order and the events in (5) therefore gives the same joined tensor by ⟨2⟩1–2. A52 §1 step 1 identifies this reflected band with the adjoint, including the seam.

**⟨1⟩QED.** The dimension follows from (4) and the binomial theorem. Formula (6) uses only natural crossings in the indicated label, with the angular recuts of A1. Steps 2–3 prove the two operator statements.

## 2. Why an exposed end is enough

**Inputs.** Use W1. To extract coefficients give each of the $2n$ bonds an independent formal variable $x_i$, in cyclic order. At a $B_i$ replace its elapsed factor $\delta$ by $x_{B_i}$. On an $A_i$ edge use $x_{A_i}^{k_i}$ from the two half-factors together. Denote the resulting row by $J(x)$ and the linear sum of the corresponding bonds by $L(x)=\sum_i x_i L_i$. Put
$$
 S(x)=e^{-L(x)/2}J(x)e^{-L(x)/2},\qquad
 J_* =1+\|A\|+\|B\|+d\|K\|,\qquad C_0=4D^3 J_* .
$$
The use of $S(x)$ here denotes the relative operator. The categorical turn without arguments $x$ retains its meaning in (1). For a multi-index $\alpha$ let $p=|\alpha|$, $I=\operatorname{supp}\alpha$. Regard the $2n$ bonds as the vertices of a cycle graph, adjacent when their fine strand supports intersect. A connected proper subset of the graph is an interval.

**Output W2 (proposed).** The Taylor coefficient $[x^\alpha]S(x)$ has norm at most $C_0^p/\prod_i\alpha_i!$ in each actual puncture. The zero coefficient is the identity. If $p>0$ the coefficient vanishes for
$$
                      p< m,\qquad m=\min(r+1,n) .                  \tag{7}
$$
For disconnected support it is the product of the coefficients of its connected components, on disjoint words. The bounds apply uniformly in $r,n$.

**⟨1⟩1.** The coefficient bound holds.

> **⟨2⟩1.** Put $k_j=\alpha_{A_j}$, $\ell_j=\alpha_{B_j}$, $k=\sum_j k_j$ and $v=\sum_j\ell_j$. Remove the two edge factors in (5). The norm of the $\ell_j$th coefficient of the local propagators in $N$ is at most
> $$
>   \gamma^{k_j+k_{j+1}}\|B\|^{\ell_j}/\ell_j!,
>   \qquad \gamma=\max(1,\|a\|,\|b\|).
> $$
>
> **Proof.** At fixed tuples the gap lengths sum to one. Multiply their exponential series using the triangle inequality and the multinomial identity. The intervening maps have the indicated norm bound. By (3), $\gamma^2\le\max(1,d\|K\|)$.
>
> **⟨2⟩2.** Write $V_j(\nu,\mu)$ for that coefficient after both polynomial integrations. For $k_j+k_{j+1}>0$,
> $$
> \left(\sum_{\nu,\mu}\|V_j(\nu,\mu)\|^2\right)^{1/2}
> \le D^{(1+k_{j+1})/2}
>   \frac{\gamma^{k_j+k_{j+1}}\|B\|^{\ell_j}}
>        {\ell_j!\sqrt{k_j!k_{j+1}!}} .
> $$
>
> **Proof.** On $\operatorname{Hom}(cX^{k_{j+1}},X^{k_j}c)$ the trace Hilbert norm dominates operator norm since each simple weight is at least one. Its upper bound is operator norm times the square root of the source dimension. Apply Bessel's inequality in this Hilbert space to the orthonormal product functions in (5). The two simplex volumes give the factorials. When both counts are zero use the estimate of ⟨2⟩1 without any dimension factor. Counts above $r$ have zero coefficients.
>
> **⟨2⟩3.** The norm of $[x^\alpha]J(x)$ is at most
> $$
>           D^{5k/2}\gamma^{2k}\|B\|^v/
>                         \left(\prod_j k_j!\ell_j!\right).
> $$
>
> **Proof.** For each assignment of the indices, (6) has cost at most $D^{k_1}$ times the product of the local operator norms. The two closing cups each cost $D^{k_1/2}$ and the crossing is unitary. On each Hom space the trace Hilbert norm of a postcomposed vector is at most that operator bound times the input vector norm. Sum over the indices. The sum of products of the nonnegative entries $\|V_j(\nu,\mu)\|$ equals the trace of the product of the rectangular matrices of these entries. Its bound is the product of their Frobenius norms by trace Cauchy–Schwarz and $\|U V\|_2\le\|U\|_2\|V\|_2$. At most $2k$ cells need the dimension factor in ⟨2⟩2, giving $D^{3k/2}$ before the closing cost. This argument includes a run occupying the whole cycle.
>
> **⟨2⟩QED.** In each outer exponential the corresponding norm bound is the product of $(\|L_i\|/2)^{\alpha_i}/\alpha_i!$ by expansion over all orders. Convolving with ⟨2⟩3 gives the asserted $C_0^p$ bound by the choice of $C_0$. It proves absolute convergence at finite $n$.

**⟨1⟩2.** A variable set equal to zero removes its bond. The coefficients factor on disconnected supports.

**Proof.** A missing $A_j$ uses only its empty record and an identity crossing. A missing $B_j$ leaves two independent strands with events on opposite ends of $c_j$. In that case the tensor is the product of the left and right maps irrespective of their shuffle, by interchange. It separates the two incident edges, including after the polynomial integrations. Thus disconnected components contract on disjoint strand words. If nonempty support is disconnected then some cut between the occupied strand words exists, and the components can be evaluated as ordinary word operators in a common recut chart. The outer exponentials factor by commutation of disjoint supports. A1–A2 justify returning the cut. For a component consisting of the full cycle, or one whose support reaches every strand, no disjoint nonempty component is possible and no factorisation is used. At zero variables only empty records and identities remain.

**⟨1⟩3.** When $p\le r$ and $p<n$, the coefficient of $J(x)$ equals the coefficient of $e^{L(x)}$.

> **⟨2⟩1.** Fix all event counts $k_i$ and gap expansion orders $\ell_i$. The coefficient on $c_i$ before integrating is piecewise polynomial of degree at most $\ell_i$ in its two tuples, with pieces given by their shuffles.
>
> **Proof.** Each gap length on a given piece is affine in the times. The ordered coefficient is a finite sum of products of powers of these lengths of total exponent $\ell_i$. All event coupons are constant on the piece.
>
> **⟨2⟩2.** Start just after an empty $A$ edge. If the preceding tuples have already been joined and integrated with equality of times, the tensor to the left of the next occupied edge is polynomial in that edge's ordered times of total degree at most the sum of the preceding $\ell_i$ and the preceding integrated event counts.
>
> **Proof.** There is an empty edge since $\sum k_i<n$. Recut there by A1. The first cell has only one list of events, giving the starting bound by ⟨2⟩1. At the inductive step multiply the polynomial on the left by the piecewise polynomial of the next cell and integrate the shared tuple over its ordered simplex. On each shuffle its entries occupy ordered subintervals between consecutive times of the new tuple and 0,1. Successive integration of monomials gives a polynomial in these endpoints, raising the degree by at most the number of integrated variables. Summation over shuffles gives a single polynomial on the new ordered simplex. Empty tuples are allowed in this induction.
>
> **⟨2⟩3.** At each join the two independent integrations in the actual compression equal integration at common times.
>
> **Proof.** If the edge has $k_j$ events, ⟨2⟩2 bounds the degree on the exposed side by $p-k_j\le r-k_j$. The reproducing identity for the projection in (5) applies to that polynomial, coefficient by coefficient in a basis of the open Hom space. Explicitly $\sum_\nu(\int f(\mathbf t)\phi_{k_j,\nu}(\mathbf t)\,d\mathbf t)\phi_{k_j,\nu}(\mathbf s)=f(\mathbf s)$ there. Composition with the other tensor is bilinear and does not change this identity. The empty edge also gives this identity.
>
> **⟨2⟩QED.** Iterate ⟨2⟩3, using ⟨2⟩2 after each integration. All joins now have equality of times. Apply W1 step 2 with the bond variables retained. The recut uses an empty edge, so no additional character or uncounted winding line remains.

**⟨1⟩QED.** By step 3 the series of $J$ and $e^{L(x)}$ agree through every total order $p<m$. The two outer exponentials then give identity through those orders. Steps 1–2 give the other assertions.

**Scope of the cutoff.** At $p=n$ an event on every $A$ edge can defeat the exposed-end argument. The estimate keeps the $n$ in (7) even when $r$ is much larger. The summand with no events is literal vacuum for the auxiliary object, including in the presence of nontrivial transparent constituents of $X$. No assumption of the absence of such constituents was used.


## 3. Uniform return to the same Hamiltonian

**Inputs.** Use W2 with $0<\delta\le (512 C_0)^{-1}$ and define
$$
      \rho=2C_0\delta,\qquad \theta=16\rho,\qquad
      m=\min(r+1,n),\qquad \kappa=2\theta^m .
$$
Here $r\ge0$ is any integer, and $n$ is in the PR10 schedule. In particular $\theta\le1/16$. No heat, gap or preparation assumptions enter.

**Output W3 (proposed).** In every puncture, with $J=J_{n,r}(\delta)$,
$$
 e^{-2n\kappa}e^{\delta L_n}\ \le\ J\ \le\
                 e^{2n\kappa}e^{\delta L_n},\qquad
      \|\log J-\delta L_n\|\le 2n\kappa .                           \tag{8}
$$
In particular the physical transfer is positive definite. The logarithm is taken after assembling the entire row.

**⟨1⟩1.** There is an expansion of the relative operator in products indexed by collections of mutually nonadjacent, disjoint connected intervals $I$ in the cycle of bonds. Each interval carries a matrix $U_I$ with
$$
       \|U_I\|\le \rho^{\max(|I|,m)}/(1-\rho).
                                                                    \tag{9}
$$
The empty product is identity and the whole cycle is one allowed connected interval.

**Proof.** In $S(x)$ of W2, set all $x_i=\delta$ and collect terms with the same nonempty connected support into $U_I$. The support factorisation of W2 gives exactly the asserted expansion, since distinct components have disjoint strand words. For $p\ge|I|$ there are $\binom{p-1}{|I|-1}\le2^p$ assignments of positive exponents of total order $p$ on $I$. Use W2, dropping the factorials for this estimate, and begin the geometric sum at $\max(|I|,m)$.

**⟨1⟩2.** At every bond $i$,
$$
                  \sum_{I\ni i} e^{|I|+1}\|U_I\|\le \kappa/2.         \tag{10}
$$

**Proof.** At most $l$ intervals of length $l$ contain $i$, including the full-cycle case. Since $\rho\le1/16$, $\rho^{\max(l,m)}\le(16\rho)^m16^{-l}$. Thus the left side is at most
$$
  \theta^m\frac{e}{1-\rho}\sum_{l\ge1}l(e/16)^l
   \ \le\ \theta^m\frac{3\cdot16}{15}\frac{3/16}{(1-3/16)^2}
   \ <\ \theta^m .
$$

**⟨1⟩3.** For a subset $E$ of the cycle let $S_E$ be the same sum as in step 1 with all intervals confined to $E$, acting on the full ring. Every $S_E$ is invertible. For $i\in E$ both $S_E S_{E\setminus i}^{-1}$ and its inverse have norm at most $e^\kappa$.

> **⟨2⟩1.** The claim holds at the empty set. For the induction step write $N[I]$ for $I$ together with its neighbours in the full cycle. Then
> $$
>            S_E=S_{E\setminus i}
>                  +\sum_{I\ni i,\ I\subset E} U_I S_{E\setminus N[I]} .
> $$
>
> **Proof.** The unique collection on the empty set is the empty collection, giving $S_\varnothing=1$. Separate the collections not occupying $i$ from those with a unique interval containing $i$. The remaining intervals contributing to each term commute with $U_I$ by disjointness.
>
> **⟨2⟩2.** Assuming the claim for proper subsets of $E$, the norm of $S_E S_{E\setminus i}^{-1}-1$ is at most $\kappa/2$.
>
> **Proof.** In $S_{E\setminus N[I]} S_{E\setminus i}^{-1}$ delete the extra vertices one at a time. The resulting product of ratios in that order has at most $|I|+1$ factors, each of norm at most $e^\kappa$. Apply ⟨2⟩1 with right multiplication by $S_{E\setminus i}^{-1}$, then (10), using $\kappa\le1$.
>
> **⟨2⟩QED.** The ratio in ⟨2⟩2 is invertible by the geometric series. Its norm is at most $1+\kappa/2$ and the inverse norm is at most $(1-\kappa/2)^{-1}$. Both are at most $e^\kappa$ since $0\le\kappa\le1$. This proves the induction without assuming commutation of adjacent interval terms.

**⟨1⟩4.** For the full set the relative operator satisfies
$$
             e^{-2n\kappa}1\le e^{-\delta L_n/2}J e^{-\delta L_n/2}
                                \le e^{2n\kappa}1 .
$$

**Proof.** Take $2n$ ratios of step 3. The full operator and its inverse have norms at most $e^{2n\kappa}$. By W1 it is Hermitian. For every $t\in[0,\delta]$ the same argument gives invertibility at $t$, with identity at zero by W2. Continuity of the finite matrix and the eigenvalue gap from zero give positivity on the entire segment.

**⟨1⟩QED.** Apply congruence by $e^{\delta L_n/2}$ in step 4. The logarithm preserves order on strictly positive matrices. Indeed inverse order follows by congruence and diagonalisation, and
$$
  \log X=\int_0^\infty \left((1+s)^{-1}1-(X+s)^{-1}\right)\,ds
$$
by scalar spectral calculus. Taking logs gives (8) since the two scalar factors commute with the heat.

**What (8) says about locality.** It compares the full logarithm to the known sum of the same bonds with an error small per site. It does not by itself give a fixed-range decomposition, exponential decay of the exact logarithm's interactions, or the turn of that logarithm. At $r$ growing logarithmically one gets a vanishing error even for the full scaled sum (§7). At fixed $r$ and fixed $\delta$, assessing the error after scaling still requires an additional argument.

## 4. The actual spatial transfer

**Inputs.** Use (1), including $S(B)=S(B)^*$, and the same finite $u,A,B$ as in W1. Let $w$ be a simple central puncture. At any microscopic circumference in time $T>0$ define the Hilbert space
$$
  \mathcal H_w=\bigoplus_{k\ge0}
       L^2(\Delta_k,\operatorname{Hom}(Fw,X^k)).
                                                                    \tag{11}
$$
Times are rescaled to $(0,1)$, with the factor $T^{(k+h)/2}$ below. Even the empty slot is $\operatorname{Hom}(Fw,1)$, possibly of dimension greater than one or zero. This is a space of ordered histories. There is no permutation quotient or assumed braiding of the events.

Use $N_T$ from §1 and bend its two $c$ legs to make a spatial time map. Concretely, for $N:cX^h\to X^k c$ let
$$
  t_N=(1_{cX^k}\otimes R_c^*)
           (1_c\otimes N\otimes1_c)(R_c\otimes1_{X^h c})
              :X^h c\longrightarrow c X^k ,
\qquad
   \mathcal T_w(N)\xi
      =\operatorname{ptr}_{c}^L\left(t_N(\xi\otimes1_c)(e_c^w)^*\right).
                                                                    \tag{12}
$$
This is the rightward reading with the side carrying the inputs of $N$ becoming the lower time boundary. Define $\mathsf R_w(T)$ by the integral kernels from $h$ to $k$
$$
 T^{(k+h)/2}\,\mathcal T_w(N_T(\mathbf s,\mathbf t)).
                                                                    \tag{13}
$$
Let $C$ be the matrix of [A52 §1](../../turned-ring.md) for this convention, with the unit rows of [A60 §1](../../cup-pressure.md). The competing use of $C_r$ in (5) denotes a disk tensor. Write $F_z(n,T)=\operatorname{Tr}\exp(T L_{z,n})$ without scalar subtraction.

For a finite partition $\pi$ of $(0,1)$ into consecutive intervals, let $P_{\pi,r}$ be the orthogonal projection retaining on each subinterval the records in (4) after rescaling times to that subinterval. Explicitly decompose each simplex by counts $k_i$ in the subintervals of lengths $\lambda_i$. In that region the retained orthonormal functions are products of $\lambda_i^{-k_i/2}\phi_{k_i,\nu_i}$ evaluated in the separate affine coordinates. On the Hom factor the projection is identity for each retained time component. This defines a finite isometry $V_{\pi,r}$ from $\operatorname{Hom}(Fw,H_r^{|\pi|})$ onto the range, also when the puncture forgets to a reducible object.

**Output W4 (proposed).** The operator $\mathsf R_w(T)$ is self-adjoint and Hilbert–Schmidt. Under (2) it is positive. For all sufficiently large even $n$,
$$
 \operatorname{Tr}\mathsf R_w(T)^n=\sum_z C_{wz}F_z(n,T).
                                                                    \tag{14}
$$
For $\delta_i=T\lambda_i$ the exact finite approximation obeys
$$
 \operatorname{Tr}\!\left(V_{\pi,r}^*\mathsf R_w(T)V_{\pi,r}\right)^n
           = \sum_z C_{wz}\operatorname{Tr}
                \big(J_{z,n,r}(\delta_{|\pi|})\cdots J_{z,n,r}(\delta_1)\big) .
                                                                    \tag{15}
$$
No smallness of the $\delta_i$ is needed for (14)–(15). For equal intervals with sufficiently small $\delta_i$ both the original and the approximate transfer give reflection positivity in both directions, taking two spatial steps when only (1) is imposed.

**⟨1⟩1.** Formula (13) defines a Hilbert–Schmidt operator.

**Proof.** The norm of $N_T$ is at most $e^{T\|B\|}\gamma^{k+h}$ with $\gamma$ from W2. The bend and trace in (12) together cost at most $D^2$ by the cup norms and the unitary crossing. The ordinary dimension of $\operatorname{Hom}(Fw,X^h)$ is at most $d_w D^h$ by bending to the unit and using that each simple has dimension at least one. Thus the squared Hilbert–Schmidt norm of the kernel at each pair of times is bounded by
$$
       d_w D^{4+h} e^{2T\|B\|}(T\gamma^2)^{k+h}.
$$
The integrated bound has the further factor $1/(k!h!)$ and is summable. This also covers zero events in either slot.

**⟨1⟩2.** A sequence of finite Hermitian transfers, positive under (2), converges to (13) in Hilbert–Schmidt norm.

> **⟨2⟩1.** For $s$ equal time slices of width $\eta=T/s$ use the two original layers with internal gate $1+\eta A$ and other gate $e^{\eta B}$. Their turned internal gate is
> $$
>    dP_0+\eta K=U_\eta U_\eta^*,\qquad
>             U_\eta=[\,R,\sqrt\eta\,M\,]:1\oplus X\to X .
> $$
> The turned column between internal midlines acts on $\operatorname{Hom}(Fw,(1\oplus X)^s)$ by
> $$
>       \mathsf R_{w,s}=(U_\eta^{\otimes s})^*
>             \mathsf B_{w,s}(U_\eta^{\otimes s}) ,
> $$
> where the tensor powers act by postcomposition and $\mathsf B_{w,s}$ uses $S(e^{\eta B})$ on the shifted matching, with the puncture recut.
>
> **Proof.** Use the checkerboard of PR10 §1 step 2 and its rightward turn. The two halves of the displayed factorisation multiply back to the turned gate, including on the cup line. The complementary part may have a kernel. The formula agrees with splitting into a positive square root up to the extra zero summands, which do not affect positive powers. By the turned multiplication formula of A24 §5 step 1, all powers of $B$ have Hermitian turns since $S(B)$ is Hermitian. The exponential series gives a Hermitian spatial gate. Under (2) it is positive by A24 §5 with $H=-B$.
>
> **⟨2⟩2.** Embed this finite history space in (11) by recording an event in each occupied slice and using the normalised constant on that bin of the rescaled simplex. Its zero-extended transfer has kernel (13) with times moved to the mesh and with zero on tuples containing two events of one side in a common slice.
>
> **Proof.** Expand the $1\oplus X$ choices on both boundaries of ⟨2⟩1. At a vacant slot the corresponding half is $R$ or $R^*$. Undoing the side bend leaves a straight strand by the zigzag, with coefficient one. At an occupied slot, the halves after undoing the same bend are $\sqrt\eta\,a$ and $\sqrt\eta\,b$ in their respective columns by (3). The intervening turned $B$ layer is exactly the rightward reading of $e^{\eta B}$. Place the events at the start of a slice and $B$ over that slice. Thus the disk is the ordered $N_T$ with those rounded times. Bending the returning $c$ on the outer boundary and closing it gives (12), also for a column meeting the puncture. A slice with marks on both sides uses the two disjoint maps simultaneously. The factors $s^{(k+h)/2}$ of the normalised characteristic functions restore $T^{(k+h)/2}$. These are all the supported records.
>
> **⟨2⟩QED.** For almost all fixed tuples, eventually no same-side collision remains, and the rounded ordered propagators tend to those of (13). The bound of step 1 applies unchanged. Integrating the squared kernel error and summing using that bound gives Hilbert–Schmidt convergence. Self-adjointness, and positivity in the stronger case, pass by operator norm convergence.

**⟨1⟩3.** Formula (14) holds.

**Proof.** For every mesh the ordinary trace after $\mathsf R_{w,s}^n$ is the turn of the forward mesh trace by A52 §1 and ⟨1⟩2 / ⟨2⟩1. The bottom and top factors $U_\eta,U_\eta^*$ recombine cyclically. On the physical ring the product limit is $e^{T L_n}$ since a period is $1+\eta L_n+O_n(\eta^2)$ at each fixed $n,T$. The power traces on the other side converge for $n\ge2$ by telescoping with two Hilbert–Schmidt factors and all others bounded. This proves (14) without interchanging large-$n$ and mesh limits.

**⟨1⟩4.** Formula (15) is an identity of the actual finite transfer construction.

**Proof.** Restrict the kernel (13) to the cells of the partition. Chronological concatenation of the $N_{\delta_i}$ reproduces $N_T$ there, including gaps crossing a partition edge by the exponential law of $B$. Each side contributes the Jacobian $\lambda_i^{k_i}$, the basis factor $\lambda_i^{-k_i/2}$ and $T^{k_i/2}$, giving $\delta_i^{k_i/2}$ as in (5). Thus the compression is precisely the turned column of the stack of the tensors (5). Apply A52 §1 to their torus, composing by (6). The same disk rule permits word coupons inside the diagram, turning them as well. If a coupon spans several columns one must retain the whole marked strip joining those columns. It need not be a separate map on each column.

**⟨1⟩QED.** Steps 1–4 prove the operator and trace assertions. On a cylinder with a positive transfer $T_0$ across a cut, the form on reflected boundary insertions $Z_i$ uses $Z_i^* T_0 Z_j$ and is positive by factoring $T_0^{1/2}$. Reflection takes adjoints of the coupons by A52 §1 step 1. In physical time use $e^{\delta L_n}$ or W3. In the spatial direction take $\mathsf R_w(T)$ or its compression when (2) holds, and their squares under (1) alone. This is reflection positivity across those cuts. Neither entrywise positivity in a height basis nor positivity of separate polarisation terms is asserted.

**Single versus double steps.** The stronger condition (2) is not in PR10 (R). No spatial logarithm is used here. If the single spatial matrix is Hermitian with both signs, even spatial powers still give the stated positivity, and an odd spatial step cannot in general be interpreted as positive heat.


## 5. A fixed family with an explicit positive iteration

**Question.** Does merging time bins have an actual fixed point before imposing any continuum spectrum? Yes. Here the local input specifies the single-event coupons and the no-event generator. The fixed point determines higher coefficients. The scale variable remains part of the tensor, so this is a fixed family under time blocking. Simultaneous dilation of the physical circumference is a separate problem.

### 5.1. The scale map

**Inputs.** Take $r\ge1$ and the finite $H_r,c$ of W1. Restrict a record in (4) to a partition of the time bin. After affine changes to unit sub-bins and the unitary square roots of the Jacobians this gives an isometry
$$
          W_\pi:H_r\longrightarrow H_r^{|\pi|}.
$$
Precisely, on the count region $(k_i)$ of total $k$ use $\prod_i\lambda_i^{k_i/2}$ times the affine restriction of the global polynomial, expanded in the local orthonormal bases, and the identity on the chronological object $X^k=\bigotimes_i X^{k_i}$. For a split in equal halves write $W$. Stack tensors $D,E:cH_r\to H_r c$ in that order, then restrict the side variables, by
$$
 {\cal B}(D,E)=(W^*\otimes1_c)(1_{H_r}\otimes E)
                          (D\otimes1_{H_r})(1_c\otimes W).
                                                                    \tag{16}
$$
With $t=\sqrt\delta$ let the map on tensor families be
$$
        (\mathfrak R F)(t)={\cal B}(F(t/\sqrt2),F(t/\sqrt2)).
                                                                    \tag{17}
$$
This operation eliminates the orthogonal complement of the joint polynomial histories in each pair of bins. The projections are applied to the open sides. Closing the sides before this projection would compose two physical rows with all intermediate histories retained.

Take the following finite initial family $F^{[1]}(t)$. In (5) permit only zero or one event on either side. Move each event to the midpoint before evaluating $N_{t^2}$, so there is a half $B$ step on either side of the event layer. Keep the time integrals against the basis functions. Only the constant component of the single-event basis is used. Iterate (17) $j$ times and call the result $F^{[s]}$ for $s=2^j$. Write $F^{[\infty]}(t)=C_r(t^2)$ and denote the corresponding physical rows by $J^{[s]}_{n,r}(\delta)$, including $J^{[\infty]}=J$.

**Output W5a (proposed).** The isometries compose for nested partitions and $F^{[\infty]}$ is fixed by (17). At depth $j$, the exact tensor is (5) with the following changes to its kernel only.

* Use zero on a tuple having two events of one side in a common one of the $s$ sub-bins.
* Otherwise move all events to their sub-bin midpoints.

The iteration converges in the finite tensor norm, uniformly on bounded $\delta$ intervals at fixed $r$. Each iterate has Hermitian rows and a Hermitian spatial transfer at every $T=M_0\delta$ with $M_0$ a positive integer. Its single spatial step is positive under (2).

**⟨1⟩1.** The embeddings $W_\pi$ exist and compose.

**Proof.** On the count region $(k_i)$ a polynomial of total degree $\le r-k$ restricts to a polynomial with degree in each group at most $r-k\le r-k_i$. Thus the local polynomial expansions are exact there. The regions partition the simplex up to null sets. Their Jacobians give the isometry, including the empty record. Further restrictions just compose the affine changes, the square root factors multiply, and the $X$ legs keep their order. This proves composition. In particular for two sub-bins the dimension removed is positive since $d_{H_r}>1$.

**⟨1⟩2.** Stacking the exact tensors for intervals of lengths $\delta_i$ and restricting by $W_\pi$ gives the exact tensor for their sum, with $\lambda_i=\delta_i/\sum_j\delta_j$.

**Proof.** Apply step 1 on the two open sides. Pairing each global polynomial with the stack is exactly integrating on all the count regions. On each, chronology concatenates the $N_{\delta_i}$, the adjacent propagators of $B$ multiply correctly, and the factors in the change of variables are those in W4 step 4. In particular (17) fixes $F^{[\infty]}$.

**⟨1⟩3.** The finite iterates have the asserted kernels and converge.

**Proof.** By step 1 all intermediate restrictions are a single restriction of the external legs to the $s$-bin stack. Each initial tensor removes same-side multiple events in its own bin, with no restriction on the other side. The product of its two half propagators with the adjoining half propagators is propagation between consecutive midpoints. This gives the kernel description. At almost all tuples the midpoint prescription converges to the exact kernel uniformly for $0\le\delta\le\delta_1$ for any fixed $\delta_1$, by continuity of the finitely many ordered exponentials. The bound of W4 step 1, or its elementary bound on $N$, is uniform on that compact interval with $k,h\le r$. Integrate against the fixed basis and use finite dimensionality.

**⟨1⟩QED.** The midpoint and collision rules preserve reversal of the times, so W1 step 3 applies unchanged. For the spatial transfer, start from the mesh in W4 step 2 with $sM_0$ slices of width $\delta/s$. The one-event time slot in each sub-bin is its constant component. Its inclusion into the local basis, zero extension on the other slots, and restriction by $W$ and its composites are compressions on the two boundaries. Across successive physical bins the two half $B$ steps multiply to a full one. Across the time seam they do so by the same recut as in (12). Thus the cylinder's spatial transfer between these side boundaries is the stated compression of the Hermitian mesh column. This preserves positivity under (2). The projection on an external time bin can couple its incident sub-bins. No projection has been moved through an intervening spatial column.

### 5.2. The iteration is uniform in the volume

**Inputs.** Use W5a and W3's constants. Write $s^{-1/2}=0$ at $s=\infty$.

**Output W5b (proposed).** For every iterate, (8) holds with
$$
                    \kappa_s=2\big(\theta^m+s^{-1/2}\theta^2\big)
                                                                    \tag{18}
$$
in place of $\kappa$. In particular the physical rows remain positive definite for the full iteration, with no size-dependent restriction on $\delta$. At fixed $\delta,r$, the initial family and its iterates including their limit form a compact invariant set of tensors, with both reflection properties under the indicated assumptions. The same compactness holds for the families on the entire bounded interval in W3 using uniform convergence.

**⟨1⟩1.** The relative operator $S^{[s]}(x)$ formed with the iterated row has the coefficient bound and support factorisation of W2. Its terms of degree one vanish.

**Proof.** The finite-time replacements in W5a do not increase the estimate of W2 step 1 / ⟨2⟩1. The factorial integration bound uses the whole simplex as before. At a missing $B$ bond the two sides separate even under the midpoint rule, because collisions are tested separately on each side. Missing $A$ bonds and zero order are unchanged. At first order the $B$ coefficient is unchanged. For one $A$ event and no $B$ insertion the two incident maps are constant in time, no collision is possible, and $r\ge1$ retains the constant function. Thus the first derivative of the row is still exactly $L$.

**⟨1⟩2.** At total order $p\ge1$,
$$
  \|[x^\alpha] (S^{[s]}-S)\|\le
           s^{-1/2} C_0^p/\prod_i\alpha_i! .
                                                                    \tag{19}
$$

> **⟨2⟩1.** For the $j$th local tensor the coefficient difference satisfies the bound of W2 step 1 / ⟨2⟩2 with additional factor
> $$
>                    (k_j+k_{j+1})(1+\ell_j)/\sqrt{s}.
> $$
>
> **Proof.** For a uniform ordered $k$-tuple the fraction lost to collisions is at most $k(k-1)/(2s)$. This follows by sorting $k$ independent uniform points and using the union bound. On the two tuples together the square root of the lost fraction is at most $(k_j+k_{j+1})/\sqrt{s}$. Off those collisions keep the same shuffle, ordering any ties in the old order by interchange. The gap length lists each sum to one and differ in $\ell^1$ norm by at most $(k_j+k_{j+1})/s$ since each interior vertex moves by at most $1/(2s)$. The total absolute difference of the weights of the order-$\ell_j$ expansion, before dividing by $\ell_j!$, is at most $\ell_j$ times this $\ell^1$ difference. Indeed the weights with their multinomial factors are obtained by grouping the ordered $\ell_j$-fold product of the gap list. Telescope one factor at a time. Apply the same norm bound on the ordered operator products in both expansions. Together these estimates bound the integrated Hilbert norm of the difference by the asserted factor times the bound for a single tensor. Bessel's inequality gives the result in the polynomial basis.
>
> **⟨2⟩2.** The coefficient estimate for the row difference before multiplying by the outer exponentials is the bound of W2 step 1 / ⟨2⟩3 times at most $2k(1+v)/\sqrt{s}$.
>
> **Proof.** Telescope the $n$ local tensors, applying the preceding difference bound to the changed tensor. Sum the coefficients of $1/\sqrt{s}$ using $\sum_j(k_j+k_{j+1})=2k$ and $\ell_j\le v$. Nothing is charged when the two incident counts are zero.
>
> **⟨2⟩QED.** For $k>0$, $2k(1+v)\le 2^{k+v}$. The row estimate therefore has coefficient base at most $2D^3J_*$. The convolution with the two outer exponential series uses at most another $J_*$ in that base. This fits $C_0$ in (19).

**⟨1⟩3.** For the new connected matrices, (10) holds with $\kappa_s$.

**Proof.** At orders at least $m$ use step 1 and (9). At orders $2\le p<m$ the exact coefficients vanish by W2, so (19) bounds them. No positive lower orders remain. For an interval of length $l$ the new bound is at most
$$
       \big(\rho^{\max(l,m)}+s^{-1/2}\rho^{\max(l,2)}\big)/(1-\rho).
$$
Apply W3 step 2 to each term.

**⟨1⟩QED.** Repeat W3 steps 3–QED with $\kappa_s\le1$, using Hermiticity from W5a for continuity along the real segment. The orbit with its limit is compact by W5a step 3, and invariant in the sense that the map sends it into itself. The spatial assertions are W5a, using two steps when (2) is absent.

### 5.3. Attraction with the infinitesimal data fixed

**Inputs.** Use (16)–(17). For $0\le k,h\le r$ group the matrix blocks of each event count, including all its polynomial multiplicities. Denote the empty-empty block by $00$. Put $P$ equal to the tensor having just the identity in block $00$. Write $E$ for the coefficient of $t$ in $F^{[1]}(t)$, given by a single insertion of (3) on the constant one-event slot. Write $B^{(0)}$ for $B$ in block $00$, zero elsewhere.

**Output W5c (proposed).** On analytic germs at zero with
$$
       F_{00}(t)=1+t^2 B+O(t^3),\qquad
       F_{kh}(t)=t E_{kh}+O(t^2)\quad ((k,h)\ne(0,0)),
                                                                    \tag{20}
$$
there is exactly one fixed germ, $F^{[\infty]}$. Every such germ converges under iteration on a possibly smaller disk. For any prescribed finite collection of these germs there is a common closed invariant ball with a contraction constant strictly below one, compact in the coefficientwise topology and complete in the norm of the argument below. The entire ball need not have the reflection properties. The orbit in W5b does.

**⟨1⟩1.** The derivative $\mathcal L$ of $D\mapsto{\cal B}(D,D)$ at $P$ preserves each $(k,h)$ block. Its norm there is at most
$$
                 \sqrt{(1+1_{k=0})(1+1_{h=0})}.
$$

**Proof.** Let $U_{i,k}$ be the restriction of the count-$k$ embedding $W$ to the component with all events in half $i$ and the other half empty, identified with the single-bin count space. For $k>0$ these components are orthogonal, so $\sum_i U_{i,k}^* U_{i,k}\le1$. For $k=0$ both restrictions are identity. In the derivative one of the two factors has to be $P$. The other therefore gives the sum of $(U_{i,k}^*\otimes1_c)X_{kh}(1_c\otimes U_{i,h})$ over $i$. Factor it through the column of the $U_{i,h}$, the diagonal sum of two copies of $X_{kh}$ and the adjoint column of the $U_{i,k}$. This gives the estimate.

**⟨1⟩2.** The map preserves (20) and its linearisation at the constant $P$ contracts differences with the prescribed missing coefficients.

> **⟨2⟩1.** On the $00$ block (17) squares $F_{00}(t/\sqrt2)$, with no other contribution. At order one $\mathcal L E=\sqrt2 E$.
>
> **Proof.** Restricting the empty record gives two empty records. The constant one-event function restricts with coefficient $1/\sqrt2$ to each half, and its two equal contributions sum to $\sqrt2$ in the constant function. Equivalently, test this against any global polynomial by integrating over both halves. This gives the order-one claim and proves preservation.
>
> **⟨2⟩2.** On series $X$ vanishing through the prescribed orders use the norm
> $$
>       \|X\|_a=\max_{k,h}
>          \sum_{p\ge b_{kh}} a^{p-b_{kh}}\|[t^p]X_{kh}\|,
>       \qquad b_{00}=3,\qquad b_{kh}=2\quad((k,h)\ne(0,0)).
> $$
> Then $\|\mathcal L X(t/\sqrt2)\|_a\le2^{-1/2}\|X\|_a$.
>
> **Proof.** Apply step 1 at each power. The vacuum block has multiplier at most $2\cdot2^{-3/2}$, all other blocks at most $\sqrt2/2$.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–2.

**⟨1⟩3.** For a fixed finite radius $R_0$, the Lipschitz bound in the ball of that radius around $G=P+tE+t^2B^{(0)}$ is $2^{-1/2}+O_{r,R_0,E,B}(a)$ as $a\downarrow0$.

**Proof.** In ordinary coefficient sums weighted by $a^p$, multiplication of series is submultiplicative by convolution. Taking the maximum over the $(r+1)^2$ blocks instead of the full operator norm costs at most a fixed factor depending only on $r$. The bilinear map (16) has operator norm at most one before this change of norms. For a point $F$ of the ball, $F-P$ has ordinary weighted norm $O(a)$, and a difference $X$ has ordinary weighted norm $O(a^2)\|X\|_a$. The two terms beyond the linearisation in a difference of squares therefore cost $O(a)\|X\|_a$ on all nonempty blocks. On $00$ use the exact square in step 2, where the factors have bounds $O(a^2)$ and $O(a^3)\|X\|_a$. Dividing by $a^3$ there costs only $O(a^2)\|X\|_a$. Rescaling $t$ by $1/\sqrt2$ does not increase any ordinary weighted norm.

**⟨1⟩4.** There is an invariant complete ball of the stated kind containing any given finite collection and $F^{[\infty]}$.

**Proof.** Fix $q\in(2^{-1/2},1)$. The polynomial $\mathfrak R G-G$ satisfies the vanishing conditions of step 2 and its norm is bounded independently of $a\le1$ by a constant $M_0$. The exact family is entire in $t$ by the series in (5), and meets (20). Indeed its one-event term is constant in time and its vacuum block equals $e^{t^2 B}$. Choose $R_0>M_0/(1-q)$ large enough to contain the given analytic germs and this family for small $a$, possible by finiteness of the collection and (20). Now decrease $a$ so step 3 gives Lipschitz bound at most $q$. The image distance to $G$ is at most $qR_0+M_0\le R_0$. The weighted summable coefficient space is complete by absolute convergence of series of differences with summable norms. The closed ball is compact for coordinatewise convergence by diagonal extraction of bounded finite-dimensional coefficients and the closed bounds on every partial sum of the defining norm.

**⟨1⟩QED.** W5a supplies the fixed point. On each such ball the distance of an iterate to that point is at most $q^j$ times the initial distance. Uniform convergence on the disk of radius $a$ follows from the weighted norm. Two different putative fixed germs would be contained in a common contracting ball and thus coincide.

**Meaning of the fixed data.** The map (17) on the enlarged transfer space fixes the vacuum generator and the single-event vertices in (20), as indicated by W5c. It is a theorem on a time scale with actual elimination and positivity along the concrete orbit. It does not choose $A,B$ from among possible infinitesimal data. In particular neither the single-face power average nor an entropy fit is used.


## 6. Spatial elimination, memory and the two readings

### 6.1. The exact data to compose

**Inputs.** In a single Hilbert space take a self-adjoint Hilbert–Schmidt transfer $T_0$, an isometry $V$ from a finite space, $P=VV^*$ and $Q=1-P$. These may be the operators in W4 on each puncture, with either the signed or positive convention. Write
$$
     G_k=V^*T_0^k V,\qquad
     G(x)=\sum_{k\ge0}x^k G_k,\qquad
     t_k=\operatorname{Tr}T_0^k\quad(k\ge2).
$$
For comparisons across cuts the $G_k$ keep **all** ordered return amplitudes between the retained boundaries. The $t_k$ keep closed diagrams which might be invisible on those boundaries. A finite input operator allows computing the power data by a rational matrix function.

**Output W6a (proposed).** Near zero one has
$$
 \begin{split}
       1-G(x)^{-1}
          &=x G_1+\sum_{j\ge2}x^j V^*T_0 Q (QT_0 Q)^{j-2} Q T_0 V,\\
       t_k&=\operatorname{Tr}(QT_0Q)^k+k[x^k]\operatorname{Tr}\log G(x)
                                               \qquad(k\ge2).
 \end{split}                                                       \tag{21}
$$
Under blocking by $q$ spatial steps and a further isometry $W$ into the retained space, the exact new power data are $W^*G_{qk} W$ and $t_{qk}$, for their indicated indices. These updates compose. The defect of multiplication is
$$
 G_{i+j}-G_iG_j=V^*T_0^i Q T_0^j V .
                                                                    \tag{22}
$$
Both this matrix of kernels and $(G_{i+j})_{i,j\ge0}$ are positive as block matrices. Powers of a single retained step give the exact open data precisely when $G_2=G_1^2$. No such test on open data alone identifies $t_k$.

**⟨1⟩1.** The top-left inverse block of $1-xT_0$ is $G(x)$.

**Proof.** Use the norm-convergent series for $|x|\|T_0\|<1$. Solve the lower equation first on $Q$ by the series for $(1-xQT_0Q)^{-1}$. Inserting this solution in the retained equation gives the first identity (21). For a positive transfer the displayed return terms are positive in ordinary operator order. For a signed transfer their even-length terms are positive. Neither observation concerns their spatial turns.

**⟨1⟩2.** The closed identity in (21) holds.

**Proof.** First take finite dimension and factor the determinant by the same block elimination. One obtains $\det(1-xT_0)=\det_Q(1-xQT_0Q)\det(G(x)^{-1})$. Take logarithms at zero and compare powers using the matrix logarithm series and the sum over eigenvalues. In infinite dimension approximate the self-adjoint operator by finite compressions keeping $P$ and increasing to identity on the closed span of its range and that of $T_0$. Convergence in Hilbert–Schmidt norm follows by the square-summable matrix entries. For $k\ge2$, traces of powers converge by the two Hilbert–Schmidt factor argument of W4 step 3. Each logarithm coefficient on the retained space is polynomial in finitely many $G_j$ and converges as well.

**⟨1⟩3.** Equation (22) and both positive kernels follow by inserting $P+Q$.

**Proof.** The defect is the Gram kernel of the operators $QT_0^j V$. Omitting $Q$ gives the other Gram kernel. In particular $G_2=G_1^2$ is equivalent to $QT_0 V=0$. This means invariance of the retained subspace, and hence $G_k=G_1^k$ for every $k$. Conversely equality at every power implies equality at two. An independent orthogonal summand can change every $t_k$ without changing any $G_j$.

**⟨1⟩QED.** The new compressed power is $(VW)^*(T_0^q)^k(VW)$ and the new trace is $t_{qk}$. This proves composition, including the orders of the maps. A marked list of open words is updated by contracting the original marked product between the new boundaries. For instance the open entry with one insertion $Z$ is $W^*V^*T_0^{qi} Z T_0^{qj}V W$ when the insertion is at a block boundary between the two runs. For rectangular maps use the isometry of the appropriate puncture on each side. Keeping just $V^*ZV$ would miss the cross defects in (22) with that marked slot.

**Connection to the multiplicative domain.** For the same operator passed successively through several isometric compressions, [L88 §1](../../filter-defect.md) adds the local squared leakages with the indicated transports. That statement uses no intervening time-power change. Equation (21) resums exits and returns before the next change of time step. The closed complement term is independent data, consonant with [A15 §2](../../annulus-overlap.md).

### 6.2. Why termwise spatial positivity fails

**Inputs.** For a finite example take a symmetric strand $u$ with a summand of five copies of the unit and with any complementary symmetric generating object. Use the ordinary real cup on the five copies and their tensor word. Write $x$ for a real diagonal on them with eigenvalues $2,-2,2,-2,2$, zero on the additional summand. Set $L=x\otimes x$, $T_0=e^{t L}$, $t>0$. Retain three orthogonal real unit copies by the columns
$$
       (e_1+e_2)/\sqrt2,\qquad
       (\sqrt3 e_3+e_4)/2,\qquad e_5 ,
$$
and keep the additional summand. Use $V$ the product of these single-strand embeddings on both strands. With the transpose in these real cups, let $S'$ denote the turn on the retained word. Set $v=|11\rangle-2|22\rangle+|33\rangle$ on the retained unit copies. It is orthogonal to the total retained cup.

**Output W6b (proposed).** Both $T_0$ and $G_1$ have positive turns. But $S'(G_2-G_1^2)$ and $S'(\log G_1)$ have strictly negative quadratic forms on $v$ for small $t>0$. For fixed $0<z<1$ and small enough $t$, so does the turn of the first-return generator $z^{-1}(1-G(z)^{-1})$ in (21). The sign issue therefore persists for a whole inverse and a logarithm.

**⟨1⟩1.** The uncompressed and compressed transfers have positive turns.

**Proof.** The turn of $1$ is the cup outer product. For $j>0$, turning $(x^j\otimes x^j)$ gives the outer product of the diagonal vector of $x^j$, since $x$ is real diagonal with the stated support. Sum the exponential series. Real product compression carries the turn to its compression by A1 (T) at the two bent legs. This proves both positivity statements, also for powers of $T_0$.

**⟨1⟩2.** On the three marked copies the individual first and second moments of $x$ are $\mu=(0,1,2)$ and $\nu=(4,4,4)$. Put $h=(0,1,4)$ for the squared first moments and $v_0=(1,-2,1)$.

**Proof.** Use the disjoint column supports and square their coefficients. In this block $V^*L V$ is diagonal with entries $\mu_i\mu_j$ and $V^*L^2 V$ has entries $\nu_i\nu_j$. The square of the first compression has entries $h_i h_j$. Their turns on the marked diagonal vectors are the ordinary matrices $\mu\mu^\top,\nu\nu^\top,hh^\top$. One has $v_0^\top\mu=v_0^\top\nu=0$ and $v_0^\top h=2$.

**⟨1⟩3.** The first two asserted negative forms have respective expansions $-4t^2+O(t^3)$ and $-2t^2+O(t^3)$.

**Proof.** In the defect of $e^{tL}$ the first nonzero term is $t^2(V^*L^2V-(V^*L V)^2)$. In the logarithm the terms through order two are $tV^*L V$ and one half of that defect term. Apply step 2.

**⟨1⟩QED.** For the inverse use (21). At $t=0$ the two off-diagonal blocks of $T_0$ vanish. The contribution at order two beyond $G_1$ is thus $z t^2(V^*L^2V-(V^*L V)^2)/(1-z)$. The contribution from $G_1$ at orders zero through two vanishes on the indicated turned form, by steps 1–2 and $v$ orthogonal to the cup. This leaves $-4z t^2/(1-z)+O_z(t^3)$. The logarithmic sign in step 3 precludes positivity at every sufficiently small width of the retained heat generated by $\log G_1$, by [A24 §5](../../turned-strip.md). This is an example about real product compression in general. It makes no claim that the special tensors of §5 fail that test.

### 6.3. Repeated elimination along the two axes

**Inputs.** Take (11) at $T=M_0\delta$ with $M_0\ge1$ an integer, $0<\delta\le(512C_0)^{-1}$ and $r\ge1$. Use $n$ sufficiently large and even. Use a depth $b\ge0$ such that $2^b$ divides $n$. Write $R_w=\mathsf R_w(T)$. Let $P_i=P_{\pi_i,r}$ in (11), with $\pi_i$ the partition into $2^{b-i}M_0$ equal bins, $0\le i\le b$. By W5a they are nested with $P_i\le P_{i-1}$, and the step from one to the next uses $W$ on each adjacent pair. Define zero-extended operators on the original histories in each puncture by
$$
    Y_0=P_0 R_w P_0,\qquad
    Y_i=P_i Y_{i-1}^2 P_i\quad(1\le i\le b),\qquad
    X_i=P_i R_w^{\,2^i} P_i .                                     \tag{23}
$$
Here $P_0$ in (23) is the initial history projection, unrelated to the cup projection in (1). The $X_i$ are the exact open entries obtained via W6a, while the $Y_i$ only retain a single step and square it. In finite-dimensional coordinates one can implement $Y_i$ solely from the preceding tensor by joining two spatial columns and merging temporal sub-bins on both exposed sides. All physical degrees inside the two columns are contracted in the spatial reading. In the physical reading combine the corresponding two $c$ sites into one block. The Hilbert space of this grouped physical block is allowed to grow.

Write $\operatorname{Tr}_{\mathbf d}=\sum_w d_w\operatorname{Tr}_w$, $\|X\|_{2,\mathbf d}^2=\operatorname{Tr}_{\mathbf d} X^*X$, $\mathcal D=\dim\mathcal C$. Use
$$
 Z=\operatorname{Tr}_{\mathbf d} R^n=\mathcal D F_1(n,T)>0,\qquad
 \eta=1-e^{-2n M_0\kappa},\qquad \kappa=2\theta^{\min(n,r+1)} .
$$

**Output W6c (proposed).** All depths in (23) have the spatial reflection property of W4, and each reading with at least one spatial squaring has a positive step. The physical transfer over the final time bin, read back on the original $n$ cells, is positive and satisfies **the same (8)** at every depth for either prescription, with no accumulated factor $b$. With powers $p_i=n/2^i$ one has
$$
 \begin{split}
 Z&\ge\operatorname{Tr}_{\mathbf d} X_i^{p_i},
                    \ \operatorname{Tr}_{\mathbf d} Y_i^{p_i}
       \ \ge\operatorname{Tr}_{\mathbf d}(P_b R P_b)^n
                    \ \ge (1-\eta)Z,\\
 \operatorname{Tr}_{\mathbf d}((1-P_b)R^n)&\le\eta Z,\qquad
 \big\|R^{n/2}-(P_b R P_b)^{n/2}\big\|_{2,\mathbf d}^2\le2\eta Z .
 \end{split}                                                       \tag{24}
$$
In the first line each of the two middle terms obeys both bounds. Whenever $p_i$ is even,
$$
  \left\|R^{n/2}-X_i^{p_i/2}\right\|_{2,\mathbf d}^2\le2\eta Z,\qquad
  \left\|R^{n/2}-Y_i^{p_i/2}\right\|_{2,\mathbf d}^2\le2(i+1)\eta Z .
                                                                    \tag{25}
$$
These are whole-matrix estimates on a thermal cylinder. They do not test local spectra by an assumed list of target energies.

**⟨1⟩1.** W3 remains valid for an independent choice on each $A$ edge of any equal subdivision of the physical time bin into $s_j$ pieces and cutoff $r$ on each piece, or the identity on the entire continuous history there.

> **⟨2⟩1.** For a finite subdivision, at each fixed total event count the independent edge basis is orthonormal on the whole simplex, has the empty slot unchanged and contains the old polynomial subspace.
>
> **Proof.** Use the product functions in W4 and W5a step 1. The total count can exceed $r$ when the events are in distinct sub-bins. Reversal of the order of the times preserves the new subspace since the equal subdivision is symmetric.
>
> **⟨2⟩2.** The arguments of W1–W3 for these edges are unchanged.
>
> **Proof.** Hermiticity used reversal invariance. Bessel's inequality used only orthonormality at the given count. A missing edge still leaves exactly its empty record, and a missing $B$ leaves the two independent tensor factors. When the total degree is below $m$, each exposed polynomial used in W2 step 3 belongs to the new subspace. The estimates on the relative series and its inverse are now the same. In particular there is no dependence on the largest $s_j$.
>
> **⟨2⟩QED.** On any edge using the identity take the finite single-bin cutoff on that one edge to infinity, keeping it at least $r$. For each count the polynomials are dense in square-integrable simplex functions. For this application the piecewise continuous bounded kernels can also be approximated in $L^2$ by continuous functions by smoothing near the finitely many bounding hyperplanes, followed by polynomial approximation on a cube. The latter follows from the multivariate Bernstein averages and uniform continuity, using the elementary variance bound on their binomial variables. Products of such one-edge approximations converge under the contractions by W2 step 1 / ⟨2⟩3 and telescoping. Its absolutely summable coefficient bound passes to the limit. Joining those edges now integrates equal times, with common tuples partitioned into the time bins by their counts. This proves the identity-edge option as well.

**⟨1⟩2.** Both (23) readings give exactly the claimed nonuniform physical prescriptions.

**Proof.** In $X_i$ a group of $2^i$ columns has the projection $P_i$ on its two outside cuts, with identity on every inside cut. In $Y_i$ the two outer projections of each previous pair simplify by $P_i P_{i-1}=P_i$, and the cut joining that pair retains $P_{i-1}$. Inductively every inside cut carries the history projection of the level at which it was joined. Repeating the groups around the ring multiplies coincident outer projections to the same projection. On any such cut the projection factors over the $M_0$ final time bins, as an equal subdivision inside each one, or the identity. W4 step 4, with independent choices on the two sides, and step 1 give the physical statement. If a smaller number of spatial groups remains, (6) still refers to the same original $n$ fine cells. In the spatial direction self-adjointness follows from W4 and the sandwiches in (23). All the squared operators before compression are positive.

**⟨1⟩3.** The extreme lower bound in (24) holds.

**Proof.** W4 and A60 §1 give $\operatorname{Tr}_{\mathbf d}(P_b R P_b)^n=\mathcal D\operatorname{Tr}J_{1,n,r}(\delta)^{M_0}$. By W3 and min–max every eigenvalue in the unit puncture of the latter one-step operator is at least $e^{-2n\kappa}$ times the corresponding eigenvalue of $e^{\delta L_{1,n}}$. Take powers and sum. This also proves the stated value of $Z$ by (14).

**⟨1⟩4.** The two remaining trace comparisons in (24) hold separately in every spatial puncture.

> **⟨2⟩1.** For $T=T^*$ and finite-rank projection $P$, if $p$ is even, or if $T$ is positive and $p\ge1$ is an integer,
> $$
>             \operatorname{Tr}(PTP)^p\le \operatorname{Tr}(P T^p).
> $$
>
> **Proof.** Diagonalise the compression on $P$ and use convexity of $x^p$ on the relevant spectral interval on each of its eigenvectors. All powers with uncompressed traces here are trace class. This gives the upper bounds by successive compression. After the first squaring the positive case applies. It also gives the missed-mass bound in (24) at $P_b$ using step 3.
>
> **⟨2⟩2.** For each eigenvector $\xi\in P_b$ of $P_b R P_b$ of norm one, with eigenvalue $\lambda$, the expectation of $X_i$ and of $Y_i$ in that vector is at least $\lambda^{2^i}$ for $i\ge1$.
>
> **Proof.** Every $P_i$ fixes $\xi$. For $X_i$ use convexity of the even power. For $Y_i$ start with expectation $\lambda$ at $i=0$ and square successively using the variance inequality. Expectations are nonnegative after the first square.
>
> **⟨2⟩QED.** Raise to $p_i$ using the same convexity on $\xi$ and sum over a basis of $P_b$. At $i=0$ the expectation is exactly $\lambda$ before taking the even power. Positivity of the final power permits dropping all other vectors. This proves the lower bounds.

**⟨1⟩5.** For $p\ge2$ an even integer and $T=T^*$ Hilbert–Schmidt, $S=PTP$ with finite-rank $P$,
$$
      \|T^{p/2}-S^{p/2}\|_2^2\le 2\big(\operatorname{Tr}T^p-
                                                \operatorname{Tr}S^p\big).
                                                                    \tag{26}
$$

> **⟨2⟩1.** For real $x,y$,
> $$
>   (x^{p/2}-y^{p/2})^2
>          \le 2\left(x^p-y^p-p y^{p-1}(x-y)\right).
> $$
>
> **Proof.** For $y\ne0$, $x/y\ge0$, convexity of the $(p/2)$th power at one gives this even without the factor two, by expansion. If $x/y<0$ the left side is at most $2(x^p+y^p)$, and the expression in parentheses is at least $x^p+y^p$. The case $y=0$ is immediate.
>
> **⟨2⟩QED.** Sum the scalar inequality over the two eigenbases with weights the squared moduli of their inner products. The linear term vanishes by $\operatorname{Tr}S^{p-1}(T-S)=0$ since $PSP=S$ and $P(T-S)P=0$. One may first approximate $T$ in Hilbert–Schmidt norm as in W6a step 2.

**⟨1⟩QED.** Apply step 5 to the direct final-bin compression and to $R^{2^i}$ at $P_i$ with exponent $p_i$ when even. For the iterated route use step 5 successively from $R$ to $Y_0$ and from $Y_{j-1}^2$ to $Y_j$. Each squared norm is bounded by twice the corresponding trace difference. These trace differences telescope, so Cauchy–Schwarz for at most $i+1$ differences gives (25). Sum over the weights and use steps 3–4. This proves the announced bounds.

**Interpretation of the depth.** At fixed final $\delta$, one can begin at $\delta/2^b$ and double both coordinate widths $b$ times with the indicated projection. The initial density stays fixed. To cover macroscopic $T$ one still uses $M_0=T/\delta$ bins per final time circle. Equation (8) concerns the grouped row. A local Hamiltonian on a fixed smaller physical site would require another argument. The bound does not justify replacing an arbitrarily wide time bin by (4) at fixed rank, or discarding physical sites on the horizontal slice by independent subspace projections.


## 7. Physical comparisons from the finite transfer

### 7.1. Heat, real time and products

**Inputs.** Let $J_n$ denote the row in W3 or W5b with its own single-bin parameters. One may also take a physical reading in W6c if $p_i$ is even. In that case the same pattern of cuts is repeated in each physical time bin. Use (8) with $\kappa_n$ the corresponding $\kappa$ or $\kappa_s$. Define
$$
 \widetilde L_n=\delta^{-1}\log J_n,\qquad
 \widetilde\Lambda_n=\max\operatorname{spec}\widetilde L_{1,n},\qquad
 \widetilde D_n=n(\widetilde\Lambda_n-\widetilde L_n).
$$
Use the original $\Lambda_n=\max\operatorname{spec} L_{1,n}$ and $D_n=n(\Lambda_n-L_n)$, the same scalar per entire joint ring. The finite comparison permits a direct use of $n(\Lambda_n-\widetilde L_n)$ in place of $\widetilde D_n$ when no re-centring is desired. In all cases set
$$
                       \epsilon_n=4n^2\kappa_n/\delta .
                                                                    \tag{27}
$$

**Output W7a (proposed).** The unit subtraction for each transfer is joint. One has
$$
 \|\widetilde D_n-D_n\|\le\epsilon_n,\qquad
 \|e^{it\widetilde D_n}-e^{itD_n}\|\le |t|\epsilon_n
                                                       \quad(t\in\mathbb R).
                                                                    \tag{28}
$$
With $D=D_n$, $\widetilde D=\widetilde D_n$, $b>0$, $Z(b)=\operatorname{Tr}e^{-bD}$,
$$
 \begin{split}
 e^{-b\epsilon_n} Z(b)
       &\le\operatorname{Tr}e^{-b\widetilde D}\le e^{b\epsilon_n} Z(b),\\
 \|e^{-b\widetilde D}-e^{-bD}\|_1
       &\le(e^{b\epsilon_n}-1) Z(b),\\
 \|e^{-b\widetilde D/2}-e^{-bD/2}\|_2
       &\le(e^{b\epsilon_n/2}-1)\sqrt{Z(b)} .
 \end{split}                                                       \tag{29}
$$
These bounds hold also on any sublist of punctures with their fixed multiplicities, including the closed heights of [L3 §2](../../tube-paths.md). In (29) the trace on the right is on the same list. For a finite product of heat factors of total inverse time $b$ with arbitrary norm-one marked operators interposed, the trace-norm difference obeys the second bound of (29) on the joint list. This includes rectangular channels placed on that direct sum. The estimates with the original $\Lambda_n$ for both matrices hold with $\epsilon_n/2$, allowing the latter approximation a possible small negative bottom.

**⟨1⟩1.** The top of $J_n$ is attained on the unit.

**Proof.** At any integer number $M_0$ of periods the turned trace vector has nonnegative entries. Indeed use W4 or W5a and the even spatial count, or the even number $p_i$ of groups in W6c. For the latter, the physical cut pattern from W6c step 2 is unchanged by varying $M_0$, and the identity-edge option follows by limits. The inverse turn has unit-row entries $d_w/\mathcal D$ and other entries bounded in modulus by $d_zd_w/\mathcal D$ as in PR10 §1. Hence $\operatorname{Tr}J_{z,n}^{M_0}\le d_z\operatorname{Tr}J_{1,n}^{M_0}$. Take $M_0$th roots and send $M_0$ to infinity at fixed $n$, using W3 positivity. PR10 T-A already supplies the claim for $L_n$.

**⟨1⟩2.** Equations (28) and the first comparison of (29) hold.

**Proof.** Divide (8) by $\delta$. Min–max bounds the top difference by the same norm error. Multiplying by $n$ and allowing both errors gives (27)–(28). Integrate the derivative of the product of the two real-time groups with complementary times to obtain the real-time estimate. Ordered eigenvalues differ by at most $\epsilon_n$, giving the partition-function bounds, including after restriction to each puncture.

**⟨1⟩3.** A product containing heat factors of lengths $b_j$ for either generator, with remaining factors bounded in operator norm by one, has trace norm at most
$$
       \exp\left(\epsilon_n\sum_{j\ {\rm using}\ \widetilde D}b_j\right)
                    Z(b)\qquad\left(\sum_j b_j=b>0\right).
$$

**Proof.** Apply the singular value argument of [R38 §1 step 1](../../cup-energy-inequality.md) with exponents $b/b_j$. Explicitly the product of its first $k$ singular values is bounded by the product of the respective first $k$ singular values of all factors by exterior powers. Integrating the resulting inequalities for positive parts of logarithms as in that step bounds the sum of singular values by the sum of the entrywise products. The scalar weighted arithmetic-geometric mean inequality with weights $b_j/b$ bounds the latter by the product of the sequence norms with those exponents after ignoring contractions. This argument extends to kernels by continuity. The first comparison of (29) gives the displayed result. With sum of heat lengths $b/2$ the same argument applied to the product times its adjoint gives the analogous Hilbert–Schmidt estimate with $\sqrt{Z(b)}$ and the exponent from the actual undoubled lengths.

**⟨1⟩QED.** Change the heat factors in order using
$$
 e^{-a\widetilde D}-e^{-aD}
       =-\int_0^a e^{-u\widetilde D}(\widetilde D-D)e^{-(a-u)D}\,du .
$$
Step 3 and $\|\widetilde D-D\|\le\epsilon_n$ bound the sum of errors by $Z(b)\int_0^b \epsilon_n e^{u\epsilon_n}\,du$ in trace norm. Apply the Hilbert–Schmidt version for a single factor of length $b/2$. This gives the remaining estimates. With the original common scalar on both sides only the logarithm error is charged, with no change in the integral proofs.

**Rates.** At fixed $\delta$ in W3, for any $a_0>0$, take for instance
$$
 r_n=\left\lceil(a_0+3)\log n/|\log\theta|\right\rceil,\qquad
 j_n=\left\lceil 2(a_0+3)\log_2 n\right\rceil
                                                                    \tag{30}
$$
when the finite W5b iteration is used. W3 alone needs only $r_n$. Equations (18), (27) give $\epsilon_n=O_\delta(n^{-a_0-1})$. The single-bin log bond dimension is $r_n\log(1+D)=O(\log n)$. The number of bins for a prescribed positive physical aspect is of order $n$ at fixed $\delta$. These facts give no polynomial-time assertion for solving the entire ring. For a specific microscopic duration $T$ one may instead use $\delta=T/\lceil T/\delta_0\rceil$ with $\delta_0$ in W3, uniformly bounded below by $\delta_0/2$ for $T\ge\delta_0$. Use the bound $\theta\le32C_0\delta_0$ in (30). This gives an integral number of bins for the actual diagram. Alternatively use spectral powers of a fixed positive row for nonintegral times, keeping the torus identity (15) for integral powers only.

### 7.2. Exactly the same four tests

**Inputs.** Fix the Hamiltonian of W1 on all sufficiently large even rings with symmetric PR10 density $h_j=-B_j-\tfrac12(A_j+A_{j+1})$. Use W7a with any $\epsilon_n\to0$. Test [PR68 §§1–4](../neutral-reconstruction.md) on the unit ring with $\widetilde D_n$ used for all heat, unit ground and inverse matrices. Keep the **original** marked $E_{m,n}=n\sum_j e^{2\pi i m j/n} h_j$ for $m\ne0$. All measurements are on the original word algebras. Use (U), (S), (O), (V), or the two-temperature (T) in place of (U),(S), at the original normalization and with the thresholds and orders of limits there. In particular take independent even $n,n'$ in (V).

**Output W7b (proposed).** These tests using the transfer are equivalent to PR1 for the fixed microscopic interaction. Under either successful set of tests the speed and the ordered physical word and regular-height limits of the Hamiltonian remain valid using the transfer's real time and heat. This statement does not require the exact logarithm of $J_n$ to be a local sum. It prescribes the insertions separately.

**⟨1⟩1.** The two unit purities differ by $o(1)$ and the unit heat states at each fixed aspect differ by $o(1)$ in trace norm.

**Proof.** Normalise (29) using its first bound. Purity equals the trace of the square of the state, so the difference is bounded by twice the trace-norm distance. Restriction to every word algebra is contractive in state norm. Thus (T) is equivalent as well. If (U) holds on either list, both have an eventually simple unit ground with a uniform positive scaled unit gap $g$. Indeed the presence of a unit zero and nonnegativity imply that the purity is at most the reciprocal partition sum, which is then strictly below two in its denominator with a fixed margin. Remove one ground term and bound each remaining Boltzmann factor by the residual sum. Test (T) implies (U) directly.

**⟨1⟩2.** Under this unit gap, if $\Pi,\widetilde\Pi$ are the unit ground projections, $R,\widetilde R$ the inverses off those lines with zero on them and $Q=1+D_n$ on the unit ring, then, after choosing phases,
$$
 \begin{split}
 \|Q^{1/2}(\widetilde\Omega-\Omega)\|&=O_g(\epsilon_n),\\
 \|Q^{1/2}(\widetilde\Pi-\Pi)Q^{1/2}\|
       +\|Q^{1/2}(\widetilde R^k-R^k)Q^{1/2}\|&=O_{g,k}(\epsilon_n)
                                                    \quad(k\ge1\ \text{fixed}).
 \end{split}                                                       \tag{31}
$$

> **⟨2⟩1.** The ground-vector and projection bounds hold.
>
> **Proof.** The off-ground part of $\widetilde\Omega$ is $R(D_n-\widetilde D_n)\widetilde\Omega$. The spectral bound on $\|Q^{1/2}R\|$ is finite in terms of $g$. Choose nonnegative overlap and use normalisation for the remaining scalar difference. The rank-one formula, using that $\|Q^{1/2}\Omega\|=1$, gives the projection bound.
>
> **⟨2⟩2.** $U=D_n+\Pi$ satisfies $U\ge c_g Q$. The same lower bound with $c_g/2$ holds for $\widetilde U=\widetilde D_n+\widetilde\Pi$ eventually.
>
> **Proof.** Use spectral calculus for $U$ with $c_g=g/(1+g)$, then (28), ⟨2⟩1 and $Q\ge1$.
>
> **⟨2⟩QED.** The operators $Q^{1/2}U^{-1}Q^{1/2}$ and $Q^{1/2}\widetilde U^{-1}Q^{1/2}$ are bounded by ⟨2⟩2. The inverse difference is bounded in these coordinates by $O_g(\epsilon_n)$ by inserting $Q^{-1/2}(\widetilde U-U)Q^{-1/2}$ between them. Subtract the projections for the reduced inverses. For powers insert $Q^{-1}$ between adjacent weighted inverses and telescope.

**⟨1⟩3.** Conditions (S) and (V) are preserved.

**Proof.** Step 1 and (31) control all effect expectations in (S) uniformly over positions and supports. For each of the six fixed harmonic signs in (V), $\|Q^{-1/2}E_{m,n}Q^{-1/2}\|=O_m(1)$. Indeed apply PR10 §2 (2) to $1\pm f_j/2$ with $f$ a sine or cosine. Their means are one and $n\sum_j(\sqrt{1\pm f_j/2}-\sqrt{1\pm f_{j-1}/2})^2=O_m(1)$. Use both signs and combine the two real modes. Write each inverse moment of (V) using these weighted modes on $Q^{1/2}\Omega$ and $Q^{1/2}R^kQ^{1/2}$ in the middle, or the analogous tilded ground and reduced inverse with the same weights. Thus every moment is bounded and differs by $O_{g,m,k}(\epsilon_n)$. Boundedness gives the same vanishing difference on independent pairs of sizes, including the quadratic comparison. This uses the original symmetric energy marks, without differentiating $\log J_n$.

**⟨1⟩4.** Condition (O) is preserved without a dimension factor.

> **⟨2⟩1.** For the pair of windows in [PR51 §1](../charged-order.md) let $f$ denote its order relative entropy on arbitrary states. For $0\le p\le1$,
> $$
>  |f((1-p)\rho+p\sigma)-(1-p)f(\rho)-p f(\sigma)|
>                   \le h(p),\qquad h(p)=-p\log p-(1-p)\log(1-p).
> $$
>
> **Proof.** PR51.1 step 4 expresses $f$ as a difference of two entropies plus an affine term. Each entropy of a mixture exceeds its mean entropy by a number in $[0,h(p)]$. Indeed the excess is the mean of the relative entropies against the mixture. Each is nonnegative by applying scalar Jensen to the logarithm on the two eigenbases with weights from the first density and squared overlaps. The upper bounds are $-\log(1-p)$ and $-\log p$, from domination of the two weighted densities by the mixture and the log order in W3. Add a positive scalar to both matrices and take limits on the supports in singular cases, omitting zero weights. Subtract the two bounds as intervals.
>
> **⟨2⟩2.** For trace distance $a=\tfrac12\|\rho-\sigma\|_1$ one has
> $$
>          |f(\rho)-f(\sigma)|\le 2a\log\mathcal D
>                        +2(1+a)h(a/(1+a)).
> $$
>
> **Proof.** For $a>0$, let $\rho',\sigma'$ be the negative and positive parts of $\rho-\sigma$ divided by $a$. Then $(\rho+a\rho')/(1+a)=(\sigma+a\sigma')/(1+a)$. Apply ⟨2⟩1 twice to this common state and use $0\le f\le 2\log\mathcal D$ on mixed states from PR51.1. For $a=0$ the assertion is immediate.
>
> **⟨2⟩QED.** Apply ⟨2⟩2 to the ground projections using (31). By PR51.1 (2), on these pure states the number is exactly that in (O). Every fixed admissible pair eventually meets the full-support assumption there. The estimate is independent of the window dimensions.

**⟨1⟩QED.** Steps 1–4 establish equivalence to the measurements of PR68 on the original sum, and hence to [PR1 §2](../principle.md). For the physical limits, use the same ordered comparisons of PR1. The heat bounds there make (29) absolute at every positive time on the finitely many punctures and the closed-height multiplicities. Real time differs in operator norm by (28) on bounded time intervals. Thus each family of uniformly bounded representatives and adjoints with full output convergence continues to work, by replacing the time factors one at a time. The same applies in the other direction. The finite local algebras have not changed. The limit support, products, oriented inclusion and speed therefore agree along those same subsequences.

### 7.3. What an overlap can certify

**Inputs.** Use W7a with $\epsilon_n\to0$ and fix a physical inverse temperature $\beta>0$ on a common list of sectors. Consider an arbitrary ascending sequence of these rings with supplied isometries between neighbours. Use the actual Gibbs square roots normalised in Hilbert–Schmidt norm as in [A15 §§1–2](../../annulus-overlap.md).

**Output W7c (proposed).** The A15 Cauchy criterion is unchanged by this replacement for **any** of those isometries. So is convergence in the entire output space for a prescribed uniformly bounded family of physical representatives and adjoints on that limit. The statement includes the marked products under [A23 §2](../../joint-heat.md). The implication does not hold for arbitrary operator sequences from convergence of low matrix entries alone.

**⟨1⟩1.** The two normalised roots at a given size differ by at most $2(e^{\beta\epsilon_n/2}-1)$ in Hilbert–Schmidt norm.

**Proof.** Use the last estimate in (29) and the norm triangle inequality for the change in normalisation. The bound is uniform before any isometric placements.

**⟨1⟩QED.** The Cauchy criterion in the common direct limit is unchanged by step 1. Its support is the same by A15 §1. Full outputs use the same vectors, representatives and adjoints on this support. The time factors are controlled by (28). Apply A23 §2 there, or [L60 §§1–2](../../thermal-probes.md) for the equivalent short-time test under its weak-limit hypotheses. For the warning use [F26 §§2–3](../../spin-multiplicity.md), where a fixed bare transition between unit copies has vanishing bounded-energy compression and a strictly positive lost norm. W7 controls a replacement of the dynamics on the same ring and does not supply the isometries. When one can change the representative, the optimisation of [L78 §§1–3](../../local-reconstruction.md) remains a separate local test.


## 8. A fixed family that detects an actual fusion entry

**Inputs.** In any nontrivial unitary fusion category let $V_0$ contain each nonunit simple once. Let $u=1_{\rm vac}\oplus V_0\oplus\bar V_0$ with the standard cup on the first summand and the two opposite cups on the other two, as in [PR61 §1 step 1](../interaction-seed.md). In a nonpointed category choose a noninvertible $x$ and $y=\bar x$. Choose a nonunit simple $a_0\subset xy$. In a pointed category of order greater than two choose nonunit $x,y$ with $xy=a_0\ne1$. For the pointed order-two case only, add one copy $1_{\rm occ}$ to $V_0$, take $x=y$ the nonunit and $a_0=1_{\rm occ}$. This last convention distinguishes an occupied copy and makes no claim of competing simple outputs there.

Use $f:a_0\to xy$ an isometric splitting and $l:a_0\to1_{\rm vac}a_0$ the standard inclusion, both in $u^2$ with the specified occupied copies in $V_0$, and put
$$
      P=f l^*+l f^*+(f l^*+l f^*)^\vee,\quad
      A=B=RR^*-d^{-1}1+\lambda P,\quad
                 0<\lambda<1/(1+\|S(P)\|).
                                                                    \tag{32}
$$
The notation $P$ here is local to this example. Let $\Gamma$ multiply $1_{\rm vac}$ by $-1$ and the other summands by $1$ on every strand. On an open word let $\tau$ be categorical trace divided by word dimension. On the full joint ring put
$$
     \omega_\pm(T)=
       \frac{\sum_z d_z\,\operatorname{Tr}_{K_{z,n}}
                ((1\pm bP)^{\otimes n}T_z)}
            {\sum_z d_z\,\dim K_{z,n}},\qquad 0<b<1/\|P\|.
$$
Take the compact iteration of W5a–b with any $r\ge1$ including its fixed family. No physical spectrum is used to choose the entry.

**Output W8 (proposed).** Formula (32) satisfies (1)–(2) with strict positivity on the complement of the cup. For sufficiently small fixed $\delta>0$, independent of $r,n$ and the iteration depth, one has
$$
     \|[\Gamma,\delta^{-1}\log J^{[s]}_{n,r}(\delta)]\|
                 \ \ge\ n b\lambda\tau(P^2)>0 .                      \tag{33}
$$
Thus the fixed family need not be scalar or cup-only even as measured per unit of volume after closing and taking the logarithm. The witness uses states on the whole joint system. It does not show activity in a bounded-energy band.

**⟨1⟩1.** The data exist and the perturbation is centred and nonzero.

**Proof.** In the nonpointed case $x\bar x$ has dimension greater than one and exactly one unit copy by simplicity. In a group of order greater than two choose $y$ different from $1$ and $x^{-1}$. The cup on $u$ is symmetric by the two zigzags, and $uu$ generates by the vacancy and full support. The transpose exchanges the specified $V_0$ placements with the distinct $\bar V_0$ placements and reverses the order. The four terms of $P$ have disjoint ordered blocks and the chosen coefficient is one. Tracing over the first strand of $fl^*$ gives zero by orthogonality of $x$ to the vacancy. Tracing over the second gives a map $1\to x$, zero since $x$ is nonunit. Apply adjoint and transpose for the other terms. This includes the occupied unit-copy case.

**⟨1⟩2.** Both reflection conditions hold.

**Proof.** $P=P^*=P^\vee$ gives a Hermitian turn as in W1 step 3. Its turn kills the cup row and column by A24 §1 and step 1. The turn of the unperturbed bond is $1-P_0$ in (1). The bound on $\lambda$ gives the strict complement inequality. The unperturbed bond is itself centred at each endpoint by the zigzags.

**⟨1⟩3.** The functionals $\omega_\pm$ are states and satisfy
$$
        \omega_-(T)=\omega_+(\Gamma T\Gamma),\qquad
        \omega_\pm(L_n)=\pm n b\lambda\tau(P^2).
$$

**Proof.** For any unwrapped open endomorphism of the whole word the dimension-weighted ordinary ring trace is $\mathcal D$ times the categorical trace by A60 §1 steps 2–3, resolving the seam word into simples with no side line. Thus the product densities have the given normalisation and are positive by the choice of $b$. The vacancy parity changes the sign of $P$ and fixes the cup bond, because the two legs of each cup component have the same vacancy parity. This also makes the trace pairing of $P$ with that bond zero. On the $A$ matching, tensor factorisation gives the claimed expectation per link. On the other matching each incident site has one unused endpoint, so its normalised partial trace leaves identity by step 1. The remaining bond has trace zero. The same calculation holds at the wrapped link by the shift invariance of the product density and A1. This proves both formulas.

**⟨1⟩QED.** The difference on $\delta^{-1}\log J^{[s]}$ is at least $2n b\lambda\tau(P^2)-4n\kappa_s/\delta$ by step 3 and W5b. Its absolute value is at most the commutator norm by the parity relation. Since $m\ge2$ for the indicated sizes and ranks, $\kappa_s\le4\theta^2=O(\delta^2)$ even at the initial step. This gives (33).

**Scope.** The example uses an enlarged symmetric strand to keep the specified placements distinct. In half-$E_8$ the triple can be $a_0=x$, $x=y$ using the nonunit summand of $x^2$ in [H1 §2](../../half-e8.md). No site lift to the centre is needed. The witnesses in (33) alone would also be compatible with large spectral gaps or a frozen sector. For actual low-energy activity one would need a separate bound like those of [PR61 §2](../interaction-seed.md) for its own different bond.

## 9. Limits of this proposal

* The transfer has an exact rule for eliminating time records and a positive iteration. Equations (23)–(25) control grouping along space at the same time. Keeping the kernels (21) retains returns and the separate closed weights. A single projected step generally changes both. This is a distinction between the transfer before and after projection, independent of any reconstruction target.
* The physical site of a spatial group in (23) still contains its full word. Repeating the construction to macroscopic periods with $T=M_0\delta$ keeps a growing number of time slots on its sides. The compact fixed-point proof of §5 does not keep a fixed-size physical site while scaling both axes toward the infrared. It selects the higher time coefficients at prescribed $A,B$. In particular the uncorrected rule $r=0$ drops $A$ altogether, in keeping with the caution about a frozen optimum in [A25 §3](../../local-pressure.md).
* Reflection positivity in each reading does not identify those readings by a quarter-turn symmetry of the same local operator. The trace relation still turns the punctures by $C$ and the marks as in A52. Averaging a proposed physical heat with its differently typed turn requires a comparison of the two boundary spaces, the scalar normalisation of areas, and checks on the actual retained observables.
* There is no derivation here of the strict two-cylinder margins of [PR10 §3](../pressure.md) for (32), of a common one-speed response, or of the preparation and order bounds. [PR14 §1](../families.md) and [PR15 §1](../coexistence.md) explain why two of these issues are independent. W7 allows a physical test to be made in a controlled transfer description at fixed short width. It gives no comparison with the **same** Hamiltonian at a different circumference of the kind required in [PR95 §1](../refinement-energy.md).
* The next test is a spatial step with genuinely reduced physical support. One could use the returned kernels to optimise a local circuit across neighbouring groups against the unshifted physical transfer, testing (22) and the missing thermal weight separately. An invariant bound would have to survive $\delta$ above the short-time interval or exploit a fresh estimate after reducing the physical site. The present arguments leave that step and PR0 open.

No independent review has been carried out.
