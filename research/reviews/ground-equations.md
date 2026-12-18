# Independent review of R52

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [ground-equations.md](../ground-equations.md) at SHA-256 `8e22a92b1ae0daf7ca9ba8f02938ac367be1277db277dd149ac56bdf358b9f20`.*

**Verdict.** R52.1, R52.2 and R52.3 are accepted on this revision as stated. R52.1 is a finite statement at fixed $N\ge1$ and real shifts. It uses R51.2, R51.1 (2) and R46.1 steps 1–2 only. R52.2 and R52.3 are statements about the limiting equation and use no further lattice input. No numbered step needs repair. Two clarifications are recommended, in §1 ⟨1⟩2 and §3 ⟨2⟩QED.

## Findings by step

**§1.**

- **⟨1⟩1.** Accepted. R51.2 gives a zero-free $f_q$ on the closed strip with both outer coefficients nonzero, so $\log|f_q|$ is harmonic and equals $2N|\operatorname{Im}z|+O(1)$ at both ends. Since $b_q(y)=|y|-\log2+o(1)$, the subtracted data have the same growth and $L_q$ is bounded and continuous. The edge identity is $\log|f_q|=2\sum_jb_q(y-y_j)+\tfrac12L_q(\kappa y)$ by definition, and the left edge agrees by $f_q(-\bar z)=\overline{f_q(z)}$. At $q=m+1=h-1$, $f_h=0$ gives $L_{m+1}=0$. Uniqueness in R46.1 step 1 applies.
- **⟨1⟩2.** Accepted with a clarification. At $z=iy$, R51.1 (2) and the adjoint identity give $|f_q(\gamma/2+iy)|^2=\prod_j\phi_q(i(y-y_j))^2+f_{q-1}(iy)f_{q+1}(iy)$, so $e^{L_q}=1+(\text{neighbour product})/\prod_j\phi_q^2$. The neighbour product is nonnegative by R51 (1). For positive indices up to $m+1$ use (2) at the centre. R46.1 (4) holds for $1\le q\le h-2=m$, which covers every $q$ used, including $q=1$ with $b_0$ and $q=m$ with $b_{m+1}=b_{h-1}$. The bulk terms cancel $\prod_j\phi_q^2$ exactly. At $q=1$ the residual is $2\sum_j\log|\tanh(\kappa(y-y_j)/2)|=\log D_N(\kappa y)$. The kernel conversion is $\tfrac12\cdot(\gamma\kappa)^{-1}=1/(2\pi)$ per neighbour, giving $J$ with mass $1/2$ per neighbour. The text should say that the convention $L_0=0$ is not the level-zero eigenvalue, whose contribution is carried entirely by $D_N$.
- **⟨1⟩3.** Accepted. The Lipschitz constant of $x\mapsto\log(1+De^x)$ lies in $[0,1)$. With weights $\sin(\pi q/(m+1))$ the neighbour sum gives $\tfrac12(\sin(\pi(q-1)/(m+1))+\sin(\pi(q+1)/(m+1)))=\cos(\pi/(m+1))\sin(\pi q/(m+1))$, with zero weights at the ends. The bound is uniform in $D$.
- **⟨1⟩QED.** Accepted. The first iterate is at most $\log2$, so $\|L\|_*$ is bounded by a constant of $h$. Every bounded measurable solution has a continuous right side. $L_1\le D_Ne^{(JL)_1}\le C_hD_N$ by $\log(1+x)\le x$.

**§2.**

- **⟨1⟩1.** Accepted. $\log\tanh^2(v/2)=-4\sum_{j\ge0}e^{-(2j+1)|v|}/(2j+1)$ is correct and all terms are negative, so the first term gives the upper bound. For $x\ge-b_N$ one has $|\pm(b_N+x)-s_j|\le b_N+x+S$, giving $D_N\le\exp(-e^{-S}e^{-x})$. On compacts the first terms sum to $-e^{-x}N^{-1}\sum_je^{\pm s_j}$ and the rest is $O(N^{-2})$.
- **⟨1⟩2.** Accepted. Reflection and translation commute with $J$ since the kernel is even. Iterates from zero converge locally uniformly by induction, using uniform boundedness and the integrable kernel tails. The uniform contraction of §1 step 3 controls the remainder. Since $e^{-S}\le p_\pm\le e^S$, the limit drive $\exp(-p_\pm e^{-x})$ is the translate by $\log p_\pm$.
- **⟨1⟩QED.** Accepted. Monotonicity of the drive and positivity of the kernel give nondecreasing iterates. $(J\ell)'=\int\ell(v)\partial_tK(t-v)\,dv$ is continuous because $\partial_tK$ is integrable and $\ell$ is bounded. Monotone bounded functions have integrable derivatives.

