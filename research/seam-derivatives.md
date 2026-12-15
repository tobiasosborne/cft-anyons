# How far must an inserted vacancy spread?

*15 December 2026. W57. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/seam-derivatives.md).*

**Question.** How small can the probability of a nonzero projection on $k$ strands be in the antiferromagnetic golden chain? What does this force on a wavelet that begins by inserting cups?

**Answer in brief.** The logarithm of the inverse probability is at most $C_d k^2\log(k+1)$, uniformly in the circumference. The proof uses the same positive operator as [W17](faithful.md) and applies the seam cup at $k$ different imaginary times. The derivative of order $j-1$ of a boundary map reaches strand $j$. Products of these derivatives with cup controls can trace out an entire interval. This works under the cup hypotheses of [G3](vacuum-circle.md), including Fibonacci.

## 1. Statement

Take the periodic ring of $2N$ alternating strands $u,\bar u$ of G3 with its input (P), either shading, loop value $d>1$, Hamiltonian $-L$, total charge one and unit ground vector $\Omega$. Denote the unnormalised categorical trace by $\mathrm{Tr}$.

**W57.** There is $C_d<\infty$ depending only on $d$ such that, for $1\le k\le N$ and every positive operator $q$ on any $k$ consecutive strands,
$$
\langle\Omega,q\Omega\rangle\ \ge\
\exp[-C_d k^2\log(k+1)]\,\mathrm{Tr}(q). \tag{1}
$$
In particular, suppose a unit vector $\xi$ is killed by a nonzero projection on such an interval. If its infidelity $1-|\langle\Omega,\xi\rangle|^2$ is at most $N^{-\alpha}$ for some fixed $\alpha>0$, then
$$
k\ \ge\ c_{d,\alpha}\sqrt{\log N/\log\log N}
$$
for large $N$. The same necessary growth holds for the number of layers in [F2.3](golden-refinement.md#3-local-gates-between-blocks) at polynomial vacuum accuracy.

Indeed a nonzero projection has trace at least one, and its vacuum weight is at most the infidelity. Invert (1), first separating $k\ge\sqrt{\log N}$. A vacant detail has a nonzero orthogonal projection which kills the insertion. After $D$ layers of two-cell gates its conjugate is supported on at most $2(1+2D)$ strands by [W17, §4](faithful.md#4-what-this-says-about-wavelet-banks). If this exceeds $N$ the layer bound is automatic. This is a lower bound only.

## 2. A positive contribution from the seam

Use the cut and notation of W17 §§1 and 3. Rotate the chosen interval to the first $k$ strands of the upper half $U=U_N$, where $U_j$ is its prefix of length $j$. The vacuum is $X\ge0$ in $\mathrm{End}(U)$ with $\|X\|_2=1$ in the trace norm of order two. Write $h$ for the sum of the $N-1$ internal cups of weight $d$ on that half, and $\rho$ for the top eigenvalue of $L$. Put $h'=h-\rho/2$. Then
$$
\mathscr L(X)=0,\qquad
\mathscr L(Z)=h'Z+Zh'+d E_1(Z)+d E_{\rm R}(Z).
$$
Here $E_j$ replaces the first $j$ strands by identity after their normalised partial trace. The right expectation traces just the last strand. This is the identity of W17 Steps 1 and 2, with both seam terms. Its Step 3 gives $E_j(Z)\ge d^{-2j}Z$ for $Z\ge0$.

For a strand $x$ use the unit cup $\beta_x\colon1\to x\bar x$, so $(1_x\otimes\beta_{\bar x}^*)(\beta_x\otimes1_x)=d^{-1}1_x$. The strand at the left cut is $u$. Put $M=u\bar u$ and
$$
B=1_u\otimes\beta_{\bar u}^*\colon M u\to u,\qquad
E_1(Z)=B(1_M\otimes Z)B^* .
$$
We extend all local maps by identities on the right. For $A\colon M U\to U$ let $\partial A=h A-A(1_M\otimes h)$ and put $B(z)=e^{zh}B(1_M\otimes e^{-zh})$. Its $s$th derivative at zero is $\partial^s B$. It is supported within the first $s+1$ strands and
$$
\|\partial^s B\|\le (2d)^s s!.
$$
At step $j$ at most $j$ bonds touch the preceding support, each costing at most $2d$ in the commutator. In particular $\|B(z)\|\le2$ for $|z|\le1/(4d)$.

Fix $t=1/(16d)$ and $X_t=e^{th'}Xe^{th'}$. Expand $e^{t\mathscr L}X=X$ by time-ordered iteration about the free part $Z\mapsto h'Z+Zh'$. Every term is positive as an operator in $\mathrm{End}(U)$. Thus $0\le X_t\le X$. Also $2\|h\|\le\rho$ by testing the left and right multiplications on the top projection of $h$ and using positivity of the expectations as Hilbert–Schmidt projections. Hence $h'\le0$, and differentiating $X_t$ using $\mathscr L(X)=0$ gives $\|X-X_t\|_2\le2dt$.

Retain only the term with $k$ copies of $dE_1$ and no right expectation. With
$$
D(z)=B(z_1)(1_M\otimes B(z_2))\cdots(1_{M^{k-1}}\otimes B(z_k)),
$$
moving the remaining exponentials to the centre gives
$$
X\ \ge\ d^k\int_{0<z_1<\cdots<z_k<t} D(z)(1_{M^k}\otimes X_t)D(z)^*\,dz. \tag{2}
$$
The variables are the cumulative times starting at the outermost map. All expansions take place in finite dimension.

## 3. Reaching the last strand

The key point is that a derivative of **order $j-1$** suffices at the $j$th strand. Write $p=\beta_u\beta_u^*$ on $M$. Define
$$
F_j=B(p\otimes1)+(\partial^{j-1}B)((1-p)\otimes1)
   \colon M U_j\to U_j .
$$
If the last strand of $U_j$ is $x$, bend its input to the output by
$$
R_j(A)=(A\otimes1_{\bar x})(1_{M U_{j-1}}\otimes\beta_x)
  \colon M U_{j-1}\to U_{j-1} x\bar x .
$$
We claim that $R_j(F_j)$ is invertible, with
$$
\|R_j(F_j)^{-1}\|\le\exp(C_d j\log(j+1)). \tag{3}
$$

For $j=1$, $R_1(B)=d^{-1}1_M$. In general use the cup line and its orthogonal complement in the initial $M$ and in the final $x\bar x$. The first column of $R_j(F_j)$ is $d^{-1}$ times the canonical identification of the cup summands, with zero component below. We show that its other diagonal block is bounded below by $d^{-1}$.

Here is the local calculation which propagates this bound. For consecutive $x,\bar x$ set $B_x=1_x\otimes\beta_{\bar x}^*$ and $P=\beta_x\beta_x^*$. On $x\bar x x$ write $P_{\rm f},P_{\rm l}$ for the first and last adjacent cup projections. Bend the last input of
$$
dP(B_x\otimes1_{\bar x})-(B_x\otimes1_{\bar x})(1_{x\bar x}\otimes dP).
$$
The two snakes give the map on $x\bar x x$
$$
(\beta_x\otimes1_x)(1_x\otimes\beta_{\bar x}^*)-d^{-1}1
    =dP_{\rm f}P_{\rm l}-d^{-1}1 .
$$
It kills the first cup and its projection on the last cup is zero by $P_{\rm f}P_{\rm l}P_{\rm f}=d^{-2}P_{\rm f}$ and the reversed equation. On the complement of the first cup the two terms have orthogonal ranges, so its lower bound there is $d^{-1}$. These are inequalities of morphisms, equivalently of matrices on every simple multiplicity block.

For $j\ge2$ write $x$ now for strand $j-1$ and take $A=\partial^{j-2}B$ on $U_{j-1}$. Only the last bond $dP$ in $\partial(A\otimes1_{\bar x})$ can contribute off the last cup after bending. All shorter terms bend to a tensor product with that cup. Undoing $R_{j-1}$ gives
$$
A=d(1_{U_{j-2}}\otimes B_x)(R_{j-1}(A)\otimes1_x).
$$
Consequently the last-bond contribution is $R_{j-1}(A)\otimes1_x$ followed on the last three strands by $d$ times the displayed local map. It kills the first cup there, and on its complement has lower bound one. This proves the claimed induction starting with $R_1(B)$. The diagonal blocks are onto since their domain and target have equal categorical dimensions and a bounded-below morphism is a subobject inclusion up to an invertible factor. The other entry is bounded by the derivative estimate. Inverting the triangular matrix proves (3).

Take the product $F$ in the order $F_k,F_{k-1},\dots,F_1$ from left to right with the same identity padding as $D(z)$. Bend all $k$ inputs of $U_k$ by its normalised coevaluation. The resulting map $M^k\to U_k\bar U_k$ is invertible with inverse norm at most $\exp(C_d k^2\log(k+1))$. Indeed, if $S_j$ denotes this full bend for $F_j\cdots F_1$, then nesting the cups gives
$$
S_j=(R_j(F_j)\otimes1_{\bar U_{j-1}})(1_M\otimes S_{j-1}).
$$
Write $M'=U_k\bar U_k$ and $B'=1_{U_k}\otimes\beta_{\bar U_k}^*$, with the unit cup for the full word. Its full bend is $d^{-k}1_{M'}$. Thus, extending over the remaining $N-k$ strands,
$$
B'=F(C\otimes1_U),\qquad C=d^{-k}S_k^{-1},\qquad
E_k(Z)=B'(1_{M'}\otimes Z)B'^*. \tag{4}
$$
No braiding or factorisation of a fusion space has been used.

## 4. A derivative detected by the vacuum

It suffices to take $q$ a nonzero projection. Put $Y=E_k(X_t)$ and
$$
f(z)=Y^{1/2}q D(z)(1_{M^k}\otimes X_t^{1/2}).
$$
Use the Hilbert–Schmidt norm of this rectangular morphism. Its square is the trace of $f(z)f(z)^*$. On the polydisc $|z_i|\le1/(4d)$ the bound $\|D(z)\|\le2^k$ and trace Cauchy–Schwarz give $\|f(z)\|_2\le(2\sqrt d)^k$, since $\|1_{M^k}\otimes X_t\|_2\le d^k$. For real ordered times (2) gives
$$
d^k\int\|f(z)\|_2^2\,dz\le\mathrm{Tr}(YqXq)\le\|qX\|_2 . \tag{5}
$$
Here $\|Y\|_2\le1$. In the other direction replace $D(z)$ in $f$ by $B'$ and the auxiliary object by $M'$. The squared norm is
$$
\mathrm{Tr}(Y q E_k(X_t)q)
=d^{-k}\mathrm{Tr}(q)\|Y\|_2^2\ \ge\ d^{-5k}(1-2dt)^2 .
$$
We used $Y\ge d^{-2k}X_t$ and monotonicity of the Hilbert–Schmidt norm on the positive cone. Equation (4) now shows that replacing $D(z)$ by $F$ gives norm at least $\exp(-C_d k^2\log(k+1))$. Indeed one composes on the right with $C\otimes1_U$, which commutes past the factor on $U$.

Expanding the $k$ choices of cup and complement in the product for $F$ expresses that last vector as a sum of at most $2^k$ mixed derivatives of $f$ at zero, each precomposed with a projection on the auxiliary factors. Each derivative has total order at most $k(k-1)/2$. At least one of their norms is therefore at least $\exp(-C_d k^2\log(k+1))$, increasing the constant if necessary.

## 5. From a derivative to the ordered integral

Make the change $z_i=(t/k)\sum_{j\le i}w_j$. The real unit cube is carried into the closed simplex, with Jacobian $(t/k)^k$. The function $g(w)=f(z)$ is analytic and bounded by $(2\sqrt d)^k$ on $|w_i|\le4$. Each $z$-derivative is $k/t$ times a difference of two $w$-derivatives, with the missing last derivative set to zero. Consequently some $\partial^\alpha g(0)$ with $|\alpha|\le k(k-1)/2$ still has norm at least $\exp(-C_d k^2\log(k+1))$.

Truncate the Taylor series to degree $m=\lceil A(k+1)^3\rceil$ in **each** variable, $A\ge1$. The polynomial $T$ retains this derivative. Cauchy's estimate and the sum of geometric tails give
$$
\sup_{[0,1]^k}\|g-T\|_2\le (2\sqrt d)^k\,k(4/3)^k 4^{-m}.
$$
For such a polynomial,
$$
\|\partial^\alpha T(0)\|_2
\le(m+1)^k(2m)^{2|\alpha|}\|T\|_{L^2([0,1]^k)}. \tag{6}
$$
Indeed the shifted Legendre polynomial $(j!)^{-1}(d/dx)^j[x^j(x-1)^j]$ is orthogonal to lower degrees and has squared norm $1/(2j+1)$ by integration by parts. Its $a$th derivative at zero has magnitude $(j+a)!/(a!(j-a)!)\le(2m)^{2a}$ for $a\le j\le m$ and vanishes for $a>j$. Use the orthonormal tensor products and Cauchy–Schwarz, summing $\sum_{j=0}^m(2j+1)=(m+1)^2$ in each variable.

Choose $A$ large enough depending only on $d$. The Taylor remainder is at most half the lower bound on $\|T\|_{L^2}$ from (6), since its log falls as $-A(k+1)^3\log4+O_d(k+\log(k+1))$ while the loss in (6) and the derivative bound is at most $C_d k^2\log(k+1)+O(k^2\log A)$. Thus $\|g\|_{L^2}\ge\exp(-C'_d k^2\log(k+1))$. Substituting the cube in (5) and absorbing its Jacobian proves the same form of lower bound on $\|qX\|_2$. Squaring gives the vacuum weight. Since $\mathrm{Tr}(q)\le d^k$, a final change of constant gives (1) on projections and then by spectral decomposition on every positive $q$. $\square$

## Scope

All constants are independent of $N$. The proof uses the periodic vacuum with both boundary cups. It gives no upper estimate on the required spread, no ground-state transport construction, and no spectral or dynamical claim. It leaves open whether the logarithm in the exponent can be removed. The analytic input is [W17, Steps 1 to 3](faithful.md#3-proof) and the spherical calculus specified in [G3](vacuum-circle.md#1-setting). The example of a circuit and its endpoint convention are in [F2](golden-refinement.md).

## Diagnostics

The [finite checks](../tests/test_seam_derivatives.py) test the triangular maps through five strands, using open Fibonacci paths of both final charges and two-dimensional tensors with symmetric or antisymmetric cup. The full bend agrees with the product of single bends for $k=4$ on the paths and $k=3$ on the tensors. The two-insertion calculation checks the cumulative times against nested partial traces, with reversed times as a negative control. These checks do not test the analytic estimate or its asymptotic rate.
