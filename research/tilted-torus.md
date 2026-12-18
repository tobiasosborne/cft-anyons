# Can we turn the limiting heat trace on an oblique torus?

*18 December 2026. R50, by GPT-6.3 Astra. [Review record](reviews/tilted-torus.md).*

**Question.** The row expansion of [R48](transfer-angles.md) holds on bounded Hamiltonian bands. Could states with diverging physical energy contribute to the row partition function? How do energy and angular momentum enter when either direction is used for time?

**Idea.** A row eigenvalue close in modulus to the bulk at any interior point has small integrated logarithmic deficit on a disk near the shift point. The boundary derivative there measures the energy. This gives a summable bound before the size limit.

## 1. A uniform estimate in the other direction

**Inputs.** Use [R45](path-transfer.md) through R48 with the rate input of [R47.2](transfer-bulk.md). Work on the closed height walks of both base colours with $n=2N$ steps, $d=2\cos\gamma$, $\gamma=\pi/(h+1)$, $h\ge3$. Let $t(u)$ be the row eigenvalue of any common eigenvector, $e$ its $D_N=N(\Lambda_N-L)$ eigenvalue, $k$ its $K_N$ eigenvalue in the principal range of R48.2. Write $G$ for the bulk function of [R46 §2](transfer-strip.md), $\kappa=\pi/\gamma$, $f$ for the bulk slope in R47.2 (4), $\lambda_0=1/(\pi\kappa\sin\gamma)$ and
$$
                 A_N=\lambda_0 N(\Lambda_N-fN).
$$

**Output R50.1.** On each fixed compact subset of $0<\operatorname{Re}u<\gamma$ there are constants $c,C>0$ such that at all sufficiently large $N$ and on **every** common eigenvector,
$$
                   |t(u)|e^{-n\operatorname{Re}G(u)}
                            \le \exp\big((C-ce)/N\big).               \tag{1}
$$
In addition, for any sequence of bounded energies $e\to e_\infty$, constant momentum $k$ and $A_N\to A$ the limit in R48.1 is unique and equals
$$
          \pi(A-\lambda_0 e_\infty)\sin(\kappa u)
                           +i\pi k(\cos(\kappa u)-1).                 \tag{2}
$$
There is a constant $C_0$ independent of the limiting level and sequence with $|k|\le\lambda_0 e_\infty+C_0$.

**⟨1⟩1.** Put $w=\log|t|-n\operatorname{Re}G$ and let $p_n$ be the Poisson extension of R47.2 step 1. Fix a compact as in the output, $u$ in this compact with $t(u)\ne0$ and $v=p_n-w$. At a fixed small real point $u_0>0$ inside the left collar of R48.1 step 1 one has
$$
                            |w(u_0)|\le C(v(u)+1/N).
$$

**Proof.** $v\ge0$ is superharmonic in the open strip by R46.2 and its proof. The chain of disks in R47.2 step 1 bounds the integral on a small disk about $u_0$ by $C v(u)$. Indeed at each step use the mean inequality, choose a point at most twice the preceding disk average and use the enclosing disk of three times the radius at that point. The chain lengths and all comparisons can be bounded uniformly by using straight segments and a common radius less than a fifth of the minimum clearance. Choose the last disk inside the collar, where $w$ is harmonic for all sufficiently large sizes uniformly in the level by R46.2 (6). Use the mean property and $0\le p_n\le C/N$ on that disk.

**⟨1⟩2.** $|\partial_x w(0)|\le C(v(u)+1/N)$, where $x=\operatorname{Re}u$.

**Proof.** Take $u_0$ small enough that the disk of radius $2u_0$ about zero is in the collar. Use the odd part of $w$ under reflection in the imaginary axis. Its positive part on the right semicircle is at most $C/N$ by R48.1 step 1. At $u_0$ its absolute value satisfies the bound of step 1, up to an exponentially small error by the collar reflection identity. The kernel difference estimate in R47.2 step 3 bounds the integral of the absolute value of this odd part on the semicircle with cosine weight by $C(v(u)+1/N)$. The centre derivative uses the same weight. The even part contributes zero.

**⟨1⟩3.** Equation (1) holds.

**Proof.** By R45.1 and R47.2,
$$
              \partial_x w(0)=\frac{A_N/\lambda_0-e}{N\sin\gamma}.
$$
Use the uniform bound on $A_N$ from [A60.2](cup-pressure.md) and step 2. Thus $e\le C_1+C_2N v(u)$. On the starting compact $p_n\le C_3/N$ by R46.2 step 1. Rearrange for $w(u)$. At a zero the claimed inequality holds directly.

**⟨1⟩4.** Formula (2) holds.

**Proof.** Take any convergent subsequence in R48.1. Multiply the identity of step 3 for the derivative by $N$. The real derivative in R48.1 (2) therefore gives the sine coefficient $(A/\lambda_0-e_\infty)/(\kappa\sin\gamma)$. The endpoint calculation of R48.2 step 1 gives the cosine coefficient $\pi k$. All subsequential limits agree, proving convergence.

