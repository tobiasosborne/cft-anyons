# Review of the Fibonacci tree obstruction

*15 December 2026. Independent reading of [F1](../fibonacci-tree.md).*

## Verdict

**F1 is accepted** for the homogeneous product isometries $v^{\otimes L}$ from $\tau$ to $\tau^k$, with $k=2,3$ and sufficiently large even $L$. Both the extensive compression loss and the exponential bound on squared vacuum overlap are uniform in $v$, including complex ternary tensors and choices that vary with $L$. I found no gap in either estimate. The two qualifications below concern the closed-path comparison and the labels used in the literature.

## Compression and the unital embedding

The dimensions of the two spaces of tensors are one and two by fusion. In the ternary case the Gram matrix of $l,h$ has diagonal entries $1$ and off-diagonal entries $r$. Its eigenvalues $1\pm r$ are positive. Thus $al+bh$ exhausts the tensors over $\mathbb C$, and its norm is one exactly when $T+2r\operatorname{Re}(\bar a b)=1$. The sum of the internal expectations is $(1+r^2)T+4r\operatorname{Re}(\bar a b)=2-rT$.

For a test $C\in\operatorname{End}(\tau X)$ on the last leg and an auxiliary object $X$, the $ll$ contraction gives $C$. Pulling $l$ or $l^*$ across the test gives $rC$ in each mixed contraction. The $hh$ contraction gives $1_\tau\otimes\operatorname{tr}_{\tau}^{\rm norm}(C)$, with the normalized left partial trace. The coefficients therefore combine to $1-|b|^2$ on the identity map and $|b|^2$ on the normalized partial-trace map. Interchanging $a,b$ gives the first-leg version. Applied to the two legs of the crossing projection, both partial traces with the trivial leg restored give $r^2 1$. This proves the claimed crossing formula with its signed $\lambda$. In the binary case the squared overlap in total unit is $r$ from the boundary cup, and taking the trace of the two exterior legs gives categorical trace one for the full compression. The eigenvalue on total $\tau$ is consequently $(1-r)/d=r^3$.

