# A convex form test between the annulus and the generator

*14 December 2026. [Independent check](reviews/annulus-form.md). Argument by GPT-6.3 Astra, written up by Sonnet 5.5.*

**Question.** [A12](annulus-resolvent.md) needs a preconditioner $P$ fixed before the couplings and a graph ball around it. Can the weight be the unknown $1+D(b)$ itself, with the test still convex in $b$? What does it cost relative to the bare annulus?

**Answer in brief.** Yes. The form residual $\|(1+D)^{-1/2}Y\|_{\rm HS}$ is cut out by one linear matrix inequality with an auxiliary $n\times n$ block, with no $P$ and no graph ball (A14.1). It vanishes exactly when the annulus residual vanishes and the first energy moments tend to zero (A14.3). The extra price is one affine equation. Preselecting the vacuum column makes its share of the residual free, which is a hidden input (A14.4). No feasibility is claimed.

## 1. Setting

As in A12. Fix $t>0$, $\Delta=\mathrm{diag}(\Delta_i)$ with $0\le\Delta_i\le\Delta_{\max}$, and columns $x_i$ of $X_N$ prepared independently of the couplings, in spin blocks, with bounded Gram matrix. Let $D=D_N(b)$ be affine in $b$ with one common density and vacuum subtraction, and $D\ge-\varepsilon_N\ge-\tfrac12$. Put
$$A=1+D\ge\tfrac12,\quad Y=DX-X\Delta,\quad R=e^{-tD}X-Xe^{-t\Delta},\quad \mu=\mathrm{tr}(X^*Y)=\sum_i\langle x_i,(D-\Delta_i)x_i\rangle.$$
$A$, $Y$ and $\mu$ are affine in $b$. Let $c,C$ be the constants of A12.2, which depend only on $t$ and $\Delta_{\max}$.

## 2. Results and proofs

**A14.**

1. For $\eta>0$, $\|A^{-1/2}Y\|_{\rm HS}\le\eta$ if and only if some Hermitian $S$ with $\mathrm{tr}\,S\le\eta^2$ satisfies $\begin{pmatrix}A&Y\\Y^*&S\end{pmatrix}\ge0$. With $A\ge\tfrac12$ and a coefficient ball imposed, the sets $K_N(\eta)$ of such $b$ are compact and convex. If every finite intersection $K_{N_1}(\eta_1)\cap\dots\cap K_{N_k}(\eta_k)$ is nonempty, one $b_*$ lies in all of them.
2. $\|R\|_{\rm HS}\le C\sqrt2\,\|A^{-1/2}Y\|_{\rm HS}$ and $\|A^{-1/2}Y\|_{\rm HS}\le\sqrt2\,\|Y\|_{\rm HS}$.
3. With $\kappa_0=(1+\Delta_{\max})\|X\|_{\rm HS}/c$,
$$\big|\,\|A^{-1/2}Y\|_{\rm HS}^2-\mu\,\big|\le\kappa_0\|R\|_{\rm HS}.$$
Hence along sequences with a fixed number $n$ of columns and bounded $\|X_N\|_{\rm HS}$, $\|A^{-1/2}Y\|\to0$ if and only if $\|R\|\to0$ and $\mu\to0$. Then each $m_i=\langle x_i,(D-\Delta_i)x_i\rangle\to0$ as well.
4. If $\Delta_i=0$, $\|x_i\|=1$, $\langle x_i,Dx_i\rangle=0$, then $\|A^{-1/2}Dx_i\|^2\le\varepsilon_N/(1-\varepsilon_N)$.

*Proof.* Item 1. For $A>0$, the block matrix is positive semidefinite exactly when $S\ge Y^*A^{-1}Y$ (Schur). The least trace is $\mathrm{tr}\,Y^*A^{-1}Y=\|A^{-1/2}Y\|^2_{\rm HS}$. The map $(A,Y)\mapsto\mathrm{tr}\,Y^*A^{-1}Y$ is jointly convex, and the constraint is a linear matrix inequality in $(b,S)$ since $A,Y$ are affine. Complex entries are harmless: $b$ is real and the block is Hermitian. Closedness is continuity on $\{A\ge\tfrac12\}$; equivalently, $S\ge0$ with $\mathrm{tr}\,S\le\eta^2$ is bounded, so $K_N(\eta)$ is the projection of a compact set. Nonempty compact nested sets intersect, as in A11b.

Item 2. $A^{-1/2}\le\sqrt2$, so $\|A^{-1}Y\|\le\sqrt2\|A^{-1/2}Y\|$, and A12.2 gives $\|R\|\le C\|A^{-1}Y\|$. For the second inequality, $A^{-1/2}Y=A^{-1/2}\cdot Y$.