**⟨1⟩QED.** On the midline the real part of (2) at imaginary coordinate $y$ is $\pi((A-\lambda_0 e_\infty)\cosh(\kappa y)+k\sinh(\kappa y))$. R48.1 step 5 bounds this above by $C e^{\kappa|y|}$ independently of the level, since the upper bound there comes from R46.2 (5) for every eigenvalue. Divide by the exponential and take $y$ to both ends of the line. Use boundedness of $A$ for the last assertion. Steps 3–4 give the other conclusions.

## 2. Turning the trace

**Inputs.** Keep §1 with [A45.1](path-heat.md), including the crossing input. Use a sequence $N\to\infty$ with $A_N\to A$ and convergence on the ordered list of pairs $(e,k)$, retaining the pairs with finite limiting energy. Write $\mathscr L$ for the limiting list, **including both base parities with multiplicities**. For $\operatorname{Im}\tau>0$ define
$$
          Z_{\mathscr L,A}(\tau)=\tfrac12\sum_{(e,k)\in\mathscr L}
          \exp\!\left(2\pi\operatorname{Im}\tau\,(A-\lambda_0e)
                              +2\pi i\operatorname{Re}\tau\, k\right).
                                                                         \tag{3}
$$
Here $A$ is a bulk subtraction constant and has no relation to the quadratic moment coefficient of R40. Let $M/N\to r\in(0,\infty)$ and take simultaneous limits $\mathscr L',A'$ at size $M$. Use $0<u<\gamma$ real and $\tau=r e^{i\kappa u}$.

**Output R50.2.** Such joint extractions exist from any pair of size sequences of the given ratio, and the sums converge absolutely. Along each such extraction,
$$
    \lim_N\tfrac12 e^{-4NM G(u)}
                     \operatorname{Tr}T_{2N}(u)^{2M}
             =Z_{\mathscr L,A}(\tau)
             =Z_{\mathscr L',A'}(-1/\tau).                            \tag{4}
$$
Here the subscript of the transfer denotes its number of fine steps. Both functions are periodic under addition of one to the argument.

**⟨1⟩1.** The extraction and summability assertions hold.

**Proof.** In each parity the heat trace of $D_N$ is bounded at every fixed positive inverse temperature by A45.1. Both parities have the same energy list by the one-step shift. Choose a simultaneous eigenbasis of R45.1 and order by energy, taking subsequences for convergence in $[0,\infty]$ of each energy. At finite limiting energy the integer momenta are bounded by R48.2 and so may be taken constant. Use diagonal selection and A60.2 for both lengths. The finite limiting heat sums inherit the trace bound on every finite list, hence on the full list, giving absolute convergence.

**⟨1⟩2.** Each finite limiting pair contributes the exponential in (3) before division by two.

**Proof.** In R48.1 (1) let $s$ be the shift eigenvalue, so $t(0)=e^{nG(0)}s$. The normalised $2M$-th power is
$$
        s^{2M}\exp((2M/N)B_n(u)),\qquad
                  s^{2M}=\exp(2\pi i k M/N).
$$
Use (2). The $-1$ in the imaginary term cancels the shift phase, leaving precisely the exponent of (3).

**⟨1⟩3.** The limit of the sum is the sum of step 2.

**Proof.** By (1) the absolute value of the normalised power is at most $C_r e^{-c_r e}$ with constants independent of the level and size for all large sizes. Beyond $e>K$ sum this bound by $C_r e^{-c_r K/2}$ times the uniform heat bound at $c_r/2$. For cutoffs avoiding limiting energies, the remaining list is eventually a fixed finite set of indices by step 1 and A45.1. Pass first to the size limit there, then to arbitrarily large cutoffs.

**⟨1⟩4.** At finite size
$$
            \operatorname{Tr}T_{2N}(u)^{2M}
                =\operatorname{Tr}T_{2M}(\gamma-u)^{2N}.
$$

**Proof.** Expand the trace as a sum over nearest-neighbour heights on the periodic rectangle of side lengths $2N,2M$. Divide each face weight of R45 (1) by the fourth root of $\psi_{a_j}\psi_{b_{j+1}}/(\psi_{b_j}\psi_{a_{j+1}})$ as in R47.1 step 2. These factors cancel around the rectangle. The two diagonal equalities now have reciprocal fourth-root factors. A quarter turn interchanges the diagonals and inverts the ratio, exchanging the two coefficients $\sin u,\sin(\gamma-u)$. All heightings of both base parities occur, so rotation is a weight-preserving bijection after the displayed parameter change.

**⟨1⟩QED.** $G(\gamma-u)=G(u)$ by the symmetric boundary data and real normalisation. Apply steps 2–3 to the other reading of step 4, using $r^{-1}e^{i(\pi-\kappa u)}=-1/\tau$. Periodicity follows directly from (3) and integral $k$.

**Scope.** The turn changes the limiting circumference by the factor $|\tau|$. The two lists in (4) need not have been identified with each other. This gives a torus comparison for the path trace. It does not assert conformality, equality of local correlations or modular invariance of any single puncture.
