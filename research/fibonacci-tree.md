# Why a tuned Fibonacci tree misses the golden-chain vacuum

*15 December 2026. F1. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/fibonacci-tree.md).*

**Question.** On the antiferromagnetic Fibonacci chain, can a single local split give the stress scaling factor? If so, does that make the split a good vacuum refinement?

**Answer in brief.** A ternary split can give exactly $3^{-2}$ on the centred bond under the translation-averaged compression. Nevertheless the largest squared overlap with the fine ground state in the entire image decays exponentially in length, uniformly over homogeneous ternary tensors. The unique binary split fails too. These statements concern the isometric image. A state defined by pulling back observables along a unital embedding is a separate question.

## 1. Two Hamiltonians on the same degrees of freedom

Use the unitary Fibonacci category with $\tau^2=1+\tau$, $d=\varphi=(1+\sqrt5)/2$, $r=1/d$, $r+r^2=1$. Take the real gauge with unit cup $\beta\colon1\to\tau^2$ and $\beta^*\beta=1$. For $l=\beta\otimes1_\tau$, $h=1_\tau\otimes\beta$, one has $l^*h=r1_\tau$. This is the unit-unit entry of the three-strand recoupling matrix. In this gauge that matrix on total $\tau$ is
$$\begin{pmatrix}r&\sqrt r\\ \sqrt r&-r\end{pmatrix}.$$
See [Feiguin et al., pp. 1–2](https://arxiv.org/pdf/cond-mat/0612341#page=2).

On $K_L=\operatorname{Hom}(1,\tau^L)$ for even $L$, let $P_i$ project strands $i,i+1$ to the unit, with the cyclic translate through the seam defined by the spherical bend. Write $A_L=\sum_iP_i$ and $H_L=-A_L$. The vacuum $\Omega_L$ is unique by [G3](vacuum-circle.md). The closed height-path representation of [G5](alternating.md) has the same ground expectations on all bond words for $L\ge6$. These Hilbert spaces differ. If $F_0=0,F_1=1$ are Fibonacci numbers, their dimensions are $F_{L-1}$ for $K_L$ and $F_{L-1}+F_{L+1}$ for closed paths, by taking a matrix entry and the trace of the $L$th power of fusion by $\tau$.

Group two neighbouring strands into $Y=\tau^2=1\oplus\tau$. Each internal $P$ is the vacancy projection. The boundary $P$ is a rank-one projection in each channel of $Y^2$. In total unit, in the order $00,(\tau\tau)_1$, its vector has entry moduli $r,\sqrt r$. In total $\tau$, in the order $0\tau,\tau0,(\tau\tau)_\tau$, they are $r,r,r^{3/2}$. Indeed the boundary cup leaves two exterior legs of the prescribed charge. Its contractions against either adjacent internal cup are the snake with coefficient $r$. Normalisation gives the remaining moduli since $1-2r^2=r^3$. Thus the Hamiltonian already creates and annihilates neutral pairs and couples one particle to two of total $\tau$. The relative coefficients come from the recoupling. For comparison, the [paired hopping model](dimer-spectrum.md) on $Y$ conserves occupied count and selects a different continuum theory.

## 2. State and observable maps

For $k=2,3$ and an isometry $v\colon\tau\to\tau^k$ put $V=v^{\otimes L}$. To get a unital embedding group the strands into the $L/2$ cells $Y$. By semisimplicity the isometries $v\otimes v$ and vacancy insertion $Y\to Y^k$ differ by a unitary in $\operatorname{End}(Y^k)$, since their source multiplicities agree in every simple block. Use [W18](periodic-bank.md) with one retained slot followed by $k-1$ vacancies per cell and conjugate by these block unitaries. A Fibonacci braiding gives the required central lift with central vacancy. This yields a local unital embedding of the natural families intertwining $V$ in the neutral component. Choose the extension once per step. Nothing below depends on that extension.

In the translation-averaged compression of a bond take the mean of the $k$ outgoing positions, one crossing to the next block. It is a unital completely positive map on $\operatorname{End}(\tau^2)=\operatorname{span}\{1,P\}$ with scalar outputs of internal bonds read as multiples of $1$.

**Binary.** There is only one $v$ up to phase since $N_{\tau\tau}^\tau=1$. The internal bond gives zero. The crossing bond gives $r^3 1+r^2P$. In the unit channel its expectation is $1-r^2=r$ by the two-cell calculation. Its categorical trace on the two coarse strands is one. To see the latter, trace the two exterior legs of the fine pair projections $vv^*=1-\beta\beta^*$. Each gives $(d-r)1_\tau=1_\tau$ by partial trace, leaving the middle projection of trace one. Therefore the value in the $\tau$ channel is $(1-r)/d=r^3$. The nonconstant eigenvalue of the average is $r^2/2$.

**Ternary.** All splits have the form $v=al+bh$ with
$$T=|a|^2+|b|^2,\qquad T+2r\operatorname{Re}(\bar a b)=1.$$
The two internal expectations are $p_l=|a+rb|^2$, $p_h=|b+ra|^2$, so $p_l+p_h=2-rT$. The crossing bond compresses to
$$r^2 1+\lambda(P-r^2 1),\qquad \lambda=(1-|a|^2)(1-|b|^2).$$
Indeed when testing the last leg of a triple against a neighbour, the $l$ summand leaves it free. The two mixed terms each give $r$ times the same test before their coefficients. The $h$ summand takes the normalised partial trace of that leg. The resulting map is the identity with coefficient $1-|b|^2$ plus the normalised partial trace with coefficient $|b|^2$. On the first leg of the next triple interchange $a,b$. Each normalised partial trace of $P$ with identity reinserted gives $r^2 1$. This proves the formula including its sign. Naturality moves the same computation through the periodic cut. Explicitly, the transpose identity (T) in [A1](annulus-lattice.md) bends $v$ through the cut, so that one coarse cyclic step intertwines $k$ fine cyclic steps under $V$.

Thus
$$V^* H_{3L} V=\lambda H_L-L(2-rT+(1-\lambda)r^2)1.$$
The nonconstant eigenvalue of the averaged bond map is $\lambda/3$. For $v=(l+t h)/\sqrt{1+t^2+2rt}$ with $0<t<1$, put $x=t+t^{-1}+2r$. Then $\lambda=2r/x+1/x^2$. Choosing
$$t+t^{-1}=r+\sqrt{9r^2+3}$$
gives $\lambda=1/3$. The centred bond $P-p_*1$ with $p_*=(2-rT+(1-\lambda)r^2)/(3-\lambda)$ has eigenvalue $1/9$. Even at this choice the internal expectations differ by $(1-r^2)(1-t^2)/(1+t^2+2rt)>0$.

## 3. Exponential obstruction

**F1.** There are $\varepsilon,c>0$ such that for every sufficiently large even $L$, $k=2,3$ and every homogeneous split above, with $\Pi=VV^*$ on $K_{kL}$,
$$\lambda_{\max}(A_{kL})-\|\Pi A_{kL}\Pi\|\ge\varepsilon L,\qquad
\|\Pi\Omega_{kL}\|^2\le e^{-cL}.$$
The tensor may change with $L$.

*The thermodynamic comparison.* Let $a_j$ be the norm of the open sum of the $j-1$ internal bonds in $\operatorname{End}(\tau^j)$. The missing joining bond is positive, and top spectral projections on two strings have nonzero tensor product. Hence $a_j$ is superadditive and $a_j/j\to m=\sup_j a_j/j$. Closing to the unit gives $a_{L-2}\le\|A_L\|\le a_L+1$ since either total charge can close on two more strands. Thus $\|A_L\|/L\to m$.

As a variational state take a product of four-strand unit vectors, each maximising $P_1+P_2+P_3$. In the two-dimensional neutral block $P_1=P_3$ and the squared overlap of the $P_1,P_2$ lines is $r^2$. Hence the maximum is $(3+\sqrt{1+8r^2})/2$. Across a join the expectation is $r^2$, by tracing the two unit vectors down to a single leg on either side. Taking long multiples of four gives
$$m\ge m_4=\frac{3+\sqrt{1+8r^2}+2r^2}{8}>0.722.$$

For ternary splits $r=1/(1+r)\le T\le1/(1-r)$. If $\lambda\ge0$, then
$$\lambda\le(1-T/2)^2\le(1-r/2)^2=:\lambda_*.$$
On a run of $j$ good blocks (each in the range of $vv^*$), the sum of internal bonds and all crossings within the run therefore has norm at most
$$j\big(2-rT+(1-\lambda)r^2+\lambda m\big)\le j\big(2+\lambda_*(m-r^2)\big).$$
We used $a_j\le mj$ and $m>r^2$. For $\lambda<0$ drop the nonpositive multiple of the open sum and use $1-\lambda\le T$. This gives at most $j(2-rT+r^2T)\le 2j$. The same bounds hold for the all-good ring with an extra additive one for its closing bond. The strict inequality
$$\frac{2-\lambda_*r^2}{3-\lambda_*}<0.721<m_4$$
follows by substituting $r=(\sqrt5-1)/2$ (or bounding $0.61803<r<0.61804$). Thus the ternary rate per block is strictly below $3m$. For a binary run the rate is at most one since every internal bond vanishes and there is at most one crossing per block. This is strictly below $2m$.

*Few defective blocks.* Let $E_S$ project onto the sector with the complementary block projection $1-vv^*$ precisely on $S\subset\{1,\ldots,L\}$ and $vv^*$ elsewhere. The projections are orthogonal with sum one, and $E_\varnothing=\Pi$. Put $B=A_{kL}$, $b=\|B\|$, and $P_j=\sum_{|S|\le j}E_S$. The run bounds hold with open ends regardless of the exterior charges by the full open algebra norm. At most four bonds touch any defective block. Consequently, for some $\delta>0$ uniform in the split, all large $L$ satisfy
$$\|E_S B E_S\|\le b-\delta L+4|S|.$$
Here one uses $b/L\to km$ and absorbs the one closing bond in the strict rate gap.

Off the diagonal in $S$, the block matrix of $B$ changes at most two defect bits per term. Inside $P_j$ orient entries from source $S$ to target $T$ first when $T\setminus S\ne\varnothing$. For this part, the column sum of block norms is at most $9L$ because each of at most $3L$ terms can reach at most three other bit patterns. The row sum is at most $12j$ since a term must touch one of the at most $j$ target defects. The remaining entries obey the transposed bounds. The scalar Schur test applied to the norms thus bounds the off-diagonal part by $2\sqrt{108jL}$.

Take $\eta>0$ so small that $4\eta+2\sqrt{108\eta}<\delta/4$. For $j+2\le\eta L$ the diagonal estimate and Schur bound give $b-P_jBP_j\ge(3\delta L/4)P_j$ on $P_j$. Also $\|P_j B(P_{j+2}-P_j)\|\le\delta L/4$ by the off-diagonal bound at $j+2$. Projecting $B\Omega=b\Omega$ gives
$$\|P_j\Omega\|\le\tfrac13\|P_{j+2}\Omega\|.$$
Iterating from zero proves the squared overlap estimate. The diagonal estimate at $S=\varnothing$ gives the claimed energy loss. $\square$

## 4. Scope and checks

The proof rules out norm transport of the golden-chain ground vector by these product isometries. [W17](faithful.md) gives a different obstruction for bounded-spread circuits with empty details. Neither proves failure of weak OAR limits on every choice of observable embeddings. [W49](ascending.md) explains why the compression factor alone cannot identify a primary.

The [finite checks](../tests/test_fibonacci_oar.py) use the four- and six-strand fusion paths for both output charges and verify the two compression formulas, the tuned eigenvalue and the imbalance of the internal bonds. No numerical estimate enters F1.

## Comparator

The [golden-chain calculation of Feiguin et al., pp. 2–4](https://arxiv.org/pdf/cond-mat/0612341#page=3) identifies the antiferromagnetic Hamiltonian with a critical restricted height model and predicts tricritical Ising with $c=7/10$. The opposite sign has a different prediction, the three-state Potts theory with $c=4/5$. [Pfeifer et al., Table III](https://arxiv.org/pdf/1006.3532#page=15) report a scaling dimension $7/8$ in the trivial charge channel and $3/40$ and $1/5$ in the other diagonal channel. These are scaling-operator labels on the infinite chain. The table alone gives no identification of these channels with a chosen finite $K_L$. They are comparison values for the [finite path diagnostic](../scripts/golden_chain.py). They do not prove a scaling limit of this Hamiltonian. For comparison the [rigorous anyonic-chain result of Shokrian Zini and Wang](https://arxiv.org/pdf/1706.08497#page=1) treats the Ising example.

## Finite-size diagnostic

Run `python3 -B -m scripts.golden_chain 16 18 20 22 24 --conformal-fit` with NumPy and SciPy. In the closed-path Hilbert space take the first gap and the first resolved positive gap with appreciable spectral weight in the staggered bond sum applied to the vacuum. Use a relative weight threshold $10^{-10}$ and 24 low eigenvalues. At $L=24$ the space has dimension 103682, compared with 28657 for the neutral space. The two gaps are $0.0358996$ and $0.4224848$. Their ratio $11.7685$ compares with $(7/8)/(3/40)=35/3$.

The norm of the staggered projection divided by $L$ goes from $0.111765$ at $L=22$ to $0.103583$ at $L=24$, giving a two-size exponent $0.8737$. If the first spin-two bond signal is a dimension-two excitation and the leading conformal Casimir formula applies, the same two sizes give $c\approx0.718$. This is a finite difference estimate, sensitive to subleading corrections. Neither the sector assignment, a continuum theorem nor an error bar follows from this calculation.
