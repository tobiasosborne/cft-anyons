# Order-$k$ wavelet refinement through every size $N\le M$

*14 December 2026. The argument (W15) is by GPT-6.3 Astra. Opus 5.5 wrote it up, rederived it and refereed it. Sonnet 5.5 reread it independently and repaired the leaf-length estimate, see [reviews/all-scales.md](reviews/all-scales.md). Registered as W15. The statements below are kinematic. Nothing here is a Hamiltonian, a hopping term or a vacuum theorem.*

**Question.** Is there one explicit, local, orthogonal family of one-particle spaces $V_1\subset V_2\subset\cdots\subset L^2[0,1]$ with $\dim V_N=N$ for *every* integer $N$, polynomial order $k$, and a lift to the categorical chain such that the isometries and the unital observable maps $N\to M$ compose exactly for all $N\le M\le L$, with support that grows like $k/N$ in space?

**Answer in brief.** Yes, on one fixed schedule. Start with Legendre polynomials, then split dyadic leaves breadth first, left to right, one detail function at a time. Each step inserts one vacant slot immediately after the coefficient block of the leaf being split and, at the last step of a split, rotates that block of $2k$ slots. Positions move by ordered minors, the inserted slot is carried to the right by the half-braiding, and nothing ever leaves the descendants of a coarse leaf. The slots are coefficient sites inside leaves. They are not $M$ equally spaced points.

## 1. Setting

**Category.** $\mathcal C$ is a unitary fusion category, strictified. A generating site $(Z,i)$ as in [generator.md](generator.md) gives $Y=F(Z)=i(\mathbf 1)\oplus B$ with a unitary half-braiding $e_W\colon Y\otimes W\to W\otimes Y$, natural and multiplicative in $W$, $e_{\mathbf 1}=1$, and a central vacancy, $e_W(i\otimes1_W)=1_W\otimes i$ for all $W$. The four-label $X$ with a central lift (H5) and $Y=1\oplus x$ for half-$E_8$ (H10) are instances. The level-$N$ chain is $Y^{\otimes N}$, with slots $1,\dots,N$ in tensor order, and $\mathcal A_N=\mathrm{End}_{\mathcal C}(Y^{\otimes N})$. For a slot interval $A$ a padded operator is $1\otimes T_A\otimes1$ with $T_A\in\mathrm{End}(Y^{\otimes A})$.

