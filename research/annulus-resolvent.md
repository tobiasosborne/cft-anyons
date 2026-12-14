# Three annuli as a resolvent test of couplings

*14 December 2026. [Review and scope](reviews/annulus-resolvent.md).*

**Question.** The annulus test of [A3](annulus-test.md) holds the Hamiltonian fixed. How does it constrain unknown local couplings when the trial columns are fixed in advance, and how much weaker is it than an unweighted generator residual (A11)?

**Answer in brief.** For fixed $t$ the three-width residual is equivalent, with constants, to the resolvent residual $\|(1+D)^{-1}(DX-X\Delta)\|_{\rm HS}$. Inside an operator-norm graph ball around a preconditioner $P_N$ chosen before the fit, it is equivalent to the weighted residual $\|P_N^{-1}(D(b)X-X\Delta)\|_{\rm HS}$, whose argument is affine in the couplings. On a fixed compact coupling set the convex weighted tests must be jointly feasible on every finite list of sizes to produce a common solution. The gap to the unweighted residual is exactly the weight $(1+D)^{-1}$ at high energy.

## 1. Setting

Fix weights $\Delta=\mathrm{diag}(\Delta_1,\dots,\Delta_n)$ with $0\le\Delta_i\le\Delta_{\max}$, a step $t>0$ and $\Lambda=e^{-t\Delta}$. For each $N$ take a finite-dimensional $\mathcal H_N$ and a map $X_N\colon\mathbb C^n\to\mathcal H_N$ whose columns $x_i$ are prepared independently of the couplings, for instance as exact angular modes. They are not heat-prepared with the couplings being varied. The couplings $b\in\mathbb R^m$ enter affinely,
$$D_N(b)=D_{N,0}+\textstyle\sum_kb_kD_{N,k},$$
with self-adjoint $D_{N,k}$, the same local coefficients $b$ for every $N$, and one energy zero for all sectors. Assume $D_N(b)\ge-\varepsilon_N$ with $\varepsilon_N\le\tfrac12$. Suppress $N$ and write
$$R=e^{-tD}X-X\Lambda,\qquad Y=DX-X\Delta,\qquad M_j=X^*e^{-jtD}X\quad(j=0,1,2).$$
$Y$ is the generator residual of A11 and is affine in $b$. Fix in advance self-adjoint $P_N\ge1$, for instance $1+D_N(b_{\rm ref})$ for nonnegative reference energy and couplings obtained independently, and put $K=(D+1-P)P^{-1}$.

## 2. Results and proofs

**A12.**

1. $\|R\|_{\rm HS}^2=\mathrm{tr}(M_2-M_1\Lambda-\Lambda M_1+\Lambda M_0\Lambda)$.
2. There are $0<c\le C$, depending only on $t$ and $\Delta_{\max}$, with $c\|(1+D)^{-1}Y\|_{\rm HS}\le\|R\|_{\rm HS}\le C\|(1+D)^{-1}Y\|_{\rm HS}$.
3. If $\|P^{-1}(1+D)\|\le\alpha$ then $\|P^{-1}Y\|_{\rm HS}\le\alpha c^{-1}\|R\|_{\rm HS}$. If $\|(1+D)^{-1}P\|\le\beta$ then $\|R\|_{\rm HS}\le\beta C\|P^{-1}Y\|_{\rm HS}$.
4. If $\|K\|\le q<1$ then $\alpha=1+q$ and $\beta=(1-q)^{-1}$ serve. Along $N$ with $q$ fixed, $\|R_N\|\to0$ if and only if $\|P_N^{-1}Y_N\|\to0$.
5. For each $N$, the sets of $b$ obeying $D_N(b)\ge-\varepsilon_N$, $\|K_N(b)\|\le q$, $\|P_N^{-1}(1+D_N(b))\|\le\alpha$, $|b-b_0|\le r$ and $\|P_N^{-1}Y_N(b)\|_{\rm HS}\le\eta_N$ are closed and convex. If, for every finite set of sizes, some $b$ meets all of them, then one $b_*$ meets them for every $N$. Then $\|R_N(b_*)\|_{\rm HS}\le C(1-q)^{-1}\eta_N$.

*Proof.* Item 1 is expansion, since $e^{-tD}$ and $\Lambda$ are self-adjoint. No bound $e^{-tD}\le1$ is used.

