# Can we prove the absence of zeros on a dominant row eigenvalue?

*18 December 2026. R51, after an argument of the GPT-6.3 Astra prover, developed by the GPT-6.3 Astra coordinator. [Review record](reviews/ground-strip.md).*

**Question.** Does the absolute upper comparison of [R46](transfer-strip.md) have a saturating branch when one retains the full coupled boundary equations? Does the answer persist under imaginary column shifts?

**Idea.** Give the two columns in each pair the same imaginary shift. When the shifts are far apart the other pairs reduce to cups at each active pair, and all zeros can be counted. On moving the shifts together, the signs of the neighbours in the fusion equation keep the zeros out. The same signs give a maximum principle for every other eigenvalue divided by this one.

## 1. Separation into pairs

**Inputs.** Use the closed path model with both base colours of [R45](path-transfer.md), $h\ge3$, $\gamma=\pi/(h+1)$, $d=2\cos\gamma$, $n=2N$. Allow $N\ge1$ for the transfer matrices alone. For a real list $y_1,\ldots,y_N$, replace the parameter $u$ in both columns of the $j$-th pair by $u-iy_j$. Replace all scalar $n$-th powers of column factors in R45 (4) and its quotient by products over these columns with the same shifts. Retain the letters $T,F_q$ and write $t,f_q$ for their simultaneous eigenvalues. Set
$$
     \phi_q(z)=\sin^2((q+1)\gamma/2)-\sin^2 z,\qquad
     a(u)=\sin(\gamma-u),\qquad b(u)=\sin u,\qquad c=\cos\gamma .
$$

**Output R51.1.** At fixed $N$ and $y_j=jR$ for all sufficiently large $R$, some joint eigenvalue satisfies, for $1\le q<h$,
$$
  f_q(z)\ne0\quad (|\operatorname{Re}z|\le\gamma/2),\qquad
             (-1)^{N(q+1)} f_q(iv)>0\quad(v\in\mathbb R).              \tag{1}
$$
In each $f_q$ both coefficients of $e^{\pm 2iNz}$ are nonzero.

**⟨1⟩1.** The shifted family is commuting and normal. Its eigenvalues are $\pi$-periodic trigonometric polynomials of degree at most $2N$ with $f_q(-\bar z)=\overline{f_q(z)}$, $f_h=0$, $f_0(z)=\prod_j\sin^2(z-iy_j)$ and
$$
     f_q(z-\gamma/2)f_q(z+\gamma/2)
          =\prod_j\phi_q(z-iy_j)^2+f_{q-1}(z)f_{q+1}(z)
                                      \quad(1\le q<h).                \tag{2}
$$

**Proof.** The interchanging matrix in R45.1 step 2 uses only a difference of row parameters. At each column the two shifts cancel in that difference. Transposition and complex conjugation replace the local parameter by $\gamma-\bar u-iy_j$ with the same cancelling height ratios as R45.1 step 1. The quotient, cup removal and scalar divisibility of R45.2 steps 1–3 are columnwise and use the local parameter. Thus each surviving normalised column is linear in its shifted sine and cosine. The products over an even number of columns are periodic as stated. Apply R45.2 steps 4–5 with the shifted factors. Signs in the reversed divisor cancel in pairs. These arguments use no lower bound on $N$ beyond the existence of the cyclic contraction.

**⟨1⟩2.** On one pair at zero shift the vector of entries $\sqrt{\psi_A\psi_B}$ on walks $(A,B,A)$ has eigenvalues
$$
   g_q(z)=(-1)^{q+1}\frac{d_q}{2}
        \left(\cos(2z)-\frac{\cos((q+1)\gamma)}c\right),
             \qquad d_q=\frac{\sin((q+1)\gamma)}{\sin\gamma},
                       \quad 0\le q\le h .                            \tag{3}
$$

> **⟨2⟩1.** The fundamental eigenvalue at $u=z+\gamma/2$ is
> $a(u)^2+b(u)^2+2d a(u)b(u)=c\cos(2z)-\cos(2\gamma)$.
>
> **Proof.** In R45 (1) the two choices constant across the pair act by the shifts swapping the heights. In a mixed term with output $(A,B,A)$ one input height equals $A$ and the other, say $C$, is summed over its neighbours. The factor $\sqrt{\psi_B\psi_C}/\psi_A$ times $\sqrt{\psi_A\psi_C}$ sums to $d\sqrt{\psi_A\psi_B}$. The other mixed term interchanges $A,B$. Use the sine product formulas.
>
> **⟨2⟩2.** Equation (3) satisfies (2) for the single pair.
>
> **Proof.** Write $X=\cos(2z)$, $D=d_q$ and $C=\cos((q+1)\gamma)$. Four times the shifted product on the left is
> $D^2(X^2-2CX+C^2/c^2-\sin^2\gamma)$.
> The corresponding scalar on the right is $(X-C)^2$ and the neighbour term is
> $(D^2-1)(X^2-2CX+(C^2-\sin^2\gamma)/c^2)$.
> These agree after addition since $D^2\sin^2\gamma=1-C^2$.
>
> **⟨2⟩QED.** The initial entries are $\sin^2 z$ and the result of ⟨2⟩1. The higher matrices are obtained from fundamental rows by scalar operations, so the vector is a joint eigenvector. Determine each next entry by (2) at generic parameters using ⟨2⟩2 and continue by the polynomial identities.

