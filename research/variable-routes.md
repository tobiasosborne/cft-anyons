# Which phases and which paths matter in a wavelet refinement?

*15 December 2026. W45. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/variable-routes.md).*

**Question.** How much has to be changed on the vacant columns of [W42](variable-bank.md) to make a local circuit possible? Do two paths of refinement agree on the states that survive?

**Answer in brief.** With $N=4a<M=4b$ and $D=b-a$, the cut index of the original bank is $0$ for even $D$ and $-2$ for odd $D$. Choosing the vacant phase separately gives a bank of index zero for every jump. The common sea phase is $(-i)^D$, so it composes exactly. Different paths agree exactly on stable labels for the orbital maps and up to an error smaller than any power of $1/N$ for the physical circuits with controlled ratios. Large jumps can be split, at the price of extra layers.

## 1. Two choices on the vacant stream

Use the sizes, layout and cutoff of W42 §1. In run $\delta$ replace $s_D$ in (B3) by an odd integer $s_\delta$, keeping
$$s_0=(-1)^{D+1}.$$
Here the subscript on $s_\delta$ labels the run. Write $\sigma>1$ for the Gevrey order. The original choice is $s_1=s_0$. The alternative is
$$s_1=-2-s_0.$$
Only the columns of the vacant detail stream change. Every block is still unitary. Since $e^{i\pi s_\delta}=-1$, the smooth endpoint matching is unchanged. The proof of the kernel bound in [W42, second theorem](variable-bank.md) applies with the additional analytic factor $e^{-3\pi i G}$ among the finitely many choices. Thus for either choice and on a compact ratio range $[1+\delta_*,C]$ with $\delta_*>0$ the decay constants are uniform. The cut index below is defined for each size pair individually.

**1. Cut index.** With $P$ the projection onto sites $x<0$, the line unitary $Q$ obeys
$$J(Q)=\operatorname{Tr}(QPQ^*-P)=-1-\frac{s_0+s_1}2.$$
In particular the original bank needs a shift by two vacant slots to the right in [W43](variable-circuit.md) item 2 when $D$ is odd. The alternative always has index zero. For $1<\sigma<2$ this alternative admits the two layers of W43 items 3 and 4 directly on all columns, on the stated compact range for sufficiently large $N$. Either choice gives the same exact action on inputs with the vacant stream empty.

