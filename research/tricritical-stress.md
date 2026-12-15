# Local lattice stress for the tricritical coset

*15 December 2026. T3. Developed and written by GPT-6.2 Sol from a proof by GPT-6.3 Astra, checked independently at integration. [Checks and review](reviews/tricritical-stress.md).*

**Question.** Does the subtraction of the current stresses in the tricritical coset have local lattice generators, with unitary limits on the physical finite-energy space?

**Answer.** Yes, under the current and physical-space inputs below. Normal ordering is a sum of commutators of overlapping filtered densities. It can be done at finite size before summing the full Fourier series of a smearing. The result is a self-adjoint generator supported within a logarithmic number of sites of the smearing. Its exponential and adjoint converge on the physical labels.

## Inputs and result

Use the six-flavour ring of [T2](tricritical-filter.md) on $S^{\otimes n}$, $S=\Lambda^*\mathbb C^6$, with $4\mid n$, $\theta=2\pi/n$ and site $y$ at angle $\theta y$. The even block is the antiperiodic orbital Fock space of even parity and the odd block the periodic one of odd parity. This is the ordered exterior-product identification, with the cyclic tensor translation acting in each block by the corresponding twisted shift. On a reference antiperiodic label the modes have momentum $\varepsilon\pi/2+\theta j$ with $\varepsilon=\pm1$ and $j\in\mathbb Z+\frac12$. Write $\mathcal E$ for the finite span of particle–hole words on the six seas. Its energy $D$ is the sum of $|j|$ over flips. Let $T_n$ transcribe stable words, $|j|<n/8$, and kill unstable words. In the estimates only even words are used, so $T_n$ takes values in $S^{\otimes n}$.

For the continuum input of [T1](tricritical-currents.md), write $J^A_{\varepsilon,m}$ for the current with flavour matrix $A$, where $A$ runs through the eight Hermitian matrices of the spin and colour triplets and two number currents. The ordinary current mode lowers the branch index $t=\varepsilon j$ by $m$. Let
$$
S^\varepsilon_m=\sum_A a_A\sum_{r\in\mathbb Z}:J^A_{\varepsilon,m-r}J^A_{\varepsilon,r}:,\qquad
L^{\mathrm{cos},\varepsilon}_m=L^{\mathrm{free},\varepsilon}_m-S^\varepsilon_m
$$
with the coefficients $a_A$ of T1. The proof uses the current formulas on $\mathcal E$, including $[J^A_{\varepsilon,0},J^A_{\varepsilon,m}]=0$ for the same $A$. It takes from T1 the physical space $\mathcal H_{\mathrm{phys}}$ in the even antiperiodic labels, its coset action, and self-adjointness of real smooth coset smearings on it with core $\mathcal E_{\mathrm{phys}}=\mathcal E\cap\mathcal H_{\mathrm{phys}}$. The proof uses the T2 filtered lattice currents as tensor-local densities with a common antiperiodic subtraction in both parity blocks. The low-energy identification by $K_n$ is separate from the generator estimates here.

**T3.** For real smooth functions $f_+,f_-$ there are self-adjoint lattice operators $A_n(f_+,f_-)$ with
$$
\|(A_n(f_+,f_-)T_n-T_n A(f_+,f_-))\xi\|\longrightarrow0
\qquad(\xi\in\mathcal E_{\mathrm{phys}}),
$$
where $A(f_+,f_-)$ is the closure of $\sum_{\varepsilon,m}\widehat f_{\varepsilon,m}L^{\mathrm{cos},\varepsilon}_m$ on $\mathcal H_{\mathrm{phys}}$. If the reflected supports $-\varepsilon\operatorname{supp}f_\varepsilon$ lie in a compact subarc of an open physical arc $I$, then $A_n$ and its exponentials are in the tensor algebra of $I$ for large $n$. Specifically the support is within $6R_n+2$ sites of those reflected supports, with $R_n$ the least odd integer at least $4096\log n$. For every $\xi\in\mathcal H_{\mathrm{phys}}$,
$$
\|(e^{it A_n}T_n-T_ne^{it A})\xi\|\longrightarrow0
$$
uniformly on compact $t$ intervals, hence also for the adjoints. The corresponding resolvents converge on labels.

## Exact support and adjoints

Fix a chirality and a matrix for the moment. The T2 density $j_y$ is the mean-subtracted fermion bilinear using the degree-$R_n$ majority filter
$$
F_\varepsilon(\kappa)=\Pr\!\left[\operatorname{Bin}\left(R_n,\frac{1+\varepsilon\sin\kappa}{2}\right)>R_n/2\right].
$$
Thus $j_y=j_y^*$ has support within $R_n$ sites of $y$. For example, on a nonwrapping window the even CAR bilinear has its tensor support in that window. Translating by the cyclic tensor shift gives the same density with the correct parity-dependent twist on a wrapping window. The scalar in $j_y$ is the antiperiodic sea expectation and is used in both parity blocks.

