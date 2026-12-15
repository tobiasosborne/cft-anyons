# Can a longer linear energy filter pass the vacuum test?

*15 December 2026. R21. Proof by GPT-6.3 Astra with independent Sonnet 5.5 readings of the [finite certificates](reviews/flux-certificate.md) and [analytic argument](reviews/flux-obstruction.md).*

**Question.** The five taps of [R18](moments.md) remove the staggered contribution at second order. Can the smooth part give the first Virasoro vacuum moment on the antiferromagnetic Fibonacci chain or the negative half-$E_8$ cup chain?

**Answer in brief.** No, for the unprojected linear bond modes of [R17](filter.md). In both chains the first moment stays bounded away from zero. The obstruction is on the smooth branch itself. Its proof uses an interval inequality on eleven or ten strands, followed by a local third-moment estimate. This tests a particular approximation to stress. The scaling limit of either Hamiltonian could still be conformal.

## 1. Statement

Use $L=2N$ fine strands, with $U_i=dP_i$ the positive Temperley–Lieb bonds of weight $d$, so $U_i^2=dU_i$. Set
$$
A=\sum_i U_i,\qquad S=-A,\qquad G=S-\min\operatorname{spec} S,\qquad
\kappa=N/(2\pi),\qquad H=\kappa G .
$$
Let $\omega$ be the ground state, represented by the vector $\Omega$. The two cases are

- $d=2\cos(\pi/5)$, the periodic neutral Fibonacci ring of [F1](fibonacci-tree.md), or its even-based path ground state,
- $d=2\cos(\pi/30)$, the negative half-$E_8$ chain on the even-based paths of [H12](two-edges.md) and [H14](parity.md), or the corresponding total-unit cup vacuum.

All bond-word expectations are invariant under a simultaneous shift by one **strand**, including when the shift changes the shading. This follows from [G3](vacuum-circle.md), [G4](graph-circle.md) and [G5](alternating.md), or H14. We use this for words of arbitrary length, in particular in the high-energy assertion. For each value of $d$ the two realisations agree on these words. Every statement is for sufficiently large $N$.

Take any fixed finite real filter $W(t)=\sum_l w_l t^l$ of R17, $W(1)=2$, $W(-1)=0$. Write
$$
p=\pi/N,\qquad
E_1=-\kappa\sum_{j=0}^{N-1}e^{2ipj}\sum_l w_l U_{2j+l},
\qquad F_1=\omega([E_1^*,[H,E_1]]) .
$$

**R21.** In both cases $\liminf_{N\to\infty} F_1>0$. This also holds for a sequence of such linear filters whenever $\liminf_N|W_N(e^{-ip})|>0$. Changing $S$ and the modes by the same fixed positive velocity factor multiplies $F_1$ by its cube and preserves the obstruction. In particular these filters fail the $F_1\to0$ test of R17 for every central charge.

If $F_1$ stays bounded, a strictly positive contribution persists even from states of **unscaled** energy $G>\eta$ for some $\eta>0$ independent of $N$. The strength of this tail is in an energy-weighted moment. No lower bound on unweighted vector error follows.

## 2. A local witness

Write
$$
T_i=[U_{i+2},[U_i,U_{i+1}]],\qquad T=\sum_i T_i,\qquad B_i=2U_i+T_{i-1}.
$$
Thus the zero mode $B(0)=\sum_i B_i$ of [R20](local-tests.md) is $2A+T$.

**Interval inequality.** There is a fixed skew-adjoint local polynomial $X$ in the bonds with
$$
\omega([B(0),X])\le-1/250 . \tag{1}
$$
Neither $X$ nor the constant depends on ring size. The coefficients of $X$ may differ between the two models.

*Construction.* On an interval of $n$ strands number the bonds $0,\ldots,n-2$. Denote the sums over internal bonds and internal triples by $A_I,T_I$. In the [Fibonacci file](../scripts/certificates/fibonacci.txt) use $n=11$. In the [half-$E_8$ file](../scripts/certificates/half_e8.txt) use $n=10$. Here is the full convention for the local polynomial $M$.

A line has a kind, a digit string $w$ and integer entries $a_j$ for all starts $j=0,\ldots,n-2-\max(w)$. For that line form $Z=\sum_j a_j U_{j+w_1}\cdots U_{j+w_m}/100000$ in digit order. For instance 021 means $U_jU_{j+2}U_{j+1}$. Sum the following contributions, writing $\operatorname{Re}C=(C+C^*)/2$.

| Kind | Contribution to $M$ | Check on coefficients |
|---|---|---|
| U | $\operatorname{Re}Z$ | Single bond, total weight one |
| D | $\operatorname{Re}Z$ | Total weight zero on each row |
| S | $\operatorname{Re}[A_I,Z]$ | One unused bond at each end of the interval |
| T | $\operatorname{Re}[T_I,Z]$ | Three unused bonds at each end of the interval |