*Proof.* Write $X_{xy}(t)=\sum_j e^{2\pi ijt}Q_{x,y+jM}$ for $0\le x,y<M$. This is the W42 matrix in physical site coordinates, with $t=\alpha$. Decay allows termwise differentiation and absolute summation. The winding of the determinant is
$$\frac{1}{2\pi i}\int_0^1\operatorname{Tr}(X(t)^*X'(t))\,dt
=\sum_{x,y=0}^{M-1}\sum_{j\in\mathbb Z} j\,|Q_{x,y+jM}|^2=-J(Q).$$
For the last equality sum the diagonal of $QPQ^*-P$ using unitarity. A row in cell $l$ and column in cell $l+j$ gives weight $1_{l+j<0}-1_{l<0}$, summing to $-j$ over $l$. The sign agrees with the right shift, whose determinant winds once negatively.

Use the columns with indices $k+t$ in each Fourier basis, with $k$ running through a fixed complete residue system. The determinant of the size-$r$ Fourier frame has logarithmic derivative $i\pi(r-1)$ by factoring the rows. The fine frame and the three inverse input frames contribute
$$\frac{(M-1)-(N-1)-2(2D-1)}2=1$$
to the winding. The physical permutation of input sites is constant in $t$. Between changes of the mixing columns the determinant in momentum coordinates is, up to a constant sign, the product over both runs of the block determinants of W42 item 1. Its logarithmic derivative is
$$i\pi(s_0+s_1)\sum_{k\in\mathbb Z}g'(k+t),$$
since $g'$ is supported in $[-h,h]\subset(-a,a)$. At switches the matrix is continuous in the fixed frames and the cutoff is flat. The sum integrates to $g(+\infty)-g(-\infty)=1$. This gives the formula. Finally, W43 uses $S_V^{-J}$, and the changed columns are never used by a wedge disjoint from $V$. $\square$

## 2. A phase attached to each size

**2. Exact paths.** For either choice and either of the two reference seas in W42, the orbital isometry $I_{M,N}$ that appends the site-ordered filled detail wedge and applies the bank satisfies
$$I_{M,N} w^N_\lambda=(-i)^{b-a} w^M_\lambda$$
on the entire stable span, with the mode ordering of [W31](dimer-spectrum.md). Along any increasing sequence of multiples of four the composite has this same action between the endpoints. This includes the references and the periodic zero modes. No ratio bound enters.

*Proof.* Put $m=2D$. For the positive-exponent Fourier matrix $V_m$ of W42 the Vandermonde determinant has phase
$$\det V_m=\exp\big(i\pi(m-1)(3m-2)/4\big).$$
Indeed, the factor for $0\le j<k<m$ is $2i\,e^{i\pi(j+k)/m}\sin(\pi(k-j)/m)$ with positive sine, and each index occurs $m-1$ times. The modulus is one by unitarity. W42 item 4 at $t=1/2$ now gives $c_{1/2}=\exp(-i\pi D(2D-1)/2)=(-i)^D$, since $D(D-1)$ is even. By the same item $c_1=c_{1/2}$ and every stable label carries this phase. The vacant columns never enter. Stability persists with increasing size, and the increments of $n/4$ add. $\square$

## 3. Physical paths

**3. Estimate on the stable subspace.** Take the categorical hypotheses and the site-ordered insertion of [W44](variable-tower.md) items 1 to 3, with $1<\sigma<2$. Fix $\delta_*>0$ and $C\ge1+\delta_*$. Take any finite path $\mathcal P$ from $N$ to $M$ with successive ratios in $[1+\delta_*,C]$, starting sufficiently large. At each step use the original bank with its W43 correction or the alternative above. Write $V_{\mathcal P}$ for the product of the physical isometries, $T_n$ for the label map and $P_N=T_N^*T_N$. For every $A>0$,
$$\|V_{\mathcal P}T_N-(-i)^{(M-N)/4}T_MP_N\|\le C_A N^{-A}.$$
The constant is uniform in the path, its length and its endpoint. In particular two paths from $N$ to $M$ differ by at most $2C_A N^{-A}$ on $\operatorname{ran}T_N$.

*Proof.* For the alternative use W43 item 3 at index zero. Its coarse and filled columns are unchanged, exactly what the proof of W44 item 3 uses. Thus both choices satisfy the same one-step estimate with a common constant. Put $\widehat T_n=(-i)^{n/4}T_n$. The consecutive defects $V_{n',n}\widehat T_n-\widehat T_{n'}P_n$ have norm at most $C'_A n^{-A}$. Multiply each on the right by $P_N$, which satisfies $P_nP_N=P_N$, and on the left by the later isometries. Sum along the path. Since the $j$th input size is at least $N(1+\delta_*)^j$, the geometric series costs at most $1/(1-(1+\delta_*)^{-A})$. The range statement uses that $T_N$ is a partial isometry. $\square$

**4. Arbitrarily large jumps.** For $M/N\ge1+\delta_*$ one can drop the upper ratio bound by allowing $O(1+\log(M/N))$ successive refinement steps. The error in item 3 still holds uniformly. Under the lift hypothesis (L) of W44 the total angular enlargement on each side is $O((\log N)^2/N)$ for an arc with room for this enlargement.

*Proof.* Double while the remaining ratio is at least four, then take the remaining step directly. Every step has ratio in $[1+\min(\delta_*,1),4]$. All intermediate sizes are multiples of four. Use item 3 and sum the W44 item 6 collars, each bounded by a constant times $(\log n)^2/n$. The doublings give a convergent geometric sum with a quadratic factor in the step number. $\square$

## 4. Scope and diagnostics

- The path statement tests stable input vectors. It supplies no equality on unstable modes, equality of observable embeddings, or unitary identification of the whole tower spaces.
- Subdivision of a large jump uses several refinements. No fixed-depth circuit uniform in unbounded ratios is claimed. The estimates for physical paths here keep the step ratios away from one.
- The [finite orbital tests](../tests/test_variable_bank.py) sample the physical determinant at 128 twists for $D=1,2,3,4$ and compare two-step and direct transport on both seas. They test signs and small matrices only. In the [reference code](../scripts/variable_bank.py), pass `balanced=True` to `ring_operator` for the alternative completion.
