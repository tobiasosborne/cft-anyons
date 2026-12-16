# Can the actual Hamiltonian sum have both stress tensors as its local modes?

*16 December 2026. R27, proposed by GPT-6.3 Astra. [Review request](reviews/stress-density.md).*

**Question.** Even an exact energy spectrum would not tell us how a local density acts. Can the inverse construction recover stress modes, including their products without energy projections between letters?

**Proposed result.** Use the annular construction of [L22](net-factors.md)–[L25](net-gns.md), in the chiral, [two-ray](net-product.md) or [diagonal](net-full-limit.md) setting, with the supplied stress fields of [R26](stress-sampling.md). The approximation tests can be strengthened so that there are two Hermitian local densities, one per ray. Their modes, including the zero modes, converge on finite energy labels with every fixed product. A single positive heat on the right gives trace-norm convergence of each word. The sum of the two zero modes can also be corrected to the **exact** microscopic Hamiltonian while leaving every fixed nonzero harmonic unchanged eventually. There is a qualification about products of the corrected zero mode in §4.

The Hamiltonian still has its original logarithmic-range presentation. The stress densities have wider support, $O((1+\log n)/n)$ in angle for $n$ coarse cells. They have polynomial strength in the number $N$ of fine blocks. There is no claim that the original two-block density itself has the required Fourier modes.

## 1. Improve the finite tests

Write $Q=Q_{E_n}$, $B=B_n$, $m=m(n)$ as in R26. Strengthen the grade cutoff in L22 to include $Q$ and take all search tolerances and the isometry error of [L23](net-purification.md) at most $\delta=2^{-n}$. Keep the summable compatibility test. This is possible since every list at a stage is finite and the proofs there permit arbitrary positive accuracy. Use the same programs and embeddings with these choices. In particular $N=nR\ge2^n$ can be enlarged at each stage as required by [L15](sparse-sweep.md) and [L24](net-carriers.md).

For each ray include the local contraction $A^\flat/B$ of R26, with the closed support there strictly inside a window of $2m+6$ cells centred at the origin. Use the corresponding open arc including the cell boundaries. Strong additivity permits approximation on the cells as in L22. Take the Hermitian part of the approximating matrix, multiply by $B$, and call its action on spin coordinates $b$, leaving the flags alone. This is one local matrix for all sectors in use.

Write $T$ for the L23 isometry on its cutoff, zero elsewhere, $T^\circ$ for the exact Gram version, and $S$ for the coarse cyclic shift. Put
$$
     b[r]=n^{-1}\sum_{a=0}^{n-1}e^{2\pi ira/n}S^a b S^{-a}.
$$
The same average in the represented cell algebra approximates $L_{\sigma r}$ on $Q$ in norm to within $B\delta+B^{-m}$ for $|r|\le m$, by rotation covariance, R26 (2) and (4). In fact
$$
    \|(b[r]T-T L_{\sigma r})Q_{E_n/2}\|
                     \le B^{-m}+O(B\delta).                             \tag{1}
$$
With $T^\circ$ the squared norm on each input is exactly the squared norm of the represented matrix error. Expand it by L23 (1) on the averaged matrix, its adjoint and its square in the sense $b[r]^*b[r]$. The target output lies in the cutoff since $E_n/2+m\le E_n$ eventually. Replacing $T^\circ$ by $T$ costs at most $\delta$ times the sum of the two operator bounds, and the bound on the exact output here is polynomial in $n$ by R26 §2.

## 2. Selecting one offset avoids a second alias

Take an actual puncture as in L25 or the neutral implementation of L32. Use the notation $D$ for the idle mark isometry of L15 and $E=R^{-1/2}\sum_s E_s Z_R^{-s}$ for the offset isometry there. The comparison on labels is $\Lambda=D E T$. Use fine blocks indexed from zero. The actual ring rotation by one block is $U_N$.

For a sample centred at zero use all groups of $R$ blocks in the chosen coarse window. Require idle letters and the data pattern with an active spin **at the first site of each group** and blanks elsewhere. Act by $b$ on these spins, as the identity on the flag and mark indices and by zero on the other local words. Include both unmarked and marked idle letters. This is a local morphism by L15 §4 and [L8 §3](annular-programs.md), including across the cut. Denote it by $b_0$ and use the density $d_j=n^{-1}\operatorname{Ad}(U_N^j)b_0$. Write
$$
                      M_r=\sum_{j=0}^{N-1} e^{2\pi i rj/N} d_j.