For item 2, let $g(d,\delta)=(e^{-td}-e^{-t\delta})/(d-\delta)=-t\int_0^1e^{-t(\delta+s(d-\delta))}ds$, which is negative, and put $\psi=(1+d)|g|$. On $[-\tfrac12,\infty]\times[0,\Delta_{\max}]$ it is continuous and positive. At $d=\delta$ it equals $t(1+\delta)e^{-t\delta}$, and it tends to $e^{-t\delta}$ as $d\to\infty$, uniformly in $\delta$. Compactness gives $c\le\psi\le C$. The spectral theorem gives $(e^{-tD}-e^{-t\Delta_i})x_i=-\psi(D,\Delta_i)(1+D)^{-1}(D-\Delta_i)x_i$, with commuting factors. Square and sum over the $n$ columns. The Hilbert–Schmidt norm is a sum over columns, so no dimension of $\mathcal H_N$ enters. Passing to operator norms costs at most $\sqrt n$, which is fixed.

For item 3, $P^{-1}Y=P^{-1}(1+D)\cdot(1+D)^{-1}Y$ and $(1+D)^{-1}Y=(1+D)^{-1}P\cdot P^{-1}Y$. Left multiplication by a bounded operator preserves the Hilbert–Schmidt bound. Combine with item 2.

For item 4, $D+1=(1+K)P$ is self-adjoint, so $D+1=P(1+K^*)$. Hence $P^{-1}(1+D)=1+K^*$ and $(1+D)^{-1}P=(1+K^*)^{-1}$, with norms at most $1+q$ and $(1-q)^{-1}$. The factors do not commute, which is why the adjoint form is taken.

For item 5, each map $b\mapsto D_N(b)$, $K_N(b)$, $P_N^{-1}(1+D_N(b))$, $P_N^{-1}Y_N(b)$ is affine, and norms are convex. The floor is a linear matrix inequality, and $\|Z\|\le q$ is $\begin{pmatrix}qI&Z\\Z^*&qI\end{pmatrix}\ge0$. The coefficient ball is compact, so a family of closed subsets with the finite intersection property meets. The last bound is items 3 and 4. $\square$

*Two inner and outer sets.* Item 3 sandwiches the passing set. For a desired tolerance $\|R\|_{\rm HS}\le\tau$, under the convex constraint $\|P^{-1}(1+D(b))\|\le\alpha$, which bounds $1+D$ by $P$ from above, a small annulus residual forces a small weighted residual, so $\|P^{-1}Y\|\le\alpha\tau/c$ is a necessary convex constraint that excludes couplings. Under $\|(1+D)^{-1}P\|\le\beta$, which bounds $P$ by $1+D$, a small weighted residual suffices. Neither direction needs $q<1$. The second set is not known to be convex, so the graph ball serves as its convex inner part.

**Necessity of the comparisons.** Take $n=1$ and $x=x_0+\varepsilon_Nw_N$ with $Dx_0=\Delta x_0$, $Dw_N=E_Nw_N$, unit $w_N\perp x_0$, $\varepsilon_N\to0$ and $\varepsilon_NE_N\to\infty$. Then $\|R\|=\varepsilon_N|e^{-tE_N}-e^{-t\Delta}|\to0$, but with $P=1$ the weighted residual $\varepsilon_N(E_N-\Delta)$ diverges, and $\|P^{-1}(1+D)\|\ge1+E_N$. So the annulus passes while the unweighted residual of A11 fails. Conversely take $x=x_0+w$ with unit $w\perp x_0$, $Dw=\Delta'w$ fixed, $\Delta'\ne\Delta$, and $P$ equal to $1+E_N$ on $w$ with $E_N\to\infty$. Then $\|P^{-1}Y\|=|\Delta'-\Delta|/(1+E_N)\to0$ while $\|R\|$ stays fixed, and $\|(1+D)^{-1}P\|\to\infty$. A preconditioner chosen after the fit could suppress any defect this way, so $P$ must precede $b$.

## 3. Scope and risk

- *Gap to A11.* Since $P\ge1$, the unweighted residual dominates the weighted one, and the first example shows it is strictly stronger. The annulus sees exactly $(1+D)^{-1}Y$.
- *Key risk, open.* A fixed intensive change of local couplings, rescaled, need not stay in one graph ball of $1+D_{\rm ref}$ uniformly in $N$. Heuristically it acts on the vacuum with norm growing like a power of $N$ at energies of order $N$, so $q$ may diverge. Then A12 applies only to coefficient changes that are relatively bounded, uniformly in $N$, and $P$ cannot be repaired after the fit.
- *Floor.* The ground energy of an affine family is concave in $b$, so one fixed zero convention confines $b$ to the convex set where the floor holds.
- *Not claimed.* No coupling vector is shown feasible for any model. Feasibility of every $m+1$ sizes is a proof obligation, not a computation. Nothing about primaries, other sectors or a net follows beyond A3.

## Relation to the inverse problem

Use [A11](annulus-inverse.md) for a concrete affine normalisation. The equivalence here concerns the vanishing residual on a fixed set of columns. A nondegenerate limiting Gram matrix and independent field normalisation are still needed to use [A3](annulus-test.md). There is no convexity assertion for the original exponential as a function of unknown couplings.
