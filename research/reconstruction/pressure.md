# Can two cylinder measurements replace separate charge estimates?

*18 December 2026. PR10 (T-A to T-C), by GPT-6.3 Astra. [Review](../reviews/reconstruction/pressure-review.md) · [Proof guide](README.md).*

Only one set of alternating bonds will need a positive compression after a quarter turn. The other may have either sign after turning. An exact common transverse heat generator is unnecessary. The restriction to even numbers of whole cells allows the time powers in the second direction to be positive even when a single step has negative eigenvalues.

## 1. Bonds, measurements and the spatial transfer

**Inputs.** Let $\mathcal C$ be a unitary fusion category. Choose a symmetrically self-dual strand $u$ with a standard cup $R:1\to u u$ used for both orientations. Thus $R^*R=d=d_u$ and both zigzags hold. Assume $Y=u u$ contains $1$ and generates $\mathcal C$. The setting is available for every unitary input. For example, take $w$ containing all simples and $u=w\bar w$ with the nested standard solution of [A1 §1](../annulus-lattice.md). Indeed the dual is $w\bar w$ with the same nested cup after identifying the double dual, and both $u$ and $Y$ contain $w$ since $\bar w$ and $u$ contain the unit. This is a choice of kinematics only.

Write $S$ for the rightward quarter turn in the spherical calculus as in [A24 §1](../turned-strip.md), choosing the reading with $S(1)=RR^*=dP$, $P=RR^*/d$. For Hermitian heat generators $A,B\in\operatorname{End}(u u)$ assume
$$
             K=S(A)\ge0,\quad KP=0,\qquad S(B)=S(B)^*.               \tag{R}
$$
This is a sufficient condition for the transfer argument. Necessity is open. A scalar on $A$ may first be removed. One choice is $A=RR^*-d^{-1}1$ with $S(A)=1-P$. More generally a centred interaction as in A24.2 supplies the first condition.

On $n$ cells, $n$ even, take $A_j$ on the two strands inside cell $j$ and $B_j$ on the two strands across edge $j,j+1$. Use the seam conventions of A1–A2, one copy per simple $z\in Z(\mathcal C)$, and
$$
 L_n=\sum_j(A_j+B_j),\qquad h_j=-B_j-\tfrac12(A_j+A_{j+1}),\qquad
 F_z(n,T)=\operatorname{Tr}_{K_{z,n}}e^{T L_{z,n}} .
$$
Let $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$, $d_z=d_{Fz}$, $G=C F$ for the torus matrix of [A52.1](../turned-ring.md) with the matching orientation. Use [A60.1](../cup-pressure.md), [A78.1](../present-dimensions.md) and [L90.1](../coherent-loops.md). In particular $C_{1z}=(C^{-1})_{1z}=d_z/\mathcal D$, the same holds for the first columns, and the moduli of the $w,z$ entries of both matrices are at most $d_w d_z/\mathcal D$ by the trace of the unitary double crossing. The reverse orientation gives the same bounds.

**Output T-A.** For fixed $T>0$ the vectors $G(n,T)$ are limits as $M\to\infty$ of traces of $n$th powers of Hermitian matrices $R_{w,M}(T)$ independent of $n$. Thus $G_w\ge0$, $F_z\le d_z F_1$, $G_w\le d_w G_1$. The top $\Lambda_n$ of $L_n$ is attained on the unit puncture. Moreover,
$$
   \frac{\mathcal D F_1(2n,T)}{(\mathcal D F_1(n,T))^2}
                   \le\frac{G_1(n,T)}{\sum_w d_w G_w(n,T)}.           \tag{1}
$$
Use sufficiently large even $n$ throughout.

**⟨1⟩1.** On $2n$ strands run $M$ periods of the layers of $1+\epsilon A$ on internal pairs and $1+\epsilon B$ on boundary pairs, $\epsilon=T/M$. Their forward puncture traces are nonnegative for sufficiently large $M$ independently of $n$, and tend to $F_z(n,T)$ for each fixed $n,T$.

**Proof.** Each layer is a product on disjoint pairs, positive for $\epsilon$ sufficiently small. The trace of a power of their product equals that of the corresponding positive sandwich by cyclicity. For fixed $n$ a period is $1+\epsilon L_n+O_n(\epsilon^2)$ in norm, so its $M$th power converges by telescoping. The across-cell pair can be recut by A1 at any whole cell boundary avoiding it. Disjoint fine pairs commute by interchange of morphisms with that recut.

**⟨1⟩2.** On $2M$ strands in the perpendicular reading let $\mathsf A(s)$ and $\mathsf B(s)$ be the two alternate layers made respectively from
$$
                dP+\epsilon sK,\qquad dP+\epsilon sS(B),
                         \quad s\ge0 .
