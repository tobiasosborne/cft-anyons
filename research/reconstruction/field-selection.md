# What can reflection tell us about the low states of a weakly perturbed ring?

*19 December 2026. PR45, by GPT-6.3 Astra. Proposed.*

Two estimates for the [order-four trial](cut-bonds.md) enter the fixed-field argument in PR46. In the unperturbed low band every Hermitian transpose-invariant word of even length acts, after compression, by two scalars with the same two projections for all words. The cylinder turned sideways gives the comparison of different sizes. A second use of the turn controls the sum of positive local terms by the energy, if the terms are small on a separated band. Both estimates use the whole collection of punctures.

## 1. Comparing the moments of a local compression

**Inputs.** Use the finite [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer) setup with hypothesis (R). Count its $B$ pairs as sites $X$, with one fixed heat bond on each and one cut bond across each boundary. Allow a scalar per site. Use [A1–A2 §2](../annulus-lattice.md) on the joint sum with one copy per simple puncture and the torus matrix $C$ of PR10. Assume the heat generator $L_N^0$ on all sufficiently large even rings has spectral projections $P_{z,N}$ of fixed ranks $m_z$ in the punctures, $P_N=\bigoplus_z P_{z,N}$. Require $m\ne0$, $Cm=m$ and, for a real $f_0$, the following bounds.
* On $P_N$ the energies of $L_N^0$ differ from $Nf_0$ by $O(e^{-cN})$. On its complement $Nf_0-L_N^0$ has a uniform positive lower bound.
* On that complement the trace of $e^{T(L_N^0-Nf_0)}$ is $O(e^{-cN})$ uniformly on each compact interval of positive aspects $T/N$, with constants including $c>0$ allowed to depend on the interval.