The margins apply only at nonzero entries. By distant commutation they make each bracket equal to the one with the full ring sum. Take $X=\sum_{\mathrm T\ {\rm rows}}(Z-Z^*)/2$. As the vacuum is an eigenvector of $A$, and translations preserve expectations,
$$
\omega(M)=\omega(U_0)+\omega([T,X])=\omega(U_0)+\omega([B(0),X]).
$$
The product of adjacent cups, normalised, has $\omega_{\rm trial}(U_{2i})=d$ and $\omega_{\rm trial}(U_{2i+1})=1/d$ after choosing the origin. The second follows from $U_{2i}U_{2i+1}U_{2i}=U_{2i}$. This trial exists in the neutral disk span and the path version. Consequently $\omega(U_0)\ge(d+1/d)/2$ by the variational principle. The following **upper** bounds on $M$ leave a gap greater than $1/250$.

| Model | Endpoint block dimensions used | $M$ bounded above by | Trial strictly above |
|---|---|---:|---:|
| Fibonacci | 89, 55 | 1.110002 | 1.115 |
| Half-$E_8$ | 42, 90, 75, 35, 9, 1 | 1.230002 | 1.235 |

*Why the endpoint calculation suffices.* For $d=2\cos(\pi/h)$ use paths of length $n$ on $A_{h-1}$ starting at height one. Write $d_j=\sin(j\pi/h)/\sin(\pi/h)$. When the neighbours of the middle height coincide at $a$, the matrix of $U_i$ between middle heights $b,c$ is $\sqrt{d_b d_c}/d_a$, and otherwise zero. This is the backtrack representation of G5. Its local relations follow by summing neighbour weights and by the two adjacent contractions.

For any starting height $v$, take the trace of each endpoint block weighted by the endpoint dimension divided by $d_v$. Call the sum $\tau_n$. This is a faithful trace. For a polynomial $Y$ on the first $n-1$ strands,
$$
\tau_n(Y)=d\,\tau_{n-1}(Y),\qquad
\tau_n(YU_{n-2})=\tau_{n-1}(Y).
$$
The first sums the possible final edges. In the second, the last step must return and the diagonal entry cancels the last endpoint weight. These rules and cyclicity fix the trace of every word starting with $\tau_0(1)=1$. Indeed the algebra on $n$ strands is spanned by the preceding algebra and words with just one occurrence of the last generator between elements of the preceding algebra. Induct on $n$, reducing two occurrences separated by a shorter word using distant commutation, $U_i^2=dU_i$ and $U_iU_{i-1}U_i=U_i$.

The same trace rules hold in the categorical arc algebra by tracing its last leg, and on the $E_8$ paths with their positive Perron dimensions. Thus the spectrum of a self-adjoint word polynomial agrees in all these interval representations. Indeed an annihilating polynomial in one has squared trace norm zero in the others, hence is zero there by faithfulness. The ring actions are postcomposition by the interval endomorphisms tensored with identities, up to rotating the cut. In paths one can also fix the exterior path and restrict the corresponding interval matrices to a fixed endpoint. These operations preserve the inequality, even if the ring representation has a kernel. No faithfulness on the ring or semisimplicity of the abstract diagram algebra is needed. One can alternatively transfer just the ground expectation by [H16](disk.md). This proves (1) from the table.

## 3. Integer verification of the table

Run the [checker](../scripts/flux_certificate.py) from the repository root.

~~~
python3 -B -m scripts.flux_certificate
~~~

It uses unbounded integers and no numerical libraries. Here are the error rules so that the finite proof can be reproduced independently.

1. Put $Q=10^{22}$. Bisect $x\in[1,2]$ in units of $Q^{-2}$ to bracket $d$. In the recursion $d_0(x)=0,d_1(x)=1,d_{j+1}(x)=xd_j(x)-d_{j-1}(x)$ the terms from one to $h$ are all positive exactly for $x>d$. Indeed write $x=2\cos\theta$ and look at the first $j$ with $j\theta\ge\pi$, using the continuous value at $\theta=0$. Interval iteration gives positive enclosures for all path weights in use.
2. Round each generator entry down using the lower enclosure and integer square root at denominator $Q$. Check the upper enclosure is at most $2/Q$ above the chosen entry. Each row has at most two nonzero entries. Symmetry gives norm error at most $4/Q$ and both norms are at most three. For every expanded word of length $m$ the operator error is thus at most $4m3^{m-1}/Q$. The sum with absolute coefficients is checked to be less than $10^{-6}$.
3. Compute the resulting rational matrix $\widehat M$ exactly in each endpoint block. For $b=111/100$ or $123/100$ produce an integer triangular matrix $R$ by successive integer divisions and square roots. The acceptance check is the absolute row-sum bound
$$
\|b1-\widehat M-Q^{-2}RR^{\mathsf T}\|_\infty<10^{-6}.
$$
Every entry in the residual is checked when its last factor is computed. Symmetry gives the same upper bound for operator norm. The positive Gram term and the two errors prove $M\le (b+2\cdot10^{-6})1$. The trial lower bounds use the same bracket for $d$.