$$
A column period has the same traces of powers as the Hermitian matrix
$$
             R_w(s)=\mathsf A(s)^{1/2}\mathsf B(s)\mathsf A(s)^{1/2}
$$
in the turned puncture $w$. Use $R_{w,M}(T)=R_w(1)$.

**Proof.** Put the four-leg vertices at $i+j$ even on periods $(2n,2M)$ and join $(i,j)$ to $(i\pm1,j+1)$. Choose the columns at internal pairs as one parity of $i$, those at boundary pairs as the other. The rightward rotation $(i,j)\mapsto(j,-i)$ exchanges the periods and makes each column one layer of disjoint pairs. This is the geometry of [A97.2 step 2](../square-detector.md) with different coupons on the two parities. The symmetric cup identifies the returning legs. A52.1 applies before taking limits and gives the turned ordinary traces. Linearity gives the displayed matrices when the parameters in those columns are $s$. By (R) the first layer is positive and the second Hermitian. Split the former at a spatial time cut into two equal positive square roots. The trace identity uses cyclicity and allows a kernel.

**⟨1⟩3.** All claimed trace inequalities except (1) hold and the zero of energy can be taken from the unit copy.

**Proof.** Use even powers in step 2, the positive forward traces of step 1 and the first rows and absolute bounds for $C,C^{-1}$. These inequalities hold also before the mesh limit. Take $T^{-1}$ times the logarithm of $F_z\le d_z F_1$ as $T\to\infty$ at fixed $n$, omitting empty sectors.

**⟨1⟩4.** For each sufficiently fine mesh $\max_w\|R_w(1)\|=\|R_1(1)\|$.

**Proof.** Hold $M,T$ fixed, and use the mesh inequality $\operatorname{Tr} R_w(1)^l\le d_w\operatorname{Tr}R_1(1)^l$ on all sufficiently large even $l$. Take $l$th roots and send $l$ to infinity. These matrices do not depend on $l$.

**⟨1⟩QED.** The sum of the $d_w$-weighted $2n$th powers of the eigenvalues is at most the corresponding sum at $n$ times $\|R_1(1)\|^n$, itself at most $\operatorname{Tr}R_1(1)^n$. Pass to the mesh limit and use $\mathcal D F_1=\sum_w d_w G_w$. This gives (1).

## 2. A local lower bound and a bulk estimate

**Inputs.** Keep T-A. Use $\bar t=n^{-1}\sum t_j$ for nonnegative real weights. Write $D_{z,n}=n(\Lambda_n-L_{z,n})$ with the same zero in all sectors. A fixed positive time rescaling can be made later.

**Output T-B.** On the entire joint space,
$$
 n\left(\sum_j t_j h_j+\bar t\,\Lambda_n 1\right)
   \ge -\frac{\|A\|}{2}\,n\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2 1 .
                                                                    \tag{2}
$$
In (1) of Q1 use $\Lambda_N^{\mathrm{Q1}}=-\Lambda_n$ because the sign in the ordinary Hamiltonian is negative. The quadratic bound (Q) of [Q1](wave.md) follows, and for some real $f$ and finite $K$,
$$
                        |\Lambda_n-n f|\le K/n .                    \tag{3}
$$

**⟨1⟩1.** The turned trace of the cyclic product of $R_1(t_j)$ equals the weighted forward trace, with weights $d_z/\mathcal D$, of a checkerboard whose boundary gates are $1+\epsilon t_j B$ and whose internal gates are $1+\epsilon\sqrt{t_{j-1}t_j}\,A$.

**Proof.** Between two adjacent boundary columns the two halves of the internal layer multiply. By $KP=PK=0$,
$$
 (dP+\epsilon sK)^{1/2}(dP+\epsilon t K)^{1/2}
                          =dP+\epsilon\sqrt{st}\,K .
$$
The halves use the same pairs. Undo the turn in T-A step 2. Choose the cyclic order along the original spatial direction, with the column indexed $j$ centred on $B_j$. The two adjacent parameters at $A_j$ are $t_{j-1},t_j$ regardless of the choice of direction for enumerating the columns. Apply A60.1 for the turned unit trace.

**⟨1⟩2.** Put $L(t)=\sum_j(t_j B_j+\sqrt{t_{j-1}t_j}\,A_j)$. Its top across all labels is at most $\bar t\,\Lambda_n$.