Set
$$
g_r=\cos^{2R_n}(\pi r/n),\qquad
J_r^n=\sum_y e^{-i\varepsilon\theta ry}j_y,\qquad B_r=g_rJ_r^n .
$$
The Fourier coefficients of $g_r$ are the binomial coefficients of the polynomial in $e^{i\theta r}$ of degrees $-R_n$ through $R_n$. They are real, symmetric and sum to one. Hence there are self-adjoint current densities $I_y$ with support within $2R_n$ sites of $y$ and $B_r=\sum_y e^{-i\varepsilon\theta ry}I_y$, obtained by convolving $j_y$ with these coefficients. All operators are defined in the physical tensor ring. In particular $B_r^*=B_{-r}$, $B_{r+n}=B_r$, and $B_{n/2}=0$.

Use representatives $-n/2<r\le n/2$. For the single matrix and chirality define the current stress before taking its Hermitian part by
$$
N_m=\sum_{r<0}B_r B_{m-r}+\sum_{r\ge0}B_{m-r}B_r .
$$
The two sums run over those representatives. Moving the first sum back to the raw order gives exactly
$$
N_m=\sum_z e^{-i\varepsilon\theta mz}
\left(n I_z^2+\sum_y C(y-z)[I_y,I_z]\right),\qquad
C(d)=\sum_{r<0}e^{-i\varepsilon\theta rd}. \tag{1}
$$
In the raw order the sum over all $r$ forces the positions to coincide by the finite Fourier identity. In the correction the range of $r$ stays fixed as $m$ varies, and the $m$-phase sits on the second density. Even tensor densities at disjoint supports commute. Thus the sum over $y$ in (1) only uses cyclic distances at most $4R_n$ from $z$, with the entire term within radius $6R_n$ about $z$.

Define $\widetilde N_m=(N_m+N_{-m}^*)/2$. It obeys $\widetilde N_m^*=\widetilde N_{-m}$. For a real smooth $f$, the sum $\sum_{m\in\mathbb Z}\widehat f_m\widetilde N_m$ is the Hermitian part of (1) with the coefficient at $z$ exactly $f(-\varepsilon\theta z)$. The full Fourier series is used. There are finitely many sites and the series is absolutely convergent at each size, so this statement includes every aliased $m$. The Fourier coefficients $C(d)$ can be long range, but multiply zero commutators outside the stated finite window.

For convergence of the adjoint, taking the adjoint of $N_{-m}$ and replacing $r$ by $-r$ interchanges the two nonzero ranges except at the representative endpoint $n/2$, which vanishes. At $r=0$ the two orders differ. Thus
$$
N_{-m}^*=N_m+[B_0,B_m]. \tag{2}
$$

## Bounds and convergence of the current stress

Let $\xi$ be a word with at most $k$ flips in $|j|\le M$. Constants for finite linear combinations follow by the triangle inequality. If $|\ell|\le n/16$ and $M+|\ell|<n/8$, applying $J_\ell^n$ to $T_n\xi$ gives an expansion with at most $C(1+k+|\ell|)$ terms. Each term changes at most two flips and every resulting flip lies in $|j|\le M+|\ell|$. For $\ell\ne0$ this follows from the one-body shift by $-\varepsilon\theta\ell$. A nonzero summand either touches a flipped flavour mode or crosses an edge of the unperturbed sea. There are at most $|\ell|$ crossing momenta and at most a fixed number of flavour matrix entries per momentum or flipped mode. For $\ell=0$ the normal-ordered diagonal contribution on the sea cancels exactly, and an off-diagonal flavour entry at a momentum can act only when that momentum has a flip. The remaining zero-mode terms have the same bounds.

In the resulting range of momenta $|\sin\kappa|\ge1/2$. The majority filter differs from one on the selected branch and from zero on the opposite branch by at most $e^{-R_n/8}$, by the binomial tail bound at distance at least $1/4$ from $1/2$. Thus each nonzero coefficient differs from the continuum one by $O(e^{-R_n/8})$, where opposite-branch terms have continuum coefficient zero. CAR signs agree because the transcription uses the same fixed words. The mean subtraction at $\ell=0$ leaves exactly the flip contributions in both calculations. These facts give the stated coefficient estimate in the word expansion, with the scalar contributions of zero-mode diagonal flips counted separately.

For $|m|\le n/64$ and $|r|\le n/32$ both current indices $r,m-r$ have absolute value at most $3n/64$. From a fixed word their two-step support satisfies $M+|r|+|m-r|<n/8$ for large $n$. Applying the previous paragraph twice, in either order, gives error $O_\xi(n^2 e^{-R_n/8})$ for the product on that word. Indeed the first step adds at most two flips, there are $O_\xi(n^2)$ ordered pairs of terms, and each product of coefficients differs by $O(e^{-R_n/8})$. This comparison includes (2) with the indices $0,m$. Its continuum commutator vanishes, and inserting $g_m$ does not increase the error.

