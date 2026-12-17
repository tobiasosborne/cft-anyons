# Can we differentiate the reconstructed stress at time zero?

*17 December 2026. R28, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/stress-clock.md).*

**Question.** The stress comparison in [R27 §5](stress-density.md) uses two times a distance $1/n$ apart. Can we replace its divided difference by the microscopic Heisenberg derivative on the actual ground state?

**Answer under the R27 inputs.** The raw derivative diverges in vector norm. A rare configuration in which the clock has collected the whole spin state is absent from the output of the stress sample. This forces some amplitude into a very high energy band. Averaging the observable over the original time step restores convergence of its derivative on this vector. The average has no proved microscopic support bound.

## 1. The last clock position

**Inputs.** Use the [L14 §§2–3](mobile-sweep.md) Hamiltonian with [L15 §§1–3](sparse-sweep.md) on $N=nR$ blocks, on a fixed neutral ring. Work in its invariant one-mark subspace $\mathcal M_N$. Write
$$
 \mathsf K=N^{108}C+W,\qquad P=\mathbf1_{\{0\}}(C),\qquad
 \delta=N^{-2},\qquad Z=1+(2N-1)\delta^2 .
$$
Here $C$ is the selector and $W$ includes the hopping, its scalar shift and the program. Let $F$ be the orthogonal projection onto the legal final collecting words of [L14 §2 (1)](mobile-sweep.md) with $k=N-1$, summed over mark positions. Each has one $P_q$ letter, $N-2$ letters $D_{q,i}$ and one $G_{q,N-1}$, with the allowed sparse data. Let $E_0$ be the ground energy of the whole ring and assume $E_0=O(1)$. Put $D=\mathsf K-E_0$. All constants below are independent of $N$.

**Output R28.1.** There are $\gamma,c>0$ such that for every sufficiently large $N$ and every $\eta\in\mathcal M_N$ with $F\eta=0$,
$$
 \|\mathbf1_{[\gamma N^{102},\infty)}(D)\eta\|\ge cN^{-2}\|\eta\|,\qquad
 \|D\eta\|\ge c\gamma N^{100}\|\eta\|,\qquad
 \langle\eta,D\eta\rangle\ge c^2\gamma N^{98}\|\eta\|^2.            \tag{1}
$$

**⟨1⟩1.** On the selector kernel $\|Fv\|=(\delta/\sqrt Z)\|v\|$.

**Proof.** By L15 §2 each position has the common sparse input on every collecting entry with amplitude $\delta$ relative to the idle entry. Prefix inclusions are isometries. The final entry is one of these copies and the squared normalisation is $Z$. Different positions are orthogonal because the marked letter records them. This proves the identity on arbitrary superpositions.

**⟨1⟩2.** If $F\eta=0$ then $\|(1-P)\eta\|\ge(\delta/\sqrt Z)\|\eta\|$.

**Proof.** Step 1 gives $\|(1-F)P\|\le\sqrt{1-\delta^2/Z}$. Apply its adjoint to $\eta=(1-F)\eta$ and subtract the squared norm of $P\eta$ from $\|\eta\|^2$.

**⟨1⟩3.** For a sufficiently small fixed $\gamma>0$ and $Q=\mathbf1_{[0,\gamma N^{102})}(D)|_{\mathcal M_N}$ one has $\|(1-P)Q\|=O(N^{-60})$.

**Proof.** By L15 §2, $C\ge c_0N^{-6}(1-P)$ on $\mathcal M_N$. By L14 §3 with $s_N=N^2$, $\|W-E_0\|=O(N^{42})$. Indeed the hopping has norm $O(N)$ before its factor $N^{40}$ and the last-head program term has norm $O(s_N^6)$. Apply [L8 §2](annular-programs.md) with gap $c_0 N^{102}$ and perturbation norm $O(N^{42})$. Taking $\gamma=c_0/2$ separates precisely the first band by min–max. The projection estimate there gives the asserted bound.

**⟨1⟩QED.** The triangle inequality gives $\|(1-Q)\eta\|\ge\|(1-P)\eta\|-\|(1-P)Q\|\|\eta\|$. Steps 2–3 give (1)'s first estimate. On the high band multiply by its lower energy bound for the norm, and by the same bound on the squared weight for the expectation, using $D\ge0$ elsewhere.

## 2. A stress excitation of the actual ground state

**Inputs.** Use [R27 §§1–5](stress-density.md) including its rates and schedule $N\ge2^n$, with a simple vacuum $\Omega$ at zero, a positive spectral gap above it and trace-class heat for the continuum energy $H$. Use the vacuum Virasoro relations $L_j\Omega=0$ for $j\ge-1$, $[L_2,L_{-2}]=4L_0+c/2$ on each supplied ray, and the grade convention of [R26 §2](stress-sampling.md). Set $r=-2$ for a left ray of positive central charge $c_L$, or $r=2$ for a right ray of positive central charge $c_R$. Denote the selected charge by $c_*$ and put $\psi=(L_r^L+L_{-r}^R)\Omega$, omitting any absent ray. Let $Y=Y_r$ be the corrected harmonic of R27 and $Y(u)=e^{2\pi i u\mathsf K}Ye^{-2\pi i u\mathsf K}$. Write $\Lambda$ for its label comparison and $\Omega_N$ for the normalised ground vector phased against $\Lambda\Omega$.