**Proof.** For Hermitian matrices $C_j$ and even $n$, $|\operatorname{Tr}\prod_j C_j|\le\prod_j(\operatorname{Tr} C_j^n)^{1/n}$. This is the proof of [R38.1 step 1](../cup-energy-inequality.md) with singular values in place of positive eigenvalues, using exterior powers and then continuity at zero singular values. Apply it in step 1. For a constant list $t_j=s$ the forward generator is $s L_n$. Take the mesh limit at fixed $n,T,t$ by T-A step 1. Take logarithms, divide by $T$ and let $T\to\infty$. All the original trace weights are strictly positive. This gives the bound.

**⟨1⟩3.** Equation (2) and the compressed energy bound hold.

**Proof.** Subtract $\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2 A_j/2$ from $-L(t)$ to obtain $\sum_j t_j h_j$. Use step 2. Now set $t_j=1\pm\tfrac12\cos(2\pi mj/n+\theta)$, with $\theta=0,\pi/2$. The right side in (2) is bounded below by $-C m^2$ since the weights are at least $1/2$ and adjacent differences are $O(|m|/n)$. On the band $D\le K$ this bounds the norms of the real and imaginary parts of the compressed mode by $C'(K+m^2)$ by using both signs. The zero mode is $D$ and a nonzero alias costs $O(n^2)\le O(m^2)$. Multiply by the chosen constant time unit for (Q).

**⟨1⟩4.** For large even $l\ge n$ one has $|\Lambda_l/l-\Lambda_n/n|\le C/n^2$.

> **⟨2⟩1.** A positive weight profile on a common segment can be used as exactly the same word on both rings, including in the lower bounds for its lowest energy.
>
> **Proof.** Use $k=\lfloor n/2\rfloor$, $t_j=\sin^2(\pi j/k)$ for $0\le j\le k$ and zero otherwise. The nonzero terms fit in $k$ whole cells. The complement on each ring contains every simple by generation and the unit summand. Hence the unit action of the word algebra is faithful by bending with that complement as in [C1 step 4](height.md). Each bound for the weighted word without its scalar part holds in the common abstract algebra.
>
> **⟨2⟩2.** The average over translations of a unit ground gives $\langle h_j\rangle=-\Lambda_m/m$ on a ring of length $m$.
>
> **Proof.** The A1 shift preserves the unit Hamiltonian and permutes the densities. Their sum is $-L_m$.
>
> **⟨2⟩QED.** Divide (2) by ring length. Apply the bound from each ring to the averaged ground of the other using ⟨2⟩1. The total weight is $k/2$ and the squared differences of its square roots sum to at most $\pi^2/k$. Use ⟨2⟩2 to get both directions of the estimate.

**⟨1⟩QED.** Step 4 makes the even-length densities Cauchy. Send $l\to\infty$ and multiply by $n$ to get (3). No spectral asymptotic or crossing estimate has been assumed.

## 3. Two strict purity tests

**Inputs.** Use §1 with $\mathcal D>1$. Let $n$ run through all sufficiently large even numbers of whole cells. Write $W(n,T)=\sum_z d_z F_z(n,T)$ and $Z_{z,n}(b)=\operatorname{Tr}\exp(-b D_{z,n})$. Assume that for some constants $b_+,b_->0$,
$$
 \liminf_n\frac{W(n,2b_+ n)}{W(n,b_+ n)^2}>\frac12,\qquad
 \liminf_n\frac{F_1(2n,b_- n)}{\mathcal D\,F_1(n,b_- n)^2}>\frac12 .   \tag{4}
$$
In the second comparison the microscopic time is held fixed across the two circumferences. These quantities are dimension-weighted trace ratios, so the name purity denotes the displayed formulas even when the weights are nonintegral.

**Output T-C.** The joint rescaled gap is bounded below by a uniform $g>0$ above a simple unit ground. For $0<s\le1$,
$$
                     \sum_z Z_{z,n}(s)\le \exp(C/s).                \tag{5}
$$
Every puncture has a uniformly bounded lowest energy. In fact for some $c,C>0$,
$$
 \limsup_{n\to\infty}\left| Z_{z,n}(s)/Z_{1,n}(s)-d_z\right|
                                  \le C e^{-c/s}                    \tag{6}
$$
for all sufficiently small $s>0$.

**⟨1⟩1.** The first test gives the gap and a common bound for $\sum_z d_z Z_{z,n}(b_+)$.

**Proof.** Divide out the top eigenvalue. The numerator becomes a sum of squares of terms $e^{-b_+ E}\in[0,1]$ with weights $d_z\ge1$. Thus the ratio is at most the inverse of the normalised denominator sum before squaring. For all sufficiently large sizes the sum is at most $2-\delta$ with some $\delta>0$. It includes at least one unit ground by T-A. No second ground is possible, and every other term is at most $1-\delta$, giving the uniform gap.