On the full tensor Hilbert space $\|J_r^n\|\le Cn$, since each $j_y$ has bounded norm uniformly in $y,n$. For $|r|>n/32$ in the representative set,
$$
g_r\le\exp\!\left(-R_n(\pi/32)^2\right)\le n^{-4\pi^2},
$$
using $\log\cos x\le -x^2/2$ for $0\le x<\pi/2$, with the endpoint zero. Thus in either order the sum of the omitted products in this range has norm $O(n^{3-4\pi^2})$. Altogether, for $|m|\le n/64$, $N_m T_n\xi$ differs by $O_\xi(n^3e^{-R_n/8}+n^{3-4\pi^2})$ from the transcription of the continuum ordered sum over $|r|\le n/32$ with coefficients $g_rg_{m-r}$. The Hermitian mode $\widetilde N_m$ has the same estimate by (2).

The continuum energy transfer identity $[D,J_\ell]=-\ell J_\ell$ follows from the single shift in its definition. If $\xi$ has energy at most $E$, a rightmost current of index greater than $E$ kills it. In the $r\ge0$ part of the normally ordered sum only $r\le E$ can contribute. In the $r<0$ part only $m-r\le E$ can contribute. Thus at most $O_\xi(1+|m|)$ terms survive, with both indices bounded by $E+2|m|$. By the same Pauli count their product on $\xi$ is bounded by $O_\xi((1+|m|)^2)$. The resulting cubic bound holds also with the coefficients $g_rg_{m-r}$ and after transcription. For $|m|>n/64$ the global $O(n^3)$ bound on the finite sum and its adjoint is $O((1+|m|)^3)$. Therefore
$$
\|\widetilde N_m T_n\xi\|\le C_\xi(1+|m|)^3
$$
uniformly in $m,n$ for large $n$. At any fixed $m$, the contributing continuum indices are finite, and $g_r\to1$ at every fixed $r$. The limit of $\widetilde N_m$ on labels is the continuum normally ordered mode, with the stated order of the zero mode. The same-matrix zero-mode commutator vanishes there.

## Subtracting the current stress

Let $b_y$ now denote the free hopping bond, summed over the six flavours, and put $E_n=-12\csc(\pi/n)$. As in [W34](dimer-stress.md), use the free generator
$$
\Theta^{\mathrm{free},\varepsilon}_n(f)
=\sum_y\left[
 f(-\varepsilon\theta(y+\tfrac12))\,\frac n{8\pi}(b_y-E_n/n)
+\varepsilon f(-\varepsilon\theta(y+1))\,\frac{in}{16\pi}[b_y,b_{y+1}]
\right].
$$
The one-body symbols of W34 apply flavour by flavour, since the free bond is a direct sum of the same shift and second quantisation respects commutators. The antiperiodic reference subtraction is exactly six times that in W34. At $m=0$ the free sea energy cancels and the free sea current is zero by symmetry of its momenta. At $m\ne0$ the symbol is supported by Pauli on the edge crossers and the flips described above, tending to $t-m/2$ on the selected branch and zero on the other. The same bounds give convergence of each fixed mode on $\mathcal E$ and the label bound $C_\xi(1+|m|)^2$ for $|m|\le n/64$. For larger $m$ the operator norm bound $C n^2$ from the local definition gives the same polynomial estimate. This uses the free bond alone.

Using a copy $\widetilde N^{A,\varepsilon}_m$ of the preceding construction for each matrix and chirality, set
$$
A_n(f_+,f_-)=
\sum_\varepsilon\left(\Theta^{\mathrm{free},\varepsilon}_n(f_\varepsilon)
-\sum_A a_A\sum_{m\in\mathbb Z}\widehat f_{\varepsilon,m}\widetilde N^{A,\varepsilon}_m\right).
$$
All series are absolutely convergent at finite size. This operator is self-adjoint for real smooth smearings. The free term uses at most three consecutive sites around each sampled angle, and (1) gives the support of the current term. Since $R_n/n\to0$, a fixed compact support inside $I$ gives the asserted membership in the arc algebra for all sufficiently large $n$. Functional calculus there places the exponentials in the same algebra.

The polynomial label bounds and rapid Fourier decay allow dominated convergence of the modes on $\mathcal E$, giving the desired difference limit on $\mathcal E_{\mathrm{phys}}$. The limiting operator is the T1 coset smearing with the indicated core on the physical space. [W34, Lemma T](dimer-stress.md#2-results) now applies to the contractions $T_n|_{\mathcal H_{\mathrm{phys}}}$ and the self-adjoint generators on the two spaces. It gives the resolvent and unitary limits. Taking negative $t$ gives the adjoints, and finite products follow by telescoping against fixed physical label vectors.

## Scope and dependencies

The construction uses the T1 coset and its smooth self-adjoint generators, the T2 label and lattice current formulas, and W34 items 1–2 and 6 for the free term and Lemma T for exponentiation. The support bound is exact on the tensor ring. The physical label sector of interest is selected by T2. Identification of the resulting operator-algebraic limit and extensions to other categories remain separate questions.