Item 3. The squared norm is a sum over columns, so no cross term between columns arises. For one column put $d$ for the spectral variable of $D$. Then
$$\frac{(d-\Delta)^2}{1+d}=(d-\Delta)-\frac{(1+\Delta)(d-\Delta)}{1+d},$$
because $(d-\Delta)/(1+d)=1-(1+\Delta)/(1+d)$. The two factors are functions of $D$, so
$$\|A^{-1/2}Y_i\|^2=m_i-(1+\Delta_i)\rho_i,\qquad \rho_i=\langle x_i,A^{-1}Y_i\rangle.$$
Both $m_i$ and $\rho_i$ are real, being expectations of real functions of the self-adjoint $D$. By A12.2, which is columnwise, $\|A^{-1}Y_i\|\le\|R_i\|/c$, so $|\rho_i|\le\|x_i\|\|R_i\|/c$. Summing and applying Cauchy–Schwarz over columns gives the bound.

If $\|A^{-1/2}Y\|\to0$ then $\|R\|\to0$ by item 2, and $\mu\to0$ by the bound. Conversely the bound gives $\|A^{-1/2}Y\|^2\to0$. For the last claim, $m_i=\|A^{-1/2}Y_i\|^2+(1+\Delta_i)\rho_i\ge-(1+\Delta_i)|\rho_i|\ge-o(1)$ once $R\to0$. So $\liminf m_i\ge0$, and $\sum m_i\to0$ forces $\limsup m_i\le0$ for each $i$.

Item 4. At $\Delta=0$ the identity reads $\|A^{-1/2}Dx\|^2=\langle x,Dx\rangle-\langle x,D(1+D)^{-1}x\rangle=-\langle x,D(1+D)^{-1}x\rangle$. The function $-d/(1+d)$ is decreasing on $d>-1$, so on $d\ge-\varepsilon$ it is at most $\varepsilon/(1-\varepsilon)$. $\square$

**Separating examples.** Take $n=1$, $D\ge0$, $Dx_0=\Delta x_0$, $Dw=E_Nw$, with $x_0\perp w$ unit, and $x=x_0+\varepsilon_Nw$. The Gram matrix tends to $1$. Then $Y=\varepsilon_N(E_N-\Delta)w$, $\mu=\varepsilon_N^2(E_N-\Delta)$, $\|R\|\le\varepsilon_N$, and
$$\|A^{-1/2}Y\|^2=\frac{\varepsilon_N^2(E_N-\Delta)^2}{1+E_N}.$$
Let $E_N\to\infty$.

- *Annulus passes, form fails.* With $\varepsilon_N^2=1/E_N$: $\|R\|\to0$, yet $\mu\to1$ and $\|A^{-1/2}Y\|^2\to1$. The first moment detects the failure, as A14.3 requires.
- *Form passes, generator fails.* With $\varepsilon_N^2=E_N^{-3/2}$: $\|A^{-1/2}Y\|^2\sim E_N^{-1/2}\to0$ and $\mu\to0$, while $\|Y\|^2\sim E_N^{1/2}\to\infty$.

So the three tests, annulus $\Leftarrow$ form $\Leftarrow$ generator (A12, A14.2), are strictly ordered. A first moment alone is also insufficient: the [A11d example](annulus-inverse.md) has $\mu=0$ and $\|A^{-1/2}Y\|^2\to\Delta(1+\Delta)$.

## 3. Scope

- *Independent columns.* $X$ must not be prepared with the heat kernel of the couplings under variation. A column $e^{-bD(b)}V$ makes $Y$ nonaffine and the LMI is lost. Spin blocks may be arranged as in A11, and $S$ then splits by spin.
- *Hidden input in the vacuum.* By A14.4 a normalised vacuum column with centred energy and floor $\varepsilon_N\to0$ contributes at most $2\varepsilon_N$ to the squared form residual for every $b$. That is no evidence. The floor with centring says $\langle y,(D+\varepsilon_N)y\rangle=\varepsilon_N$, so $y$ must already be a form-almost ground vector of every admissible $H(b)$. A preselected $y$ is thus a strong input, which this test does not construct.
- *Weaker sufficient test, suggested by Fable.* For fixed positive $P$ and $c_0>0$, $c_0P\le A$ implies $A^{-1}\le c_0^{-1}P^{-1}$, so $\|A^{-1/2}Y\|^2\le c_0^{-1}\|P^{-1/2}Y\|^2$. Small $\|P^{-1/2}Y\|$ with the affine bound $c_0P\le A$ therefore suffices. It needs the fixed $P$ and gives only a sufficient condition.
- *Not claimed.* Novelty is not claimed: the Schur form of a quadratic is standard. Feasibility on any lattice model is not claimed. Nothing about highest weight, other sectors or a net follows beyond [A3](annulus-test.md). Higher moments are not tested, because A14.3 shows they are not needed for the annulus limit.