**Configurations.** As in [lift.md](lift.md) §1 with the K11 substitution, for $J\subset[N]$, $|J|=p$, let $\iota_J\colon B^{\otimes p}\to Y^{\otimes N}$ put $B$ at the slots of $J$ in increasing order and $i$ elsewhere. Then
$$\mathcal H_N(z):=\mathrm{Hom}(z,Y^{\otimes N})\ \cong\ \bigoplus_{p=0}^N\Lambda^p\ell^2([N])\otimes\mathrm{Hom}(z,B^{\otimes p}),\qquad f\mapsto(\iota_J^*f)_J .$$
For an isometry $G\colon\ell^2([N])\to\ell^2([M])$ write $\Gamma^{\rm ord}(G)=\bigoplus_p\Lambda^pG\otimes1$. Its matrix elements are the minors $\det G_{J'J}$, and $\Gamma^{\rm ord}(GH)=\Gamma^{\rm ord}(G)\Gamma^{\rm ord}(H)$.

**One-particle schedule.** Fix $k\ge1$. For an interval $P=[a,b]$ let $s^P_1,\dots,s^P_k$ be the $L^2$-orthonormal Legendre basis of polynomials of degree $<k$ on $P$, ordered by degree. Fix once and for all orthonormal $d_1,\dots,d_k$ on $[0,1]$ spanning the orthogonal complement of $\mathbb P_{<k}[0,1]$ in the functions that are polynomial of degree $<k$ on each half. Transport them, $d^P_j(x)=|P|^{-1/2}d_j((x-a)/|P|)$. One admissible choice (Alpert's) orders the $d_j$ by decreasing number of extra vanishing moments.

- *Root phase, $N\le k$.* $V_N=\mathbb P_{<N}[0,1]$ with ordered basis $s^{[0,1]}_1,\dots,s^{[0,1]}_N$.
- *Split phase, $N>k$.* Dyadic leaves are split breadth first, left to right. If the leaves already split number $m-1$ and the next leaf is $P$, with $i$ of its $k$ details already added, the ordered basis of $V_N$ lists the leaves in spatial order, each leaf $\ell\ne P$ contributing its block $s^\ell_1,\dots,s^\ell_k$, and $P$ contributing the block $s^P_1,\dots,s^P_k,d^P_1,\dots,d^P_i$.
- *Step $N\to N+1$.* Insert a new slot immediately after the block of $P$ carrying $d^P_{i+1}$. If $i+1<k$ nothing else happens. If $i+1=k$ the block of $2k$ slots is rotated by the real orthogonal matrix $Q_P$ that takes the coordinates in $(s^P,d^P)$ to those in the ordered child bases $(s^{P_L}_1,\dots,s^{P_L}_k,s^{P_R}_1,\dots,s^{P_R}_k)$, and $P$ is replaced by $P_L<P_R$. $Q_P$ is unitary because both are orthonormal bases of the same $2k$-dimensional space.

Let $\Phi_N\colon\ell^2([N])\to L^2[0,1]$ send $e_j$ to the $j$-th basis vector, and $G_{N+1,N}=\Phi_{N+1}^*\Phi_N$. Then $G_{N+1,N}=R_N\,\iota_N$, where $\iota_N$ is the order-preserving injection skipping the new slot $\sigma_N$, and $R_N$ is $1$ or $Q_P$ on the contiguous block $D_N$ of $2k$ slots ending at $\sigma_N$.

**Leaf sizes.** At level $N\ge k$ write $N=km+i$ with $0\le i<k$ and $2^j\le m<2^{j+1}$. The leaves, with $P$ counted unsplit, are $2(m-2^j)$ leaves of length $2^{-j-1}$ followed by $2^{j+1}-m$ of length $2^{-j}$. So the short leaves have length in $[1/(2m),1/m)$ and the long ones in $[1/m,2/m)$. Since $m\le N/k$ the lower bound $1/(2m)\ge k/(2N)$ holds, and since $N<k(m+1)\le k2^{j+1}$ the long length obeys $2^{-j}<2k/N$. For $N<k$ there is one leaf of length $1$. Hence
$$\tfrac{k}{2N}\ \le\ |\ell|\ \le\ \min\big(1,\tfrac{2k}{N}\big).\tag{1}$$
The lower bound uses $m\le N/k$.

## 2. Results

**Theorem W15.** Assume the setting of §1. Define $V_{N+1,N}=\widehat R_N\,(1_{L}\otimes i\otimes1_{R})\in\mathrm{Hom}(Y^{\otimes N},Y^{\otimes N+1})$, where $L$ and $R$ are the slots before and after $\sigma_N$ and $\widehat R_N$ is the block lift $T_{R_N}$ of [lift.md](lift.md) Lemma B, padded, and
$$\alpha_{N+1,N}(T)=\widehat R_N\,(1_{L}\otimes e_{R})^*\,(T\otimes1_Y)\,(1_{L}\otimes e_{R})\,\widehat R_N^{\,*},\qquad T\in\mathcal A_N .$$
For $N\le M$ let $V_{M,N}$ and $\alpha_{M,N}$ be the composites along the schedule, with $V_{N,N}=1$ and $\alpha_{N,N}=\mathrm{id}$.

1. *Positions.* On every $\mathcal H_N(z)$, $V_{M,N}=\Gamma^{\rm ord}(G_{M,N})$ with $G_{M,N}=\Phi_M^*\Phi_N$, an $M\times N$ isometry, and $\Phi_MG_{M,N}=\Phi_N$.
2. *Composition.* For all $N\le M\le L$, $V_{L,M}V_{M,N}=V_{L,N}$ and $\alpha_{L,M}\alpha_{M,N}=\alpha_{L,N}$. Each $\alpha_{M,N}$ is a unital injective $*$-homomorphism.
3. *Intertwining.* $\alpha_{M,N}(T)\,V_{M,N}=V_{M,N}\,T$, so $V_{M,N}^*\alpha_{M,N}(T)V_{M,N}=T$.
4. *Support.* Let $H$ be a set of consecutive level-$N$ leaves, the partially split leaf counting as one leaf with its $k+i$ slots, and $S_N(H)$ their slots. If $T$ is padded from $S_N(H)$, then $\alpha_{M,N}(T)$ is padded from $S_M(H)$, the level-$M$ slots of the descendants of $H$, for every $M\ge N$. The physical hull of $H$ is unchanged, each boundary leaf has length $\le\min(1,2k/N)$, and $|S_M(H)|\le 2M|H|+k$, which is $\le 4kM/N+k$ for one leaf.
5. *Details.* $W_{M,N}:=V_M\ominus V_N$ has the orthonormal basis of the detail vectors added at steps $N,\dots,M-1$. For $N\ge k$ each of them is supported in one leaf and has vanishing moments of order $<k$ there, so $W_{M,N}\perp\mathbb P_{<k}[0,1]$. For $N<k$, $W_{M,N}$ contains the global Legendre polynomial of degree $N$, so only the moments of order $<N$ vanish and locality is lost.
6. *Approximation.* $\bigcup_NV_N$ is dense in $L^2[0,1]$. For $f\in C^k[0,1]$ and $N\ge k$, $\|f-P_{V_N}f\|_2\le\|f^{(k)}\|_\infty(2k/N)^k/k!$. For $N<k$ and $f\in C^N$, $\|f-P_{V_N}f\|_2\le\|f^{(N)}\|_\infty/N!$.
7. *Fock limit.* The $\Gamma^{\rm ord}(\Phi_N)$ identify the inductive limit of $(\mathcal H_N(z),V_{M,N})$ with
$$\mathcal H(z)=\bigoplus_{p\ge0}\Lambda^pL^2[0,1]\otimes\mathrm{Hom}(z,B^{\otimes p})\cong\bigoplus_{p\ge0}L^2(\Delta_p)\otimes\mathrm{Hom}(z,B^{\otimes p}),$$
$\Delta_p=\{x_1<\dots<x_p\}\subset[0,1]^p$, and the $\alpha$ define a unital representation of $\varinjlim(\mathcal A_N,\alpha)$ on it. At finite $N$ the sum stops at $p=N$.

### Proofs

**(1)** Lemma B, which holds for $Y$ by K11, gives $\widehat R_N=\Gamma^{\rm ord}(R_N\oplus1)$, since $D_N$ is a slot interval. Inserting $i$ at $\sigma_N$ sends $\iota_J$ to $\iota_{\iota_N(J)}$, and $\Lambda^p\iota_N\,e_J=e_{\iota_N(J)}$ with no sign because $\iota_N$ preserves order. So $V_{N+1,N}=\Gamma^{\rm ord}(G_{N+1,N})$. Functoriality of $\Lambda^p$ gives $V_{M,N}=\Gamma^{\rm ord}(G_{M,M-1}\cdots G_{N+1,N})$. Next, $\Phi_{N+1}G_{N+1,N}=\Phi_N$: for $i+1<k$ the old basis vectors keep their values on the relabelled slots, and for $i+1=k$ this is the definition of $Q_P$. Iterating, $\Phi_MG=\Phi_N$ for the composite $G$, and applying $\Phi_M^*$ gives $G=\Phi_M^*\Phi_N$.

**(2)** Both composites are defined along one chain of single steps, so the composition laws hold by associativity. No other schedule and no rebracketing is compared. Each $\alpha_{N+1,N}$ is conjugation of $T\otimes1_Y$ by a unitary of $\mathcal C$, hence a unital injective $*$-homomorphism, and so are composites.

**(3)** Centrality on the object $R=Y^{\otimes|R|}$ gives $(1_L\otimes e_R)(1_L\otimes i\otimes1_R)=1_{Y^{\otimes N}}\otimes i$. Hence
$$\alpha_{N+1,N}(T)V_{N+1,N}=\widehat R_N(1_L\otimes e_R)^*(T\otimes1)(1\otimes i)=\widehat R_N(1_L\otimes e_R)^*(1\otimes i)T=V_{N+1,N}T,$$
and the relation composes along the chain.

**(4)** *One step.* Let $T=1\otimes T_A\otimes1$ with $A$ a slot interval and drop $\widehat R_N$ for the moment. Write $\beta(T)=(1_L\otimes e_R)^*(T\otimes1_Y)(1_L\otimes e_R)$.

- If $A\subset L$, interchange gives $\beta(T)=T_A$ padded, with the new slot outside $A$.
- If $A\subset R$, naturality of $e$ in $R$ applied to $T_A$ gives the same.
- Otherwise $A$ contains $\sigma_N-1$ and $\sigma_N$ in old numbering. Split $R=A_RR'$. Then $e_R=(1_{A_R}\otimes e_{R'})(e_{A_R}\otimes1_{R'})$, and $1\otimes e_{R'}$ commutes with $T\otimes1$ by interchange. So $\beta(T)$ is padded from $A\cup\{\sigma_N\}$.

Conjugation by $\widehat R_N$ adds $D_N$ when $D_N$ meets the support and changes nothing otherwise. This is the one-detail case of the shuffle $\beta_Z$ of lift.md Lemma C, carried at most past a block.

*Induction.* Let $T$ be padded from $S_N(H)$ and let $P$ be the leaf split at this step. If $P\in H$, its block and $\sigma_N$ lie in $S_{N+1}(H)$, because the new slot is inserted *immediately after* the block of $P$, which lies inside $S_N(H)$. If $P$ lies left of $H$, the support moves right by one slot and stays $S_{N+1}(H)$. If $P$ lies right of $H$, nothing changes. In each case the support is $S_{N+1}(H)$, which is again the contiguous slot set of the descendants of $H$, because leaves are listed in spatial order and descendants of consecutive leaves are consecutive. The intermediate leaf is covered, since its $k+i$ slots form one block and its later details are inserted inside its own run.

*Counts.* The descendants of $H$ tile its hull, so the physical hull never grows. By (1), every level-$M$ leaf has length $\ge k/(2M)$, so there are at most $2M|H|/k$ of them. Each has $k$ slots except one with at most $2k-1$, which gives $|S_M(H)|\le2M|H|+k$. For $M<k$ there is one leaf with $M$ slots and the bound is trivial. For one level-$N$ leaf (1) gives $|H|\le2k/N$. If $T$ is padded from slots meeting a physical interval $I$, $H$ exceeds $I$ by at most one leaf, of length $\le\min(1,2k/N)$, at each end.

**(5)** By construction $V_{N+1}=V_N\oplus\mathbb C\,d$, with $d$ the vector placed on $\sigma_N$. This holds also at final steps, since $Q_P$ only changes the basis. So $W_{M,N}$ is the orthogonal sum of these lines. For $N\ge k$, $d=d^P_{i+1}$ is supported on $P$ and orthogonal to $\mathbb P_{<k}(P)$ by the choice of $d_j$, and $\mathbb P_{<k}[0,1]\subset V_k\subset V_N$. For $N<k$, $d=s^{[0,1]}_{N+1}$, the Legendre polynomial of degree $N$, which is orthogonal to $\mathbb P_{<N}$ and has $\int d\,x^N\ne0$.

**(6)** For $N\ge k$, $V_N$ contains every function that is polynomial of degree $<k$ on each leaf, $P$ counted unsplit. On a leaf $\ell$ with left end $a$ the Taylor polynomial of degree $<k$ has remainder $\le\|f^{(k)}\|_\infty|\ell|^k/k!$, and $|[0,1]|=1$ turns the sup bound into an $L^2$ bound. Use (1). Density follows because $k\ge1$ gives piecewise constants on leaves of length $\le2k/N\to0$, and these approximate continuous functions uniformly. The case $N<k$ is the Taylor bound on $[0,1]$.

**(7)** As in lift.md W7 (c). The $\Lambda^p\Phi_N$ are isometries with $\Lambda^p\Phi_{N+1}\Lambda^pG_{N+1,N}=\Lambda^p\Phi_N$, and $\bigcup_N\Lambda^pV_N$ contains every wedge of vectors in the dense union, so it is dense in $\Lambda^pL^2$. The multiplicity spaces $\mathrm{Hom}(z,B^{\otimes p})$ are finite-dimensional and fixed, so the limit is the closed sum of the sectorwise limits. Antisymmetric functions correspond to $L^2(\Delta_p)$ by restriction, times $\sqrt{p!}$. For the algebra, set $\rho(T)\Gamma^{\rm ord}(\Phi_M)v=\Gamma^{\rm ord}(\Phi_M)\alpha_{M,N}(T)v$ for $T\in\mathcal A_N$, $M\ge N$. This is well defined, because the levels form a chain and (1), (3) give consistency between $M$ and $M'\ge M$. It is a bounded $*$-representation on a dense subspace and extends. $\square$

## 3. Worked example: $k=2$, $N=3\to M=5$

$k=2$, with the Alpert-type choice $d_1=6x-1$ on $[0,\tfrac12)$ and $6x-5$ on $[\tfrac12,1]$, which also kills $x^2$, and $d_2=\sqrt3(4x-1)$ on $[0,\tfrac12)$ and $\sqrt3(3-4x)$ on $[\tfrac12,1]$.

- $N=3$: slots $(s_1,s_2,d_1)=(1,\sqrt3(2x-1),d_1)$. The root is partially split with $i=1$.
- $N=4$: insert $d_2$, then rotate. Slots $(l_0,l_1,r_0,r_1)$ with $l_0=\sqrt2$, $l_1=\sqrt6(4x-1)$ on $[0,\tfrac12)$ and $r_0=\sqrt2$, $r_1=\sqrt6(4x-3)$ on $[\tfrac12,1]$.
- $N=5$: split $[0,\tfrac12]$ first and insert its first detail after $l_1$. Slots $(l_0,l_1,d^{L}_1,r_0,r_1)$.

$$Q=\begin{pmatrix}\tfrac{\sqrt2}2&-\tfrac{\sqrt6}4&\tfrac{\sqrt2}4&0\\0&\tfrac{\sqrt2}4&\tfrac{\sqrt6}4&\tfrac{\sqrt2}2\\\tfrac{\sqrt2}2&\tfrac{\sqrt6}4&-\tfrac{\sqrt2}4&0\\0&\tfrac{\sqrt2}4&\tfrac{\sqrt6}4&-\tfrac{\sqrt2}2\end{pmatrix},\qquad
G_{5,3}=\begin{pmatrix}\tfrac{\sqrt2}2&-\tfrac{\sqrt6}4&\tfrac{\sqrt2}4\\0&\tfrac{\sqrt2}4&\tfrac{\sqrt6}4\\0&0&0\\\tfrac{\sqrt2}2&\tfrac{\sqrt6}4&-\tfrac{\sqrt2}4\\0&\tfrac{\sqrt2}4&\tfrac{\sqrt6}4\end{pmatrix}.$$
$G_{5,3}=G_{5,4}G_{4,3}$ is a $5\times3$ isometry. Row $3$ vanishes because slot $3$ is the vacant $d^L_1$. The three columns are the first three columns of $Q$ with a zero row inserted. Two particles on slots $\{1,2\}$ go to $\{1,2\},\{1,4\},\{1,5\},\{2,4\},\{4,5\}$ with minors $\tfrac14,\tfrac{\sqrt3}2,\tfrac14,-\tfrac14,\tfrac14$, whose squares sum to $1$. Labels in $\mathrm{Hom}(z,B^{\otimes2})$ ride along unchanged. For $\alpha_{5,3}$, the step $4\to5$ inserts slot $3$, which crosses $R=Y^{\otimes2}$ (slots $r_0,r_1$) by $e_{Y\otimes Y}$ and is not rotated. An observable padded from the right leaf, slots $\{3,4\}$ at level $4$, is carried to slots $\{4,5\}$ at level $5$ unchanged, by naturality. One padded from $\{1,2\}$ at level $4$ goes to an operator on $\{1,2,3\}$.

## 4. Limitations and open points

- **Not a uniform grid.** The slots are $k$ coefficient sites per leaf, ordered by degree within a leaf, and leaves have two lengths at intermediate $N$. Slot $j$ is not the point $j/M$, and the order of labels inside one leaf is a convention, not a spatial order. Equally spaced sample sites with all sizes nested are not constructed here.
- **One schedule.** Composition is exact on the fixed breadth-first, left-to-right schedule. Other orders of details, other insertion points and other dyadic trees are not compared. [fock.md](fock.md) K7 item 4 suggests that disjoint splits commute, but that is not used or claimed here.
- **Choices.** The $d_j$ and their order are a choice. Different choices change $Q_P$ and hence $\alpha$.
- **Root phase.** For $N<k$ there is a single non-local leaf and details have only $N$ vanishing moments.
- **Interval only.** $[0,1]$ with no boundary wavelets and no circle. Translation covariance fails between leaves of different lengths.
- **Not a W9–W10 comparison.** The maps here are particular isometries in the sense of [W10](anyon-bank.md). No bandwidth bound of [W9](rectangular.md) or independence of the completion is claimed.
- **No dynamics.** No hopping, Hamiltonian, vacuum state, energy estimate or comparison with [lift.md](lift.md) banks on the line.

## 5. References

- B. K. Alpert, *A class of bases in $L^2$ for the sparse representation of integral operators*, SIAM J. Math. Anal. 24 (1993) 246–262, [doi:10.1137/0524016](https://doi.org/10.1137/0524016). Context for piecewise-polynomial multiwavelets with vanishing moments. The DOI resolves to SIAM, but the page was not readable (HTTP 403), so no theorem or page is cited and nothing here relies on it. No priority is claimed.
- [lift.md](lift.md), Lemma B (block lift), Lemma C (shuffle), W7 (c) (Fock limit). [generator.md](generator.md), K11 (transfer to $Y=1\oplus B$). [fock.md](fock.md), K7 (detail insertion past the right-hand block).

## 6. Diagnostics

Scratch scripts, not committed. They are not evidence for the theorem.

- The example of §3 was computed exactly in SymPy. $Q^TQ=1$, $G_{5,3}=G_{5,4}G_{4,3}$, $G_{5,3}^TG_{5,3}=1$, and the listed $2\times2$ minors were checked.
- For $(k,M_{\max})=(1,20),(2,30),(3,40)$ a numerical build of the schedule confirmed, for all $N\le M\le M_{\max}$: orthonormality and isometry to $10^{-14}$; one-particle support of every column of $G_{M,N}$ in the descendants of its level-$N$ leaf; the leaf bound (1); the count $\le4kM/N+k$; $\min(N,k)$ vanishing moments of $V_{N+1}\ominus V_N$, exactly $N$ for $N<k$; and the Taylor bound for $\sin3x$.
- The many-body statements were not tested numerically. They rest on Lemma B and on the crossing algebra above.
- Sonnet 5.5, scratch, not committed: for $k\in\{1,2,3,5\}$ and $k\le N<400$ the leaves sum to $1$, there are $m$ of them, and (1) holds. The interval $(1/(2m),1/m]$ of the first draft is violated at 1505 of these levels by long leaves, which is why the argument above changed. The matrix $Q$ of §3 is orthogonal to $2\times10^{-16}$.
