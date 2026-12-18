# Can we replace a supremum over local experiments by one scalar overlap?

*18 December 2026. PR3 (M1–M3), by GPT-6.3 Astra. [Review](../reviews/reconstruction/overlap-review.md) · [Proof guide](README.md).*

The local preparation test in [the vacuum note](vacuum.md) quantifies over an entire operator ball. Here the equivalent scalar is a fractional trace of two ordinary reduced densities. This is a target for estimates on positive operators. No finite-size fit or continuation from integer powers is required.

## 1. One-sided continuity at the end of the interval

**Inputs.** Let $R,S$ be trace-one positive matrices in a direct sum of matrix blocks with the sum of ordinary traces. Define
$$
 d(L)=\operatorname{Tr}(R-LS)_+,\qquad
 q(t)=\operatorname{Tr}(R^{1-t}S^t)\quad(0<t<1).
$$
The positive part is taken before the trace. Write $r_i,u_i$ and $s_j,v_j$ for eigenvalues and normalised eigenvectors in block-respecting orthonormal bases, including zeros. Write $c_{ij}=\langle u_i,v_j\rangle$. Put
$$
 T(k)=\sum_{r_i>k s_j} r_i |c_{ij}|^2,\qquad k>1.
$$
No commutation or invertibility is assumed.

**Output M1.** For $L>0$, $k>1$ and $0<t<1$,
$$
 \begin{split}
 d(L)&\le T(k)+k/L,\qquad
 T(k)^{1/2}\le d(L)^{1/2}+(L/k)^{1/2},\\
 (1-k^{-t})T(k)-t &\le 1-q(t)\le 1-k^{-t}+T(k).
 \end{split}                                                         \tag{1}
$$
In particular on any sequence of such algebras and pairs,
$$
 \lim_{L\to\infty}\limsup_N d_N(L)=0
     \quad\Longleftrightarrow\quad
 \lim_{t\downarrow0}\liminf_N q_N(t)=1 .                              \tag{2}
$$

**⟨1⟩1.** For any projection $P$ put $r=\operatorname{Tr}(RP)$ and $s=\operatorname{Tr}(SP)$. Then $r\le\sqrt{T(k)r}+\sqrt{k s}$.

**Proof.** Expand $r=\sum_{i,j}r_i\langle u_i,Pv_j\rangle\overline{c_{ij}}$. On the tail apply Cauchy–Schwarz and $\sum_j|\langle u_i,Pv_j\rangle|^2=\langle u_i,Pu_i\rangle$. On the rest use $\sum_{i,j}r_i|c_{ij}|^2=1$ and bound $\sum_{r_i\le k s_j}r_i|\langle u_i,Pv_j\rangle|^2$ by $k s$.

**⟨1⟩2.** The first inequality of (1) holds.

**Proof.** Use $2\sqrt{T(k)r}\le T(k)+r$ in step 1. Then $r-Ls\le T(k)+2\sqrt{ks}-Ls\le T(k)+k/L$. Choose the positive spectral projection of $R-LS$.

**⟨1⟩3.** The second inequality holds.

**Proof.** Since $R\le LS+(R-LS)_+$, the contraction argument of V1 step 2 gives $\sqrt R=\sqrt L B\sqrt S+T_0$ with $\|B\|\le1$ and $\|T_0\|_2^2\le d(L)$. In row basis $u_i$ and column basis $v_j$ the squared Hilbert–Schmidt norm of the tail entries of $\sqrt R$ is $T(k)$. The tail of the first term on the right has squared norm at most
$$
      L\sum_{r_i>k s_j}s_j|\langle u_i,Bv_j\rangle|^2
       \le (L/k)\sum_i r_i\|B^*u_i\|^2\le L/k.
$$
Use the triangle inequality for these entries.

**⟨1⟩4.** The last two inequalities hold, and $0\le q(t)\le1$.

**Proof.** With probability weights $r_i|c_{ij}|^2$ on the entries with $r_i>0$, put $X=s_j/r_i$. Then $\mathbb E X\le1$ and $q(t)=\mathbb E X^t$, so concavity gives the bounds on $q$. On the tail $1-X^t\ge1-k^{-t}$. The negative contribution elsewhere is at most $\mathbb E[t(X-1)_+]\le t$ by concavity. In the other direction $q(t)\ge k^{-t}(1-T(k))$.

**⟨1⟩QED.** The two tests with $d$ and $T$ are equivalent by steps 2–3, using $k=\sqrt L$ in step 2 and $L=\sqrt k$ in step 3. If the upper tail vanishes, first fix a large $k$ then send $t$ down to zero in the upper bound of step 4. Conversely fix $t>0$, let $k$ increase to infinity in the lower bound after taking upper limits in $N$, then decrease $t$ to zero. No order has been exchanged.