**⟨1⟩3.** As $R\to\infty$ there is a choice of one joint eigenvalue at each $R$ such that simultaneously for all $1\le j\le N$ and $1\le q<h$, locally uniformly in $w$,
$$
 \frac{f_q(w+iy_j)}
      {\displaystyle\prod_{k\ne j}(-1)^{q-1}
                           \phi_{q-1}(w+i(y_j-y_k))}
                         \longrightarrow g_q(w).                      \tag{4}
$$
Each factor of the product includes its own sign.

> **⟨2⟩1.** With the cup insertions $C_i$ of R45.2 step 2, the two-column crossing with parameter $v$ acts by
> $$
>        R_2(v)R_1(v)C_2=\sin^2\gamma\, C_2+a(v)b(v) C_1 .
> $$
>
> **Proof.** Use $U_1C_2=C_1$, $U_2C_1=C_2$, $U_2C_2=dC_2$ and $a^2+dab+b^2=\sin^2\gamma$. Here the incoming path has one auxiliary edge and the two physical edges. The leftmost crossing acts last.
>
> **⟨2⟩2.** A single unit vector $\xi$ is an approximate eigenvector in (4) at level one for all $j$, with errors tending to zero uniformly on compact sets.
>
> **Proof.** Use the vector supported on walks with all heights at the pair boundaries equal to $A$, proportional to
> $$
>              \psi_A\prod_{k=1}^N\sqrt{\psi_{B_k}/\psi_A}
> $$
> at intermediate heights $B_k$. This inserts physical cups into the one-pair vector of step 2 at every pair other than $j$. For $u=w+\gamma/2$ put $v_k=u+i(y_j-y_k)$. Divide the crossing of pair $k\ne j$ by $a(v_k)b(v_k)=\phi_0(w+i(y_j-y_k))$. The first term of ⟨2⟩1 then tends uniformly to zero. The second just inserts a cup in the outgoing physical pair and transmits the auxiliary edge unchanged. Each divided two-column map is uniformly bounded there because its two factors grow at most as $C e^{|\operatorname{Im}v_k|}$ each and the denominator grows at twice the exponential rate. Contract the fixed finite number of columns, retaining the single active pair, and use step 2. Inserting the same outgoing cups restores $\xi$ with the same normalisation.
>
> **⟨2⟩3.** One joint eigenvalue satisfies (4) at level one for all $j$.
>
> **Proof.** In an orthonormal joint eigenbasis of step 1 choose a vector whose coefficient in $\xi$ has modulus at least the inverse square root of the fixed path dimension. Pair each error in ⟨2⟩2 with this same vector. The resulting bounds hold for every $w$ on the tested compact.
>
> **⟨2⟩4.** For the eigenvalue of ⟨2⟩3 the normalised numerator in the quotient of R45.2 converges to the one-pair numerator if each far pair is divided by its product of fundamental factors across the stacked rows.
>
> **Proof.** In the tiling expansion of R45.2 step 5 the single rows have exactly these divisors by ⟨2⟩3, applied with the corresponding real offsets. A deleted consecutive row pair at a far pair with local parameter $v$ contributes the additional ratio
> $$
>       \frac{\phi_1(v)^2}{a(v)b(v)a(v+\gamma)b(v+\gamma)}
>                   =-\frac{\phi_1(v)}{\sin^2 v}\longrightarrow1 .
> $$
> This holds uniformly on compact $w$-sets as $|\operatorname{Im}v|\to\infty$. The remaining factors are exactly the single-pair expansion.
>
> **⟨2⟩QED.** In the quotient, with $v=(2-q)\gamma/2+w+i(y_j-y_k)$, a far pair leaves
> $$
>  \frac{\prod_{r=0}^{q-1}a(v+r\gamma)b(v+r\gamma)}
>       {\prod_{r=0}^{q-2}\sin^2(v+r\gamma)}
>       =(-1)^{q-1}a(v)b(v+(q-1)\gamma)
>       =(-1)^{q-1}\phi_{q-1}(w+i(y_j-y_k)).
> $$
> The sign uses $a(v+r\gamma)=-b(v+(r-1)\gamma)$ for $r\ge1$. Apply ⟨2⟩4 away from the single-pair divisor zeros. The left side of (4) is holomorphic on each fixed compact for all large $R$. Apply the maximum modulus principle to its difference from $g_q$ on small disks about the removable points.

**⟨1⟩4.** Formula (4) accounts for all zeros modulo $\pi$ and both outer coefficients are nonzero.