**Output R28.2.** For $\eta=Y\Omega_N$,
$$
 \|\eta-\Lambda\psi\|\to0,\quad \|\psi\|^2=c_*/2,\quad
 \|\mathbf1_{(L,\infty)}(D)\eta\|\to0\quad\text{for each fixed } L>2 .
$$
Nevertheless (1) holds for $\eta$. In particular the energy-weighted tail above every such $L$ diverges, as does $\|Y'(0)\Omega_N\|$. For $\widetilde Y(u)=n\int_0^{1/n}Y(u+v)\,dv$ one has
$$
 \|\widetilde Y(0)\Omega_N-\Lambda\psi\|\to0,\qquad
 \|\widetilde Y'(0)\Omega_N-4\pi i\Lambda\psi\|\to0 .                  \tag{2}
$$

**⟨1⟩1.** For some $a>0$, set $\varepsilon=N^{-1}+e^{-a n^2}$. Then $|E_0|+\|\Omega_N-\Lambda\Omega\|=O(\varepsilon)$ and the ground state is eventually simple and in $\mathcal M_N$.

**Proof.** By R27 (5) at time one the operator norm distance from $e^{-\mathsf K}$ to $\Lambda e^{-H}\Lambda^*$ is $O(\varepsilon)$. The latter has top eigenvector $\Lambda\Omega$ of eigenvalue one and all remaining eigenvalues at most $e^{-g}$ for a fixed gap $g>0$, since $\Lambda$ is isometric on the cutoff and zero beyond it. Min–max gives the isolated largest eigenvalue $1+O(\varepsilon)$ of the actual heat. Project its eigenvector equation onto the orthogonal complement of $\Lambda\Omega$ and divide by the gap $1-e^{-g}-O(\varepsilon)$. This gives the vector bound after phasing. Taking the logarithm gives the energy bound. Mark number is conserved and $\Lambda\Omega$ has one mark, so nonzero overlap and simplicity force that mark number.

**⟨1⟩2.** $\eta$ lies in $\mathcal M_N$ and $F\eta=0$.

**Proof.** The R27 §4 correction is identically zero at the fixed harmonic for all sufficiently large $n$. By R27 §2 every translated sample acts only on a nonempty window of idle letters and preserves the marked and unmarked indices there. Its range is orthogonal to the words in $F$, which have no idle letter at any position. Summing and applying Step 1 proves both assertions even for windows through the seam.

**⟨1⟩3.** The unweighted vector and tail limits hold.

**Proof.** R27 §§2–3 give $\|Y\|\le2B$ with $B=2^{\lfloor n^{1/4}\rfloor}$ and $\|Y\Lambda\Omega-\Lambda\psi\|\to0$. Step 1 permits the actual ground vector since $B\varepsilon\to0$. The vacuum relations leave the selected $L_{-2}\Omega$ alone with squared norm $c_*/2$ and energy two. By R27 (5) and Step 1, $\|(e^{-D}-e^{-2})\Lambda\psi\|\to0$. On excitation energies above $L>2$ the absolute multiplier is at least $e^{-2}-e^{-L}$. This gives the stated tail limit by the first vector comparison.

**⟨1⟩4.** For any fixed $L>2$, $\|D\mathbf1_{(L,\infty)}(D)\eta\|$ grows at least as a positive constant times $N^{100}$.

**Proof.** Steps 1–2 permit R28.1, and Step 3 bounds the norm of $\eta$ away from zero. Restrict its energy-weighted norm to the band in (1), eventually above $L$. Since $Y'(0)\Omega_N=2\pi iD\eta$, the raw derivative diverges.

**⟨1⟩5.** The time average has the comparison (2).

**Proof.** For $0\le v\le1/n$, $Y(v)\Omega_N=e^{2\pi i v D}\eta$. By Step 3, R27 (5a) on the energy-two vector and $E_0=O(\varepsilon)$, this is $e^{4\pi i v}\Lambda\psi+o(1)$ uniformly. Averaging gives the first assertion. In finite dimension $\widetilde Y'(0)=n(Y(1/n)-Y)$. Apply R27 §5 ⟨1⟩4 on $\Lambda\Omega$. The target on either selected ray is $4\pi i\psi$. Changing to $\Omega_N$ costs $O(nB\varepsilon)=o(1)$ by Step 1.

**⟨1⟩QED.** Steps 2–4 give the loss and both scales of behaviour on the same vector. Step 5 gives the averaged representative.

**Scope.** The gap and powers of $N$ are specific to the clock in L14–L15. The derivative obstruction uses the range of the R27 samples. It leaves open a spatially local choice acting on the clock histories, including the final position. The result changes no fixed-word or two-time conclusion of R27. It says nothing about an intrinsic failure of Virasoro dynamics in the target theory.

**Diagnostics.** [Finite checks](../tests/test_stress_clock.py) test the angle to the terminal entry on two short paths with an internal spin, then compare the raw derivative and the short average in a two-level clock. The tests use smaller energy scales for numerical stability.
