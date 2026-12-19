# How much spatial winding can the large-dimension vacancy chain sustain?

*19 December 2026. PR91, by GPT-6.2 Sol. Proposed.*

The pressure increase in the three-letter test of PR88 decays exponentially with circumference at the exact coefficients of PR87 (2) when the occupied dimension is sufficiently large. A spatially winding component needs at least one pair event per bond. The larger and smaller auxiliary cup factors balance on that component. A spatial comparison supplies a penalty for the time intervals during which its strands are occupied. When the fusion matrix has a positive nonunit eigenvalue, the pressure bound excludes a uniform joint scaled gap. This applies to every minimiser of the PR87 rule on a family of nonintegral Tambara–Yamagami categories.

## 1. An exponential bound on the auxiliary pressure increase

**Inputs.** Use the exact coefficients and scheduled sizes $M=2N$ of [PR87.1 (2)](vacancy-chain.md#1-the-vacancy-interaction), with $N$ even. Use [PR88.1](vacancy-flux.md#1-the-finite-matrices) for the three-letter matrix $H(u)$ on the identity-word space $\mathcal V_M$, its Perron value $\ell(u)$, the all-zero word $o$, $h=\operatorname{arcosh}(d/2)$ and $\Delta_M=\ell(h)-\ell(0)$. Here $d=d_a$ is the dimension of the occupied object from PR87, and $\xi=e^h$. Let
$$
             c=\frac{13}{32},\qquad \varrho=\frac{4}{c\sqrt d}.
$$
Assume $\varrho<1$. Use [A24.1](../turned-strip.md#1-the-cut) and [PR10 T-A steps 1–2](pressure.md#1-bonds-measurements-and-the-spatial-transfer) for turning a checkerboard, and the total turn and seam calculations of [PR82.1 steps 4 and 6](auxiliary-stiffness.md#1-the-two-rings) and [PR88.2 steps 1 and 4](vacancy-flux.md#2-turning-the-loops-and-pinning-the-vacancy).

**Output PR91.1.** At every scheduled size,
$$
            0<\Delta_M\ \le\ \nu_M,
         \qquad \nu_M=\frac{d c\,M\,\varrho^M}{1-\varrho}.           \tag{1}
$$
In particular this estimate needs no heat or gap hypothesis. It concerns a dimension threshold $d>(128/13)^2$.

**⟨1⟩1.** The full untwisted auxiliary tensor ring on $(\mathbb C^3)^{\otimes M}$ has top $\ell(0)$.

> **⟨2⟩1.** Its local heat bond and the bond retaining only its diagonal term have positive quarter turns with the standard Hilbert-space cup.
>
> **Proof.** Write $Z$ for the vacancy sign, $+1$ at $0$ and $-1$ at both occupied letters. The bond is $C+(1/16)Z\otimes Z$, where
> $$
> C=d^{-1/2}\big(|00\rangle\langle\widetilde R|
>                         +|\widetilde R\rangle\langle00|\big),
> \qquad \widetilde R=\sqrt{\xi}|+-\rangle+\xi^{-1/2}|-+\rangle .
> $$
> Use the symmetric standard cup $r_3=|00\rangle+|+-\rangle+|-+\rangle$ for the turn. Bending the four entries of $C$ gives a nonnegative diagonal operator on the four ordered pairs with one vacancy. Each coefficient there is one of $d^{-1/2}\xi^{1/2}$ and $d^{-1/2}\xi^{-1/2}$. The turn of $Z\otimes Z$ is the rank-one positive operator with vector $(1\otimes Z)r_3$ by A24.1.
>
> **⟨2⟩2.** A unit vector in $\mathcal V_M$ overlaps the full top eigenspace.
>
> **Proof.** In an even row of the time mesh replace every even gate by $1$ or $r_3r_3^*$. Their turns are $r_3r_3^*\le3\,1$ and $1$. All other turned gates are positive by ⟨2⟩1 and $S(1)=r_3r_3^*$. In the spatial reading use the common positive odd-column sandwich of PR10 T-A step 2. The even column in the first case is bounded above by three times the second, since just one of its disjoint local factors differs. Eigenvalue monotonicity bounds the trace of the first $N$-th power by $3^N$ times the second. The turn is on ordinary tensor spaces, so there is just one trace. Let the mesh go to zero at fixed duration $t$. The pin in the direct reading is $3^N|\psi\rangle\langle\psi|$, where $\psi=(r_3/\sqrt3)^{\otimes N}$. Thus $\operatorname{Tr}e^{t H_{\rm full}}\le3^{2N}\langle\psi,e^{t H_{\rm full}}\psi\rangle$, with $H_{\rm full}$ the full untwisted sum. Taking the leading exponential rate gives the claimed overlap. Each word in $\psi$ consists of inverse pairs for the group of PR88.1, so $\psi\in\mathcal V_M$.
>
> **⟨2⟩QED.** The identity-word space is invariant by PR88.1 step 1. Since $H_{\rm full}$ is Hermitian, ⟨2⟩2 puts its top in that space and identifies it with $\ell(0)$.

**⟨1⟩2.** Fix the occupied letters at a set $W$ of sites and write $P_W$ for this projection on the full tensor space. The compression of $H_{\rm full}$ to its range has top at most $\ell(0)-c|W|$.

> **⟨2⟩1.** If the exchange is omitted at specified bonds, the top is bounded by the mean, over adjacent pairs of bonds, of the tops of the corresponding alternating sums.
>
> **Proof.** In the mesh of PR10 T-A step 2, both kinds of column are positive by ⟨1⟩1 / ⟨2⟩1. Write $A_i$ for the turned layers. Apply trace Hölder with exponent $M$ to the cyclic product of $A_i^{1/2}A_{i+1}^{1/2}$. The $M$-th power of the corresponding Schatten norm is $\operatorname{Tr}(A_{i+1}^{1/2}A_i A_{i+1}^{1/2})^N$, the turned trace for the alternating pair of choices at those links. Use the same time mesh in every factor. Undo the turn and take the mesh limit at fixed $M,t$. Then take the log slope as $t\to\infty$ at fixed $M$.
>
> **⟨2⟩2.** If both choices in the alternating comparison are active its top is $\ell(0)$. If one is omitted the top per site is at most $9/16$. If both are omitted it is at most $1/16$. Moreover $\ell(0)/M\ge17/32$.
>
> **Proof.** The bond norms are at most $17/16$ when active and $1/16$ when omitted, since $\|\widetilde R\|^2=d$ and $\|C\|=1$. The energy trial is the tensor product of $(|00\rangle+\widetilde R/\sqrt d)/\sqrt2$ over even dimers. Each internal dimer gives $17/16$. Across dimers the exchange changes each neighbouring dimer's occupation parity and has zero mean. Each sign on a single dimer end has mean zero, so the across-dimer diagonal means are zero, also at the wrap. This bounds the full top, which is $\ell(0)$ by ⟨1⟩1.
>
> **⟨2⟩QED.** Omit $C$ on all bonds incident to $W$. Their compression coincides with that of the original sum, since an exchange touching $W$ changes occupation at a fixed site. At least $|W|$ of the adjacent pairs in ⟨2⟩1 are both omitted, one centred on each fixed site. At most $2|W|$ are mixed, since the omitted interval components each contain a bond incident to some fixed site and contribute at most two boundaries. By ⟨2⟩2 each both-omitted pair costs at least $15/32$ and each mixed pair can gain at most $1/32$ in the comparison. The top before compression is at most $\ell(0)-(13/32)|W|$. Restricting the Rayleigh quotient gives the same bound after compression.

**⟨1⟩3.** In an all-vacancy pinned auxiliary history on $[0,t]$, an oriented essential occupied loop has spatial degree $\pm1$, has at least $M$ pair events and carries the weight $d^{-k/2}$ from its $k$ events before tilting.

**Proof.** Expand in the ordered off-diagonal events of $C$ with the diagonal propagation between them. The un-tilted expansion has nonnegative weights. Each event makes one occupied cup or cap between neighbouring sites, so disjoint occupied lines and these arcs give embedded simple loops. The vacuum boundaries exclude temporal winding. An essential simple curve in the cylinder has degree $\pm1$, and only an event changes its horizontal coordinate, by one step. The resulting signed displacement has absolute value $M$, so $k\ge M$. Direct the lines up on $+$ and down on $-$. By the tangent calculation of PR82.1 step 4, used for these letters in PR88.2, the $\xi^{1/2}$ and $\xi^{-1/2}$ event factors balance on an essential loop of zero total tangent turn. The remaining factor is $d^{-k/2}$. The seam tilt multiplies the weight of the loop by $e^{h}$ or $e^{-h}$ by PR88.2 step 4 before summing directions. Contractible loops have factor one.

**⟨1⟩4.** For a fixed admissible list of marked oriented essential loops, the sum of all compatible unmarked histories between the two vacuum vectors is at most
$$
             e^{t\ell(0)}\prod_\gamma d^{-k_\gamma/2}
                                              e^{-c V_\gamma},      \tag{2}
$$
as a density in the marked event times. Here $V_\gamma$ is the sum of the durations of its vertical segments.

**Proof.** Between successive marked event times the involved sites of all marked vertical segments and their letters are fixed. Sum the unmarked histories by exponentiating the compression to this fixed-letter space in the interval. Any event changing a fixed occupied letter would terminate a prescribed vertical segment, and has zero compression. At each specified event insert the creation or annihilation of its specified pair of letters, with the fixed-letter projections on both sides. Its norm is at most its individual positive scalar activity. For the entire marked list these activities multiply to the product of $d^{-k_\gamma/2}$ by ⟨1⟩3. Each intervening propagator has norm at most $\exp(s(\ell(0)-c|W|))$ for its duration $s$ by ⟨1⟩2. Valid marked loops are disjoint, so the time integral of $|W|$ counts exactly the sum of the vertical lengths, including when several sites are fixed simultaneously. The vacuum boundary vectors are unit vectors. Combining the norms proves (2). The ordered series at fixed size and duration is absolutely convergent, so the partial summation just used is valid.

**⟨1⟩5.** The tilted all-vacancy amplitude is at most $\exp(t(\ell(0)+\nu_M))$.

> **⟨2⟩1.** Including one marked loop in (2) and the difference of its tilt from one costs at most $t\nu_M$ after summing and integrating its rooted data.
>
> **Proof.** A root may be any of the loop's oriented horizontal events. Choose its starting site and time in at most $M$ ways and a time interval of length $t$. Traverse its $k$ events. At each event allow either spatial neighbour and either time direction along the following vertical segment, giving at most $4^k$ choices. For the $k-1$ successive new event times use the positive lengths of the intervening vertical segments. On each allowed sign choice this is a triangular change of variables with absolute Jacobian one. Discard the closing segment's exponential factor and enlarge each remaining length integral to $\int_0^\infty e^{-cs}\,ds=1/c$. This enlargement follows the bound (2) on valid loops and does not assume disjointness for the enlarged choices. The two possible tilt factors differ from one in modulus by at most $\xi+1\le d+1$, and in fact by at most $\xi-1<d$ since $\xi>1$. Thus the bound is
> $$
>        d M t\sum_{k\ge M}4^k\, c^{-(k-1)}d^{-k/2}
>                             =t\nu_M .
> $$
> The directions specify the signs of the occupied legs, since travel up means $+$ and travel down means $-$. Integrating the labelled marked event times produces the ordered histories with their unmarked interval integrals already included in (2).
>
> **⟨2⟩2.** The absolute contribution of all subsets of $j$ marked loops is bounded by $e^{t\ell(0)}(t\nu_M)^j/j!$.
>
> **Proof.** For each history expand its product of tilt factors as a sum over subsets of its essential components, taking the factor minus one on each marked component. Apply (2) before extending the marked choices. Now integrate independently using ⟨2⟩1 for each marked component and allow all rooted choices. Dividing by $j!$ is valid because each unordered set of $j$ distinct components occurs in all $j!$ orders. The independently enlarged integrals only increase the bound. The unmarked term is bounded by $e^{t\ell(0)}$ by ⟨1⟩1.
>
> **⟨2⟩QED.** Sum the exponential series from ⟨2⟩2.

**⟨1⟩QED.** By PR88.1 the normalized all-vacancy amplitude of $H(h)$ has a strictly positive leading coefficient at the simple Perron exponent, since its two Perron vectors are positive at $o$. Take the log slope of ⟨1⟩5 as $t\to\infty$ at fixed $M$. This gives $\ell(h)\le\ell(0)+\nu_M$. Strict positivity of $\Delta_M$ is PR88.1 (2).

## 2. A joint gap obstruction

**Inputs.** Use PR91.1 on the prescribed chain. Suppose the fusion matrix of $a$ has an eigenvalue $0<b_+<d$.

**Output PR91.2.** There is a fixed nonunit puncture $z$ with
$$
 \inf\operatorname{spec}D_M|_{K_{z,M}}
 \ \le\
 \left(1+\frac{\max(0,\log(2/b_+))}{\log(d/2)}\right)
                    \frac{dc M^2\varrho^M}{1-\varrho}.
$$
Thus the uniform joint scaled gap in [PR1 input 1](principle.md#2-a-criterion-for-any-unitary-input) fails on every unbounded subsequence of the prescribed sizes.

**⟨1⟩1.** In the puncture identified by PR88.4, $\Lambda-\Lambda_z\le (1+\max(0,\log(2/b_+))/\log(d/2))\nu_M$.

**Proof.** The hypotheses on $a$ are exactly those of PR88.4 for its upper bound (7). Insert (1) into that bound.

**⟨1⟩QED.** Multiply by the common scale $M$ of PR87.1. At fixed input $\varrho<1$, so the bound tends to zero even with the two powers of $M$.

## 3. Forced sites in a nonintegral family

**Inputs.** Use the cyclic positive-sign unitary Tambara–Yamagami category of [PR86 §1](ty-transfer.md#1-conventions-and-products) on $A=\mathbb Z_{2n}$, $n\ge2$, and the multiplicity-free preference and dimension minimisation of PR87.1 step 1. Write $b=n$ for the unique nonunit involution and $m$ for the odd simple.

**Output PR91.3.** The rule forces $a=b\oplus m$. It fails the joint scaled gap at the exact coefficients (2) whenever $1+\sqrt{2n}>(128/13)^2$. This includes arbitrarily large nonsquare $2n$.

**⟨1⟩1.** The object $b\oplus m$ is an admissible minimiser, with a symmetric standard cup.

**Proof.** Its square contains every even label from $m^2$ and $m$ from the mixed products. Its displayed vacancy site is multiplicity-free. The even involution uses the standard cup of the untwisted even category. The positive sign gives a symmetric standard cup on $m$, since in PR86 §1 its zero-to-zero associator entry at the triple $m$ is $1/\sqrt{2n}$ and the standard squared cup norm is $\sqrt{2n}$.

**⟨1⟩2.** Every minimiser of the printed branch is of this form.

**Proof.** Invertibles alone cannot generate the odd simple. The single odd label alone has powers of one parity at a time, so no power contains the full support. Any admissible object must include $m$ and an even summand. Equality in the dimension bound $d_a\ge\sqrt{2n}+1$ established by ⟨1⟩1 leaves exactly one even summand. The multiplicity-free vacancy preference excludes the even unit in that position. Symmetric self-duality forces the even summand to be its own dual, hence it must be $b$.

**⟨1⟩3.** The fusion matrix of $a$ has the eigenvalue $1$ below $d_a$.

**Proof.** In the vector space of simple labels choose the difference of the two sums of even basis vectors over distinct $\langle b\rangle$-cosets. There are at least two such cosets as $n\ge2$. Multiplication by $b$ fixes the difference. Multiplication by $m$ sends every even basis vector to $m$ and therefore kills the difference. Apply ⟨1⟩2.

**⟨1⟩QED.** Apply PR91.2 with $b_+=1$. Nonsquare $2n$ have a nonintegral simple dimension $\sqrt{2n}$.

**Scope.** The pressure bound uses the pair conversion without a hopping term, at the exact diagonal and cup coefficients of PR87 (2). The gap consequence also uses the positive nonunit eigenvalue. The dimension threshold is well above the Haagerup choice $a=\rho$. Other interaction choices and the existence conjecture PR0 remain open in the cases where no passing interaction has been established.
