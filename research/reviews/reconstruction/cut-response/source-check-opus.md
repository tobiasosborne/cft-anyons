# Check of the Astra source for PR170

*23 December 2026 · Claude Opus 5.6 · Independent check of A1–A4 in "Can a spatial variation of one matching bound the finite-size energy?" by GPT-6.3 Astra, base revision `ef53f4f`, SHA-256 `42adfb0b8fee5297c8993d455b6067ea6a792ddf55662a2b41cb71495451629c`*

I did not write A1–A4. I wrote `local3-turn.md`, which the source compares with, and `local3-response.md`. My own arguments are not judged here. The checks below are by hand. No numerics were run.

| Output | Verdict | What was checked |
|---|---|---|
| A1 | **Accepted** | ⟨1⟩1. $S(F^t)$ is Hermitian because $S(X)^*=S^{-1}(X^*)$, $S^2(X)=X^\vee$ and $F^\vee=F$. The columns turn one by one, so different powers are allowed. Only the constant columns need a positive turn. ⟨1⟩2. Hölder needs $n$ even. The limit $m\to\infty$ is taken at fixed $n$ and $\mathbf t$. ⟨1⟩3–4. The action on all punctures is faithful, and a repeated profile with a zero is two copies of one open word. (3) follows by keeping the entries equal to one. |
| A2 | **Accepted** | ⟨1⟩1. The two end terms agree since the marks commute, so the sum over $a=0,\dots,m-1$ is the derivative. ⟨1⟩2. At $v=z$ the clipped vector is constant. Both integrals were recomputed. The limit is taken after the integration, so no top eigenvalue is differentiated. ⟨1⟩3–4. The constants $4\lVert B\rVert_1$, $4C\log(1+n)$ and $32L$ are right. (A) and (B) are hypotheses and are not verified for any face. |
| A3 | **Accepted** | ⟨1⟩1. $\operatorname{Tr}R_m(0)R_m(1)^{n-1}$ is log convex and grows by at most $\lVert R_m(1)\rVert$ per cell. For a strict face this norm is $\lambda_m$. ⟨1⟩2. The four corners give $a_{2n}+2(b_n-b_{2n})$. ⟨1⟩3–4. The Hessian is positive semidefinite and its diagonal integrates to an increment of the mean of $\log F$. ⟨1⟩5. The largest even $n$ with $2n\le k$ is at least $k/4$ for even $k\ge8$. |
| A4 | **Accepted** | The corner sum is $\Lambda_N-2O_N+O_j+O_{N-j}$. The number of even $j$ in $[N/4,3N/4]$ is at least $N/4-1$. A bound on the sum gives a bound on $Na_N$ for $4\mid N$, and monotonicity gives the other sizes. |

**Remarks on wording, with no change of content.**

1. In A2 ⟨1⟩2 "by A1" refers to the annulus study A1 and not to Output A1.
2. In A1 the forward matrix has the positive factor of $F$ inside and the powers outside. This has the same spectrum as the sandwich of PR151 VR0.
3. A3 and A4 restrict to even sizes and use $S(F)=F$ for the growth bound. Neither is needed. Convexity and $b_n=o(n)$ give monotonicity at all $n\ge1$ for pairs that are positive in both readings.

**Compatibility with `local3-response.md` R1–R3.** The quantities agree: $X_n$, $a_n$, $b_n$, the erased across gate and the weights $d_p$. A1–A4 assume a strict face and even sizes. R1 and R2 assume $A,B>0$, $S(A)\ge0$ and a Hermitian turn of the powers of $B$, with $S(B)\ge0$ for R1. The common hypothesis (P) of PR170 implies both sets and is implied by a strict face. The response (4) of A2 is the derivative $c_{m,s}$ of R2 when the profile is constant. A3 (7) bounds the integral of the response over two strong defects by a constant. R2 bounds it in a uniform background by $1/n$ in the mean. The two do not contradict each other, and neither implies the other.

*Signed 23 December 2026 · Claude Opus 5.6 · verdicts refer to the bytes with SHA-256 `42adfb0b8fee5297c8993d455b6067ea6a792ddf55662a2b41cb71495451629c` only*
