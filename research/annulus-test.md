# Three annuli as a test of a primary candidate

*14 December 2026. [Independent review and scope](reviews/annulus-test.md).*

**Question.** Given prescribed lattice vectors meant to be primary states of fixed weights, what do three annulus amplitudes prove, and what can pass them spuriously?

**Answer in brief.** Three amplitudes converge to the predicted values exactly when the Gram matrix converges and the vectors are asymptotically intertwined by one step of radial evolution (A3). This propagates to all positive times, derivatives and energy windows. A Gram matrix alone, one ratio, or a spectrally chosen normalisation can pass falsely (A4). Nothing about highest weight, other states, cross-scale convergence or a net follows.

## 1. Setting

Fix real lifted weights $h_i,\bar h_i$ for $i=1,\dots,n$, with $\Delta_i=h_i+\bar h_i\ge0$ after vacuum subtraction and spin $s_i=h_i-\bar h_i$. The twist is $e^{2\pi is_i}$. For a fixed step $t>0$ put $\Delta=\mathrm{diag}(\Delta_i)$ and $\Lambda=\mathrm{diag}(e^{-t\Delta_i})$.

For each $N$ let $U_N$ be unitary on a finite-dimensional $\mathcal H_N$ with $U_N^N=\theta$, a punctured ring of twist $\theta$. Let $D_N\ge0$ commute with $U_N$, with one common vacuum subtraction and velocity for all blocks. Let $\Pi_{s,N}$ be the eigenprojection of $U_N$ at $e^{2\pi is/N}$, which needs $e^{2\pi is}=\theta$. Candidates of one spin $s$ are treated together.

$V_N$ maps the fixed space $\mathbb C^n$ to $\mathcal H_N$, for instance fixed local insertions on the ground vector, times a field renormalisation fixed in advance. Neither $V_N$ nor its normalisation may depend on the spectrum of $D_N$. Fix a collar $b>0$ and a step $t>0$ and set
$$X=e^{-bD_N}\Pi_{s,N}V_N,\qquad M_j=X^*e^{-jtD_N}X\quad(j=0,1,2),\qquad A=e^{-tD_N}.$$
These are three annuli of widths $2b$, $2b+t$ and $2b+2t$. Suppress $N$.

## 2. Results and proofs

**A3.** Let $G>0$. Then $M_0\to G$, $M_1\to G\Lambda$ and $M_2\to G\Lambda^2$ if and only if $M_0\to G$ and $\|R\|\to0$ for $R=AX-X\Lambda$. Either condition forces $G\Lambda=\Lambda G$. Moreover the following hold.

1. $R^*R=M_2-M_1\Lambda-\Lambda M_1+\Lambda M_0\Lambda$ exactly.
2. Once $M_0$ is invertible, the sewing defect $S=M_2-M_1M_0^{-1}M_1$ equals $L^*L$ with $L=(1-Q)AX$, where $Q=XM_0^{-1}X^*$ projects onto the range of $X$. So $S\ge0$ and $\|S\|\le\|R\|^2$.
3. For every $f$ continuous on $[0,\infty]$, $\|f(D)X-Xf(\Delta)\|\to0$. This holds uniformly for $f$ in a compact subset of $C[0,\infty]$. Hence $e^{-\tau D}U^mX\approx e^{2\pi ims/N}Xe^{-\tau\Delta}$ uniformly for $\tau$ in compacts of $(0,\infty)$ and all $m$, and $D^ke^{-\tau D}X\approx X\Delta^ke^{-\tau\Delta}$ for each fixed $k$.
4. If in addition $\sup_N\|D^mX\|<\infty$ for some $m>k$, then $D^kX\to X\Delta^k$.
5. Let $\Lambda e_i=\lambda_ie_i$ and $x_i=Xe_i$. For $E>\Delta_i>E'$,
$$\|1_{(E,\infty)}(D)x_i\|\le\frac{\|R\|}{\lambda_i-e^{-tE}},\qquad\|1_{[0,E')}(D)x_i\|\le\frac{\|R\|}{e^{-tE'}-\lambda_i}.$$

*Proof.* Item 1 is expansion, using $A=A^*$ and $\Lambda=\Lambda^*$. Since each $M_j$ is self-adjoint, a limit $G\Lambda$ of $M_1$ is self-adjoint, which is $G\Lambda=\Lambda G$. If the three limits hold, item 1 tends to $G\Lambda^2-2G\Lambda^2+\Lambda G\Lambda=0$. Conversely $\|X\|^2=\|M_0\|$ is bounded, $M_1=M_0\Lambda+X^*R\to G\Lambda$ and $M_2=(X\Lambda+R)^*(X\Lambda+R)\to\Lambda G\Lambda=G\Lambda^2$.

For item 2, $M_1M_0^{-1}M_1=X^*AQAX$, so $S=X^*A(1-Q)AX=L^*L$. Since $(1-Q)X=0$, $L=(1-Q)R$.

For item 3, $A^kX-X\Lambda^k=\sum_{j<k}A^{j}R\Lambda^{k-1-j}$ has norm at most $k\|R\|$, because $0\le A,\Lambda\le1$. So the claim holds for polynomials in $e^{-td}$. These are dense in $C[0,\infty]$ by Weierstrass on $[0,1]$, and $\|f(D)\|\le\|f\|_\infty$ with $\|X\|$ bounded. Uniformity on compacts follows from equicontinuity. The functions $e^{-\tau d}$ and $d^ke^{-\tau d}$ for $\tau>0$ lie in $C[0,\infty]$, depending continuously on $\tau$. Angular transfer is exact, since $U\Pi_s=e^{2\pi is/N}\Pi_s$ and $U$ commutes with $D$.