Floating-point minimisation of a largest eigenvalue helped **find** the integers. Only the displayed coefficients and exact checks enter the proof. Neither convergence of that minimisation nor knowledge of the thermodynamic energy is needed.

**Diagnostic only.** The [tests](../tests/test_flux_certificate.py) include failures of the margins, normalisation and Gram comparison. In a separate floating-point check I constructed the full commutators before taking their Hermitian parts, on paths starting at every vertex of $A_4$ and of the $E_8$ tree itself. The largest eigenvalues were approximately $1.10596313$ and $1.22062324$, respectively, at every starting vertex. This checks the change of path representation in §2 without entering the exact certificate.

## 4. From the witness to the first vacuum moment

For a fixed local density $Y$ let $Y(p)=\sum_j e^{ipj}Y_j$ on the fine ring, using its translates. Write $D(p)$ for the sum with density $U_0$. For an integer $r\ge1$ put
$$
M_r(Y,p)=L^{-1}\left(\|G^{r/2}Y(p)\Omega\|^2+\|G^{r/2}Y(p)^*\Omega\|^2\right).
$$
For $r$ odd this is $L^{-1}\omega([Y(p)^*,\operatorname{ad}_S^rY(p)])$, by expanding against the exact vacuum. In particular $M_1(X,p)$ and $M_3(X,p)$ are bounded uniformly in $L,p$. At each fixed commutator order each local term meets a bounded number of other terms, and only $O(L)$ terms remain in the outer bracket. Write $M_r(D,p)$ for the bond moments.

Translation invariance and disjoint commutation give
$$
L^{-1}\omega([B(p),X(-p)])=\sum_j e^{ipj}\omega([B_j,X]).
$$
Only a fixed finite set of relative offsets contributes. At $p=2\pi/L$ this differs from the value in (1) by $O(1/L)$. Its absolute value is therefore at least $\epsilon=1/500$ for sufficiently large rings. By the exact identity of [R20, item 3](local-tests.md#3-proof),
$$
[S,[S,D(p)]]=4\sin^2(p/2) B(p).
$$
Insert this on the left of the preceding bracket. The first term pairs $G^2D(-p)\Omega$ with $X(-p)\Omega$, and the second pairs $X(-p)^*\Omega$ with $G^2D(p)\Omega$. Split $G^2$ into powers $1/2$ on the bond vector and $3/2$ on the test vector. Cauchy–Schwarz on the two pairs gives
$$
4\sin^2(p/2)\epsilon\ \le\ \sqrt{M_1(D,p) M_3(X,-p)} . \tag{2}
$$
Hence $M_1(D,p)\ge c_d p^4$ with $c_d>0$ independent of $L$.

Finally the Fourier identity of R17 gives
$$
E_1=-\tfrac{\kappa}2\big(W(e^{-ip})D(p)+W(-e^{-ip})D(p+\pi)\big).
$$
The two momenta are orthogonal in the vacuum energy form by the one-strand shift, so
$$
F_1\ge \frac{\kappa^3 L}4 |W(e^{-ip})|^2 M_1(D,p).
$$
Here $\kappa^3 Lp^4=\pi/4$. This proves the first assertion. We use only the existence of a uniform upper bound for $M_3(X,-p)$, so we report no numerical value for the asymptotic floor.

If $F_1$ stays bounded, then $M_1(D,p)=O(p^4)$. Insert the spectral projections of $G$ at $\eta$ in the two pairs of (2). The part at energy at most $\eta$ contributes at most $\sqrt{M_1(D,p)}\,\eta\sqrt{M_1(X,-p)}=O(\eta p^2)$. Choose $\eta>0$ small and fixed. The remaining part forces $M_1^{>\eta}(D,p)\ge c'_d p^4$. The cross term between the two Fourier branches still vanishes with the spectral projection inserted, since in finite dimension it is a polynomial in $S$. This proves the assertion about the tail. $\square$

## Scope and next test

This rules out the raw first vacuum target for the specified linear bond modes. It also excludes the joint boundedness of the two second commutators on the true vacuum by R20 item 3 and (1). It does not exclude weak convergence on energy windows, a different density with the same sum, smearing in time, nonlinear local corrections, or the predicted continuum CFT. The obstruction is evaluated on the exact fine ground vector. Norm proximity alone need not control this energy-weighted expression. For a possible alternative, test modes between low-energy projections or heat factors and estimate the effect of inserting the intermediate projection in products. That change would require new locality and domain arguments.

For comparison, [Gräns-Samuelsson et al., pp. 26–28](https://arxiv.org/pdf/2010.12819#page=27) discuss intermediate high-energy states in products of lattice Virasoro approximants in the critical XXZ chain. R21 addresses the particular energy bracket and representations in §1. The proof uses no continuum identification.