## 2. A test on finite chains

**Inputs.** Use the joint word space of [V3](vacuum.md), with one puncture copy per simple. Let $\Omega_N$ be the unit ground. Use one fixed $\beta>0$ with $\sup_N Z_N(\beta)<\infty$ and a common subtraction. On the represented word algebra of a proper arc $J$, let $S_{N,J}$ represent the restricted vacuum state and $R_{N,J}$ the restriction of $e^{-\beta H_N}/Z_N(\beta)$. Use densities against the sum of matrix traces on that algebra, taking multiplicities into account when restricting. The two density matrices belong to the same algebra.

**Output M2.** The test
$$
 \boxed{\quad \lim_{t\downarrow0}\liminf_{N\to\infty}
      \operatorname{Tr}\!\left(R_{N,J}^{\,1-t} S_{N,J}^{\,t}\right)=1
                       \quad\text{for each fixed proper }J \quad}     \tag{3}
$$
is equivalent to (V) at this $\beta$. Under (H) of [P1](separation.md) it is equivalent to V2 statement 1. In particular (3) holds for the ordinary uniform cups below two under the quoted hypotheses of A85, without using R63 or any chiral identification.

**⟨1⟩1.** With these normalisations the defect of (V) equals $Z_N(\beta)d_N(L/Z_N(\beta))$.

**Proof.** The two functionals have densities $Z_N(\beta)R_{N,J}$ and $S_{N,J}$. Use the positive spectral projection. The unit ground gives $1\le Z_N(\beta)$, so monotonicity in $L$ and the assumed trace bound give equivalence of the two vanishing defects.

**⟨1⟩2.** Equation (3) is equivalent to (V) and, under (H), to V2 statement 1.

**Proof.** Apply M1 to step 1. With (H), take $\beta_0=\beta/2$ in V2.

**⟨1⟩QED.** [A85.2 step 1](../vacuum-exhaustion.md) is exactly the implication of V2 statement 1 for the common energy bands of the uniform cup models. Fix a slightly larger proper arc to contain the closure of $J$, including rounding. The energy comparison in A85.1 and [A84.2 (5)](../height-vacuum.md) works along arbitrary subsequences. Eventually the sector action on such a segment is jointly faithful by the unit summand and generation. Alternatively lift effects by zero on unrepresented blocks. [A48.2](../charged-heat.md) gives (H). Apply step 2.

## 3. One sufficient test for the separate survival condition

**Inputs.** This section is optional. Retain the common unit-ground normalisation of M2 in its heat application. For a finite labelled torus with nonnegative puncture traces in both readings let $f$ be the forward vector and $g$ the turned vector, with $g=Cf$ in the convention of [A52.1](../turned-ring.md) and [A78.1](../present-dimensions.md). For the argument it suffices to have $f=C^{-1}g$, $(C^{-1})_{p1}=d_p/\mathcal D$, $(C^{-1})_{1w}=d_w/\mathcal D$ and $|(C^{-1})_{pw}|\le d_p d_w/\mathcal D$. The coefficients and bound come from the inverse turn in [A60.1](../cup-pressure.md) and the normalised spherical trace of a unitary double crossing, as in [L90.1](../coherent-loops.md) and [A97 §1](../square-detector.md). For the application let $f_p$ be proportional by one common scalar to the actual sector heat at the fixed physical $\beta$ and require a uniform bound on $Z_N(\beta/2)$. The identities may hold after a fixed-size time-mesh limit. Require $g_1>0$ and
$$
                  \sum_{w\ne1}d_w g_w\le \eta g_1,\qquad 0\le\eta<1
                                                                    \tag{4}
$$
uniformly at all sufficiently large sizes.

**Output M3.** $f_p/f_1\ge d_p(1-\eta)/(1+\eta)$ for every $p$. All lowest energies are bounded above in physical units.

**⟨1⟩1.** $\mathcal D f_p\ge d_p(1-\eta)g_1$ and $\mathcal D f_1\le(1+\eta)g_1$.

**Proof.** Retain the unit summand and bound the other terms by their absolute values using (4). For the unit row use the exact coefficients.

**⟨1⟩QED.** Divide, using $f_1>0$. The ground gives $Z_{1,N}(\beta)\ge1$. With $a_{p,N}$ the lowest energy, $Z_{p,N}(\beta)\le e^{-\beta a_{p,N}/2}Z_N(\beta/2)$. The ratio bound gives the claim.

**Scope.** The power in (3) is a real fractional power of the restricted matrices, not a power before restriction. No evaluation at $t=0$ at fixed size tests (3). A single overlap strictly above zero at $t=1/2$ is insufficient. Neither (3) nor (4) supplies the common gap, the local energy law, or a method of choosing the interaction.
