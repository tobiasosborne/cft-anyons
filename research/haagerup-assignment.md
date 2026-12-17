# Which of the two lattice extensions carries $\mathcal H_3$?

*16 December 2026. HJ14, by GPT-6.3 Astra. [Conditional review by Opus 5.5](reviews/haagerup-assignment.md).*

**Question.** Does either assignment of the two intrinsic names fail the necessary crossing equations of [HJ13](haagerup-blocks.md)?

**Conclusion, conditional on HJ10–HJ13 and their chiral and categorical inputs.** In the root coordinates of [HJ11](haagerup-weights.md),
$$
       \boxed{\quad X_+=M_a,\qquad X_-=M_{c_0}.\quad}                        \tag{1}
$$
In particular the class of $\varpi_0+\varpi_6$ gives the $\mathcal H_2$ extension, and the class of $\varpi_0+\varpi_7$ gives the $\mathcal H_3$ extension, by [Arhancet III, Corollary 6.2, pp. 25–26](https://hexagonmath.org/pdf/2611.00164v1#page=25) and [Theorem 3.1(2)–(3), pp. 7–8](https://hexagonmath.org/pdf/2611.00164v1#page=7). Equivalently, on the unique $(0,6)$ lines the smaller reading of the second stress in [HJ5](haagerup-tops.md) belongs to $a$.

The proof below excludes $X_+=M_{c_0}$. A finite matrix has a bounded approximate left inverse. The infinite tail of the equations is too small to restore a nonzero solution. Existence for one of the two assignments comes from the assumed chiral identification in HJ13. The argument does not use a construction of lattice approximations, fusion localisers or the braided equivalence search of HJ7.

## 1. Fourier projection

Write $s=(i,j,n)$ for an index in HJ13 (8), using the twelve channels and four affine types there. Use ordering 0 if $j<2$ and ordering 1 otherwise. For $j<2$ keep only $(-1)^{n+j}=\epsilon_i$, and for $n=0$ impose the top restrictions HJ13 (4). Put
$$
       \tau=x+iy,\qquad y=1/2,\qquad
       u_s^p=b^p_s e^{-\pi y\nu_s^p},\qquad \sigma_s=(-1)^n\epsilon_i .
$$
Here $b^p_s$ is the unweighted coefficient in that ordering. For a fixed row $s$ and $p$ project on $-1/2\le x\le1/2$ against $e^{-\pi i\nu_s^p x}$. For $j<2$ use $f^p_{0ij}$. For $j\ge2$ use
$$
                 \tfrac12\left(f^p_{1ij}+\sigma_s f^p_{2ij}\right).
$$
The exchange rule in HJ13 (7) leaves the indicated coefficient and removes the opposite parity. All other frequencies in this component then differ by nonzero even integers. The integral is exactly $u_s^p$.

Use the reversal equation before integrating. The reversal matrices square to the identity, so each output on this horizontal segment is obtained from the input at $-1/\tau$ with multiplier $(-1)^p(-i\tau)^{p-2/5}$. Write $t=(k,l,m)$ for a column. Then $u^p=K^p u^p$ with
$$
 \begin{split}
 K^p_{st}&=(-1)^p F_{ik} E_{st} J_p(\nu_s^p,\nu_t^p),\\
 J_p(\mu,\nu)&=\int_{-1/2}^{1/2}
        (-i\tau)^{p-2/5}\exp\left(-\pi i\mu x+\pi(y-i/\tau)\nu\right)\,dx,\\
 E_{st}&=\begin{cases}
 0&j,l<2,\\
 C_{j,l-2}\sigma_t&j<2,\ l\ge2,\\
 C_{l,j-2}\sigma_s/2&j\ge2,\ l<2,\\
 (U_{11})_{j-2,l-2}/2&j,l\ge2 .
 \end{cases}
 \end{split}                                                          \tag{2}
$$
Use the zero-based indices of [HJ12](haagerup-recoupling.md) and HJ13 (5)–(6). The two terms in the mixed row come from orderings 2 and 1, respectively. All integrals are real by conjugating $x\mapsto-x$. The solution coefficients may be complex. Absolute convergence on the segment and at its reversed points justifies integration term by term.

## 2. A bound for the discarded columns

Let $W$ be the supremum of $|u_s^p|$ over all indices and both $p$, finite by convergence at $iy$. Let $L$ be the maximum on $n<16$. We have
$$
    \nu_s^p\ge -7/10,\qquad \nu_s^p\ge n-3/2.
$$
The first bound at $n=0$ follows by the allowed types, otherwise the second suffices. On the segment $1\le\operatorname{Im}(-1/\tau)\le2$ and $|(-i\tau)^{p-2/5}|<2$. For a fixed column grade the row sum of the absolute mixing coefficients in (2) is at most $\sqrt{24}<5$ by Cauchy–Schwarz on the unitary tensor product. For mixed rows take the mean of two such bounds. Consequently in any row the omitted contribution is at most
$$
     \delta W,\qquad
     \delta=13\exp[-\pi(16-3/2)/2]<2\cdot10^{-9},                       \tag{3}
$$
by summing the geometric series with ratio $e^{-\pi/2}$ and using $10/(1-e^{-\pi/2})<13$. The lower grades contribute at most
$$
     10\left(2e^{1.05\pi}+
           \frac{e^{-\pi/4}}{1-e^{-\pi/2}}\right)L<1024L .
$$
The first two grades use the uniform lower bound on frequency. This argument applies also to **rows** of arbitrarily high grade, since the outgoing Fourier phase has magnitude one. Thus $W\le1024L+\delta W$ and $W\le2048L$. In particular the omitted coefficients are controlled by the very vector we are testing.

## 3. Enclosing the finite matrix

Keep the $564$ indices with $n<16$ for each of $p=0,1$. Take both diagonal blocks $1-K^p$ on these indices and append HJ13 (9)–(12), using $X_+=M_{c_0}$ and $X_-=M_a$. Each equation $b^1_s=v b^0_t$ is written as
$$
                  u_s^1-v e^{\pi y(\nu_t^0-\nu_s^1)}u_t^0=0 .
$$
This defines a $1141\times1128$ matrix $M$. By construction the retained vector $u$ satisfies
$$
                       \|u\|_\infty=L,\qquad \|Mu\|_\infty\le\delta W.     \tag{4}
$$
The condition $x_{000}=1$ is used only to force $L>0$. It is not a row of $M$.

Compute (2) with eight equal panels and 40-point Gauss–Legendre quadrature on each. Here is an absolute error bound including the derivatives implicit in the quadrature. Extend the integrand in $x$ to the closed disk of radius $1/8$ about each panel midpoint. There $|\operatorname{Re}\tau|\le5/8$ and $3/8\le\operatorname{Im}\tau\le5/8$, so
$$
                 1/2\le\operatorname{Im}(-1/\tau)\le8/3 .
$$
For the lower bound minimise $v/((5/8)^2+v^2)$ at $v=3/8$. The logarithm of $-i\tau$ is analytic there. Since $|\mu|\le16$ and $\nu\ge-7/10$, the modulus of the integrand is at most
$$
              2 e^{2\pi}e^{(7/10)\pi(8/3-1/2)}<2^{18}.
$$
Every point of a panel lies within $1/16$ of its midpoint. Cauchy's estimate makes the remainder after degree 79 at most $2^{18}2^{-79}$. The quadrature is exact to degree 79 with positive weights. Indeed divide a polynomial by the degree-40 Legendre polynomial and use orthogonality for the quotient and interpolation for the remainder. Integrating the squares of the cardinal polynomials proves positivity. The sum of all panel lengths and the sum of all weights are each one. Thus the absolute error is at most $2^{-60}<2^{-56}$, and the script enlarges **each integral** by $2^{-56}$. It uses twice the real part on the four positive panels. Nodes, weights, elementary functions and all matrix products are enclosed by ball arithmetic.

## 4. A left inverse with slack

The [verifier](../scripts/haagerup_assignment.py) uses a floating-point pseudoinverse of the midpoint matrix to propose a $1128\times1141$ witness $C_*$. It converts the resulting binary floats back to balls and computes two induced maximum-row-sum bounds with the enclosed matrix, accepting only if
$$
     \|C_*\|_\infty<512,\qquad \|1-C_*M\|_\infty<1/4 .                   \tag{5}
$$
Neither the rank nor an error estimate from the pseudoinverse routine is trusted. The exact matrix is in the intervals of §3. Apply (4) and (5) to the retained vector,
$$
 L\le \|1-C_*M\|_\infty L+\|C_*\|_\infty\|Mu\|_\infty
      \le (1/4+512\cdot2048\,\delta)L<L .
$$
This contradicts $L>0$. Hence under the hypotheses of HJ13 the assignment used in §3 is impossible, proving (1).

## 5. Reproduction, control and limits

Run from the root with Python 3.12 and python-flint 0.9.0. No supplement data are needed to check the matrix after verifying the constants in [HJ11](haagerup-weights.md).

```sh
OPENBLAS_NUM_THREADS=2 python3 -B -m scripts.haagerup_assignment --control
```

Both NumPy 1.26.4 and 2.3.5 gave upper bounds below $467$ and $10^{-10}$ in the two tests respectively, using 256 bits for the recoupling and 100 for the matrix. The [small tests](../tests/test_haagerup_assignment.py) check indices, quadrature and conditions. The command above performs the full check.

**Control.** Transposing the last two names keeps the crossing matrices and changes just two coefficient relations. With those data the analogous floating-point witness failed the second test, with defect about $3.49$. Failure of a witness supplies no existence proof. It is the nonzero vacuum contraction in the assumed chiral theory that supplies existence.

**Scope.** The proof is conditional on the supplied VOA, the equivalence with the centre, the charged stresses, and the analytic passage to (7) of HJ13. Ball arithmetic tests the finite inequalities once that reduction is justified. The exclusion also needs the absence of $(1,3)$ from the top of $d_1$ and of $(0,0)$ from the top of $d_5$ in HJ13 (4). In floating tests, allowing either one gives a nonzero solution for both assignments. The root classes in (1) refer to the fixed embedding $S^{(9,0)}$ and its numbered simple roots. The [diagonal vacuum](haagerup-diagonal.md) can be assembled without (1). For a specified *intrinsic* annular puncture, (1) removes the last choice in the correspondence with the chiral models.