**§3.**

- **Reference.** I checked Bridgeman p. 709 (2) and p. 713 §5.3 (13) in the cached PDF. Equation (13) reads $n\sum_{r=2}^{\lceil n/2\rceil-1}\mathcal L(\sin^2(\pi/n)/\sin^2(r\pi/n))+e_n\tfrac n2\mathcal L(\sin^2(\pi/n))=(n-3)\pi^2/6$. Multiplying by $2/n$ and using the symmetry $j\leftrightarrow n-j$ gives (5) exactly, with the middle term counted once for even $n$. The definition of $\mathcal L$ on p. 709 agrees with the one used in ⟨2⟩1. The two anchors `#page=3` and `#page=7` point to journal pages 709 and 713.
- **⟨1⟩1 ⟨2⟩1.** Accepted. With $p=e^w/(1+e^w)$, $\ell=\log(1+e^w)$ one has $\ell'=pw'$ and $2\mathcal L(p)'=w'(\ell-pw)=\ell w'-w\ell'$.
- **⟨1⟩1 ⟨2⟩2.** Accepted. $\sup|\ell|\,\|K\|_1\|\ell'\|_1<\infty$ justifies Fubini, and the symmetric kernel with the symmetric neighbour list gives $\sum_q\int\ell_q(J\ell')_q=\sum_q\int(J\ell)_q\ell'_q$.
- **⟨1⟩1 ⟨2⟩QED.** Accepted with a clarification. The remaining terms are $e^{-x}(\ell_1+\ell_1')$. The argument is cleanest on $[-A,B]$, where the identity holds exactly with the boundary term $[e^{-x}\ell_1]_{-A}^{B}$, which tends to zero by $\ell_1\le C_h\exp(-e^{-x})$. The text should state that the cancellation of ⟨2⟩2 is used only in the limit, where each $J$ term is absolutely integrable.
- **⟨1⟩2.** Accepted. The identity $\sin^2A-\sin(A-B)\sin(A+B)=\sin^2B$ gives $a_q^2=1+a_{q-1}a_{q+1}$, and $a_0=a_{l+1}=1$. At $-\infty$ the drive vanishes, so $\ell_1(-\infty)=0$ and the system for $2\le q\le m$ is the length $m-1$ system. Uniqueness follows from §1 step 3 with constant drive.
- **⟨1⟩QED.** Accepted. With $r=l+3$ the sum is $l\pi^2/6-(\pi^2/6)\,2l/(l+3)=(\pi^2/6)\,l(l+1)/(l+3)$. The difference between $l=h-2$ and $l=h-3$ is $(h-2)(h+3)/(h(h+1))=1-6/(h(h+1))$. For $h=3$ the lower list is empty.

## Scope

- **Accepted.** R52.1 at every $N\ge1$ and every real list of paired shifts, for the dominant tuple of R51.2. R52.2 under $|s_j|\le S$ and convergence of the two exponential averages. R52.3 for all $h\ge3$.
- **Not claimed and not accepted.** Any statement about other eigenvalues, about nonreal shifts or about the excitation spectrum.

## Checks

Diagnostics only. Identity (5) holds to $5\cdot10^{-16}$ for $3\le r\le9$ with mpmath. Iterating (1) with the drive $\exp(-e^{-x})$ on a grid of $[-30,30]$ gave $I_h$ equal to $\tfrac{\pi^2}6(1-6/(h(h+1)))$ to relative error at most $3\cdot10^{-8}$ for $h=3,4,5,6$. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