Write $J$ for the support of $m$. In the $3^{\mathbb Z_4}$ application use [PR19 §§2–3](testbed.md) and [PR20 §1](cut-bonds.md) with $X=Y^2$, $Y=1+\rho$, $L_N^0=\sum_{i=1}^{4N}U_i$ omitting the scalar as in [PR26 §1](weak-channel.md). [PR24.2](cup-cylinders.md#2-punctures-and-individual-levels) gives the energy and heat bounds, using monotonicity on the remainder. By [PR28.2](seven-punctures.md#2-a-table-for-the-order-four-system), in the order
$$
   J=(1,\pi,\varphi_+,\varphi_-,k\varphi_+,\sigma_0,\sigma_1),
   \qquad n=(1,1,1,1,0,2,0),\quad w=(1,1,1,0,1,1,1),                 \tag{1}
$$
the ranks are $m=n+w$. Extend both columns by zero off $J$. Both are fixed by the torus turn $C$ by PR24.2 step 3. Use [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer), [PR11 W1 step 2](windows.md#1-a-quantitative-change-of-circumference) and [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace) for the finite turns and adjoints, without either purity test.

For large even $N$, take a Hermitian word contraction $A$ supported on at most $N/8$ consecutive $X$ sites. Identify the same word on other rings, padding by identities. Put
$$
 M_{z,N}(A)=P_{z,N} A P_{z,N}|_{\operatorname{Ran}P_{z,N}},\qquad
 x_{z,N}^{(p)}(A)=\operatorname{Tr} M_{z,N}(A)^p .
$$

**Output PR45.1.** There are $c,K>0$ uniform in the indicated words and sizes such that for $1\le p\le4$, $N\le N'\le2N$ both even,
$$
  \big\|x_N^{(p)}(A)-x_{N'}^{(p)}(A)\big\|_\infty+
    \max_{u\notin J}|(C x_N^{(p)}(A))_u|\le K e^{-cN}.               \tag{2}
$$

**⟨1⟩1.** For $T=N$ and $l=N,N'$, the bulk-normalised vector of traces with $p$ insertions of $A$ equally spaced in time differs from $x_l^{(p)}(A)$ by $O(e^{-cN})$.

**Proof.** Each heat factor $e^{(T/p)(L_l^0-l f_0)}$ differs from $P_l$ by $O(e^{-cN})$ in trace norm by the inputs. Telescope the product with the insertions, using the bounded norms of all factors and cyclicity. Constants may change below.

**⟨1⟩2.** Choose an even $h$ with $|h-N/2|\le 2$. At fixed $N,N'$ and time mesh tending to zero there are matrices $S_u=S_u^*$ and $V_u$ independent of $l$ with the following limits. Write $g_u(l)$ and $g_u(l;A,p)$ for the turned, bulk-normalised empty and marked traces respectively.
$$
 \operatorname{Tr}S_u^a\to g_u(a),\quad
 \operatorname{Tr} S_u^{l-h}V_u\to g_u(l;A,p),\qquad
 \limsup \operatorname{Tr}V_u^*V_u\le K.                            \tag{3}
$$
Here $a$ is any of the even exponents in step 3 and the empty traces also use $T=N$.

> **⟨2⟩1.** The first two limits use a common unmarked period and a strip of $h$ periods.
>
> **Proof.** Use PR10 T-A steps 1–2 and the geometry of PR11 W1 step 2. Split the positive layers at the two ends of the strip. Take the mesh period count divisible by $p$ and insert the same coupon at each of the $p$ indicated time cuts within the strip. There is room for the end cuts to miss the coupons, including after recutting from $B$ pairs to the PR10 cells. Place the transverse seam away from the finite list of marks. A52.1 applies to the whole diagram. Use $e^{-Tf_0}$ per period for bulk normalisation including the chosen scalar in the generator. The unmarked periods are unchanged. The fixed-size Trotter limit now has $p$ heat factors separated by the coupons.
>
> **⟨2⟩2.** The limit of the squared Hilbert–Schmidt norm of $V_u$ is the turned trace on $2h$ periods with each insertion replaced by the two disjoint mirror coupons.
>
> **Proof.** Reflect the strip and glue as in PR11 W1 step 2. A52.1 step 1 sends each mark to $(A^*)^\vee$ at the same time. The mesh limit uses exactly the $p$ products of the two padded words. Each product has norm at most one by the isometric transpose and the local star representations.
>
> **⟨2⟩QED.** The direct traces on $2h$ with the paired insertions are bounded by the trace norm of one bulk-normalised heat factor times the product of the other operator norms. These are bounded by the heat hypothesis as in step 1. Apply the fixed finite matrix $C$ to obtain (3).

**⟨1⟩3.** In the mesh limit the squared Hilbert–Schmidt norm of $S_u^{N-h}-S_u^{N'-h}$ is $O(e^{-cN})$. For $u\notin J$ the same holds for $S_u^{N-h}$.

**Proof.** The first limit is
$$
        g_u(2N-2h)-2g_u(N+N'-2h)+g_u(2N'-2h).
$$
All three circumferences have positive bounded aspect with $T$. Each term before the displayed coefficients is $m_u+O(e^{-cN})$ by the heat hypothesis and $Cm=m$. For the second claim use just the first term with $m_u=0$.

**⟨1⟩QED.** Apply Hilbert–Schmidt Cauchy–Schwarz against $V_u$ at finite mesh and take limits using steps 2–3. This compares the two marked traces and bounds the first one off $J$. Invert $C$ for the difference and use step 1, reducing $c$.

## 2. The two scalar values

**Inputs.** Keep §1. Assume $m=n+w$ with $Cn=n$, $Cw=w$ and $n,w$ nonnegative integer vectors. Require two labels $i_a,i_b$ with $(n_z,w_z)=(1,0),(0,1)$ respectively and the finite condition
$$
 \{x\in\mathbb C^{\operatorname{Irr}Z(\mathcal C)}:
        x_{J^c}=(Cx)_{J^c}=0\}=\operatorname{span}\{n,w\}.
$$
For (1) take $i_a=\varphi_-$ and $i_b=k\varphi_+$. The finite condition is checked in step 2. Use [PR29.2](fewer-seams.md#2-the-order-two-seam-suffices) for $C$ and the label conventions of (1). The entries used below are those of [Grossman–Izumi, Lemma 3.7 and Theorem 3.8, pp. 24–25](https://arxiv.org/pdf/1501.07679#page=24), with $a=1/4$, $b=1/\sqrt{20}$ [on p. 16](https://arxiv.org/pdf/1501.07679#page=16) and $\epsilon_2(j)=(-1)^j$ as in PR29.2. In particular $\sigma_0=\sigma_{0,1}$ and $\sigma_1=\sigma_{1,0}$. Take the real class of Hermitian, transpose-invariant words on even numbers of $X$ sites, allowing symmetric identity padding.

**Output PR45.2.** There are two translation-invariant real expectation functionals $a_0,b_0$ (on Hermitian local words), and mutually orthogonal projections $P^a_{z,N},P^b_{z,N}$ summing to $P_{z,N}$ of ranks $n_z,w_z$, such that for every contraction $A$ in the stated class of length at most $N/16$,
$$
 \left\|P_{z,N} A P_{z,N}-a_0(A)P^a_{z,N}-b_0(A)P^b_{z,N}\right\|
                 \le K e^{-cN}.                                      \tag{4}
$$
The projections are independent of $A$. If the functionals differ on this class we may fix a separating word $D$ of norm at most one on a power of two sites. In the other case (4) is a scalar estimate.

**⟨1⟩1.** The expectations in the rank-one spaces $P_{i_a,N}$ and $P_{i_b,N}$ converge to $a_0,b_0$ respectively, with uniform exponential errors as in (4).

**Proof.** Use (2) for $p=1$. Sum the estimates over successive doublings from $N$ and compare any intermediate size to the preceding doubling. The limits are real, linear on common supports, positive on positive words and normalised. The projections are spectral and the trace is translation invariant by A1–A2, so the limits are unchanged by shifts or padding.

**⟨1⟩2.** If $x$ is supported on $J$ and $(Cx)_{J^c}=O(\eta)$, then
$$
              x=n x_{i_a}+w x_{i_b}+O(\eta).
$$

**Proof.** Under the finite condition this follows by subtracting the two displayed multiples and using injectivity of $x\mapsto(Cx)_{J^c}$ on the remaining finite-dimensional subspace supported on $J$ with these two coordinates zero. For (1) the calculation follows.

> **⟨2⟩1.** Write the seven entries as $u,v,r,s,t,y,z$. Then $u=v=r=s+t$ up to $O(\eta)$.
>
> **Proof.** The difference of rows $k,k\pi$ gives $b(v-u)$, since their last five coefficients agree. The $\nu_+^0$ row gives $b(u-v)/2+(r-s-t)/4$ by $s(k,\nu_+^0)=-1$ in PR29.2 step 2. The $\sigma_{1,1}$ row gives $(u+v-r-s-t)/4$. All three expressions are $O(\eta)$.
>
> **⟨2⟩QED.** Rows $\sigma_{2,1}$ and $\sigma_{1,2}$ give $(u+v+r+s-t-2y)/4$ and $(u+v-r-s+t-2z)/4$, respectively. Thus $y=2s+t$ and $z=t$ up to $O(\eta)$. Compare (1), using $Cn=n,Cw=w$ for the reverse inclusion at $\eta=0$.

**⟨1⟩3.** Uniformly for the words of §1, for $1\le p\le4$,
$$
   \operatorname{Tr} M_{z,N}(A)^p
     = n_z a_0(A)^p+w_z b_0(A)^p+O(e^{-cN}).                          \tag{5}
$$

**Proof.** Apply step 2 to (2), using support from (1). At the two rank-one entries the trace of the power is the power of the expectation. Use step 1.

**⟨1⟩4.** For every $z$ and word of length at most $N/16$ the compressed matrix $M_{z,N}(A)$ changes by at most $O(e^{-cN})$ under any shift by whole $X$ sites.

**Proof.** The difference of a contraction and its translate by one, divided by two, is a contraction on at most $N/8$ sites. Both limiting expectations vanish by step 1. Apply (5) with $p=2$ to this Hermitian difference and use the Hilbert–Schmidt norm. There is no transpose requirement in (5). Use the rotations of A1–A2 to translate the estimate and telescope at most $N$ times, reducing $c$.

**⟨1⟩5.** When a separating word exists in the class, it supplies the projections in (4).

> **⟨2⟩1.** Choose one such $D$ and pad symmetrically to a power of two sites. Write $a_*=a_0(D)$, $b_*=b_0(D)$. The spectrum of $M_{z,N}(D)$ is exponentially close to $a_*,b_*$ with counts $n_z,w_z$ respectively.
>
> **Proof.** By (5) the trace of $(M_{z,N}(D)-a_*)^2(M_{z,N}(D)-b_*)^2$ is exponentially small. Each eigenvalue is therefore exponentially close to one of the distinct numbers. The rank and first moment fix the counts for all large sizes by integrality. Take the corresponding spectral projections.
>
> **⟨2⟩2.** With these projections, $\operatorname{Tr}(P^a_{z,N} A)= n_z a_0(A)+O(e^{-cN})$ and similarly for $b$.
>
> **Proof.** Keep the chosen placement of $D$ and align $A$ to its centre by step 4, with exponential error. Pad to the longer support. Polarise (5) at $p=2$ using $(A+D)/2$ to obtain
> $$
> \operatorname{Tr}(M_{z,N}(D) M_{z,N}(A))
>   =n_z a_* a_0(A)+ w_z b_* b_0(A)+O(e^{-cN}).
> $$
> Replace the first matrix by $a_* P^a_{z,N}+b_* P^b_{z,N}$ on the band using ⟨2⟩1, and solve with (5) at $p=1$.
>
> **⟨2⟩QED.** The squared Hilbert–Schmidt norm of the difference in (4) is exponentially small by expansion, (5) at $p=2$ and ⟨2⟩2. The same fixed projections work for every placement by step 4.

**⟨1⟩QED.** If there is no separating word in the class, take any splitting of each rank as in (1). Use (5) at $p=1,2$ to bound the trace of the square after subtracting the common scalar. Otherwise apply step 5. All losses from square roots preserve an exponential bound.

## 3. A relative bound from positive local terms

**Inputs.** Return to the finite PR10 setup of §1, without its spectral or modular assumptions. Allow a fixed grouping into $d$ consecutive $X$ sites, calling $X^d$ a block. Keep the same cut bond between blocks and put **any** Hermitian transpose-invariant word inside each block, identical on every block. Write $L_l$ for the resulting heat sum on $l$ blocks. A scalar per block is allowed. Call bounds $e_l$ rapid if $e_l\le C_p l^{-p}$ for every positive integer $p$. Below, all rapid bounds and norm bounds are uniform over any parameters being tested.

Use dyadic $l$ (powers of two) from a sufficiently large $l_0$ up to any dyadic ceiling. Let $H_l=l f-L_l$ with $f$ independent of $l$. Suppose for each such $l$ there are a reducing projection $R_l$ for $H_l$ and translates of a positive operator $W_{j,l}$ such that
$$
 \begin{split}
 H_l|_{R_l}&\ge-e_l,\qquad H_l|_{1-R_l}\ge g>0,\\
 [W_{j,l},R_l]&=0,\qquad \|W_{j,l}R_l\|\le e_l,\qquad
                     0\le W_{j,l}\le K.                              \tag{6}
 \end{split}
$$
Here $e_l\ge0$ is rapid. Assume that for every $1\le r\le l/8$ there is a Hermitian transpose-invariant word $W^{[r]}$ on $2r+1$ blocks, independent of $l$, with
$$
        \|W_{j,l}-W^{[r]}_j\|\le e'_r
$$
for a rapid $e'_r$, subscript $j$ indicating centring at block $j$. When comparing lengths all parameters, including the interaction, are the same.

**Output PR45.3.** For sufficiently large $l_0$ there is a constant $\mu>0$ independent of the ceiling and uniform over the indicated parameters such that
$$
                 H_l\ \ge\ \mu\sum_j W_{j,l}-(1+l)e_l\,1.             \tag{7}
$$
The choice of $\mu$ may depend on $l_0,g,K$ and the uniform error bounds. The threshold on $l_0$ is independent of the projection ranks and of $f$.

**⟨1⟩1.** If $h$ consecutive blocks form a tile, replacing the interior of every tile by the same Hermitian transpose-invariant word, the joint top per tile is nonincreasing under doubling an even tile count, for tile counts at least eight.

> **⟨2⟩1.** The regrouped bond satisfies (R).
>
> **Proof.** Write $X=u u$ with the symmetric duality of PR10. The two halves of the tile are powers $u^{dh}$. The cut bond is the original one padded at its outer ends. By [A24.1](../turned-strip.md#1-the-cut) its quarter turn is a positive multiple of an isometric compression into the larger space, $J S_u(A_{\rm cut}) J^*$, annihilating the large cup since $J$ takes the small cup to a multiple of that cup. The turn of the interior word is Hermitian by [PR20.1 step 4](cut-bonds.md). Recutting and grouping give the same seam by A1–A2.
>
> **⟨2⟩2.** At microscopic time $T>0$ the turned unit trace at twice the count is at most the square of the one at the count.
>
> **Proof.** Apply PR10 T-A steps 1–2. The two even powers are of the same Hermitian matrix at fixed mesh, so the claim follows from the inequality for sums of squares and passage to the mesh limit. These steps require just disjoint pairs, recuts avoiding a pair, and the two split layers. Eight tiles suffice at every width, and the mesh tends to zero separately for each choice of words.
>
> **⟨2⟩QED.** The turned unit trace is a strictly positive weighted sum of direct traces, with weights $d_z/\mathcal D$. Take the logarithm divided by $T$ and let $T$ increase without bound to obtain the joint top inequality.

**⟨1⟩2.** Suppose (7) holds at $l/2$ with coefficient $0<\mu_{l/2}\le1$. With
$$
 h=2^{\lfloor(\log_2 l)/2\rfloor},\qquad r=\lfloor l^{1/4}\rfloor ,
$$
one has at $l$
$$
   H_l\ge \mu_{l/2}(1-2r/h)\sum_j W_{j,l}
             -B_l\,1,\qquad B_l=2(1+l/2)e_{l/2}+2l e'_r.              \tag{8}
$$

> **⟨2⟩1.** On $l/2$ blocks one can add $\mu_{l/2} W^{[r]}_j$ to $L_{l/2}$ at every centre whose $r$-neighbourhood fits in its tile, at a joint top cost above $(l/2)f$ of at most $(1+l/2)e_{l/2}+(l/2)e'_r$.
>
> **Proof.** Drop all omitted terms on the right of (7) by positivity and approximate the retained ones. Use $l_0$ large enough that $2r<h$ and $l/(2h)\ge8$.
>
> **⟨2⟩2.** The same additions on $l$ blocks have cost above $lf$ at most twice that in ⟨2⟩1.
>
> **Proof.** The unmodified tile interior is fixed by transpose. Indeed the cut operator is Hermitian and has Hermitian turn, hence is fixed by transpose by PR20.1 step 4. The retained centres form a symmetric list, so the modified interior is also fixed. Apply step 1 with $l/(2h)$ tiles.
>
> **⟨2⟩QED.** Restore the retained $W_{j,l}$ at cost at most $l e'_r$ and average the resulting operator inequality over the $h$ offsets of the tiling by A1–A2. Each centre occurs $h-2r$ times.

**⟨1⟩3.** Inequality (7) holds at $l$ with coefficient
$$
       \mu_l=(1-l^{-1})(1-2r/h)\mu_{l/2}.
$$

**Proof.** On $1-R_l$ combine (8) with weight $1-l^{-1}$ and (6) with weight $l^{-1}$. The error $B_l$ is rapid, hence at most $g/l$ for large $l_0$. On $R_l$ apply (6) directly with $\mu_l\le1$. Both sides reduce the projection.

**⟨1⟩QED.** Start at $l_0$ with $\mu_{l_0}=\min(1,g/(l_0(K+1)))$ by (6). Use steps 2–3. The factors in step 3 have a positive infinite product since $r/h=O(l^{-1/4})$ along dyadic sizes. Decrease all coefficients to their common positive lower bound using positivity. This proves (7).

## 4. Local filters along a path

**Inputs.** Use §§1–3, grouping an even fixed number $d$ of $X$ sites into a block. Thus $N=dl$. Starting from $L_l(0)=L_{dl}^0$, vary the interior block word along a piecewise $C^1$ path, keeping the cut bond fixed. The word and its derivative are Hermitian and transpose-invariant. Bound the parameter duration, norms and speeds by fixed constants. Use one-sided derivatives at corners, writing $L_l'(s)=\sum_j A_j(s)$ for the translates of a block derivative $A(s)$. Identify $P_N,P_N^a,P_N^b$ with the projections of §§1–2 on this grouping, summed over punctures. Call an operator error rapid when its norm is rapid in $l$. Use the finite interaction-path argument of [L83.2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) on words.

Choose any $\gamma>0$ and a real even smooth function $\psi$ equal to one near zero and supported in $(-\gamma,\gamma)$. Let $u(t)$ be its inverse Fourier transform with $\int u(t)e^{itx}dt=\psi(x)$. For $L=L_l(s)$ put
$$
 \tau_t(B)=e^{itL}Be^{-itL},\qquad
 F(B)=\int u(t)\tau_t(B)\,dt,\quad
 K(B)=i\int u(t)\int_0^t\tau_v(B)\,dv\,dt .
$$
Define the unitary $U_l$ by $U_l(0)=1$, $U_l'=\sum_j K(A_j) U_l$.

**Output PR45.4.** For a Hermitian transpose-invariant one-block word $B$, uniformly on bounded sets, put $M_{j,l}(B)=U_l^* F(B_j) U_l$. Then
$$
 \begin{split}
 \partial_s(U_l^*L_l U_l)&=\sum_j M_{j,l}(A),\\
 P_N M_{j,l}(B) P_N&= a_s(B) P_N^a+b_s(B) P_N^b+\text{rapid error}.    \tag{9}
 \end{split}
$$
The real linear functionals are the limits of the two rank-one expectations as in §2 step 1, equal at $s=0$ to those of §2 on this block. If §2 has no separating word then $a_s=b_s$. For fixed $B$ the expectations at finite sizes and their limits are equicontinuous in $s$ over the stated paths. For paths converging in piecewise $C^1$ with fixed breakpoints, the limiting functionals converge uniformly. All estimates are uniform with the bounds of the inputs.

The operators $F(B_j)$ have no entries between energy sets at distance at least $\gamma$. For real bounded $a$, the positive parts $(F(B_j)-a)_+$ have the local word approximants required before (7) with uniform bounds. No spectral assumption along the path is needed for these conclusions.

**⟨1⟩1.** The filter and derivative claims hold.

**Proof.** The time integrals converge in norm since $u$ is rapidly decreasing. At eigenvalue difference $x$ of $L$, the multipliers are $\psi(x)$ and $(\psi(x)-1)/x$, with the latter zero at zero. Thus $K$ on a Hermitian word is skew-adjoint and $B+[L,K(B)]=F(B)$. Differentiate the conjugation. This proves the first line of (9) and the entry assertion.

**⟨1⟩2.** Restricting $L$ to the interval of radius $r$ blocks about $j$ in either filter on $B_j$ makes an error rapid in $r$, uniformly for $1\le r\le l/8$. The resulting words have transpose equal to themselves for $F$, and to their negatives for $K$.

> **⟨2⟩1.** For $|t|\le c r$ with fixed sufficiently small $c>0$, the error of restricting the evolution of $B_j$ is exponentially small in $r$.
>
> **Proof.** In L83.2 steps 1–2 use block distances, the fixed range two and bounded strengths and overlap counts. The commutator with either crossing term of the restricted evolution is bounded by $C\exp(-c_1 r+C_1|t|)$ with positive fixed constants. Terms wholly outside commute. Integrate the commutators as in the final step of L83.2. The argument works after any recut by A1–A2.
>
> **⟨2⟩2.** The transpose assertions hold on the interval.
>
> **Proof.** The open sum is invariant under transpose by §3 step 2 and the symmetry of the interior word. Transpose reverses products, sending the centred evolution at $t$ to that at $-t$. Use evenness of $u$ and the signed inner integral.
>
> **⟨2⟩QED.** On $|t|>cr$ use the norm bound for unitary evolution and the rapid tails of $(1+|t|)|u(t)|$. Combine with ⟨2⟩1–2.

**⟨1⟩3.** Taking the positive part after subtracting $a$ preserves rapid approximation and transpose symmetry.

**Proof.** For bounded Hermitian $D,E$ and $\epsilon=\|D^2-E^2\|$, the difference of $|D|,|E|$ has norm at most $C\sqrt\epsilon$. Indeed use
$$
             X^{1/2}=\pi^{-1}\int_0^\infty q^{-1/2} X(q+X)^{-1}\,dq
             \qquad(X\ge0),
$$
by scalar integration. The resolvent difference after multiplication by $q$ is bounded by $\min(2,\epsilon/q)$, giving the claim by splitting at $\epsilon$ (with equality of the roots if $\epsilon=0$). Apply $(D+|D|)/2$ on the two approximants of step 2 after subtracting $a$. Functional calculus commutes with transpose for a single Hermitian matrix.

**⟨1⟩4.** $M_{j,l}(B)$ admits common Hermitian transpose-invariant word approximants on $2r+1$ blocks with errors rapid in $r$ for $r\le l/8$.

> **⟨2⟩1.** Set $R=\lfloor r^{1/4}\rfloor$. Use the radius-$R$ approximation to $F(B_j)$ and conjugate by the solution for $U_l$ retaining just centres at distance at most $\lfloor r/2\rfloor$ from $j$, with their $K$ terms truncated at radius $R$. For large $r$ this is a common word of the stated symmetry.
>
> **Proof.** These supports lie inside the indicated interval. The generator is negated by transpose by step 2 and reflection of its list of centres. Transposing the differential equation thus gives the equation for the inverse of the approximating unitary with the same initial value. Apply step 2 also to the initial observable.
>
> **⟨2⟩2.** The error from the initial observable and the retained generator terms is rapid in $r$.
>
> **Proof.** Use step 2 and the norm bound for the difference between unitary conjugations obtained by integrating the generator error. There are at most $r+1$ retained terms over bounded parameter duration. A fixed positive power of $r$ in the radius preserves rapid decay.
>
> **⟨2⟩3.** The omitted generator terms have total commutator with the observable evolved by the truncated dynamics rapidly small in $r$, also on every subinterval of parameter time.
>
> **Proof.** At distance $D>r/2$ first truncate the omitted term at radius $\lfloor D/4\rfloor\le l/8$. Step 2 costs a summable rapid tail since there are at most two centres per distance. For the truncated term use the path iteration of L83.2 steps 1–2 for the retained generator. Its initial commutator with the observable is zero. At depth $k\ge1$ there are at most $C(D+R)(C R)^{k-1}$ paths, since the first interaction must meet the large test support and subsequent radius-$R$ supports must overlap the preceding one. Time-ordered integration over an interval of bounded length and the uniform interaction norm give a further factor $C^k/k!$. This iteration is valid for varying generators since the homogeneous commutator equation still evolves by unitaries, with the path remainder tending to zero at each fixed size. A contributing path must traverse at least $D/2$ using steps of diameter $2R$, for large $r$. Multiplying its bound by $e^{k-D/(4R)}\ge1$ and summing gives $C(D+R)e^{-D/(4R)+C R}$. Summing over $D>r/2$ is rapid in $r$.
>
> **⟨2⟩QED.** In the difference of the full and truncated conjugations, differentiate the composition that uses one evolution before the intermediate time and the other afterwards. The generator difference acts by commutator on the observable evolved for the remaining interval by the truncated evolution. Integrate and use ⟨2⟩2–3. Increase the error bounds at finitely many small radii as needed.

**⟨1⟩5.** The second line of (9) holds.

> **⟨2⟩1.** The two rank-one expectations have limits with rapid errors.
>
> **Proof.** For fixed $r$ apply §2 step 1 to the common approximant of step 4, using size $N=dl$. This gives the Cauchy criterion by taking $r$ arbitrarily large. For a rate at $l$, compare to every larger ring using $r=\lfloor l/64\rfloor$ so that the support fits in $N/16$ for large $l$. The errors of step 4 and §2 are then rapid in $l$.
>
> **⟨2⟩QED.** These approximants span an even number of $X$ sites. Apply (4) at the same radius to obtain (9). Equality of the two limits when there is no separating word follows from the same approximation. Linearity holds before the limit. At $s=0$ the two rank-one expectations of $F(B_j)$ equal those of $B_j$ since both projections are spectral and $\psi(0)=1$.

**⟨1⟩QED.** For fixed radius, step 4 uses a finite-dimensional evolution with uniformly bounded speed. Its filtered observable varies equicontinuously since the instantaneous open Hamiltonian has bounded speed and the filter integral has finite first absolute time moment. The approximants depend continuously, uniformly in time, on the path and its piecewise derivatives by integration of the finite equations. Step 4 and ⟨1⟩5 give the stated continuity properties by uniform approximation, keeping the finitely many smaller sizes separately. Steps 1 and 3 supply the remaining assertions.

**Scope.** The relative bound requires the reducing projections and the lower bounds in (6). The local filter by itself does not give these bounds. In particular it need not transport an excited phase after its energy enters a higher band.
