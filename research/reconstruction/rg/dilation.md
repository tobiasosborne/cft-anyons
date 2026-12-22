# Can an energy inequality pick a genuine dilation-fixed cylinder?

**PR131 · Proposal · 22 December 2026.** Proposals by GPT-6.3 Astra. [PR132 §§A–C](dilation-check.md#a-audit-by-step) give same-model qualifications for the marked comparison. [PR133 §1](synthesis-check.md#1-what-one-temperature-fixes) gives the proposed overlap variant. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Conclusion.** One extra **signed, averaged trial-energy inequality** at one positive inverse temperature gives a genuine simultaneous fixed limit with integer multiplicities on both axes. Test the original interaction at the larger size in trials transported from a smaller size. The trials may arise from a proposed blocking circuit. They need no compatibility with one another. Only doubling and tripling are used. A sparse square of such sizes suffices. Section 4 gives a version requiring very few leading entries of a positive compressed row. Section 5 treats the actual maps and marks. Section 6 extends the marked comparison between the sampled scales. Section 7 proves a separate result without the trial inequality. The field embeddings of the quantum dimensions specify central labels with infinitely many surviving levels on every limit, and identify exactly when they already generate the centre.

I cannot derive the signed estimate from turn positivity. Existence of a passing density from an arbitrary input and exclusion of recurrent scale cycles from the spectral premises alone remain open. No unregistered theorem about a tensor iteration is used in the proof for the original Hamiltonian. For the optional transfer application I give the operator estimate required of the proposed rows explicitly.

## 1. Auditing the two spectral representations

**Inputs.** Use [PR10 T-A, T-B, T-C](../pressure.md) on all sufficiently large even numbers of whole cells. In particular use a nontrivial unitary fusion category, $\mathcal D=\dim\mathcal C>1$, symmetrically self-dual $u$, $Y=u u$ generating and containing the unit, fixed Hermitian heat bonds $A,B$ with turn (R), and the same seam, common subtraction and times in all punctures. Write
$$
 \begin{split}
 K_n&=\bigoplus_z\operatorname{Hom}(Fz,Y^n),&
 L_n&=\textstyle\sum_j(A_j+B_j),&
 D_n&=n(\Lambda_n1-L_n),\\
 Z_n(b)&=\operatorname{Tr}_{K_n}e^{-bD_n},&
 Z_{z,n}(b)&=\operatorname{Tr}_{K_{z,n}}e^{-bD_n},&
 W_n(b)&=\textstyle\sum_z d_z Z_{z,n}(b),\\
 w_n&=\Lambda_n-n f,& a_n&=n w_n,& |a_n|&\le K .
 \end{split}
$$
Here $\Lambda_n=\max\operatorname{spec} L_{1,n}$, $d_z=\dim Fz$, and $f,K$ are from T-B (3). Use ordinary Hilbert-space multiplicity in $Z_n$, with no factor $d_z$. Assume

* (H) $\sup_{n\ {\rm large}} Z_{1,n}(b_*)<\infty$ at one fixed $b_*>0$.
* (G) a simple joint zero and all other eigenvalues of $D_n$ at least $g>0$ uniformly at large sizes.

By T-A the zero is in the unit label. The first strict test of PR10 (4) suffices for (H),(G). The second test is absent.

For $T>0$ write $F_z(n,T)=\operatorname{Tr}e^{T L_{z,n}}$ and $G(n,T)=\mathsf C F(n,T)$ for the PR10 torus turn. In particular
$$
 G_1(n,T)=\mathcal D^{-1}e^{T\Lambda_n}W_n(T/n).
$$
For real $N\to\infty$ form
$$
 \begin{split}
 \mathcal F_{z,N}(x,t)&=e^{-f n Nt}F_z(n,Nt),&
 \mathcal G_{w,N}(x,t)&=e^{-f n Nt}G_w(n,Nt),\\
 \alpha_N(x)&=N w_n,&\nu_N(t)&=N u(Nt),\qquad
 u(T)=\lim_{n\to\infty}\frac1n\log G_1(n,T)-f T .
 \end{split}                                                     \tag{1}
$$
Here $x=n/N$ on the even mesh and $t>0$. Interpolate the first three functions linearly in $x$.

**Output DIL1.** There are constants $c,C,T_0>0$ with
$$
 \begin{split}
  &\log W_n(b)\le C/b\quad (0<b\le1),\qquad
  \log Z_{1,n}(b)\ge c/b-Kb-\log\mathcal D \quad (bn\ge T_0),\\
  & c\le a_n\le K,\qquad c\le T u(T)\le C\quad (T\ge T_0)
 \end{split}                                                     \tag{2}
$$
on the late even schedule. Every sequence of $N$ tending to infinity has a locally uniform extraction of (1). Limits have $\mathcal G=\mathsf C\mathcal F$ and
$$
 \mathcal F_z(x,t)=\sum_i e^{-t E_{i,z}(x)},\qquad
 \mathcal G_w(x,t)=\sum_i e^{-x \widehat E_{i,w}(t)}.                \tag{3}
$$
Each list has integer multiplicities, is bounded below with finite counts below each finite energy, and can be empty in an individual nonunit label. Both unit lists are infinite, with minima $-\alpha(x),-\nu(t)$, respectively. The former is a simple joint minimum with gap at least $g/x$. For each fixed $b>0$, $\log Z_n(b)$ has consecutive even differences $O_b(1/n)$.

This is the part of [scale.md S1](scale.md) and [scale-check.md §F](scale-check.md) needed here. I checked it directly from the registered inputs. The following argument includes the points about spatial multiplicities and limiting orders. The checked SHA-256 of scale-check.md is 446d70bab41307e3be5633f08bf4097a7e1716224bc503a737db46570b851b42.

**⟨1⟩1.** The heat upper bound in (2) holds. At each fixed $T$, all sufficiently large even powers of one list $r_{i,w}(T)\ge0$ sum to $G_w(n,T)$ in each label, with the size threshold independent of $T$.

**Proof.** T-A gives $W_n\le \mathcal D^2 Z_{1,n}$ using $\sum d_z^2=\mathcal D^2$ as in [PR59 §3](../order-quantization.md). T-C step 2 requires only the weighted heat upper bound at $b_*$, T-A and T-B. For the lists use T-A at a fixed controlling even $n_0$. The finite mesh absolute eigenvalues in descending order padded by zeros are bounded by $C_T i^{-1/n_0}$ since their $n_0$th sums converge. Extract coordinates and use the summable bound at each even $n>n_0$. The matrices are independent of $n$ before the mesh limit. No spatial eigenbasis common to different $T$ is needed.

**⟨1⟩2.** The limit defining $u$ exists, is nonnegative, nonincreasing and convex. One has
$$
 u(T)=\log r_{1,1}(T)-fT,\quad u(T)\le C/T,\quad
 W_n(b)\ge\mathcal D e^{n u(bn)-ba_n}.
                                                               \tag{4}
$$
The numbers $a_n$ are eventually bounded below by a positive constant, and some joint energy belongs to $[g,B]$ for fixed $B<\infty$ at every late size.

> **⟨2⟩1.** Formula (4) holds.
>
> **Proof.** The $n$th root of the unit sum tends to its largest entry by bounding the other powers with one fixed summable power times the remaining power of that entry. It is positive by the weighted trace identity. The expression for $u$ equals $\lim_n n^{-1}\log W_n(T/n)$ by T-B, giving the three shape properties since the terms are nonnegative, decreasing in the weak sense and convex by the weighted exponential sum. Apply step 1 and retain the largest entry, respectively.
>
> **⟨2⟩QED.** The two remaining assertions follow.
>
> **Proof.** At $b\ge1$ use $W_n(b)\le1+W_n(1)e^{-(b-1)g}$ and fix $b$ large enough to give a bound $\sqrt{\mathcal D}$. Apply (4). At a small fixed $b>0$, (4) instead gives $W_n(b)\ge\mathcal D e^{-bK}>1$. Remove the tail above $B$ at cost $e^{-bB/2}W_n(b/2)$ and use (G).

**⟨1⟩3.** One has $\liminf_{T\to\infty}T u(T)>0$.

> **⟨2⟩1.** If the conclusion fails, choose $T_j\to\infty$ with $T_j u(T_j)\to0$ and $m_j$ nearest to $T_j$ in $4\mathbb N$. Put
> $$
> X_{i,j}(s)=\big(e^{-fsT_j}r_{i,1}(sT_j)\big)^{m_j},\qquad
> H_{j,l}(s)=\sum_i X_{i,j}(s)^l
>   =\mathcal D^{-1}e^{b a_{lm_j}}W_{lm_j}(b),\qquad b=\frac{sT_j}{lm_j}.
> $$
> For $s\in[1,2]$ the half-power sum is bounded, $X_{1,j}(s)\to1$ uniformly, and $\limsup_j\sup_s H_{j,l}(s)\le C_0$ with the same $C_0$ for every fixed positive integer $l$.
>
> **Proof.** Steps 1–2 bound the half and first sums on compact aspects. The half circumference is even. The largest entry lies in $[1,\exp(m_j u(T_j))]$ by (4). Bound higher sums by the first times its $(l-1)$st power, taking $j$ first at fixed $l$.
>
> **⟨2⟩2.** Along a further extraction there are three consecutive points $s_-,s_0,s_+$ of a fixed equally spaced grid with
> $$
> \lim_j H_{j,l}(s_\nu)=h+O(e^{-\delta l}) \qquad (\nu=-,0,+)
> $$
> for one positive integer $h$ and $\delta>0$.
>
> **Proof.** Choose more than $2\lceil C_0\rceil$ grid points. Extract the ordered coordinates simultaneously. The half-power bound gives $O(i^{-2})$ domination, retaining the first and all higher sums. The number of unit entries lies in $[1,C_0]$ and the remaining sum decays exponentially in $l$ by the next entry. This integer is nonincreasing across the grid since for $s<t$ one has $H_{j,l}(t)\le e^{3K/l}H_{j,l}(s)$ eventually by the physical formula. Send $j$ and then $l$ to infinity. A constant run of length at least three follows.
>
> **⟨2⟩3.** The lower limit in $j$ of $H_{j,l}(s_-)H_{j,l}(s_+)-H_{j,l}(s_0)^2$ is at least $c_0/l^2$ for every fixed $l\ge1$.
>
> **Proof.** In the physical sums set $b$ at the middle point and let $d$ be the step in $b$, at least the fixed grid spacing divided by $2l$ for large $j$. For any pair of energies $e,e'$ the two orders give the factor $2(\cosh(d(e-e'))-1)$ times their positive weights and $e^{-b(e+e')}$. Keep the zero and the bounded positive energy of step 2. Use $b\le3$ and $2(\cosh y-1)\ge y^2$. The overall scalar is $\mathcal D^{-2} e^{2ba_{lm_j}}$ since the three aspects are equally spaced.
>
> **⟨2⟩QED.** The hypothesised failure is impossible.
>
> **Proof.** This contradicts ⟨2⟩2 as $l\to\infty$. The positive lower bound and (4) with step 1 imply the lower unit heat bound in (2).

**⟨1⟩4.** The four arrays in (1) are uniformly bounded and Lipschitz on each compact subrectangle inside the open quadrant at large $N$.

**Proof.** On the mesh $\mathcal F_{z,N}=e^{t\alpha_N(x)}Z_{z,n}(t/x)$. Use (2), T-B and the fixed matrix $\mathsf C$. A $t$ derivative is bounded by the same estimates at half the least positive aspect since $y e^{-a y}$ is bounded on $y\ge0$ for any $a>0$. Each $\mathcal G_{w,N}$ is convex in $x$ by step 1, including the bulk exponential in each power before interpolation. The log convexity of $G_1(n,T)$ in even $n$ follows by Cauchy–Schwarz. Dividing its logarithm by $T$ and letting $T\to\infty$ at fixed sizes gives convexity of $\Lambda_n$, hence of $\alpha_N$. Use step 2 for $\nu_N$. Convex functions bounded on a slightly larger rectangle have uniformly bounded interior secant slopes. Apply $\mathsf C^{-1}$ for the $x$ bound on the physical traces. For $\log Z_n(b)$ take $N=n$ on the segment from $(1,b)$ to $(1+2/n,b(1+2/n))$, remove the corresponding $\alpha_N$ factors, sum labels and use $Z_n(b)\ge1$.

**⟨1⟩5.** The compact extraction and lists in (3) exist.

> **⟨2⟩1.** A diagonal extraction on countable dense sets gives locally uniform convergence by step 4, with $\mathcal G=\mathsf C\mathcal F$.
>
> **Proof.** Use finite nets of exhausting compact rectangles to obtain the uniform Cauchy property. Interpolation commutes with the finite matrix.
>
> **⟨2⟩2.** For fixed $x$, take the even $n$ nearest $Nx$. The ordered physical energies $(N/n)D_{z,n}-\alpha_N(n/N)$ give the claimed lists after a further coordinate extraction.
>
> **Proof.** Pad by $+\infty$. They are bounded below uniformly. At every fixed $t>0$ the half-time bound gives an ordered $O_t(i^{-2})$ majorant for the heat at $t$. Use step 4 to replace the mesh point by $x$. The unit minimum and gap pass directly.
>
> **⟨2⟩QED.** At fixed $t$ the spatial energies are the coordinate limits of $-N\log(e^{-fNt}r_{i,w}(Nt))$, with the same padding.
>
> **Proof.** The sums at mesh exponents tending to one bound energies below. For any fixed $x>0$, take the even mesh exponents $n/N\to x$ and $l/N\to x/3$. The sum at $l/N$ is bounded, so the entries at $n/N$ are $O_x(i^{-2})$ by ordering and $n/l\ge2$ eventually. Use steps 1 and 4 and the largest root in (4). These per-argument extractions leave the limiting functions fixed. Finiteness of traces gives all finite counts.

**⟨1⟩QED.** The unit lists are infinite and the stated assertions hold.

**Proof.** Let $t\downarrow0$ at fixed $x$ using (2) after the extraction. For the spatial unit use $\mathcal G_1\ge\mathcal D^{-1} e^{t\alpha(x)}$ with $\alpha(x)\ge c/x$ and let $x\downarrow0$. A finite list could not have either divergence. Combine steps 1–5.

**Audit of the optional count test.** [Scale-check §G](scale-check.md) is consistent at the original spectral level. This is separate from imposing (H),(G). The check of transferring counts to a proposed row is conditional on its operator estimate as in §4 below.

**Inputs.** Retain PR10 (R), T-A and T-B on the full large even schedule. Omit (H),(G). Set $l=n-2$, $\theta=2/n$, $q=n/l$ and $L_n^\circ=n l(q\Lambda_l-\Lambda_n)/(n-l)$.

**Output DIL1a.** One has $0\le L_n^\circ\le4K+o(1)$. A uniform finite count through $L_n^\circ+\epsilon$ for one $\epsilon>0$ is equivalent to (H). A uniform finite count through any one fixed cutoff $>4K$ is also equivalent.

**⟨1⟩1.** The bound on $L_n^\circ$ holds.

**Proof.** The convexity proof in DIL1 step 4 for $w_n$ requires no heat assumption. Since $w_n\to0$, it is nonincreasing and nonnegative. Taking $u$ nearest even to $l/2$ gives $0\le L_n^\circ/n=w_l+l(w_l-w_n)/(n-l)\le l K/[u(l-u)]$ by secants.

**⟨1⟩2.** If ordinary counts through $E_n\in[L_n^\circ+\epsilon,E_*]$ are at most $M$, then
$$
 W_n(b)\le M'(1-e^{-b\theta E_n})+e^{-b\theta\epsilon}W_l(b)^q,\qquad M'=M\max_z d_z .
$$

**Proof.** Use T-C step 2, substep 2 at $T=b l$ to get $W_n(b(1-\theta))\le\mathcal D^{1-q}e^{b\theta L_n^\circ}W_l(b)^q$. Subtract $e^{-b\theta E_n}W_n(b(1-\theta))$ from $W_n(b)$. Each difference is nonpositive above $E_n$, and below that threshold it is bounded by the first factor of the count estimate times the weight.

**⟨1⟩QED.** Both equivalences hold.

**Proof.** Fix $B>\max(1,M'\max(1,2E_*/\epsilon))$. At $b\ge4\log B/\epsilon$ the second term for $W_l\le B$ is at most $B e^{-b\theta\epsilon/2}$ by $q-1\le2\theta$. The first term is at most $B(1-e^{-b\theta\epsilon/2})$ by concavity of $1-e^{-y}$. Increase $b$ until the bound holds at one sufficiently large starting size by the finite ground count, then induct. Conversely a fixed-aspect heat bound controls counts on each bounded energy range by step 1 of DIL1. Step 1 here gives the fixed-cutoff version.


## 2. A signed trial-energy estimate on the actual rings

**Inputs.** Use DIL1. Choose one fixed $b>0$, any positive weights $\gamma_2,\gamma_3$ summing to one, and any fixed even schedule divisor $d\ge2$. Only the measurements below may be restricted to multiples of $d$. For each measured edge $n\to qn$, $q=2,3$, choose an isometry $V_{n,q}:K_n\to K_{qn}$. The maps may depend on the sampling window. Unit padding gives the dimension inequality even label by label. The theorem on traces allows maps mixing labels. For a statement about transport of given labels the maps must preserve them. Put
$$
 \rho_n=e^{-bD_n}/Z_n(b),\qquad
 \Delta_{n,q}=\operatorname{Tr}\rho_n(V_{n,q}^*D_{qn}V_{n,q}-D_n).
                                                               \tag{5}
$$
In particular this is a linear test of the **larger generator** in a specified state. It uses no independently fitted scalar on the new ring.

Use either of the following sequences of probability measures $\mu_j$ on sizes. Take only sizes beyond a fixed threshold for DIL1.

1. Give $d\mid n$ in $[A_j,B_j]$ weights proportional to $1/n$, where $\log(B_j/A_j)\to\infty$. One may keep $A_j$ fixed.
2. Give the $L_j^2$ points $n=r_j 2^a3^k$ for $0\le a,k<L_j$ equal weight, where $d\mid r_j$ and $L_j\to\infty$. One may keep $r_j$ fixed.

Use the actual outgoing edges even for right or upper boundary points. Assume the single inequality
$$
 \boxed{\displaystyle
 \liminf_j\sum_n\mu_j(n)\sum_{q=2,3}\gamma_q\,\Delta_{n,q}\ \le\ 0 .}
                                                               \tag{6}
$$
A bound by a sum of telescoping terms and errors vanishing in this average would suffice. The left side is always nonnegative in the limit inferior. No individual step is required to improve its energy. The signed inequality is the new analytic hypothesis.

**Output DIL2.** On some sequence of even $N_i\to\infty$ the actual arrays (1) tend locally uniformly to a simultaneous dilation-fixed quadruple. In particular for every $\lambda>0$,
$$
 \mathcal F_z(\lambda x,\lambda t)=\mathcal F_z(x,t),\quad
 \mathcal G_w(\lambda x,\lambda t)=\mathcal G_w(x,t),\quad
 \alpha(x)=a/x,\quad \nu(t)=c'/t,\qquad a,c'>0.                    \tag{7}
$$
Equivalently, for some lists of constants $e_{i,z},\widehat e_{i,w}\ge0$ one has
$$
 \mathcal F_z(x,t)=e^{a t/x}\sum_i e^{-(t/x)e_{i,z}},\qquad
 \mathcal G_w(x,t)=e^{c'x/t}\sum_i e^{-(x/t)\widehat e_{i,w}}.
                                                               \tag{8}
$$
The integer multiplicities, unit infinitudes and physical simple gap in DIL1 hold. A list can be empty in a physical nonunit label. The argument leaves possible degeneracy of the spatial joint minimum open.

There is also a statement about the **specified maps**. For every $s\in\Gamma=\{2^a3^k:a,k\in\mathbb Z\}$, $n=sN_i$ is eventually a measured size and, for $q=2,3$,
$$
 {\rm Ent}(V_{n,q}\rho_n V_{n,q}^*\mid \rho_{qn})\longrightarrow0 .
                                                               \tag{9}
$$
Here $\operatorname{Ent}(P\mid Q)=\operatorname{Tr}P(\log P-\log Q)$ with the first term restricted to its positive support. The convergence holds for any fixed finite subdiagram at once. There is no assertion of a coherent choice around a commuting square.

**⟨1⟩1.** On a single edge let $P=V\rho_nV^*$ and $Q=\rho_{qn}$. Then
$$
 b\Delta_{n,q}+\log Z_{qn}(b)-\log Z_n(b)
   ={\rm Ent}(P\mid Q)\ \ge\ \|\sqrt P-\sqrt Q\|_2^2\ \ge\ 0.      \tag{10}
$$

**Proof.** The nonzero part of $P$ has the eigenvalues of $\rho_n$, giving the identity including its sign. For eigenvalues $p_i,r_k$ of $P,Q$ and squared basis overlaps $u_{ik}$, expand the relative entropy as $\sum_{i,k}u_{ik}[p_i\log(p_i/r_k)-p_i+r_k]$. Both lists include the full larger space, $r_k>0$, and $0\log0=0$. Each bracket is at least $(\sqrt{p_i}-\sqrt{r_k})^2$ by $y\log y-y+1\ge0$ at $y=\sqrt{p_i/r_k}$. The weighted sum of these squares is the stated Hilbert–Schmidt quantity.

**⟨1⟩2.** For either choice of $\mu_j$,
$$
 \sum_n\mu_j(n)(\log Z_{qn}(b)-\log Z_n(b))\to0\qquad(q=2,3).        \tag{11}
$$

> **⟨2⟩1.** The variable $h_n=\log Z_n(b)$ is bounded uniformly with $|h_{n+d}-h_n|\le C_d/n$.
>
> **Proof.** Use DIL1 and sum consecutive even differences. Its heat bounds at $b>1$ follow from those at one.
>
> **⟨2⟩2.** Under logarithmic weights the unnormalised difference of sums in (11) is $O_d(1)$.
>
> **Proof.** Write $m=qn$. Each term $h_{qn}/n$ is $q h_m/m$. Replace this by $\sum_{a=0}^{q-1}h_{m+ad}/(m+ad)$ with $O_d(m^{-2})$ error by ⟨2⟩1, summable uniformly in both endpoints. These blocks tile the multiples of $d$ between the rescaled endpoints up to $O_d(1)$ extra or missing terms. Changing the endpoints from $q A_j,q B_j$ to $A_j,B_j$ costs at most a constant by boundedness and the harmonic sum over each fixed ratio. The normalising sum is $d^{-1}\log(B_j/A_j)+O_d(1)$ by integral comparison.
>
> **⟨2⟩QED.** Both sampling rules give (11).
>
> **Proof.** For square sampling only two boundary lines of bounded terms remain for each shift. Division by $L_j^2$ gives $O(1/L_j)$. Use ⟨2⟩2 in the first case.

**⟨1⟩3.** A sequence $N_i$ can be chosen to satisfy (9).

> **⟨2⟩1.** Along a subsequence of windows the mean of the sum of the two relative entropies tends to zero.
>
> **Proof.** Apply (10), (11), (6), and positivity of both weights. This also proves the claimed sign of the limit inferior.
>
> **⟨2⟩2.** For fixed integer $h>0$, almost every sampled $m$ in these windows has every base point $m2^a3^k$, $0\le a,k\le2h$, in the sample with both relative entropies at most $1/h$. Here “almost every” means a probability tending to one.
>
> **Proof.** The bad fraction at the base tends to zero by ⟨2⟩1 and the elementary bound for a nonnegative variable above $1/h$. On a square a fixed positive shift of both indices costs at most $O_h(1/L_j)$ at the boundary, and the remaining bad fraction is bounded by the original one. On logarithmic windows the upper boundary cost for multiplication by $Q_0=2^a3^k$ tends to zero by the harmonic sum estimate. For interior points the weight of $m$ is $Q_0$ times that of $Q_0m$ and the map is injective into sampled multiples. Sum over finitely many shifts.
>
> **⟨2⟩QED.** Recentring gives (9).
>
> **Proof.** Take a sufficiently late window for each $h\to\infty$, choose such an $m$, and put $N_h=m2^h3^h$. Then (9) holds simultaneously at every fixed $s\in\Gamma$. Pass to a DIL1 extraction without changing this fact.


**⟨1⟩4.** For each $y>0$ the ordinary joint sum
$$
 Z(x,y)=\sum_z e^{-xy\alpha(x)}\mathcal F_z(x,xy)
$$
is independent of $x$.

> **⟨2⟩1.** At every edge of (9), $\|\rho_{qn}-V\rho_nV^*\|_1\to0$ and $|Z_{qn}(b)-Z_n(b)|\to0$.
>
> **Proof.** The trace difference is at most $2\|\sqrt P-\sqrt Q\|_2$ by factoring the difference of the squares into two terms and using Hilbert–Schmidt Cauchy–Schwarz. The operator norms of these states are $1/Z_n(b)$ and $1/Z_{qn}(b)$ by the actual zero on each ring. They differ by at most the trace distance and are bounded away from zero by (H). Thus the absolute partition sums agree asymptotically.
>
> **⟨2⟩2.** At each such edge and every $y>0$ the unnormalised heats satisfy
> $$
> \|e^{-yD_{qn}}-V e^{-yD_n}V^*\|_1\to0 .
>                                                               \tag{12}
> $$
> **Proof.** At $b$ use ⟨2⟩1. Put $X=e^{-bD_{qn}},Y=V e^{-bD_n}V^*$. For $p=y/b$, continuous powers $X^{p/2},Y^{p/2}$ differ by $o(1)$ in operator norm by polynomial approximation on $[0,1]$. Their trace norms are bounded at $y/2$ by (H) and DIL1. Factor the difference of the squares again. Zero extension is compatible with every positive power.
>
> **⟨2⟩3.** $Z(s,y)=Z(qs,y)$ for $s\in\Gamma$, $q=2,3$.
>
> **Proof.** At $n=sN_i$ the expression with $\mathcal F_N,\alpha_N$ is exactly $Z_n(y)$. Use (12) and local convergence at both sites.
>
> **⟨2⟩QED.** The joint partition function is constant in circumference.
>
> **Proof.** The graph with vertices $\Gamma$ and these undirected edges is connected. It is dense in positive reals since $\log 2/\log 3$ is irrational by unique factorisation, and integer combinations of the two logarithms have arbitrarily small nonzero magnitudes by pigeonholing fractional parts. Multiples of each such combination give arbitrarily fine nets in bounded intervals. Use continuity from DIL1.

**⟨1⟩5.** Each summand $Z_z(x,y)=e^{-xy\alpha(x)}\mathcal F_z(x,xy)$ is also independent of $x$.

**Proof.** At each $x$ the joint list of energies $x(E_{i,z}(x)+\alpha(x))$ in this heat is discrete and nonnegative. It is determined by the joint trace as a function of $y$ since the least differing exponent of two such lists would dominate the difference as $y\to\infty$. The remainder after removing a fixed finite prefix is bounded by the trace at $y=1$ times the exponential at its next exponent for time $y-1$. Thus step 4 gives a single joint list with fixed distinct energy values and finite multiplicities. At the first value, the multiplicity in a given label is a uniform limit in $x$ of continuous functions by the same tail estimate after multiplying by the leading exponential. It is integer-valued, hence constant on $(0,\infty)$. Subtract that term and repeat at each next value, using the common joint majorant. This argument also handles absent labels and does not assign individual eigenvectors to labels through a label-mixing $V$.

**⟨1⟩6.** The bulk correction is exactly homogeneous.

> **⟨2⟩1.** Fix $\lambda>0$ and put $d(x)=\alpha(x)-\lambda\alpha(\lambda x)$. For every fixed $t>0$,
> $$
> R_t(x)=\frac{\mathcal G_1(x,t)}{\mathcal G_1(\lambda x,\lambda t)}
>                 =e^{td(x)}\longrightarrow1\qquad (x\to\infty).
> $$
> **Proof.** Use step 5 and the first row of the turn. The common weighted factor is positive. Both terms of $d$ are $O(1/x)$.
>
> **⟨2⟩2.** Either $R_t\equiv1$ or $R_t(x)-1=r_t e^{-\kappa_t x}(1+o(1))$ with $\kappa_t>0$ and $r_t$ a nonzero rational.
>
> **Proof.** The numerator and denominator are spatial Dirichlet series (3), the latter with exponents multiplied by $\lambda$. Since their ratio tends to one, their least exponents and the associated positive integer multiplicities agree. If the two lists differ, subtract. At the least differing exponent the coefficient is a nonzero integer. The finite counts and convergence at one positive argument control the tail as in step 5. Dividing by the common leading term gives the claim.
>
> **⟨2⟩QED.** The difference $d$ vanishes for every fixed dilation.
>
> **Proof.** If $R_1$ differs from one, $R_{\sqrt2}=R_1^{\sqrt2}$ would have the same decay exponent and first coefficient $\sqrt2 r_1$, impossible by ⟨2⟩2. Hence $d=0$ identically for this arbitrary $\lambda$.

**⟨1⟩QED.** The actual limiting pair satisfies (7)–(8).

**Proof.** Step 6 gives $\alpha(x)=a/x$. Step 5 now gives both fixed traces by the linear turn. Comparing the leading spatial exponents under each dilation gives $\nu(t)=c'/t$. Positivity of $a,c'$ follows from DIL1. The other spatial minima are at least the unit one by T-A's $G_w\le d_w G_1$ and the large-$x$ limit. Use uniqueness of the discrete lists as in step 5 at $x=1$ or $t=1$ to get (8). Step 3 gives the map assertion.

**Why the last argument matters.** Recovering the state normalisation by the largest eigenvalue corrects the actual ring subtraction. The area-removed torus still has a separate finite-size scalar. The leading rational coefficients in the *turned* direction force that scalar too. Replacing the spatial lists by continuous positive measures, or by mixtures with arbitrary real multiplicities, would invalidate this particular argument.


## 3. Sparse variational trials and sharpness

**Inputs.** Use DIL1. Denote the ascending ordinary joint eigenvalue list of $D_n$ by $e_{n,i}$, $1\le i\le d(n)=\dim K_n$. Let $N_n(E)$ count all its entries through $E$ and $N_{1,n}(E)$ count the unit entries. Repeated eigenvalues count separately.

**Output DIL3.** For constants independent of $n,i$, on late even sizes,
$$
 c\log^2(i+1)-C\ \le e_{n,i}\le\ C(1+\log^2(i+1)) .               \tag{13}
$$
In particular the upper bound holds throughout the finite list, irrespective of individual label survival.

**⟨1⟩1.** There are $E_0,\delta,c_1,C_1>0$ with
$$
     e^{c_1\sqrt E}\le N_{1,n}(E)\le N_n(E)\le e^{C_1\sqrt E},
     \qquad E_0\le E\le\delta n^2 .
$$
The upper count bound holds for all $E\ge E_0$.

**Proof.** In $N_n(E)\le e^{b E}Z_n(b)$ take $b=1/\sqrt E$ and apply (2). For the lower count take $b=A/\sqrt E$, with $A$ fixed so large that $2C/A-A/2<0$ using (2). Then
$$
 N_{1,n}(E)\ge Z_{1,n}(b)-e^{-b E/2}Z_n(b/2)
  \ge \mathcal D^{-1}e^{c\sqrt E/A-KA/\sqrt E}
           -e^{(2C/A-A/2)\sqrt E}.
$$
Choose $E_0$ large enough and $\delta$ small enough to have $b\le1$ and $bn\ge T_0$ in the stated range.

**⟨1⟩QED.** The ordered energy bounds (13) follow.

**Proof.** The count bound above gives the lower energy bound after adjusting constants at bounded $E$. Use $E=\max(E_0,(\log(i+1)/c_1)^2)$ for the upper energy bound when it is at most $\delta n^2$. Otherwise $\|D_n\|\le2n^2(\|A\|+\|B\|)$ gives the same order. Distinguish the scalar $A$ in step 1 from the bond here.

### A finite list in place of a vector map

**Inputs.** Use DIL2's $b,\gamma,\mu_j$ without (6). Choose integers $k(n)\to\infty$ with $k(n)\le d(n)$ eventually. At the $i$th input level, $1\le i\le k(n)$, one may use any orthonormal family of trials $v_{n,q,i}\in K_{qn}$. Repeated copies require orthogonal trials. Write
$$
 \begin{split}
 Z_n^{[k]}&=\sum_{i\le k}e^{-b e_{n,i}},\qquad p_{n,i}^{[k]}=e^{-b e_{n,i}}/Z_n^{[k]},\\
 \Delta_{n,q}^{[k]}&=\sum_{i\le k}p_{n,i}^{[k]}
                 \left(\langle v_{n,q,i},D_{qn}v_{n,q,i}\rangle-e_{n,i}\right),\\
 \delta_{n,q}^{[k]}&=\sum_{i\le k}p_{n,i}^{[k]}(e_{qn,i}-e_{n,i}).
 \end{split}                                                     \tag{14}
$$
In edge expressions take $k=k(n)$ at both endpoints. A superscript $[\mathrm{all}]$ uses $k=d(n)$, even at the larger endpoint of that edge.

**Output DIL3a.** In (6) either $\Delta^{[k]}$ or $\delta^{[k]}$ may replace $\Delta$ to obtain (7)–(8). The latter is the minimum over the unrestricted orthonormal trials in (14) and uses **only ordered numbers**. The first gives (9) with $V\rho_nV^*$ replaced by the corresponding mixture of the stated trials, and gives (12) for any isometric extension of those trials. The second gives that map conclusion only for appropriate choices of eigenvectors, without locality. For the optimised test with *sliding* windows or bases there is an exact converse. Existence of even one genuine fixed limit in DIL1 implies (6) with $\delta^{[k]}$ on some such windows, for every fixed $b>0$. Thus the optimised form tests an obstruction, while (5) with a geometric trial is a possible way to prove a sufficient estimate locally.

**⟨1⟩1.** The minimum in (14) is as claimed.

**Proof.** For each $j\le k$ the sum of the first $j$ trial expectations is the energy of an orthogonal rank-$j$ projection traced against $D_{qn}$. Its diagonal entries in the fine energy basis are in $[0,1]$ and sum to $j$, so the minimum fills the first $j$ positions. Multiply these inequalities by $p_{n,j}^{[k]}-p_{n,j+1}^{[k]}$, with last successor zero, and add. Ordered fine eigenvectors attain every minimum.

**⟨1⟩2.** DIL2 applies to the truncated trials.

> **⟨2⟩1.** For $P^{[k]}=\sum_{i\le k}p_{n,i}^{[k]}|v_{n,q,i}\rangle\langle v_{n,q,i}|$ one has
> $$
> \operatorname{Ent}(P^{[k]}\mid\rho_{qn})
>   =b\Delta_{n,q}^{[k]}+\log Z_{qn}(b)-\log Z_n^{[k]} .
> $$
> **Proof.** Apply the eigenvalue computation of DIL2 step 1, using the given orthonormality.
>
> **⟨2⟩2.** Replacing $\log Z_n^{[k]}$ by $\log Z_n(b)$ costs $o(1)$ in the mean.
>
> **Proof.** The error is at most $\sum_{i>k}e^{-be_{n,i}}$ since $Z_n^{[k]}\ge1$. By (13) this is uniformly $o_k(1)$. Both sampling measures assign vanishing mass to every fixed finite set of sizes.
>
> **⟨2⟩QED.** The truncated trials yield (7)–(8) and the stated map conclusions.
>
> **Proof.** Use DIL2 steps 2–3 for the truncated entropy. On the good edges $n\to\infty$, extend the trial isometry to the entire coarse system, possible by unit padding. The states $P^{[k]}$ and $V\rho_nV^*$ then have trace distance at most twice the omitted coarse probability. Use DIL2 step 4, substeps 1–2 and the rest of that proof. Vanishing of the **full** relative entropy for arbitrary extensions is not asserted.

**⟨1⟩3.** The difference $\delta_{n,q}^{[k]}-\delta_{n,q}^{[\mathrm{all}]}$ tends to zero uniformly as $k\to\infty$ over all available $n,q$.

**Proof.** By (13) the absolute value of each unnormalised summand is bounded by $C_b(1+\log^2(i+1))\exp(-b c\log^2(i+1))$, a summable sequence. The denominators are at least one, and their difference is bounded as in step 2.

**⟨1⟩4.** On a fixed-limit extraction $N\to\infty$, for every $0<u<v<\infty$,
$$
 \sup_{uN\le n\le vN,\ n\ {\rm even},\ q=2,3}
                         |\delta_{n,q}^{[\mathrm{all}]}|\to0 .
$$

**Proof.** Otherwise take offending $n$ and a fixed $q$ on a subsequence with $n/N\to x\in[u,v]$. At every fixed aspect the two ordinary joint heat sums tend to the same limit by (1),(7). By (13) take coordinatewise extractions of the two ordered lists, with every fixed coordinate present by DIL3 step 1. The uniform tail in step 3 passes both traces to the limits. Uniqueness of the list in DIL2 step 5 gives equality at each fixed coordinate. Apply the same majorant to the trial sum, contradicting the choice of $n$.

**⟨1⟩QED.** The optimised test also has the asserted converse.

**Proof.** The converse follows by choosing an extraction member for each $h\to\infty$ so late that step 4 holds within $1/h$ on $[1,2\cdot 6^h]$ and step 3 is uniformly small there. Use the logarithmic window $[N,6^h N]$, or a square of side $h$ with first base the least multiple of $d$ above $N$. The sufficient implications follow from steps 1–2. The converse does not require the averages anchored at a preassigned small base to vanish.


## 4. What compressed data suffice?

**Inputs.** In addition to DIL1, suppose that at each sampled size $n$ and its outgoing neighbours a proposed positive physical row $T_n$ has a known width $\tau_n\in[\tau_-,\tau_+]$ with $0<\tau_-\le\tau_+<\infty$ in $D_n$ units, and a joint isometric placement $S_n$ into the actual ring such that
$$
      \|S_nT_nS_n^*-e^{-\tau_n D_n}\|\le\eta_n,\qquad
                   \eta_n=O(n^{-\epsilon}),\quad \epsilon>0.        \tag{15}
$$
This is an **extra premise** about a row. At the final level of [scale.md S2, (S3)](scale.md) it is the proposed $O(n^{2-P})$ operator estimate plus twice $e^{-\tau_n\Lambda}$, with $\Lambda$ the large cutoff there. [Scale-check §D (D2)](scale-check.md) proposes it directly with $\epsilon=P-2$. I use neither construction as a reviewed input. The relative errors on the leading entries below need no trace-norm assumption on a fractional power of $T_n$.

Order the positive eigenvalues $\lambda_{n,i}$ of $T_n$ downwards, with ordinary joint multiplicities, and set
$$
        \tilde e_{n,i}=\tau_n^{-1}\log(\lambda_{n,1}/\lambda_{n,i}).
                                                                  \tag{16}
$$
This top-relative choice is for computing the trial scalar. The conclusion about the original Hamiltonian uses its own unit subtraction.

**Output DIL4.** Use $k(n)=\lceil\log n\rceil$, or any diverging $k(n)$ with $\log^2(k(n)+1)=o(\log n)$. The trial scalar $\delta^{[k]}$ of (14) formed solely with (16) differs from its original value by $O(n^{-\epsilon+o(1)})$ per edge. Hence these data suffice for (6) and the genuine fixed-point conclusion (7)–(8). The same statement needs only the corresponding ordered eigenvalue error in (15) if no placements are used. Finitely many early samples may be evaluated directly.

**⟨1⟩1.** All needed entries exist eventually and their energy errors are $O(n^{-\epsilon+o(1)})$.

**Proof.** By (13) those energies at both $n$ and $qn$ are $o(\log n)$, so their original heat entries exceed $n^{-o(1)}$ in the sense that their negative logarithms divided by $\log n$ tend to zero uniformly. Min–max on the zero extension in (15) gives the claimed absolute eigenvalue comparison before taking logarithms. Relative errors are $O(n^{-\epsilon+o(1)})$ and the top has reference value one. Use the logarithm on ratios within $1/2$ of one, including division by $\tau_n\ge\tau_-$.

**⟨1⟩2.** The same order of error holds for the signed observable in (14).

**Proof.** A uniform energy error $r$ changes the normalized truncated probabilities by factors in $[e^{-2br},e^{2br}]$. The normalized mean absolute energy difference is uniformly bounded by DIL3a step 3. Perturbing the two energy entries costs at most $2r$. Apply step 1.

**⟨1⟩QED.** The compressed test suffices.

**Proof.** The errors vanish in either average since finite sets have vanishing weight. Use DIL3a. More generally, if only $\eta_n=o(1)$ is known, any slowly diverging rank with $\eta_l\exp(C\tau_+(1+\log^2(k(n)+1)))\to0$ for $l=n,2n,3n$ suffices by the same proof with $C$ from (13).

**Independently testing (H),(G).** With the operator comparison (15) available *before* these assumptions and the exact energies in DIL1a, a uniform finite count of row eigenvalues through a bounded energy cutoff with positive slack over $L_n^\circ$ tests (H) on all large even sizes as in scale-check §G. A fixed cutoff strictly above $4K$ is enough. An eventual strict separation of the second ordinary joint eigenvalue from one tests (G).

**⟨1⟩QED.** The count and gap equivalences hold.

**Proof.** For bounded original energies a fixed increase of cutoff gives a positive uniform decrease in $e^{-\tau_n E}$ by the width bounds. Thus (15) compares counts with arbitrary fixed slack in either direction by min–max. The top differs from one by $O(\eta_n)$ so the test with (16) is equivalent after reducing the slack. Use DIL1a. The same norm error for the first two ordered entries and the actual original top one prove the gap equivalence. This part requires the full late schedule. It does not transfer a bound on a sparse grid to all even rings.

**Computational scope.** The number of ordered entries queried at a size can grow arbitrarily slowly in DIL4. There is still an estimate over unboundedly many sizes. Producing the rows, their error guarantees, their original normalisations and any actual isometries can require much more than reading their leading eigenvalues. In particular (16) produces neither a local trial map nor a turned marked matrix.


## 5. What the actual maps carry

### Heat, escaped states and products

**Inputs.** Use DIL2 with the actual maps (5). Work on the selected sequence with edges at $s\in\Gamma$. Denote their source and target by $n,m=qn$, put $V=V_{n,q}$, $P_V=VV^*$, $C(X)=V^*XV$, $F=\sqrt{\rho_m}$, $B=\sqrt{\rho_n}$ and $R=\operatorname{Ent}(V\rho_nV^*\mid\rho_m)$.

**Output DIL5.** The one-step error of [A15 §§1–2](../../annulus-overlap.md) satisfies
$$
 \|C(F)-B\|_2^2+
 \operatorname{Tr}\!\left(C(F^2)-C(F)^2\right)+
 \operatorname{Tr}((1-P_V)\rho_m)
       =\|F-VBV^*\|_2^2\le R .                                    \tag{17}
$$
In ordered comparisons, after one further simultaneous extraction for all fixed edges, $V$ and $V^*$ converge in whole output norm on physical inputs to inverse unitaries intertwining the physical times. With label preservation the limit unitaries also preserve labels. Fixed products of such maps and their adjoints along paths, with bounded physical times, converge on physical inputs. These assertions also hold with truncated trials in DIL3a, using the bound in (17) for full trials only.

**⟨1⟩1.** The three nonnegative terms in (17) vanish, and every bounded-energy target band is captured by the range.

**Proof.** Apply A15.2 to the single edge and (10), (9). The three terms measure the compressed root error, its Schwarz defect and the missing Gibbs weight. In particular
$$
 \|(1-P_V)1_{[0,K]}(D_m)\|^2
   \le e^{b K} Z_m(b)\operatorname{Tr}((1-P_V)\rho_m).
$$
For truncated trials $\sqrt{V\rho_n V^*}$ differs from the truncated square root by a vanishing Hilbert–Schmidt norm. Both states are diagonal on the chosen extended trial basis, so the squared norm is bounded by the omitted-probability trace distance in DIL3a step 2. Use (10) with the truncated state.

**⟨1⟩2.** In ordered comparisons the limiting physical spaces at all $s$ can be identified with the same labelled space $\mathcal H$ carrying one $D$ with finite-dimensional energy eigenspaces.

**Proof.** Order independently in each label and place in countably many coordinates padded by zero for vectors and $+\infty$ for eigenvalues. On a common extraction use the bounded half-time traces and uniqueness of the discrete spectra (8), as in DIL1 step 5. This gives trace-norm convergence of the heats for all positive times to the same diagonal heat on the finite limiting energy coordinates. The remaining coordinates are outside its support. On the finite energy span, real-time convergence is uniform on compact time intervals coordinatewise, hence on $\mathcal H$ by density. Take the unit ground as the first coordinate in its label.

**⟨1⟩3.** After a further extraction, each edge converges on physical inputs in both directions to a unitary $U_{s,q}$ commuting with $D$.

**Proof.** For any regular cutoff $K$ outside $\operatorname{spec}D$, the target band projection and the conjugated source band projection differ in norm by $o(1)$ by (12). Indeed use a continuous cutoff on the common heat gap about $e^{-bK}$, positive above the threshold and zero below, equal to one on the retained spectrum. The gap holds eventually by step 2. Both bands in ordered coordinates are eventually exactly the same finite-dimensional span. Thus the restrictions between them have both Gram matrices tending to identity. Extract finite matrices for a countable exhausting sequence of regular cutoffs and all edges. The limits are unitary there and compatible by the vanishing leakage. Equation (12) gives commutation with $e^{-bD}$, hence with the energy and real time. If each map preserves labels, so do these limits. Use density and uniform bounds to obtain whole output convergence, including the adjoints.

**⟨1⟩QED.** The fixed products converge.

**Proof.** The product assertion follows from steps 2–3 by telescoping on limiting intermediate inputs. Uniform boundedness extends the estimates to compact families of such inputs, giving the bounded time assertion. This proves DIL5. It does not give the summability or long-composite Cauchy criterion of A15.1 on an original infinite tower.

**Additional direction of energy control.** With the full entropy bound (9) the forward map also converges in the energy form norm on every fixed input band. For clarity, for $K$ fixed and $M>2(K+b^{-1}\log\sup_l Z_l(b)+b^{-1})$,
$$
 \|D_m^{1/2}1_{(M,\infty)}(D_m)\,V1_{[0,K]}(D_n)\|_2^2
   \le 2 b^{-1}e^{bK}Z_n(b)R.                                     \tag{18}
$$

**⟨1⟩QED.** Estimate (18) holds.

**Proof.** In (10) the bracket for source energy $e\le K$ and target energy $e'>M$ is at least $p_i[b(e'-e)+\log(Z_m/Z_n)-1]\ge p_i b e'/2$. Use $p_i\ge e^{-bK}/Z_n$ on that source band and sum. Below a larger regular $M$ use DIL5 step 3 and convergence of the finite energies. This argument is directional and gives no second-moment estimate on the escaping part.

**Effect on marks.** If the fine bounded representatives and adjoints converge on all physical inputs in full output, their single compressions also do, and so do all fixed ordered products with times and composable maps, by DIL5. For such representatives the diagonal product losses of [L88 §1](../../filter-defect.md) vanish on physical input vectors. A bare local coupon need not satisfy this output hypothesis.

**⟨1⟩QED.** The product losses vanish for implemented marks.

**Proof.** For a fine mark $A$ the relevant diagonal loss is $\|(1-P_V)AV\xi_n\|^2$ on converging inputs. Step 3 applies before and after the mark. On a fixed path apply the same proof to its composite and use L88.1 to identify the sum of transported losses. Without full outputs, [L60 §§1–3](../../thermal-probes.md) gives the independent two-sided thermal test and the example of a flip from the ground to a diverging energy. Heat comparison alone leaves such flips uncontrolled. The fixed-path conclusion does not estimate an unbounded number of unsmoothed products.

### A one-sided locality test gives equivalence of inner operations on the dense grid

**Inputs.** Assume DIL2 with actual label-preserving isometries. Use angular coordinates of circumference one. For each rational proper open arc $I$, let $\mathcal B_n(I)$ denote the full ball of word contractions in the joint representation. Optionally require the following additional test for regular height balls on the closed ring as well. Use [L3 §2](../../tube-paths.md) with the same finite multiplicity identities to amplify all label-preserving maps and comparisons. Include both ball types in that option. In either case use every pair $I\Subset J$ of rational arcs with positive clearance. Require, for $q=2,3$ and every fixed $K$,
$$
 \sup_{A\in\mathcal B_{qn}(I)}
 \inf_{B\in\mathcal B_n(J)}
  \big\|P_n(K)(V_{n,q}^*AV_{n,q}-B)P_n(K)\big\|\to0,\qquad
              P_n(K)=1_{[0,K]}(D_n).                               \tag{19}
$$
For the closed ring use the amplified $P_n(K)$. Require this on the tested edges as the source size tends to infinity, uniformly if a size occurs in several windows. A genuine local compression with a vanishing angular enlargement suffices, even without band projections. No lifting of every local operation through the finite map is assumed. The proof also works if, for each fixed test, its nonnegative left side tends to zero in the same averages on the subsequence of windows realising (6). In that case include finitely many of the tests at each stage of the good-box selection in DIL2 step 3, using integer cutoffs and the same union bounds.

**Output DIL5a.** One can select scales with all conclusions of DIL2 and DIL5 on which the edge unitaries carry the actual physical inner word algebras *onto* one another at the same angles. With the optional height test they carry both systems and the included word actions, using the same amplifications. For every $s\in\Gamma$ this is an equivalence with the system at $1$, with products, adjoints and time. It can involve different representatives on each system. The chosen edges can have nontrivial holonomy. No assumption of PR1 preparation or one-speed propagation is needed for this implication.

**⟨1⟩1.** At every grid point $s$, extract compact sets $K_s(I)$ of limiting weak ball data for all tested rational arcs.

**Proof.** Use DIL5's ordered placements and the physical compression. On the bounded operator ball use the metric
$$
      d_D(X,Y)=\|e^{-bD}(X-Y)e^{-bD}\|_2 .
$$
It induces the weak operator topology there since diagonal entries of the heat are positive on the support, and finite truncations approximate the sandwich uniformly in Hilbert–Schmidt norm. Compactness follows by diagonal entries and norm bounds on finite vectors. The compact sets of compressed balls have converging subsequences in Hausdorff distance by the distance-function argument of [L83.3 step 2](../../local-time-limit.md). Take all countably many sets and spaces together. The same proof applies to the closed heat, whose multiplicities are uniformly bounded multiples of the joint ones. Every limit member can be approximated along the entire chosen sequence. The sets are isotone in $I$.

**⟨1⟩2.** For the inner compact sets
$$
       K_s^-(I)=\overline{\bigcup_{B\Subset I}K_s(B)}
$$
with rational $B$ and metric closure, one has
$$
     U_{s,q}^* K_{qs}^-(I)U_{s,q}\subseteq K_s^-(I) .               \tag{20}
$$

**Proof.** Given a fine limit in $K_{qs}(B)$ and $B\Subset J\Subset I$, choose approximating contractions by step 1. Their compressions converge weakly on physical inputs to the conjugated limit by DIL5 step 3. Use (19) at successively larger cutoffs, or successively on initial finite coordinate sets, to get an approximating coarse contraction sequence in $J$ with this same weak limit. Closure gives (20). The conjugations are isometries for $d_D$ by energy intertwining. In the closed case these are the amplified unitaries.

**⟨1⟩3.** For any $I,s,q$ the Hausdorff distance in (20) tends to zero after replacing $s$ by $6^h s$ and sending the integer $h\to\infty$.

> **⟨2⟩1.** For each fixed $\epsilon>0$ the maximal cardinality of an $\epsilon$-separated subset of $K_{2^a3^k}^-(I)$ is a finite integer nonincreasing separately in $a,k$.
>
> **Proof.** Take distances at least $\epsilon$. Use compactness in step 1 and the isometric inclusions (20).
>
> **⟨2⟩QED.** The inclusions have vanishing Hausdorff discrepancy on shifted grids.
>
> **Proof.** On $a,k\ge0$ this integer takes its minimum somewhere and is constant on the northeast quadrant from there. Both $6^h s$ and $q6^h s$ eventually lie there. A point of the larger compact set at distance at least $\epsilon$ from the smaller could be added to a maximal packing of the latter, contradicting equality. Now take $\epsilon$ arbitrarily small.


**⟨1⟩4.** A diagonal recentering gives actual extractions with equality in (20).

> **⟨2⟩1.** Pass along $h\to\infty$ so that at every $s,I$ the two sets $K_{6^h s}(I),K^-_{6^h s}(I)$ converge in Hausdorff distance to $K'_s(I),H'_s(I)$ and every $U_{6^h s,q}$ converges strongly with adjoints to a unitary $U'_{s,q}$.
>
> **Proof.** Use step 1's compact space argument. The unitaries lie in a product of finite-dimensional unitary groups within fixed energies and labels. Take a countable diagonal. On the bounded balls, their conjugations converge uniformly in the chosen metric by first truncating the two heat factors to finitely many complete energy blocks.
>
> **⟨2⟩2.** One has $(U'_{s,q})^*H'_{qs}(I)U'_{s,q}=H'_s(I)$ and
> $$
> \overline{\bigcup_{B\Subset I}K'_s(B)}
>       =\overline{\bigcup_{B\Subset I}H'_s(B)} .
> $$
> **Proof.** Apply step 3 and ⟨2⟩1. For the second assertion use $K^-_{6^h s}(B)\subseteq K_{6^h s}(B)\subseteq K^-_{6^h s}(J)$ whenever $B\Subset J\Subset I$, then pass to the limits.
>
> **⟨2⟩QED.** The sets $K'_s(I)$ and maps $U'_{s,q}$ occur for an actual sequence $N'_h=6^hN_{i(h)}$ along the selected $h$.
>
> **Proof.** At each fixed $h$ choose $i(h)$ sufficiently large that the finite ball sets, edge actions with adjoints on initial vectors, edge entropies and ordered heats approximate their step 1 and DIL5 limits at the first $h$ members of the countable lists to accuracy $1/h$. Include the convergence of ordered energies at each fixed coordinate allowing an infinite limit. Require (1) at scale $6^h N_{i(h)}$ within $1/h$ on the $h$th exhausting compact rectangle. This last requirement is available by (7) since for fixed $h$ changing the parameter implements that exact dilation, including interpolation. All the indicated scales are eventually in the samples for this fixed finite list. Use ⟨2⟩1–2. One may increase $i(h)$ to make $N'_h$ strictly increasing.

**⟨1⟩QED.** These equalities give equivalence of the physical inner algebras.

**Proof.** The physical inner algebras are generated by the weak limit sets on strictly smaller rational arcs, and every such generator has implementing representatives with its adjoint in an arbitrarily small extra collar. Indeed apply [L83 §§1–3](../../local-time-limit.md) as in [PR1 §2 step 1](../principle.md). For connected segments, the commutation on disjoint supports is interchange for words, and for regular heights follows from fixing common endpoint heights. Restricted evolutions are in the larger segment algebra. L83.2 uses only those commutations, $O(n)$ norm per scaled term, bounded overlap, range $O(1/n)$ and $O(n)$ terms. The common scalar drops out. Thus L83.1 applies on the given extraction using the Hausdorff property of step 1, just as in L83.3 steps 2–3. Enlarging from compact sets to their weak closures does not change the generated von Neumann algebras. Step 4 therefore gives equality of the inner algebras conjugated by each edge. On the closed ring conjugation uses the same amplified maps as on the included words. Implementable representatives preserve fixed products with bounded times by L83.1. This proves DIL5a.

**What an additional square measurement tests.** Keep DIL5a, or DIL5 for a test just on the heat spaces. For each fixed grid square define
$$
 H_n= V_{2n,3}V_{n,2}-V_{3n,2}V_{n,3},\qquad
             h_n=\|H_n\rho_n^{1/2}\|_2^2 .
$$
The limit of $h_n$ is zero precisely when the two limiting paths agree as unitaries. To force this one may add $+\sum_n\mu_j(n) h_n$ to the left-hand expression *inside* the limit inferior in (6), using any fixed positive coefficient and any maps on additional outgoing edges needed at the boundary. The argument is for full trials.

**⟨1⟩1.** The limiting difference of paths vanishes exactly under the stated test.

**Proof.** The trace has $O(1)$ operator factors and a uniformly negligible tail outside initial regular energy bands by DIL1. On those finite bands the paths converge by DIL5. The limiting squared difference is tested with a Gibbs state faithful on the entire physical support. For the amended (6), equation (10) and (11) force the mean of this additional nonnegative quantity to vanish along the chosen windows. Use the same good-box argument in DIL2 step 3, including translated squares. In DIL5a step 4, equality of paths persists by strong convergence of fixed products with uniform bounds.

**⟨1⟩QED.** With this test on all grid squares, all unitary transports using the prescribed edges and their inverses are path independent.

**Proof.** The vertices are the free lattice $\mathbb Z^2$ in logarithmic coordinates. Adjacent steps in different coordinate directions can be interchanged by a shifted square, using inverses for negative steps. Adjacent inverse steps cancel, reducing any path to the same coordinate-ordered one. Without the test, conjugating one edge by a scalar phase already leaves (5), (17), (19) invariant while it can change a path phase. The comparison as algebras is insensitive to such a phase. The theorem does not force any holonomy to be scalar.

**Limits of coherence.** Even before testing squares one may choose paths to a reference vertex to obtain *some* coherent equivalences of the extracted systems. They need not be the given edges. Even after testing squares, identifying Hamiltonians and algebras at countably many circumferences is distinct from constructing a strongly continuous action of positive dilations. In a common trivialisation one would still have to check the group law for the induced action, including base-point dependence, and continuity at one. Grid words approaching one can have arbitrarily large length.


## 6. Extending the marked equivalence beyond the grid

**Question.** Does a different marked theory fit between the dense samples? The unmarked argument used continuity of scalar heats. For the unit word net there is a stronger continuity principle using time-separated products of arbitrarily many bounded word marks. It works without preparation. For the whole joint system I give an extension under preparation below.

### Nearly equal circumferences

**Inputs.** Use DIL1, with even $n,l\to\infty$ and $l/n\to1$. Use paired ordered heat and weak-ball extractions, with a common cut line (the circle minus one chosen point). Fix a finite list of word contractions $A_{j,n}$ within a common segment of length at most $\alpha n$, $\alpha<1$, used at the same cell positions on both rings within this chart. The marks may depend on $n$. Keep any fixed $p$ positive time spacings $y_1,\ldots,y_p$. In particular the list may include adjoints, identities and repeated choices.

**Output DIL6.** Uniformly in such contractions, for every label $z$,
$$
 \operatorname{Tr}_{z,n}\prod_{j=1}^p(e^{-y_jD_{z,n}} A_{j,n})
   -\operatorname{Tr}_{z,l}\prod_{j=1}^p(e^{-y_jD_{z,l}} A_{j,n})
                 \longrightarrow0 .                                 \tag{21}
$$
This gives a single unitary intertwining time and all physical **unit-puncture word algebras**, including across the omitted point. It preserves the vacuum line. On the cut line, the same statement also holds label by label with the same correspondence on simultaneous bounded words. No claim about a coherent family of charged endpoints is made from (21) alone.

The argument generalises the strip geometry of [PR11 W1 step 2](../windows.md) and [A61.1 step 2](../../varying-ring.md). The stronger spectral hypotheses of PR11 and the uniform cup hypotheses of A61 are not invoked.

**⟨1⟩1.** With $T=n\sum_j y_j$, replace each heat on a size $r=n,l$ by $e^{n y_j(L_{z,r}-fr)}$. The resulting traces differ by $O(|l-n|/n)$.

> **⟨2⟩1.** There is a common turned strip at a fixed time mesh for the two readings at $r=n,l$. For an even $k\sim an$, $\alpha<a<1$, each turned component is a trace of $S_w^{r-k} V_w$, with $S_w$ Hermitian and $V_w$ independent of $r$.
>
> **Proof.** Apply PR10 T-A steps 1–2 and [A52.1 steps 1–2](../../turned-ring.md) before the mesh limit. Use $M$ uniform periods at time $T/M$, inserting the successive marks at the period cuts with spacings rounding $M n y_j/T$ to integers of total $M$. They converge to the required spacings at fixed $n,l$ as $M\to\infty$. Use the same positions and mesh on both rings. Split the positive internal-pair layers at the ends of the padded segment, strictly missing all incident legs. A transverse seam can avoid the finitely many insertion rows. The empty column is $S_w=e^{-fT}R_{w,M}(T)$ as in PR10. The intervening $k$ columns include all marks and the factor $e^{-fTk}$. By composition of bands they give a single matrix $V_w$. The empty powers are even. Passing to the mesh limit is always at fixed $n,l$ with this same list and $T$.
>
> **⟨2⟩2.** The mesh upper limits of $\|V_w\|_2^2$ and $\operatorname{Tr} S_w^d$ at even $d$ comparable to $n$ are bounded uniformly in size and insertions, for each fixed compact range of the ratios.
>
> **Proof.** The empty bound is DIL1 with the bulk factors. Glue the strip to its spatial adjoint. By A52.1 step 1 each mark reflects at its original time row, now the transpose of its adjoint in reversed spatial order. The empty gates and split ends meet as in PR11 W1 step 2, substep 2 by (R). On each marked row the two disjoint copies form a contraction. Turning back at width $2k$ and passing to the mesh limit gives a fixed linear combination of traces of the products of positive heats with these contractions. Each such trace is bounded uniformly by putting the first heat in trace norm and the rest in operator norm, since all $n y_j/(2k)$ stay in compact positive intervals and T-B bounds the bulk correction. This is the norm estimate for $V_w$, even if the original marks do not commute with one another.
>
> **⟨2⟩3.** $\limsup_{M\to\infty}\|S_w^{n-k}-S_w^{l-k}\|_2\le C|n-l|/n$.
>
> **Proof.** Let $u=\min(n-k,l-k)$, $v=\max(n-k,l-k)$, and choose even $d_-\sim u/2$, $d_+\sim 2v$. For any absolute eigenvalue $r>0$ the difference is bounded by
> $$
>  (v-u)|\log r|\max(r^u,r^v)
>        \le C(v-u)n^{-1}(r^{d_-}+r^{d_+}).
> $$
> Use $\sup_{s\ge0}s e^{-\delta n s}\le1/(\delta n)$ separately for $r\le1$ and $r\ge1$. At zero the difference vanishes. Square, sum, and apply ⟨2⟩2 to the powers $2d_\pm$.
>
> **⟨2⟩QED.** The stated bulk trace estimate follows.
>
> **Proof.** Use Hilbert–Schmidt Cauchy–Schwarz against $V_w$, pass to the fixed-size mesh limits and undo the finite matrix $\mathsf C$. This proves step 1.

**⟨1⟩2.** Equation (21) follows. In particular corresponding unit ground expectations of each word differ by $o(1)$.

**Proof.** The total scalar $e^{T w_r}$ in the bulk expression is bounded above and below, with the two logarithms differing by $O(|l-n|/n)$ by DIL1 step 4. Ground-subtracted traces at aspects $ny_j/l$ can be changed to $y_j$ on the $l$ ring by telescoping in trace norm, since $\operatorname{Tr}D_l e^{-sD_l}$ is uniformly bounded on compact positive intervals. This proves (21). For one unit mark use (G) to remove excited terms at cost $O(e^{-g(y_1-1)})$ uniformly for $y_1\ge1$. Send $y_1$ to infinity after size.

**⟨1⟩3.** On the cut line there is a single unitary per label intertwining heat and matching the weak limits of common fixed-position word sequences in the two ordered comparisons, after further selection.

> **⟨2⟩1.** Take a countable dense list from each of the compact **joint** weak limit sets in rational subarcs compactly inside the line, in both comparisons. For every listed limit choose representatives along that entire comparison, and transport them unchanged to the other. On a common further extraction the paired weak limits exist. All mixed moments (21) of these limits agree in each label.
>
> **Proof.** Use the compact sets and Hausdorff property of DIL5a step 1, which uses only ordered heat convergence. Finite word contractions on the represented image can be lifted by zero on unrepresented blocks. Any fixed finite list is contained in a common proper line segment with positive fractional clearance, including on the other ring since $l/n\to1$. Extract its members on the other comparison by weak compactness. In (21) truncate the positive heats to fixed regular finite bands. Uniform trace tails and norm bounds control every discarded term, and the truncated traces converge by entry convergence. Include the identity. The empty moments determine identical ordered spectra in each label by DIL2 step 5's uniqueness argument.
>
> **⟨2⟩2.** All traces of cyclic products of the paired limiting marks and their adjoints with individual **energy projections** between them agree.
>
> **Proof.** At fixed positive values of all other spacings, the series in each $y_j$ has coefficient at energy $e$ bounded by $\operatorname{rank}P_e$ for contractions and nonnegative energies. Uniqueness of the discrete exponential series, proved by removing successive least exponents as in DIL2 step 5, gives coefficient equality. Iterate over all positions. The same bound in the next variable holds with the already inserted projections.
>
> **⟨2⟩3.** A unitary matching all pairs and preserving energy exists on the entire space for each label.
>
> **Proof.** Truncate to a common finite spectral sum. By ⟨2⟩2 all ordinary traces of star polynomials in the truncated marks and the individual energy projections agree, including the identity by equal ranks. Applying this to $P^*P$ shows polynomial relations are identical and gives a trace-preserving star isomorphism of their generated matrix algebras. For explicit implementation, decompose identity into mutually orthogonal minimal projections of the first algebra by successive splitting. Each minimal corner is scalar by spectral projections. A nonzero corner between two minimal projections is spanned by a partial isometry connecting them, by normalising its squared length in the scalar corners. This connection is an equivalence relation by adjoints and compositions. In each class choose partial isometries from one base projection to the others. Their products with the adjoints span all the corners. The corresponding base ranges in the two representations have equal ranks by the ordinary traces. Choose a unitary between them and extend using the chosen partial isometries and their images. This implements the isomorphism and matches the energy projections. Extend arbitrarily preserving energies outside the truncation, then take a converging subsequence on every finite energy block as the truncation increases. The limit unitary matches all matrix entries of every paired mark.
>
> **⟨2⟩QED.** One unitary per label compares the inner operations on the line.
>
> **Proof.** Pass from the dense lists to inner algebras by weak closure and arbitrarily small collars. In each direction the transported representative of an inner arc eventually fits in any fixed slightly larger arc. L83.1–3 as used in DIL5a give the generated algebras and products. In fact for a further paired sequence having weak limits, include it in the moments against the dense lists. If needed, choose the lists dense in the compact set of *pairs* of weak compressions of common chart contractions, by the same Hausdorff extraction in the product ball. Their two projections then cover both sets of inner generators with arbitrary collars. This choice matches every common subsequential weak pair.

**⟨1⟩QED.** The unit word equivalence extends across the cut.

**Proof.** Let $I$ contain the cut in its interior and $J$ be the open complementary arc, with $J$ inside the line. Every unit action in the first $I$ commutes with the first $J$ and is carried to the commutant of the second $J$. For any slightly larger $I'$, take an intermediate $I_0$ with $I\Subset I_0\Subset I'$. The finite word algebra of $I_0$ on the unit has commutant the word algebra of its complementary cells by [A54.2 steps 1–2](../../arc-fields.md) at $p=1$. The weak cluster algebra of these complements lies in the second $J$, since they fit with clearance. By [L78.3 (4) and L78.4](../../local-reconstruction.md) the transported action has full-output representatives on $I_0$, hence belongs to the second $I'$. Here using joint ball limits to identify unit ball limits is valid since unit image contractions lift to the full word algebra by zero on missing blocks, and restricting a weak compact set to the unit commutes with taking its image limit. Use inner exhaustion inside any given arc, enlarging each inner subarc within it, and reverse the roles. Arcs ending at the cut are exhausted from the line. The vacuum line is the simple unit ground. This proves DIL6.


### Joint comparison if local preparation holds

**Inputs.** In DIL6 assume additionally [PR1 §2 (I)](../principle.md) along the two sequences compared, with the full proper-arc quantifiers. Use simultaneous word and regular height extractions, further selected if necessary. No wave assumption is made.

**Output DIL6a.** The paired limits are equivalent by a single label-preserving unitary, fixing the vacuum, intertwining time and all inner word algebras, whose amplification by multiplicity identities intertwines the inner regular height algebras. For compact supports on the common cut line it carries the simultaneous charged families with products and adjoints when paired by the same coupons. This is a use of the idea of [A76 §§1–2](../../matched-rings.md) with a new proof of the required inputs. A76's uniform cup and angle hypotheses are not assumed here.

**⟨1⟩1.** On each extraction, vectors prepared by bounded endpoint coupons acting on the ground inside any fixed open subarc of the line are dense in every labelled physical space.

**Proof.** By (2) and (I) use [PR3 M1–M2](../overlap.md) and [PR2 V3–V4, especially V4 (4) and step 5](../vacuum.md). The hypotheses concern the same fixed word Hamiltonian and all fixed proper arcs, with the heat bound at every positive aspect. Representatives can depend on the target vector and the required accuracy. No common bound over a dense list is asserted. Further selection preserves the inner algebras through the weak-ball and implementation inclusions of L83.3.

**⟨1⟩2.** Suppose bounded preparations of the same charge with compact support on the line give vectors $\xi_n$ converging in full norm to a physical vector on the first sequence. On the other sequence the identical preparations give relatively compact vectors $\xi_l$ in ordered coordinates, with physical cluster points. Pairwise ground inner products of any fixed finite list are preserved up to $o(1)$.

> **⟨2⟩1.** The inner products agree up to $o(1)$.
>
> **Proof.** Use the same common segment extensions and polarise the first line of [A70.1 (1)](../../charged-spectators.md) on the unit input. The product is one identical bounded neutral word on both rings. Apply DIL6 step 2.
>
> **⟨2⟩2.** For every sufficiently small fixed real $t$,
> $$
>      \|(e^{it(n/l)D_l}-1)\xi_l\|^2
>          \longrightarrow\|(e^{itD}-1)\xi\|^2 .
> $$
> **Proof.** Apply PR2 V3 step 4 to each translate in a common slightly larger segment, with the same microscopic time $tn$ on both rings. The restricted unitaries and hence the resulting coupons are identical. The collar errors vanish for a common open neighbourhood of zero, since $l/n\to1$. The ground is stationary on each ring. Apply ⟨2⟩1 to the difference preparations and take the source limit by the finite-band real times.
>
> **⟨2⟩QED.** The transferred vectors are relatively compact with physical limits.
>
> **Proof.** Average this identity on $[-s,s]$ for sufficiently small fixed $s>0$. Bounded norms give dominated convergence. The target spectral multiplier $2(1-\operatorname{sinc}(s(n/l)E))$ is at least one for $E\ge4/s$ at late sizes. The limiting right side averaged over this interval tends to zero as $s\downarrow0$. This gives uniform tails in the iterated limit. Bounded heat keeps each finite band in boundedly many coordinates. Thus all cluster points are physical and the vectors are relatively compact. The same holds in reverse.

**⟨1⟩3.** A unitary matching all convergent line preparations exists and intertwines the energy evolutions.

**Proof.** Choose countable dense lists of step 1 on each ring sequence, including the ground and using one fixed short subarc with room for enlargement. Transfer the lists both ways and extract norm convergence by step 2. Equality of Gram matrices gives an isometry with dense range in each label. For any other convergent preparation, its transported cluster vectors have prescribed inner products with the whole dense list, hence are the same matched vector. For sufficiently small fixed times apply the common restricted evolution of step 2 to the dense lists. The ratio $n/l\to1$ gives the same limiting time on each side. The neighbourhood is common because the supports lie in a fixed arc with fixed clearance. Extend by density and the group law.

**⟨1⟩4.** This unitary carries implemented word and charged families on the line, with adjoints, and after amplification carries the corresponding height actions.

**Proof.** On each dense prepared input and for one output channel, the finite product is itself a preparation on a common enlarged line segment. Indeed compose the acting coupon $t$ and preparation $u$ as $t(1_{Fp}\otimes u)$ for added charge $p$ and precompose at a chosen channel $v$ by $Fv\otimes1$, by the finite formulas of A70.1 and A70.3 step 2. This common bounded preparation has norm-convergent output on the first side by implementation. Apply step 3. Use A70.1 (1) for adjoints via conjugate coupons and rotated vertices. Extend from the dense inputs by the uniform bound for each family. Now use the fixed finite height expansion, inverse bound and multiplicity action of [PR7 C1 (1)–(4) and C2 steps 1–3](../height.md). Its needed simultaneous implementations are those from PR2 V4 step 5. This proves both inner inclusions using the two directions of step 3. Products and real times follow by L60 §2.

**⟨1⟩QED.** The comparison of full circle nets follows by paired small shifts.

**Proof.** For each sufficiently small rational displacement choose a common integer shift with that limiting angular displacement on both sides. On each ring multiply the joint shift by a common scalar so that it fixes the unit ground, possible by simplicity. This does not change its conjugation on any channel. By [A1–A2 §2](../../annulus-lattice.md) the shifts preserve energy. Extract them with adjoints on all finite physical energy blocks on a common subsequence by finite-dimensional compactness and ordered regular cutoffs. Their limits move inner arc algebras by that displacement, by finite covariance, the weak and implemented descriptions of L83.3 and arbitrarily small collars. The same holds for closed heights by L3 §2, items 1–4. The shifted dense preparations still fit in the line at these displacements and use the identical translated coupons by A70.1 step 3, since the finite vacuum is now fixed. Thus step 3 intertwines each such paired limiting shift. Repeating one small shift a fixed finite number of times moves any prescribed proper arc off the cut, by choosing a suitable rational total displacement. Use step 4 there and conjugate back. This argument needs neither a continuous choice of all the shifts nor a winding convention for comparing charged coupons on different cut lines.

### All real scale ratios as equivalence classes

**Inputs.** Keep DIL5a's recentered extraction. Let $x>0$ be arbitrary and take *any* even sizes $m_i$ with $m_i/N_i\to x$. Take any further ordered weak-ball extraction there. For the joint and closed conclusion assume DIL5a with the height option and (I) on the full large even schedule.

**Output DIL6b.** Its physical unit word net, vacuum line and time are equivalent to those at $1$. With the additional assumptions its joint and closed word and height systems are equivalent as in DIL6a. This is a statement for each such extraction. It gives no strongly continuous dilation representation.

**⟨1⟩1.** The $m_i$ can be compared on a subsequence to grid sizes $l_i$ with $l_i/m_i\to1$ whose inner systems are equivalent to those at $1$.

> **⟨2⟩1.** Choose $s_j\in\Gamma$ tending to $x$. In the grid limits at $s_j$, pass to limits of the compact sets $K_{s_j}(I)$ and of the unitaries transporting from $1$ along any chosen grid paths.
>
> **Proof.** Use the compactness in DIL5a step 4, substep 1. The group consists of block unitaries preserving labels and energies. We use DIL5a's final recentered sets here. Its step 4, substep 2 and closure under unions imply that each path transports $K_1^-(I)$ **onto** $K_{s_j}^-(I)$.
>
> **⟨2⟩2.** The limiting unitary carries the reference inner systems onto the ones generated by these limiting compact sets.
>
> **Proof.** For $B\Subset J$ we have $K_{s_j}^-(B)\subseteq K_{s_j}(B)\subseteq K_{s_j}^-(J)$. The first and last sets converge to the corresponding conjugates of the fixed reference inner sets by ⟨2⟩1. Take the limit of both inclusions and exhaust strictly inner arcs in each direction. This applies also to the amplifications.
>
> **⟨2⟩QED.** Actual comparison rings realise these limiting sets.
>
> **Proof.** For each $j$ choose $i(j)$ sufficiently large that $l_{i(j)}=s_jN_{i(j)}$ is a grid size and the ordered coordinates and first $j$ compact sets there approximate their limits at $s_j$ within $1/j$ as in DIL5a step 4. Then $l_{i(j)}/m_{i(j)}\to1$. Use ⟨2⟩2. The extraction at the original $m_i$ keeps its weak-ball limits.

**⟨1⟩QED.** The comparison extends as an equivalence at every real scale.

**Proof.** Apply DIL6 on the paired subsequence for the unit assertion. With the extra assumptions apply DIL6a. The unitaries for different $x$ may depend on further selections and on choices of paths. In particular no extension of the *given* edges by continuity has been established.


## 7. Charges forced before proving any fixed-point inequality

**Question.** Does every charge other than the unit have to be absent in a worst-case limit? No for nonintegral categories. A finite list of specific labels is forced by the dimension vector. The argument works already on the full compact limit set, **without** (6), locality of trial maps or preparation. It concerns spectral survival in the total physical systems. It does not assert local reachability from the vacuum. Compare [A73 §2](../../turned-components.md), which uses additional hypotheses and a central projection to study the vacuum component.

**Inputs.** Use DIL1 alone. Set $\mathbf d=(d_w)_w$. Let $b_1,\ldots,b_r$ be a rational basis of the rational span of all these dimensions, write $\mathbf d=\sum_{j=1}^r b_j v_j$ with rational vectors $v_j$, and compute
$$
     \mathcal S_*=\{z:(\mathsf C^{-1}v_j)_z\ne0
                              \text{ for at least one }j\}.          \tag{22}
$$
This set is independent of basis by invertible rational changes of coordinates.

**Output DIL7.** Each $z\in\mathcal S_*$ has infinitely many levels at every circumference of every DIL1 limit. Equivalently, on the full late even schedule, for every fixed $k\ge1$ the $k$th smallest scaled energy in that puncture is eventually bounded above by a finite constant allowed to depend on $k,z$ and the interaction. The set contains the unit and has cardinality at least
$$
            r=[\mathbb Q(d_i:i\in\operatorname{Irr}\mathcal C):\mathbb Q] .
$$
Thus any nonintegral input has a **specified nonunit** puncture with this property, in addition to the unit. Every spatial label has infinitely many levels at every fixed $t$. A further rigidity statement applies even to labels outside (22). If a physical label has finite rank at just one circumference in a DIL1 limit, its entire trace there and at all circumferences in that limit has the form
$$
          \mathcal F_z(x,t)=\sum_{i=1}^{k} e^{-\lambda_i xt},
                    \qquad 0\le \lambda_i<\infty                     \tag{23}
$$
including the empty sum. In a dilation-fixed limit the finite nonempty case can only be a positive integer constant.

**⟨1⟩1.** In any one limit, the total rank (with multiplicities) of a physical label is independent of $x$.

> **⟨2⟩1.** For $j\ge1$ the $j$th elementary symmetric sum $P_j(x,t)$ of the entries $e^{-t E_{i,z}(x)}$ is real analytic in $x$ at every fixed $t>0$. It is itself a sum of exponentials in $t$ with unit coefficients.
>
> **Proof.** Each $\mathcal F_z(x,\ell t)$ is a fixed linear combination of the spatial Dirichlet series, absolutely holomorphic for $\operatorname{Re}x>0$ by local domination. The recursion $jP_j=\sum_{\ell=1}^j(-1)^{\ell-1}P_{j-\ell}\mathcal F_z(x,\ell t)$, $P_0=1$, follows by logarithmically differentiating the finite product $\prod_i(1+s e^{-t E_{i,z}(x)})$ in $s$ and comparing coefficients. Pass through finite prefixes by absolute summability. Each $P_j$ sums products over strictly increasing lists of indices, keeping multiplicities distinct.
>
> **⟨2⟩2.** If the rank were less than $j$ at $x_0$ and at least $j$ anywhere else, the order $k(t)$ of the zero at $x_0$ would be a finite positive integer at every $t>0$, concave in $t$.
>
> **Proof.** The same ranks apply at every $t$ for a fixed $x$. Analyticity gives the finite orders. Hölder for the positive exponential sum gives $P_j(x,\theta s+(1-\theta)t)\le P_j(x,s)^\theta P_j(x,t)^{1-\theta}$ for $0<\theta<1$. Comparing leading powers of $|x-x_0|$ gives $k(\theta s+(1-\theta)t)\ge\theta k(s)+(1-\theta)k(t)$.
>
> **⟨2⟩QED.** The rank is constant.
>
> **Proof.** A finite concave function is continuous in the open interval by the interior secant bounds, so this integer must be constant. Yet $P_j(x,2t)\le P_j(x,t)^2$ gives $k(2t)\ge2k(t)$. This contradiction for any such $j$ proves step 1.

**⟨1⟩2.** If that rank is finite and nonzero, its entries at $t=1$ are exactly $p_i(x)=e^{-\lambda_i x}$ for all sufficiently large $x$, with constants $\lambda_i\ge0$.

> **⟨2⟩1.** Order the $k$ entries $p_i(x)=e^{-E_{i,z}(x)}$ nonincreasingly. For some $0\le\lambda_1\le\cdots\le\lambda_k$ one has $p_i(x)\asymp e^{-\lambda_i x}$ as $x\to\infty$.
>
> **Proof.** Each entry is bounded by $e^{K/x}$, so all elementary sums are bounded at infinity. The recursion of step 1 writes each $P_j(x,1)$ as an absolutely convergent signed Dirichlet series in $x$ with real exponents bounded below and finite counts through each finite threshold, after combining equal exponents. Finite products preserve this property. By the leading term of the nonzero sum, $P_j(x,1)\asymp e^{-\beta_j x}$ for some $\beta_j\ge0$, with $\beta_0=0$. The product of the $j$ largest entries is between $P_j/\binom{k}{j}$ and $P_j$. Divide consecutive products to get the assertion with $\lambda_i=\beta_i-\beta_{i-1}$, using boundedness and ordering for the asserted signs and order.
>
> **⟨2⟩2.** For the first group $i=1,\ldots,m$ with common least $\lambda$, one has $a_i(x)=e^{\lambda x}p_i(x)\to1$.
>
> **Proof.** Take any sequence $x\to\infty$ along which these bounded, positively bounded-below entries have limits $a_i$. For every fixed $t>0$,
> $$
>        \lim_{x\to\infty} e^{\lambda t x}\mathcal F_z(x,t)
>                           =\textstyle\sum_{i=1}^m a_i^t
> $$
> along that sequence. The later groups decay after rescaling. At each $t$ the right side must be the leading coefficient of the signed spatial series. Such coefficients lie in the same **countable** set $\{(\mathsf C^{-1}h)_z:h\in\mathbb Z_{\ge0}^{|\operatorname{Irr}Z(\mathcal C)|}\}$ for all $t$, since each exponent carries an integer multiplicity vector. The displayed sum is continuous in $t$, hence constant. Its second derivative $\sum_i(\log a_i)^2a_i^t$ forces every $a_i=1$. The argument applies to every cluster list.
>
> **⟨2⟩3.** In fact $a_i(x)=1$ identically at large $x$ for every member of that group.
>
> **Proof.** Suppose some deviations $u_i(x)=a_i(x)-1$ persist at arbitrarily large $x$. Put $B(x)=\sum_{i\le m}u_i(x)^2$. Take a positive integer $L$, to be chosen below. For every fixed $t>0$ put
> $$
>   Q_t(x)= e^{\lambda t x}\mathcal F_z(x,t)-m
>      =t\sum_{i\le m}u_i(x)
>        +\tfrac12 t(t-1) B(x)+o(B(x))
>        +O_t(e^{-\Delta t x}),                                     \tag{24}
> $$
> where $\Delta=\lambda_{m+1}-\lambda>0$ when applicable and the last error is zero otherwise. Here the Taylor remainder is bounded by $C_t\max_i|u_i(x)| B(x)$. Each $Q_t$ is a signed Dirichlet series after a common exponent shift. To isolate the effect of this group without assuming a decay rate, use
> $$
>      Q_{2L}(x)-2Q_L(x)
>       =\sum_{i\le m}(a_i(x)^L-1)^2+O_L(e^{-\Delta L x}).
> $$
> The following subargument specifies a common finite exponential order for the deviations or deals with faster decay.
>
> **⟨3⟩1.** If $B$ is bounded by $O_A(e^{-A x})$ for every $A>0$, then all deviations are identically zero at large $x$.
>
> **Proof.** To justify this even with further groups, form the monic polynomial
> $$
>     P(X,x)=\prod_{i=1}^k(X-e^{\lambda x}p_i(x)).
> $$
> Each coefficient is a shifted elementary symmetric sum as in ⟨2⟩1. For the derivatives in $X$ of orders $0,\ldots,m-1$ evaluated at $X=1$, every summand has at least one factor $1-a_i(x)$ from the first group. All other factors are bounded. Hence those derivatives decay faster than every exponential. They are signed Dirichlet series of the same kind and so vanish identically by their first nonzero term if present. At least $m$ roots therefore equal one, and all later groups tend to zero.
>
> **⟨3⟩2.** Otherwise there is a fixed $L$ such that
> $$
>      \sum_{i\le m}(a_i(x)^L-1)^2
>                      \sim B_0 e^{-\kappa x},\quad
>            B_0>0,\quad 0<\kappa<\Delta L
> $$
> with the last upper bound omitted if there is no later group.
>
> **Proof.** Choose $A>0$ with $B(x)$ not $O(e^{-A x})$ and $L$ with $\Delta L>A$ if applicable. The sum of squares is asymptotic in ratio to $L^2B(x)$ whenever $B(x)>0$ by ⟨2⟩2. Thus $Q_{2L}-2Q_L$ is not $O(e^{-A x})$. It tends to zero and is a signed Dirichlet series. Its leading exponent $\kappa$ is positive and less than $A$, and the positive group term forces its coefficient positive.
>
> **⟨3⟩3.** This latter alternative is impossible.
>
> **Proof.** Write $v_i=a_i(x)^L-1$. Then $S_2=\sum v_i^2\sim B_0 e^{-\kappa x}$, $S_1=\sum v_i=Q_L(x)+O(e^{-\Delta L x})$. Choose the first exponent $\xi\le\kappa$ present among $Q_L$ and $S_2$, omitting $Q_L$ if it has no term through $\kappa$. Thus $e^{\xi x} S_1\to A_1$ and $e^{\xi x} S_2\to A_2$, with at least one limit nonzero. Apply (24) with variables $v_i$ and powers $s>1$ to $Q_{Ls}$. The limit of $e^{\xi x}Q_{Ls}(x)$ is $s A_1+\tfrac12 s(s-1)A_2$. The later groups are negligible by ⟨3⟩2. For every $s>1$ this limit is zero or a coefficient of a shifted spatial series at a positive exponent, hence belongs to a fixed countable set by ⟨2⟩2. A continuous polynomial with those values is constant, forcing $A_1=A_2=0$, a contradiction.
>
> **⟨3⟩QED.** The two alternatives force exact equality in the leading group.
>
> **Proof.** Use ⟨3⟩1 or the contradiction in ⟨3⟩2–3.
>
> **⟨2⟩QED.** All groups have exact exponential form.
>
> **Proof.** Remove its exact $m e^{-\lambda t x}$ contribution for large $x$ and repeat ⟨2⟩2–3 on the remaining groups. Their estimates in ⟨2⟩1 persist. Signed coefficients still range over a countable set with the finitely many integer subtractions. The remaining elementary sums still have signed Dirichlet expansions on this tail by the same recursion. Finitely many groups suffice. This proves step 2.

**⟨1⟩3.** Formula (23) holds at all $x,t>0$.

**Proof.** For each fixed $t$ the series in $x$ and the stated finite sum agree at all large $x$ by step 2 and the physical powers. They are analytic on the positive half-line. The empty case follows from step 1. In a fixed limit positivity makes dilation invariance impossible for this sum if any $\lambda_i>0$.


**⟨1⟩4.** For any fixed $t>0$ the real span of the spatial multiplicity vectors after discarding all exponents below any fixed finite cutoff contains every rational vector $v_j$ in (22).

> **⟨2⟩1.** As $x\downarrow0$,
> $$
>      e^{-t\alpha(x)}\mathcal G(x,t)\longrightarrow
>                           \mathbf d/\mathcal D .
> $$
> **Proof.** The scaled physical lists $x(E_{i,z}(x)+\alpha(x))$ have the joint gap $g$ and a uniform heat bound at aspect one from DIL1. Suppressing all excited terms costs $O(e^{-g(t/x-1)})$ in the ground-normalised physical vector. Apply $\mathsf C$ and its first column. In particular every spatial label has infinite rank by $\alpha(x)\ge c/x$.
>
> **⟨2⟩2.** The indicated span contains $\mathbf d$.
>
> **Proof.** Only finitely many spatial terms are discarded, and they vanish after multiplication by $e^{-t\alpha(x)}$ in ⟨2⟩1. Every scaled tail belongs to the closed finite-dimensional real span of its integer vectors. Take the limit.
>
> **⟨2⟩QED.** The span contains the rational coordinate vectors.
>
> **Proof.** The span is defined by finitely many rational homogeneous linear equations, by row reduction on a finite basis of its integer vectors. Each such equation on $\mathbf d$ holds separately on every $v_j$ by rational independence of the $b_j$.

**⟨1⟩5.** Every label of (22) has the claimed infinite rank and the corresponding uniform bounds for each fixed rank.

**Proof.** If the physical rank is finite, fix $t$ and choose a spatial cutoff above all exponents $\lambda_i t$ of (23). By uniqueness of signed Dirichlet series, row $z$ of $\mathsf C^{-1}$ annihilates each spatial vector in this tail. Step 4 contradicts membership in (22). If a fixed rank were unbounded or missing along some size sequence, DIL1 at $x=1$ along that sequence would give finite rank below that index, by the ordered extraction and half-time bound. Conversely uniform bounds through each fixed rank imply infinite rank on every ordered extraction at every fixed $x$, since the mesh size there tends to infinity too.

**⟨1⟩QED.** The asserted lower count and identification of the field follow.

**Proof.** The vectors $v_j$ are linearly independent over the rationals because the $d_w$ span the chosen space, and over the complex numbers by their rational entries. Thus the union of supports of $\mathsf C^{-1}v_j$ has cardinality at least $r$. It contains the unit since $\mathsf C^{-1}\mathbf d=\mathcal D e_1$. For the field identification use the finite calculation in A73.2 step 3. Explicitly, the rational span of the ordinary dimensions is a field by multiplication through fusion and injectivity of multiplication by a nonzero number on a finite-dimensional rational space. In [L3 §2 item 1](../../tube-paths.md) take word $i$ and sum dimensions with seam weights $d_s$. The puncture side gives $\sum_w d_w\dim\operatorname{Hom}(Fw,i)$. The path side is $\sum_a d_a^2 d_i$ by bending $\operatorname{Hom}(s a,a i)$ to $\operatorname{Hom}(s,a i\bar a)$. Hence the central dimensions span at least the ordinary field multiplied by its nonzero member $\mathcal D$, and they already belong to it by decomposition of $Fw$. A rational simple dimension is integral since it is an eigenvalue of an integer fusion matrix and a rational root of a monic integer polynomial. This proves DIL7.

**Scope.** The rank bound concerns each fixed rank separately and gives no energy slope, chiral velocity or estimate for a matrix element. A73.2 counts labels on a vacuum component under its own hypotheses. DIL7 instead uses the entire physical heat and identifies forced labels by (22) on the full schedule.


### Exactly which labels (22) forces and when they generate

**Inputs.** Use DIL1 and the finite identities of [A78 §1, especially steps 2–4 and QED](../../present-dimensions.md) in PR10's rightward convention. The reverse convention conjugates the characters and gives the same real dimension characters below. Write $\mathcal Z=Z(\mathcal C)$, $K_{\rm dim}=\mathbb Q(d_i:i\in\operatorname{Irr}\mathcal C)$ and $r=[K_{\rm dim}:\mathbb Q]$. The symbol $K_{\rm dim}$ is separate from the bulk bound $K$. Write $\mathcal E$ for the **full fusion subcategory generated by** (22), taking all summands, products and duals. Write $\mathcal E'$ for its double-crossing centraliser. Use the customary notion of integral dimension, $d_w\in\mathbb Z$. The finite categorical identities give
$$
 \mathsf C_{wy}=\mathsf C_{yw}=\frac{d_w}{\mathcal D}\chi_w(y),
 \qquad
 \dim \mathcal E\,\dim\mathcal E'=\mathcal D^2,
 \qquad \chi_w(y)=d_y\ \Longleftrightarrow\
                   c_{w,y}c_{y,w}=1_{yw}.
                                                               \tag{25}
$$
The $\chi_w$ are unital fusion-ring characters. Only this finite part of A78 is used.

**Output DIL7a.** There is exactly one label $z_\sigma$ for each field embedding $\sigma:K_{\rm dim}\to\mathbb C$ with
$$
 \chi_{z_\sigma}(w)=\sigma(d_w)\quad\text{for all }w,\qquad
 d_{z_\sigma}=\frac{\mathcal D}{\sigma(\mathcal D)},\qquad
 \mathcal S_*=\{z_\sigma:\sigma\},\qquad |\mathcal S_*|=r.             \tag{26}
$$
For each DIL1 limit, fix **any** $t>0$. Let $h_w(t)$ be the multiplicity at the spatial joint minimum $-\nu(t)$ in label $w$, zero when absent there. Set $h=h(t)$. Then
$$
 \begin{split}
 \lim_{x\to\infty} e^{-x\nu(t)}\mathcal F_{z_\sigma}(x,t)
    &=(\mathsf C^{-1}h)_{z_\sigma}
      =\sigma\!\left(\frac{\sum_w h_w d_w}{\mathcal D}\right)>0,\\
 \operatorname{Irr}\mathcal E'
    &=\{w\in\operatorname{Irr}\mathcal Z:d_w\in\mathbb Z\}.
 \end{split}                                                     \tag{27}
$$
In particular the forced labels already provide the **generator energies** of [PR1 §2 input 1](../principle.md) on the full even schedule exactly when the centre has no integral simple other than the unit. This condition refers to the generating power of (22) alone. It does not exclude other surviving labels.

**⟨1⟩1.** The rational span of the $d_w$ is $K_{\rm dim}$. The distinct embeddings of this field into $\mathbb C$ number $r$, and the square matrix $(\sigma(b_j))_{\sigma,j}$ is invertible.

> **⟨2⟩1.** The field and span identification holds independently of any spectral statement.
>
> **Proof.** Use the fusion and seam calculation in DIL7 QED, equivalently A73.2 step 3. This uses L3 §2 item 1 alone for the seam sum. In particular $\mathcal D$ belongs to this field, and all its dimension generators are algebraic by their fusion matrices.
>
> **⟨2⟩2.** There are $r$ embeddings.
>
> **Proof.** Adjoin successively the finitely many dimension generators to $\mathbb Q$. At a simple finite extension each embedding of the previous field extends by sending the new generator to any root in $\mathbb C$ of the transported minimal polynomial, by the quotient presentation of the simple extension. These roots are distinct since characteristic zero makes the irreducible polynomial coprime to its derivative. Their number is its degree. Multiplying degrees counts the embeddings and gives $r$ by multiplying tower bases.
>
> **⟨2⟩QED.** The embedding matrix is invertible.
>
> **Proof.** The distinct embeddings are linearly independent as functions over $\mathbb C$. Otherwise take a nonzero relation of shortest length. At least two terms occur by evaluation at one. Choose a field element on which two participating embeddings differ. Evaluate the relation at its product with a variable and subtract the original relation multiplied by the value of one of those two embeddings on the chosen element. This shortens the relation without making it zero. Independence on the whole field implies independence on the rational basis, proving invertibility.

**⟨1⟩2.** The list $\chi_w$ in (25) exhausts all complex characters of the centre fusion ring, and $\mathsf C$ is unitary.

> **⟨2⟩1.** The complexified fusion algebra is identified with a coordinatewise product of copies of $\mathbb C$ by $a\mapsto(\chi_w(a))_w$.
>
> **Proof.** This is a unital algebra map by A78.1 step 3 and a linear isomorphism by (25) and invertibility of $\mathsf C$ in [A52.1](../../turned-ring.md). A unital character of the product sends the coordinate idempotents to zeros or ones and their sum to one. Hence it is one coordinate.
>
> **⟨2⟩2.** The rows of $\mathsf C$ are mutually orthogonal and $\chi_w(\bar y)=\overline{\chi_w(y)}$.
>
> **Proof.** Give the simple basis the ordinary orthonormal metric and write $N_y$ for left multiplication by $y$ on columns. Rigidity gives $N_y^*=N_{\bar y}$ by bending a leg. These are commuting matrices since the centre is braided. Each is normal. The row with entries $\chi_w(\cdot)$ is a left eigenvector of $N_y$ of eigenvalue $\chi_w(y)$ and of $N_y^*$ of eigenvalue $\chi_w(\bar y)$. For a normal matrix $M$, $\|(M-\lambda)v\|=\|(M^*-\bar\lambda)v\|$ by expanding both squares. Thus the eigenvalues on this row are conjugate, and rows with different eigenvalues for some $N_y$ are orthogonal by moving $N_y$ to its adjoint in the inner product. Distinct rows have distinct characters by ⟨2⟩1.
>
> **⟨2⟩QED.** The turn matrix is unitary.
>
> **Proof.** The diagonal matrix $\mathsf C\mathsf C^*$ equals $\mathsf C^*\mathsf C$ by symmetry and transposition. It commutes with $\mathsf C$, whose entire first row is nonzero, so the diagonal is scalar. Its first entry is $\sum_w d_w^2/\mathcal D^2=1$ by L3 §2. This gives unitarity.

**⟨1⟩3.** Formula (26) holds.

> **⟨2⟩1.** The map $[w]\mapsto\sigma(d_w)$ extended complex linearly is a unital fusion-ring character and determines a distinct $z_\sigma$ for each $\sigma$.
>
> **Proof.** Apply $\sigma$ to the dimension multiplication identities with integer fusion coefficients, and use step 2. Distinct embeddings differ on the dimensions by step 1. Since $d_{\bar w}=d_w$, step 2 also implies that every $\sigma(d_w)$ is real, so $\sigma$ is real on the entire dimension field.
>
> **⟨2⟩2.** The dimension of this label is $\mathcal D/\sigma(\mathcal D)$.
>
> **Proof.** The squared row norm in (25) is
> $$
>  1=\frac{d_{z_\sigma}^2}{\mathcal D^2}\sum_w \sigma(d_w)^2
>    =\frac{d_{z_\sigma}^2}{\mathcal D^2}\sigma(\mathcal D)^2 .
> $$
> Here $\sigma(\mathcal D)=\sum_{i\in\operatorname{Irr}\mathcal C}\sigma(d_i)^2>0$ since the field is real under $\sigma$ and includes the unit. Take the positive sign.
>
> **⟨2⟩QED.** The support assertion in (26) holds.
>
> **Proof.** Symmetry in (25) gives $\sigma(\mathbf d)=\sigma(\mathcal D)\mathsf C e_{z_\sigma}$. By step 1 the vectors $\sigma(\mathbf d)=\sum_j\sigma(b_j)v_j$ span exactly the same complex space as the $v_j$. Apply $\mathsf C^{-1}$ and take the union of supports. This proves (26).

**⟨1⟩4.** For every integer vector $h$ one has
$$
    (\mathsf C^{-1}h)_{z_\sigma}
                  =\sigma\!\left(\sum_w h_w d_w/\mathcal D\right).
$$
For the spatial leading vector this is strictly positive and gives the first assertion of (27).

**Proof.** By step 2 the row of $\mathsf C^{-1}$ is the conjugated column of $\mathsf C$. The column in question is real and equal to $\sigma(\mathbf d)/\sigma(\mathcal D)$ by step 3. The $h_w$ are integers, including for a degenerate spatial ground. At fixed $t$, use $G_w\le d_w G_1$ from T-A passed to (3) to bound every spatial minimum below by the unit one in the sense $\min\widehat E_w\ge-\nu(t)$. Taking the large-$x$ limit after removing $e^{x\nu(t)}$ leaves exactly $h$, with an exponentially small remainder for this fixed $t$ by discreteness and finiteness of the label set. Now $h_w\ge0$, $h_1\ge1$, so $\sum h_wd_w/\mathcal D$ is positive and its image under the injective embedding cannot vanish. The physical heat is nonnegative, so the limiting coefficient is strictly positive. This last sign uses positivity in the physical direction.

**⟨1⟩5.** The first equality in (27) gives a shorter independent proof of infinite rank for the labels of (22).

**Proof.** Use only DIL7 step 1 in addition to the finite identities and DIL1. Finite rank $k$ at even one $x$ would give that same rank everywhere and hence $\mathcal F_{z_\sigma}(x,t)\le k e^{Kt/x}$. This contradicts (27) since $\nu(t)>0$. The fixed-rank schedule argument of DIL7 step 5 applies. In particular the classification of the remaining possible finite labels in DIL7 steps 2–3 is optional for this implication.

**⟨1⟩6.** The centraliser statement of (27) holds.

**Proof.** By (25) and the symmetry of trivial double crossing, a simple object $w$ centralises all $z_\sigma$ exactly when $\sigma(d_w)=d_w$ for all embeddings. Trivial double crossing passes to products, sums, summands and duals by A78.1 step 4, so this tests $\mathcal E'$. If every embedding fixes $d_w$, then its minimal polynomial over the rationals has only one root since every embedding of $\mathbb Q(d_w)$ extends to the dimension field by step 1's adjoining argument. The roots are distinct, so $d_w$ is rational and hence an integer by the fusion matrix argument. The converse is immediate.

**⟨1⟩QED.** The generating criterion follows.

**Proof.** By (25) and $\dim\mathcal Z=\mathcal D^2$, the equality $\mathcal E=\mathcal Z$ holds exactly when $\dim\mathcal E'=1$, equivalently when (27) lists only the unit. Apply step 5 to rank one of each generator. This gives the full generator-energy input in that case, as (H),(G) and DIL1 give the other spectral requirements.

**Uniformity of (27).** The positive coefficients on the first line of (27) are uniformly bounded below on the full limit set and all $t>0$. In a fixed limit of (7) the ratio of the physical ground-normalised heat in $z_\sigma$ to the unit heat therefore tends, as its aspect goes to zero, to a strictly positive constant.

**⟨1⟩QED.** These are statements on the leading coefficients and on individual homogeneous limits.

**Proof.** DIL1 bounds each $\mathcal G_w(t,t)$ by a constant independent of $t$ and of the limit from the aspect-one heat and $t\alpha(t)\le K$. A ground term contributes $e^{t\nu(t)}\ge1$, so $h$ ranges over a finite set of integer vectors. The positive values of (27) on this finite set have positive minimum. In a homogeneous limit take $t=1$ and $x\to\infty$ in (27) and divide by the positive unit coefficient, since the original subtraction cancels and the aspect is $1/x$. The proof gives no uniform rate of approach over nonhomogeneous limits or varying $t$.

**Interpretation.** If the input is integral then all $d_w$ are integers by decomposition of $Fw$, so (22) gives only the unit. Even for a nonintegral input, one nontrivial integral central simple prevents these particular forced labels from generating the entire centre. This is a limitation of the guaranteed set. It does not imply failure of the remaining charged heat bounds. When $\mathcal D$ is irrational, some embedding moves it by the same extension argument, and (26) then gives a nonintegral forced dimension. Indeed if $\mathcal D/\sigma(\mathcal D)$ were rational and positive it would equal one, since a finite set of conjugate algebraic numbers cannot be permuted by nontrivial rational rescaling.

**⟨1⟩QED.** A rational positive ratio of the two global dimensions would be one.

**Proof.** For the last arithmetic assertion specifically, if $\sigma(\mathcal D)=r_0\mathcal D$ with positive rational $r_0$, every root of the minimal polynomial of $\mathcal D$ is a root of that polynomial with the variable multiplied by $r_0$, by polynomial division over the rationals. Thus multiplication by $r_0$ maps the finite nonzero root set into itself. Positivity forces $r_0=1$.


## 8. What the argument does not force

**A spectral control for the integral case.** For every nontrivial integral input the following abstract pair obeys the positive two-way integer heat identities, simple physical gap, linear exponential growth at both ends, and exact dilation invariance, with *no* charged physical traces. It is an obstruction to deducing all-label survival from the unmarked limit identities alone. It is not a microscopic counterexample to PR1 or a scale cycle.

**Inputs.** Let $r=t/x>0$, set $q=e^{-\pi r}$ and
$$
 \theta_3(r)=\sum_{n\in\mathbb Z} q^{n^2},\qquad
 \theta_2(r)=\sum_{n\in\mathbb Z} q^{(n+1/2)^2},\qquad
 \theta_4(r)=\sum_{n\in\mathbb Z}(-1)^n q^{n^2},\qquad
 P_R(r)=\frac{2\theta_3(r/R^2)\theta_3(r)}{\theta_2(r)\theta_4(r)}
 \quad(R>0).
$$
Use the turn data (25) with each $d_w$ integral.

**Output DIL8.** Take $\mathcal F(x,t)=e_1 P_{\mathcal D}(r)$, $\mathcal G=\mathsf C\mathcal F$. Then
$$
     \mathcal G_w(x,t)=d_w P_{1/\mathcal D}(1/r).
$$
Both unit ground exponents are $\pi/4$ in the respective aspects, and the physical joint ground is simple and separated by a positive scaled gap. All spatial labels have a degenerate *joint* lowest energy in the sense that they share this same leading exponent, with multiplicity $d_w$ in each.

**⟨1⟩1.** One has
$$
 \theta_2(r)\theta_4(r)
    =2q^{1/4}\prod_{j\ge1}(1-q^{4j})^2(1-q^{2j-1})^2 .
$$

> **⟨2⟩1.** For $z\ne0$,
> $$
> \sum_{n\in\mathbb Z}q^{n^2}z^n
>      =\prod_{j\ge1}(1-q^{2j})(1+z q^{2j-1})(1+z^{-1}q^{2j-1}).
> $$
> **Proof.** The product converges on compact annuli. Replacing $z$ by $q^2z$ multiplies it by $q^{-1}z^{-1}$ by cancellation, so the Laurent coefficients are the constant coefficient times $q^{n^2}$. The coefficient of $z^k$ in the factors containing positive powers of $z$ is $q^{k^2}/\prod_{j=1}^k(1-q^{2j})$ by subtracting the first $k$ odd numbers from the chosen increasing odd numbers and summing the remaining weakly increasing even increments by their successive differences. Thus before including $\prod_j(1-q^{2j})$ the constant is $\sum_{k\ge0}q^{2k^2}/\prod_{j=1}^k(1-q^{2j})^2$. This counts all integer partitions with weight $q^2$ per box. Split each Ferrers diagram at its largest upper-left square of side $k$. The right and lower remainders independently have at most $k$ rows or columns, with generating function $\prod_{j=1}^k(1-q^{2j})^{-1}$ by transpose and part counts. Counting all partitions by part sizes gives $\prod_{j\ge1}(1-q^{2j})^{-1}$. This fixes the constant to one.
>
> **⟨2⟩QED.** The denominator formula follows.
>
> **Proof.** Set $z=-1$ and $z=q$, multiplying the latter by $q^{1/4}$. Pair $(1-q^{2j})(1+q^{2j})=1-q^{4j}$.

**⟨1⟩2.** $P_R(r)=R P_{1/R}(1/r)$.

**Proof.** The periodic Gaussian $\sum_n e^{-\pi r(n+u)^2}$ has Fourier coefficients $r^{-1/2} e^{-\pi k^2/r}$ by integrating over the real line. Indeed the transform $J(\xi)$ of $e^{-\pi r s^2}$ with kernel $e^{-2\pi i \xi s}$ has $J'(\xi)=-(2\pi/r)\xi J(\xi)$ by integration by parts and $J(0)=r^{-1/2}$ by squaring the integral and using polar coordinates. The absolutely convergent Fourier series recovers the continuous periodisation by uniqueness (equivalently, convolve the difference with the nonnegative unit-mass kernels $|\sum_{j=0}^{N-1}e^{2\pi iju}|^2/N$ which tend uniformly to zero away from the integers). Evaluate at $u=0,1/2$ and exchange $r,1/r$ to obtain the transforms of $\theta_3,\theta_2,\theta_4$, respectively $\theta_3,\theta_4,\theta_2$ at $1/r$ times $r^{-1/2}$. Substitute in the definition.

**⟨1⟩QED.** The two traces and claimed spectral properties hold.

**Proof.** Step 1 gives $e^{-\pi r/4}P_R(r)$ a convergent expansion with nonnegative integer coefficients, constant one and positive remaining exponents bounded below by $\pi\min(1,R^{-2})$ in the $r$ variable. Counts on bounded exponent intervals are finite, and the product gives infinitely many terms. Step 2 and the first column in (25) give the spatial formula, with integral $d_w$. The leading behaviours at both ends follow by the same two steps. The positive heat kernels in both directions follow by summing rank-one kernels of exponentials. This verifies the asserted obstruction at the level of traces only.

### Scope for interaction selection

The principal unsolved estimates are (H), (G) and a bound such as (6) from a category-selected interaction. A specified geometric trial can be tested by one expectation of the larger local sum. Its energy cost must be measured with the factor $qn$ in (5), including the exact common subtraction. Even signed control at this precision is an additional assertion. The optimised scalar on sliding intervals is sharp, so it can also diagnose a missing fixed point. Compactness, a dilation average and two positive orientations have not been shown to supply that inequality. I have neither excluded every recurrent scale cycle from (R),(H),(G) nor constructed such a cycle inside those hypotheses.

DIL7a sometimes supplies tensor generator energies before the fixed-point step. No assertion here makes any specific branching matrix element nonzero. Genuine participation of fusion branching needs a marked estimate, for example a specified local branch tested after propagation between surviving inputs and outputs. No proof of local preparation or a common velocity follows from the trace comparisons. Under (R),(H),(G), T-B gives (II), [PR59 §3](../order-quantization.md) supplies all charged bottoms if (I) is obtained, and [PR68 §§2–4](../neutral-reconstruction.md) retains its separate hypotheses. The marked control in DIL5a requires local compression, and DIL6a uses preparation. These are additional conditions on the original interaction and the chosen maps. A spatial trace kernel with positive integer multiplicities alone contains no spatial isometry or reflected marked strip after changing scale. A proposed blocking must still verify the two cut forms at each contraction, as distinct from the limiting scalar kernels. None of these conclusions chooses one passing Hamiltonian for every category.