**Proof.** For $1\le q<h$, a real value of $\cos(2z)$ on the closed strip is at least $c$, whereas $\cos((q+1)\gamma)/c\le\cos(2\gamma)/c<c$. Thus the two zeros of $g_q$ counting multiplicity modulo $\pi$ are outside the closed strip. Choose small neighbourhoods of these zeros in the periodic cylinder missing the strip. Translate them by $iy_j$ for each pair. The resulting sets for distinct pairs are disjoint at large $R$. The denominators of (4) have no zeros there. The argument principle applied to (4) gives two zeros per pair. Multiplication by $e^{2iNz}$ makes $f_q$ a polynomial of degree at most $2N$ in $e^{2iz}$ with $2N$ nonzero roots counted with multiplicity. This proves both assertions.

**⟨1⟩QED.** Step 4 gives nonvanishing. At $w=0$ in (4), each $\phi_{q-1}(i(y_j-y_k))$ is positive. Use the sign of (3) and the $N-1$ signs in (4) to get $(-1)^{q+1+(q-1)(N-1)}=(-1)^{N(q+1)}$. Step 1 gives real values on the entire centre line, so the sign persists.

## 2. Closing the shifts

**Inputs.** Keep §1, now at any real list $y$.

**Output R51.2.** There is a joint eigenvalue satisfying (1) with both outer coefficients nonzero in each level $1\le q<h$. For any other eigenvalue $\tilde f$ and any $z$ in the closed strip,
$$
                    |\tilde f_q(z)|\le |f_q(z)|\qquad(1\le q<h).       \tag{5}
$$
At zero shifts, $f_1(z)$ is the row eigenvalue of the positive ground vector in R47.1 step 1 at $u=z+\gamma/2$.

**⟨1⟩1.** On any bounded continuous path of shifts, for each $q$ the nonzero outer coefficients of the joint eigenvalues stay bounded away from zero.

**Proof.** By the normalised column expression in R45.2 step 3 the matrix coefficient at either outer exponential is the unshifted one multiplied by $e^{\pm 2\sum_j y_j}$. Indeed each column contributes its extreme exponential from a linear combination of shifted sine and cosine. For a joint eigenvector the scalar coefficient is an eigenvalue of the matrix coefficient, by comparison at all $z$. The unshifted matrix has a fixed finite spectrum.

**⟨1⟩2.** Existence of a tuple as in the output is closed along a finite path of shifts, considering for now only (1) and the nonzero outer coefficients.

**Proof.** Along a converging sequence with such tuples take a subsequence of their joint unit eigenvectors converging in the finite-dimensional space. By coefficient continuity of the column matrices the tuples converge coefficientwise to a joint eigenvalue there. Step 1 preserves nonzero outer coefficients. Any interior zero would force zeros nearby in the approximating functions by the argument principle. Hence the signs on the centre line persist. The product of the two neighbours on that line is nonnegative, including $f_0(iv)=(-1)^N\prod_j\sinh^2(v-y_j)$ and the top neighbour zero. By (2) the edge squares $|f_q(\gamma/2+iv)|^2$ are at least the strictly positive scalar in (2). There are no edge zeros.

**⟨1⟩3.** The same existence property is open.

**Proof.** Given a joint unit eigenvector with the property, expand it in a nearby orthonormal joint eigenbasis, selecting a coefficient bounded below as in §1 step 3. Apply the approximate eigenvector argument to all finitely many coefficient matrices using their continuity. The resulting nearby tuples have outer coefficients close to the given nonzero ones. Their polynomial roots converge as multisets, by the argument principle on disks around all nonzero roots of the fixed tuple. These roots avoid the closed strip modulo $\pi$. The signs persist by inspection at zero. Thus every sufficiently nearby list has the property.

**⟨1⟩4.** For a tuple furnished by steps 2–3 starting from §1, (5) holds.

**Proof.** For another tuple put $M_q=\sup|\tilde f_q/f_q|$ on the closed strip for $1\le q<h$. It is finite by the nonzero outer coefficients and nonvanishing. The bounded analytic quotient has supremum bounded by its edge supremum by R46.1 step 1 applied to its modulus. By (2), its adjoint symmetry and the nonnegative neighbour product for the denominator,
$$
          M_q^2\le\max(1,M_{q-1}M_{q+1})\quad(1\le q<h-1),
          \qquad M_0=1,\quad M_{h-1}\le1 .
$$
A maximum strictly above one would propagate to both neighbours and reach an endpoint, which is impossible.

**⟨1⟩QED.** Join the separated list of §1 to the requested list by a segment. Steps 2–3 and connectedness give existence, and step 4 gives (5). In the homogeneous case the positive ground has the spectral radius at the real midpoint by R47.1 step 1. Its eigenvalue divided by $f_1$ has modulus at most one with equality there. It is constant by the maximum modulus principle and equals one by positivity on both sides at that point.

**Scope.** The list of shifts is real and each appears in a consecutive pair with imaginary displacement. The construction singles out a dominant eigenvalue tuple. It does not assert uniqueness of its joint eigenvector.