For item 4, take $E>\max\Delta_i$ and $f_E(d)=\min(d,E)^k\in C[0,\infty]$. Then $f_E(\Delta)=\Delta^k$ and $|d^k-f_E(d)|\le E^{k-m}d^m$. Hence $\limsup\|D^kX-X\Delta^k\|\le E^{k-m}\sup_N\|D^mX\|$, which is arbitrarily small.

For item 5, let $P=1_{(E,\infty)}(D)$. Then $PAx_i=\lambda_iPx_i+PRe_i$ and $\|PAx_i\|\le e^{-tE}\|Px_i\|$. The lower window is the same with $\|PAx_i\|\ge e^{-tE'}\|Px_i\|$. $\square$

*Mixed weights.* $G\Lambda=\Lambda G$ makes $G$ block diagonal over distinct $\Delta$, so candidates of different weight become orthogonal. Within a block of equal $\Delta$ one may diagonalise $G$ by a fixed unitary. The block projectors are the spectral projectors of $\Lambda$. No $N$-dependent rotation $U_N$ of $\mathbb C^n$ fitted to the data is allowed, since it would be spectral adaptation.

*Without a target.* If $M_0\to G>0$, $M_1\to K>0$ and $S\to0$, then $\|AX-XM_0^{-1}M_1\|^2=\|S\|\to0$, and $G^{-1/2}KG^{-1/2}$ assigns weights. This extracts weights and does not test a prediction.

*Tail.* Item 4 fails without a tail bound. Add to $x_1$ a component $\varepsilon_N w_N$, orthogonal to the rest and of spin $s$, with $Dw_N=E_Nw_N$, $\varepsilon_N\to0$ and $\varepsilon_NE_N\to\infty$, with bare amplitude $\varepsilon_Ne^{bE_N}$. The $M_j$ change by at most $\varepsilon_N^2$, while $\|DX\|\to\infty$.

**A4.** Each weaker test can miss an incorrect target energy or a loss of weight.

1. *Spectral renormalisation.* With $\widetilde V=VM_0^{-1/2}$ the Gram test passes whenever $M_0$ is invertible.
2. *One ratio.* Take $n=1$, $\Delta>0$ and orthonormal eigenvectors $\psi_\pm$ with $e^{-tE_\pm}=\lambda(1\pm u)$, where $\lambda=e^{-t\Delta}$ and $0<u<1$ with $\lambda(1+u)\le1$. Let $V=c(e^{bE_+}\psi_++e^{bE_-}\psi_-)$ with fixed $c>0$. Then $M_1/M_0=\lambda$ exactly for every $N$, but $M_2/M_0=\lambda^2(1+u^2)$. For $\Delta=0$ the target eigenvalue is the upper endpoint $1$, so convergence of the first ratio to one already implies concentration. In general $S/M_0$ is the variance of $e^{-tD}$ in the normalised state $X/\|X\|$, so the second ratio is the content.
3. *Bare weight loss.* For fixed $c>0$ and orthonormal eigenvectors let $V=c(\cos\vartheta_N\,\psi_\Delta+e^{-b(\Delta-E)}\sin\vartheta_N\,\psi_E)$ with $E\ne\Delta$ and $\vartheta_N\to\pi/2$. Then $M_0=c^2e^{-2b\Delta}$ for every $N$ while the weight on $\psi_\Delta$ vanishes. A3 rejects it, since $M_1/M_0\to e^{-tE}$. Conversely under A3 the window weight $X^*1_W(D)X$ tends to $G$ for every open $W$ containing all $\Delta_i$, by item 5.

*Proof.* Items 1 and 3 are direct. In item 2 the collar cancels the bare amplitudes, so $X=c(\psi_++\psi_-)$ and $M_j=c^2\lambda^j\big((1+u)^j+(1-u)^j\big)$. This gives $2c^2$, $2c^2\lambda$ and $2c^2\lambda^2(1+u^2)$. $\square$

## 3. Scope

- *Primary versus local.* A3 detects concentration of $D$ near $\Delta_i$ in spin $s$. A descendant or quasi-primary eigenvector passes equally. A point field inserted on the ring sits at finite radius from the puncture. For $h\bar h>0$ its spin-$s$ part carries the [tower](annulus-fields.md) $\Delta+2n$, which a fixed collar damps but does not remove. A3 then fails, correctly. The test is for a state prepared at the puncture, not a generic finite-radius insertion.
- *Stronger test.* With prescribed lattice modes $L^{(N)}_n,\bar L^{(N)}_n$, require additionally $\|e^{-bD}L^{(N)}_nX\|\to0$ and the same for $\bar L$, for $n=1,2$. These Ward defects would test the highest-weight condition only once the modes are shown to converge to Virasoro, which is open here.
- *Not implied.* Highest weight, the rest of the spectrum, convergence across scales in the operator-algebraic renormalisation, and any net.

## 4. Applying the test

The [ordinary three-cell observable](field.md) acts in the neutral ring. To test a different twist one needs a map into [a punctured sector](annulus-lattice.md). Neither the operator nor the full turn supplies a real $\Delta$. Even a successful energy test would need independent control of the positive Virasoro modes to identify a primary.

The [exact examples](../tests/test_annulus.py) include a two-energy mixture that passes the first ratio, the three-width residual and bounds on the spectral tails.