$$
One has $M_r^*=M_{-r}$ and $\|M_r\|\le B$ on the **whole** microscopic space. Indeed centres $aR,\ldots,aR+R-1$ have pairwise orthogonal support projections on both sides. The earlier sample requires a blank at the later centre. Group into these $n$ sums and use the triangle inequality. Here it is important to check the blanks even if $b$ itself acts only on a few of the spins.

On a fixed offset $s$ only $j=s+aR$ contribute. Thus
$$
              M_r D E_s=e^{2\pi irs/N}D E_s b[r].                     \tag{2}
$$
All phases from moving the mark cancel in conjugation, and no move of the mark occurs in $b_0$. For labels of momentum $p$ in $Q$ the coarse shift phase is $e^{2\pi i(p-t_X)/n}$, with the fixed turn lift $t_X$ of L23, zero for the diagonal vacuum. Since $|p|\le E_n$ no branch wrap occurs at these grades. Hence on the comparison of such a label $Z_R^{-s}$ acts by $e^{-2\pi i(p-t_X)s/N}$. The factor in (2) converts exactly to the phase of the target momentum $p-r$. This also works for the opposite ray with target $L_{-r}$. Distinct momentum grades remain orthogonal under the coarse rotation for these distinct momenta in the same sector. More directly, in (1) apply the error to the input rotated by $e^{-2\pi i(P-t_X)s/N}$ and use the phase identity on the exact output. Summing the orthogonal offsets gives
$$
              \|(M_r\Lambda-\Lambda L_{\sigma r})Q_{E_n/2}\|
                           \le B^{-m}+O(B\delta).                       \tag{3}
$$
The selection of one offset before summing translations is essential for this formula. Using every offset with equal weight in the original sample would insert a discrete averaging factor.

## 3. Products and heat

Write $\mathsf K$ for the full microscopic Hamiltonian, $V$ and $J$ for the ring and physical isometries of L25. For any fixed word $W_N$ of the $M_r$ of either ray let $W$ be the word in $L_{\sigma r}$ in the same order. Then
$$
 \|(W_N\Lambda-\Lambda W)Q_{E_n/4}\|\to0,\qquad
          V W_N e^{-t\mathsf K} V^*\ \longrightarrow\
                        J W e^{-tH}J^*\quad\text{in trace norm}
                        \quad(t>0).                                    \tag{4}
$$
The first statement follows by telescoping exactly as in R26 §3. It includes all adjoint words. For the second we need some rate information about the heat on the actual ring, since $\|W_N\|$ can grow like $B^s$ for word length $s$.

For clarity, the L15 and L23 estimates here give, for every fixed $t>0$,
$$
       \|e^{-t\mathsf K}-\Lambda e^{-tH}\Lambda^*\|_1
                 =O_t(N^{-1})+O_t(e^{-c_t n^2}).                       \tag{5}
$$
Indeed in [L14 §3](mobile-sweep.md) with $s_N=N^2$ the two polar isometries have errors $O(s_N^{21-48})$ and $O(s_N^{6-18})$ by the perturbation-to-gap ratios. Removing the two small clock branches costs $O(\sqrt N N^{-2})$ in operator norm. Multiply these errors by the uniform heat traces. Both additive errors $O(s_N^{-6})$ in the effective Hamiltonian cost $O_t(s_N^{-6})$ in trace norm by the split Duhamel estimate of L8. The omitted trace is bounded by $\exp(O(N\log N)-c t s_N^{18})$. The unwanted offset trace is at most $N^2e^{-tN}$. Finally the unwanted spin trace is bounded by
$(\dim V_{\rm spin})^n\exp(-t(2+n\dim V_{\rm spin})^2)$
from L23, uniformly of order $O_t(e^{-c_t n^2})$. The cutoff projection in $\Lambda$ already accounts for all omitted continuum grades.

Consequently multiplying (5) by $B^s$ still gives a vanishing error. On the right of $W_N\Lambda$ discard grades above $E_n/4$ at trace cost at most $B^s e^{-t E_n/8}\operatorname{Tr}(e^{-tH/2})$. On the remaining grades use (3) and telescoping. The limit word times heat is trace class by the polynomial grade estimates of R26 §2. Finally $V\Lambda\to J$ strongly, so finite-rank approximation proves (4). In particular no heat is inserted **between** the letters. For instance the vacuum limit of $M_2 M_{-2}$ on the left ray is $c_L/2$, and the reversed order gives zero. The right ray exchanges the two orders. The mixed commutators vanish in the same sense and the two Virasoro brackets follow on the supplied graded domain.