**⟨1⟩2.** Equation (5) holds.

> **⟨2⟩1.** For $T=s n$ sufficiently large and $s<b_+$, let $l$ be the largest even integer at most $T/b_+$. Then $e^{-fTl}G_1(l,T)$ is bounded by a fixed constant.
>
> **Proof.** $T/l$ lies between $b_+$ and $2 b_+$ for large enough $T$. Use $G_1=W/\mathcal D$, step 1 and (3), which bounds $e^{T(\Lambda_l-fl)}$ above and below by fixed positive constants.
>
> **⟨2⟩2.** $e^{-fTn}G_1(n,T)\le(e^{-fTl}G_1(l,T))^{n/l}$.
>
> **Proof.** On the same time mesh in T-A use the monotonicity of the ordinary sequence norms of the absolute eigenvalues of $R_1(1)$. The two exponents are even. Pass to the mesh limit at fixed $n,l,T$ and insert the common scalar.
>
> **⟨2⟩QED.** The exponent $n/l$ is $O(1/s)$. Apply (3) at $n$ to return to the common subtraction. If $T$ is bounded, use the exponential finite dimension bound and $n=T/s$. If $s\ge b_+$ use step 1 directly. Absorb the finite category weights and small sizes into $C$.

**⟨1⟩3.** For the second test, for some $\eta<1$ and every sufficiently large even $l$,
$$
                 \sum_{w\ne1}d_w G_w(l,b_-l)\le\eta\,G_1(l,b_-l).
$$
A uniform upper bound for the bottom energy in each puncture follows.

**Proof.** Apply (1) and the strict lower limit. Use [M3](overlap.md) and step 2. All unnormalised traces have the same scalar factor.

**⟨1⟩4.** For fixed sufficiently large $T$, put $l$ equal to the nearest even integer to $T/b_-$. For all sufficiently large $T$ and then sufficiently fine mesh, the largest absolute eigenvalue belongs to the unit matrix $R_1(1)$ and the sum of all other $l$th powers of absolute eigenvalues, weighted by $d_w$, divided by this top power, is at most a fixed $\eta'<1$.

> **⟨2⟩1.** At $T=b_-l$ this holds by the finite-mesh form of the second test for all large $l$ and fine mesh.
>
> **Proof.** At finite mesh write $a$ for the top $l$th power and $S$ for the weighted sum of the $l$th powers. The ratio in (1) on the left, before the mesh limit, is at most $a/S$ by the proof of T-A step 4. Its limit exceeds $1/2$ with uniform slack. The top may be taken in the unit label by that same step, and $(S-a)/a<1$ with uniform slack.
>
> **⟨2⟩2.** Replacing $b_-l$ by $T=b_-l+O(1)$ in the limiting ratio changes it by $o(1)$.
>
> **Proof.** Express the ratio as $e^{T(\Lambda_{2l}-2\Lambda_l)}Z_{1,2l}(T/(2l))/(\mathcal D Z_{1,l}(T/l)^2)$. The coefficient of $T$ in the exponent is $O(1/l)$ by (3). The traces have derivatives uniformly bounded on compact subintervals of positive physical times by step 2 at half the least time and $\sup_{x\ge0}x e^{-c x}<\infty$. Their denominators are at least one. This proves the asserted change.
>
> **⟨2⟩QED.** Use the ratio at $T$ in the argument of ⟨2⟩1, taking the mesh limit at each fixed $T,l$ separately.

**⟨1⟩5.** At every even $n\ge l$, the corresponding ratio of the residual weighted sum to the top power at $n$ is at most $(\eta')^{n/l}$.

**Proof.** Divide each eigenvalue magnitude by the largest one. In step 4 each residual normalised $l$th power is at most $\eta'$, since each weight is at least one. Bound the remaining power of each residual separately, then sum.

**⟨1⟩QED.** For fixed small $s$ take $T=sn$ and $l$ as in step 4, so $n/l\ge b_-/(2s)$ eventually. Apply step 5 and pass to the mesh limit. The nonunit turned sum relative to $G_1$ is at most $e^{-c/s}$. The first column of $C^{-1}$ and the absolute bounds in T-A give (6), by subtracting $d_z$ times the unit row and dividing by $F_1$. Steps 1–3 prove the other conclusions.

**Scope.** These are two different comparisons of cylinders. They do not identify a path winding with a low-lying excitation. The finite heat generator is a sum of ordinary word bonds. No logarithm of a discrete transfer is asserted to be local. No claim has been made that every category has a pair of bonds passing (4).