The seam uses covariance for morphisms between different objects. The transpose identity (T) in [A1](../annulus-lattice.md#1-setting) gives $L_{X'}((f\otimes g)\xi)=(g\otimes f)L_X\xi$ for $f:X\to X'$, by the same contraction as the endomorphism statement. Together with A1 (3), this moves a whole fine $k$-block across the cut and identifies its bend on the product image with the coarse bend. The computation therefore includes the closing bond.

In [W18](../periodic-bank.md) items 4 and 7, take the right details empty in each group of $k$ cells. The braiding of Fibonacci gives a lift with central vacancy by naturality at $\beta$. The two isometries $Y\to Y^k$ have equivalent range projections in each matrix summand of $\operatorname{End}(Y^k)$, so their complements are equivalent as well. A unitary extending the resulting partial isometry maps the vacancy embedding to $v\otimes v$. Conjugate the W18 map by the product of those block unitaries. This constructs a unital embedding for each tensor on the natural-family algebras and gives neutral intertwining. The classification is of the homogeneous tensors. The extension to the complement and the choice of lift need not be unique, and the argument gives no classification of unital observable embeddings.

## Uniform energy bound

For the open norm $a_j$, the tensor of two top eigenspaces is nonzero and the bond joining them is positive. Fekete's lemma gives $a_j/j\to m$. In the lower comparison $a_{L-2}\le\|A_L\|$, choose a simple charge supporting a top open vector. Its dual occurs in $\tau^2$, so an isometric closing cup gives a unit vector in $K_L$. The new terms are positive. The upper comparison follows by removing the seam bond. Neither comparison assumes a value for the limiting energy density.

The four-strand trial gives a strictly larger lower bound than alternating dimer cups alone. On total unit $P_1=P_3$ and $P_1P_2P_1=r^2P_1$. The trace and determinant of $2P_1+P_2$ on that two-dimensional block are $3$ and $2(1-r^2)$. In a product of the maximizing four-strand unit vectors, each joining bond has expectation $r^2$. The reduced density of either bordering leg is $1_\tau/d$ with respect to the categorical trace, by simplicity. This gives the stated $m_4$.

Here is an exact certificate for the strict separation. With $s=r^2$, one has $3819/10000<s<3820/10000$ by squaring rational bounds for $\sqrt5$. Then $\lambda_*=(1-r/2)^2=5s/4<191/400$. The function $(2-\lambda s)/(3-\lambda)$ increases in $\lambda$ and decreases in $s$ in this range. Its upper bound at $\lambda=191/400$ and $s=3819/10000$ is $7270571/10090000<721/1000$. On the other side, $\sqrt{1+8s}>2013/1000$ by squaring, so $m_4>7221/10000$.

On an open good ternary run of $j$ blocks the exact compression is
$$
\big[j(2-rT)+(j-1)(1-\lambda)r^2\big]1+\lambda A_j^{\rm open}.
$$
It is positive since it is a compression of a sum of projections. If $\lambda\ge0$, use $a_j\le mj$ and $\lambda\le(1-T/2)^2\le\lambda_*$. For the last step, $r\le T\le1/(1-r)=2+r$ covers both sides of $T=2$. If $\lambda<0$, the open term is nonpositive and $1-\lambda=T-|a|^2|b|^2\le T$. These estimates yield a uniform rate per block strictly below $3m$. The binary rate is at most one, strictly below $2m$. The open-run norm bounds remain valid in every exterior charge because they were proved in the full open algebra. An ordinary seam bond costs at most one for the all-good ring, and any defective block meets at most four bonds.

## Exponential bound

For a fixed source pattern and a fixed bond, only the one or two block flags in the support can change. There are at most three different target patterns. For entries oriented by $T\setminus S\ne\varnothing$, a fixed target $T$ requires at least one bond touching a defect of $T$. Counting bond and pattern pairs gives the column bound $9L$ and the row bound $12j$ inside $P_j$. This includes entries that simultaneously remove and create a defect. The remaining entries have $T\subsetneq S$, so the transposed bounds apply. The Schur estimate on the scalar matrix of block norms controls the operator on the Hilbert direct sum of the flag spaces.

A bond changes the number of defects by at most two, giving $P_jB(1-P_{j+2})=0$. Thus the restricted eigenvalue equation has inverse bound $4/(3\delta L)$ on $P_j$ and off-diagonal source norm at most $(\delta L/4)\|(P_{j+2}-P_j)\Omega\|$. It follows that $\|P_j\Omega\|\le3^{-1}\|P_{j+2}\Omega\|$. There are $\lfloor\eta L/2\rfloor$ steps from $j=0$ before reaching the cutoff. Squaring proves the overlap bound with any fixed $c<\eta\log 3$ for all large $L$. The energy estimate uses the same uniform diagonal bound at the all-good flag.

## Source qualifications and limits

- The closed height-path comparison cites [G5](../alternating.md), whose closed ground-state statement has $L/2\ge3$. The dimensions follow from the fusion matrix at every even length. Use the G5 comparison for $L\ge6$ under the cited statement. This qualification has no effect on F1.
- Feiguin et al. give the displayed real gauge in Eq. (2) and the restricted height-model comparison on p. 3. Pfeifer et al. Table III lists $7/8$ under $y_1=y_2=1$ and $3/40,1/5$ under $y_1=y_2=\tau$. These are their scaling-operator labels on the infinite chain. The table does not identify those labels with the finite Hilbert spaces $K_L$. Shokrian Zini and Wang explicitly verify the scaling-limit construction for the Ising example. [Feiguin et al., pp. 2–3](https://arxiv.org/pdf/cond-mat/0612341#page=2), [Pfeifer et al., pp. 14–15](https://arxiv.org/pdf/1006.3532#page=15), [Shokrian Zini and Wang, abstract and §3](https://arxiv.org/pdf/1706.08497#page=1).
- The review uses no numerical estimate. F1 controls norm transport through homogeneous product images. The existence of compatible restricted states on the unital observable embeddings and the critical scaling limit of the golden chain remain separate questions.