## 4. Correcting the total energy

Let $e_j$ be the original Hermitian two-block densities including the distributed constant, so $\sum_j e_j=\mathsf K$. Let $d_j$ now denote the sum of the ray densities of §2. On cyclic sequences put $(\mathcal T v)_j=v_{j+R}$ and
$$
 Q_m(z)=\prod_{a=1}^m
   \frac{(z-e^{2\pi ia/n})(z-e^{-2\pi ia/n})}
        {(1-e^{2\pi ia/n})(1-e^{-2\pi ia/n})},\qquad
        h=d+Q_m(\mathcal T)(e-d).
$$
Its coefficients are real, $Q_m(1)=1$ and it kills every harmonic $1\le |r|\le m$. Therefore $\sum_j h_j=\mathsf K$ exactly and the corresponding nonzero modes are exactly $M^L_r+M^R_r$ (or the sole ray). Equivalently $h-e$ is a discrete divergence by divisibility by $1-z$. The support grows by at most $2m$ coarse cells. The sum of absolute coefficients is at most $(C n^2)^m$ by the sine bound, hence polynomial in $N\ge2^n$. The stride of $R$ blocks keeps this cost under control. Every $h_j$ is a local translate.

Thus (4) gives the nonzero stress harmonics of an actual decomposition of the Hamiltonian. For the separate ray densities it also gives both zero modes without a correction. For the corrected density the zero mode is $\mathsf K$ itself. At a positive heat boundary its powers are allowed by (4) and spectral calculus: factor the heat in two and use uniform polynomial approximation to $x^a e^{-tx/2}$ in $e^{-x}$ on the common lower-bounded spectral half-line with vanishing value at infinity. This gives operator-norm convergence for the second factor by L25 (4). No uncontrolled application of $\mathsf K$ to a small leakage vector is justified **inside** a word. When needed one can instead recover a ray zero mode by $\tfrac12[M_\sigma,M_{-\sigma}]$ using the uncorrected modes, by the Virasoro relation and (4).

## 5. Separating the two rays using only the corrected energy density

The two auxiliary samples need not be measured separately. Let $Y_r$ be the $r$th Fourier mode of $h$ for $0<|r|\le m$. Evolve it for a vanishing time in turn units,
$$
     Y_r(u)=e^{2\pi i u\mathsf K}Y_r e^{-2\pi i u\mathsf K},
             \qquad u=1/n,\qquad \gamma=2\pi r/n .
$$
Use the two combinations
$$
 \mathcal L_r=\frac{e^{i\gamma}Y_r-Y_r(u)}{2i\sin\gamma},
 \qquad
 \mathcal R_{-r}=\frac{Y_r(u)-e^{-i\gamma}Y_r}{2i\sin\gamma}.           \tag{6}
$$
In (4) these have limits $L_r^L$ and $L_{-r}^R$, including for all their fixed products. They are adjoint-paired on reversing the index. This is a measurement using one density at two times. No microscopic locality bound for the evolved density is used.

Indeed on the cutoff the same polar comparison as in (5) gives
$$
 \|(e^{2\pi i v\mathsf K}\Lambda-\Lambda e^{2\pi i vH})Q_{E_n}\|
                           =O(N^{-1})\qquad (|v|\le1).
$$
Use the low isometry of L14 in place of the idle one, then the operator-norm Duhamel bound for its effective error. The spin program acts exactly on $T$ of the cutoff. The continuum left and right terms acquire phases $e^{-i\gamma}$ and $e^{i\gamma}$ since their energy changes are $-r$ and $r$. Thus (3) for $Y_r(u)$ holds with this phased sum and an additional error $O(B/N)$, using $Q_{E_n/4}$ for the input. Dividing by $2i\sin\gamma$ costs $O(n)$ for fixed $r\ne0$, and each resulting operator has norm $O(nB)$. These extra polynomial factors leave the telescoping and heat estimates unchanged, shrinking the initial energy window by another fixed factor. For the zero modes use half the bracket at indices $1,-1$ on each recovered ray. In particular with $c_L=c_R$ a central term can cancel in the equal-time energy commutator while (6) still measures each central charge separately.

**Limit.** This inverse result assumes the chiral fields and their local functional calculus. It does not derive Virasoro symmetry from the spectrum, meet a sub-power radius bound in the number of fine sites, give a uniform bound for all microscopic modes, or certify an unmodified nearest-neighbour energy density.
