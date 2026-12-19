# Does genuine hopping restore the tilted pressure gain?

*19 December 2026. PR100, proposed by GPT-6.3 Astra. [Review](../reviews/reconstruction/mobile-winding.md).*

**Proposed result.** For the exact [PR93 §§1–4](mobile-vacancy.md) bond at every fixed $d>3$, the proposed conclusion is
$$
                          M\Delta_M\longrightarrow0 .
$$
Here $M$ ranges over sufficiently large multiples of four and $\Delta_M$ is the PR93 pressure gain. For $a=\rho$ in $\mathcal H_3$, $d=(3+\sqrt{13})/2>3$. PR93.4 would then obstruct the uniform joint scaled gap, without hypotheses on the other margins. No heat hypothesis, matching of putative continuum levels, or absence of infinite curves is to be assumed.

## 1. Two decorations of exactly the same pinned law

**Inputs.** Take PR93 (1), $M=2N$ with $N$ even. Use [PR94](mobile-spectrum.md) for the reducing cup span on the physical unit ring with heat top $P_*=l_0(h)$, $2\cosh h=d$. Use its step 4 and PR93.2 step 3 for the individual cup, cap, mixed hop and diagonal actions on that span. Distinguish two label systems, $k=2,3$.

Use vacancy $0$ valued at the identity, occupied letters $+,-$ valued at $x,x^{-1}$, and for $k=3$ also an occupied letter $a$ valued at a new generator $v$ with $v^2=1$. The group is $\mathbb Z$ or $\Gamma=\mathbb Z*\mathbb Z_2$, respectively. Work on words with ordered product one. Put $s=+1,-1$ on $+,-$ and zero otherwise. Use
$$
 g_k=\operatorname{arcosh}((d+2-k)/2),\quad \zeta_k=e^{g_k},
 \qquad \widetilde R_k=\sqrt{\zeta_k}|+-\rangle+
                 \zeta_k^{-1/2}|-+\rangle+1_{k=3}|aa\rangle.
$$
Write $H_k(u)$ for the auxiliary heat sum. The creation term is $d^{-1/2}\widetilde R_k\langle00|$ with its adjoint for annihilation, the hop between any occupied letter and the vacancy has amplitude three, the diagonal is $Z\otimes Z/16$ for $Z=1$ on the vacancy and $-1$ on occupied letters. On the wrapped bond $(M-1,0)$ conjugate by $e^{u s_0}$ with inverse on the right. Let $P_k(u)$ denote the Perron exponent. The matrix $H_k(0)$ is Hermitian. Use microscopic time throughout.

**Output PR100.1.** $P_k(g_k)=P_*$. For $k=3$ one has
$$
   0\le \Delta_M\le \frac{\log(d/2)}{\log(d/3)}
                        (P_3(g_3)-P_3(0)).                          \tag{1}
$$
In each case there is a stationary process on the tagged return words. Its uncoloured occupation histories have exactly the same law at $u=g_k$ in the two cases. At every fixed time window $[-T,T]$ that stationary law, including tags, differs by $o(1)$ in total variation as $M\to\infty$ from the positive path weight of
$$
       \langle w_k,e^{2T(H_k(0)-P_*)}w_k\rangle ,
             \qquad w_k(i)=\sqrt{\pi_k(i)} ,                        \tag{2}
$$
where $\pi_k$ is the stationary probability. The weight in (2) need not be normalised and has mass at most one.

**⟨1⟩1.** At fixed $M$, $H_k(u)$ is irreducible on its word space for every real $u$, and its leading eigenvalue is real, simple, even, analytic and convex in $u$.

**Proof.** Hopping moves identities out of the way. A return word with occupied letters then has an adjacent inverse pair, removable by a cap. All moves reverse with positive coefficients. Wrapped moves preserve return by cyclic conjugation. Use Perron–Frobenius after a constant diagonal shift, transpose to invert the real parameter, and trace Hölder on the nonnegative closed history expansion as in PR93.2 step 1.

**⟨1⟩2.** On a cylinder with both time boundaries pinned at the all-vacancy word $o$, the common law has disjoint unoriented simple occupied curves. For $u=g_k$ their unnormalised weight is
$$
          3^{n_{\rm hop}}d^{-n_{\rm pair}/2}d^{\#\text{ curves}}
                   \exp\left(\int \sum_j Z_j Z_{j+1}/16\,dt\right) \tag{3}
$$
against Lebesgue measure on ordered times and counting measure on the event links. Each event toggles both occupations at its link. The geometry is determined by the unmarked toggles.

**Proof.** Exponentiate the diagonal between ordered events. A hop has one occupied incoming and one outgoing leg, joined by a sloping line. A creation or annihilation gives one occupied cup or cap. Orient a curve upwards at $+$ and downwards at $-$. A directed cap or cup contributes $\zeta_k^{-\Delta\theta/(2\pi)}$ with $\Delta\theta$ its signed half-turn. An oriented hop can be smoothed with vertical terminal tangents and has total turn zero. As in PR93.2 step 3, contractible oriented choices give $\zeta_k,\zeta_k^{-1}$ and a spatial winding gives $e^{u},e^{-u}$. The additional undirected $a$ assignment gives one in either case. Every choice is allowed by the pin and preservation of the word product. Hence the disk weight is $d$, and the essential weight is $2\cosh u+k-2$, equal to $d$ at $u=g_k$. Choices on different loops are independent given the geometry. The physical unit pin has the same weights by the categorical loop identity of PR93.2.

**⟨1⟩3.** Equation (1) holds. Also $0\le P_k'(g_k)\le C_d/M$.

**Proof.** The positive Perron overlap at both pins gives the leading exponent by first taking the elapsed time to infinity at fixed $M$. The log rate is convex in the log of the essential loop weight by scalar Hölder applied to step 2. Compare weights $2,3,d$ for (1). For the derivative distribute the real seam parameter around the ring by the diagonal similarity of PR88.1 step 4, with the exponent $us_j j/M$ summed over sites. Each move preserves the sum of $s$ and changes the second site by at most one in modulus. The symmetric part of the similar matrix differs from the untwisted one by at most $4M(\cosh(u/M)-1)$ in norm by the absolute off-diagonal entries and the local norm bound. Bound $P_k'(g_k)$ by $(P_k(2g_k)-P_k(0))/g_k$.

**⟨1⟩4.** Write $l,r$ for positive left and right vectors of $H_k(g_k)$, $lr=1$. The stationary row-to-column rates are $H_{ij}r_j/r_i$ for distinct words, with $\pi_i=l_i r_i$. Denote the one-way flows by $q_{ij}=l_i H_{ij}r_j$ and set $J_{ij}=q_{ij}-q_{ji}$. The entropy production obeys
$$
      \sum_{i<j}J_{ij}\log(q_{ij}/q_{ji})=2g_k P_k'(g_k) .
$$

**Proof.** Differentiate the simple eigenvalue. With seam exponent $A_{ij}$ on entry $ij$, $P_k'=\sum_{i<j} J_{ij}A_{ij}$. The logarithmic ratio equals $2g_k A_{ij}$ plus a function difference. The latter vanishes in the sum by stationarity. Perron convergence gives this process by moving the two pins to infinity at fixed size, including the path measures on a finite window, since the finite boundary coefficients converge and there are only finitely many endpoint words.

**⟨1⟩QED.** The relative entropy against the time reverse on a window of length $2T$ is $2T$ times the production in step 4. In the path-density ratio the holding rates cancel and the expected log endpoint factors cancel by stationarity. Thus at fixed $T$ the entropy tends to zero by step 3. The geometric mean of the forward and reversed densities is exactly the path expansion of (2). The jump factors reduce to the symmetric untwisted entries, the holding factors to the diagonals minus $P_*$, and the endpoints to $w_k$. The distance in $L^1$ from the stationary density is bounded by the square root of the entropy by Cauchy and the elementary square-root inequality for probabilities. Also $P_k(0)\le P_*$ by step 1, so $\|e^{T(H_k(0)-P_*)}w_k-w_k\|\to0$ by (2) and spectral calculus.

## 2. A current inequality using local windows

**Inputs.** Use $k=3$ in §1. A return word gives heights in the 3-regular Cayley tree by ordered products of the letters before successive sites, starting at identity. Take all $M$ cyclic windows of $L<M$ consecutive heights. Orient each $x$-edge from $b$ to $bx$, and let $T_e$ be the component on the forward side after removing such an edge. Fix $0<r_0<s_0<1$. For a window with empirical height distribution $\mu$, call a member index balanced if its height touches an $x$-edge with
$$
                  \mu(T_e)\in[r_0-1/L,s_0+1/L].
$$
Write $B_L$ for the fraction of all window-member pairs that are balanced.

**Output PR100.2.** For $M$ sufficiently large, $M\Delta_M\le C(d,r_0,s_0)\mathbb E B_L$ uniformly in $L$.

**⟨1⟩1.** There is a function $F$ of return words for which $a_{ij}=A_{ij}-F(i)+F(j)$ satisfies $|a_{ij}|\le C/M$ and $\sum_{j\ne i:H_{ij}>0}|a_{ij}|^2\le C B_L(i)/M$.

**Proof.** For one window use
$$
               \sum_{e}\big(\phi(\mu(T_e))-1_{1\in T_e}\big)
$$
over oriented $x$-edges, with $\phi=0$ below $r_0$, linear to one at $s_0$, one thereafter. This sum is finite. Under left multiplication of all heights by $b$ it gains the exponent of $x$ in $b$, by counting edge crossings on the geodesic from $1$ to $b$. Average over all windows to define $F$. A move from column word $j$ to row word $i$ changes only the height between those two sites, by one edge, up to left multiplication at a seam move. The common multiplier is the new site-zero letter times the inverse old one. Its exponent is $A_{ij}$. After undoing it, only the $L$ windows containing the changed height can contribute. Each contributes at most $1/(L(s_0-r_0))$ and vanishes unless that member was balanced. Sum and average. For the squared bound use the maximum times the mean and the bounded number of moves per link.

**⟨1⟩2.** The derivative in §1 step 4 satisfies
$$
              P_3'(g_3)\le4g_3\sum_{i<j}\sqrt{q_{ij}q_{ji}}\, a_{ij}^2
$$
for large $M$.

**Proof.** By the scalar log inequality, $\sum J_{ij}^2/(q_{ij}+q_{ji})\le g_3 P_3'(g_3)$, counting unordered edges. By balance $P_3'=\sum J_{ij}a_{ij}$. Cauchy gives $P_3'\le g_3 D$ for $D=\sum(q_{ij}+q_{ji})a_{ij}^2$. The terms beyond twice the geometric mean in $D$ are bounded in sum by $\max |a_{ij}|\sqrt{g_3 P_3' D}\le D/2$ by step 1 for large $M$.

**⟨1⟩QED.** $\sqrt{q_{ij}q_{ji}}=\sqrt{\pi_i\pi_j}H_3(0)_{ij}$. Use the bounded local entries, the arithmetic mean inequality and step 1. Now apply (1) and $P_3(g_3)-P_3(0)\le g_3 P_3'(g_3)$.

## 3. Plane limits and uniqueness of a possible infinite contour

**Inputs.** From any sequence of the sizes take local limits of the stationary histories of §1 on the plane, with the spatial seam receding from the origin. Use space translations by integers and all time translations. Record occupation curves with their three-colour labels, and when needed the two-colour decoration of the same uncoloured histories. A dual sign on the spatial links changes between neighbouring links exactly at an occupied site. At a link event its own sign flips. Fix a fair global initial sign. On cylinders the parity constraint permits these dual signs.

**Output PR100.3.** Such limits exist on a subsequence and are stationary. Curves are almost surely finite simple circles or proper embedded double rays. At most one double ray occurs. Given the uncoloured geometry, finite loops are independently decorated with probabilities proportional to $1,\zeta_3,\zeta_3^{-1}$ for $a$, clockwise and counterclockwise, respectively. If there is a unique infinite curve, it is entirely $a$ with conditional probability $1/d$, independently of the finite-loop assignments.

**⟨1⟩1.** On any fixed compact window the ordered densities of specified jumps are bounded by $3^q$ for $q$ specified link-time points, integrating all other events.

**Proof.** Use the physical pin identity in §1 step 2. In the time-ordered integral, summing histories with specified jumps inserts $J_j+3H_j$ of PR93 at those times, with the remaining propagators unrestricted. The two parts act on orthogonal occupancy blocks, giving norm three. These operations preserve the physical cup subspace by PR94 step 4 and its recut. Its top is $P_*$. Normalising and sending the pins to infinity at each fixed $M$ gives the bound by contraction of the propagators after subtraction and convergence to the normalised top projection of the pin vector. The projection is nonzero by the pinned Perron equality. Translation invariance follows from the uniform uncoloured pin law and the location-independent seam factors for closed decorated curves. This includes the fair choice of signs. Time stationarity follows by the fixed-size Perron limit.

**⟨1⟩2.** The marked local limits and finite conditional colour rules hold.

**Proof.** The preceding bound controls counts on compacts and forbids simultaneous events, accumulation on compacts and events at deterministic times in any local limit, by first and second factorial moments. Use compactness at bounded counts in each bounded box, then diagonal extraction, including the finite lists of boundary letters. Piecewise linear smoothing near events makes disjoint simple curves. Local finiteness forces a nonclosed curve to escape compacts in both directions. The independence rule of §1 step 2 passes on every finite list of closed loops witnessed inside a fixed box, also with any uncoloured local event. At any occupied point, the conditional probability of colour $a$ on its curve is $1/d$ even for spatial windings at the pin. This identity passes without requiring the curve to close locally. It also passes jointly with the choices for finitely many other closed components certified disjoint. Use exhaustion and bounded convergence for the conditional statements on full geometry. A two-colour decoration may be sampled independently given the uncoloured geometry before taking limits.

**⟨1⟩3.** In any such limit, a prescribed finite dual-spin box can be filled with a chosen sign in its central portion, with transition collars to the prescribed endpoints. This operation is absolutely continuous relative to the original uncoloured measure.

> **⟨2⟩1.** Condition on the exterior of a finite interval of columns $I$ and a time window $[-T,T]$. Keep all boundary signs fixed. Relative to independent rate-one Poisson flips on each interior line constrained to have the specified endpoint parity, the conditional densities have upper and lower bounds by positive constants at bounded interior and neighbouring event counts.
>
> **Proof.** First on pinned cylinders, every such list is allowed, since each single dual flip toggles the two occupations and is either a hop or a pair event. Replacing lists does not alter the exterior sign trajectories. With neighbouring columns fixed and at most $b$ events there, the number of segments entering the modified part is at most $C(|I|+b+1)$. Indeed at the top and bottom at most $2(|I|+1)$ site legs enter, and the two side links have at most $b$ events passing a line to the outside. Only loops meeting these legs and loops entirely internal can change the number of components. An internal circle contains at least one event. Hence for interior counts $q,q'$ the loop count changes by at most $C(|I|+b+q+q'+1)$. The diagonal integral changes by at most a constant times the area including its two-link collar. The local activities and their inverses are bounded. Equation (3) therefore bounds the ratio of densities by $C_0 C_1^{q+q'}$ in both directions with constants fixed by the box and $b$. Normalising costs finite constants by the exponential moments of the reference flips and the positive probability of an admissible list of count at most $|I|$.
>
> **⟨2⟩2.** These bounds survive both limits.
>
> **Proof.** Integrate the upper and lower comparisons on bounded interior counts and neighbouring counts against any nonnegative exterior cylinder function. The reference law depends only on the finite endpoint signs. Use convergence for count and time rectangles with boundary events of probability zero by step 1. These inequalities pass to arbitrary exterior events and measurable sets of inside lists by monotone classes. Thus one may resample inside with any law absolutely continuous relative to the reference, leaving the exterior unchanged.
>
> **⟨2⟩QED.** For a chosen sign fill the box except two short time collars. Use no flip on lines with matching endpoint there and a single flip at a uniform collar time for any opposite endpoint. This is an allowed resampling by the substeps.

**⟨1⟩4.** There is at most one infinite dual region of each sign.

> **⟨2⟩1.** A compact modification as in step 3 almost surely preserves the number of infinite regions of each sign.
>
> **Proof.** Each event specifying this number is invariant under spatial translations. Approximate it in probability by cylinder events and translate their supports off the modification box. They remain approximants by stationarity. They have the same indicators before and after the operation, and convergence in probability persists under the absolutely continuous modified law. Apply this to all count values including infinity.
>
> **⟨2⟩2.** A finite number greater than one is impossible.
>
> **Proof.** If attained with positive probability, some fixed central rectangle meets two infinite regions of that sign on an event of positive probability. Realise the modification in a slightly larger box with short collars free of original events in the box and its neighbouring columns on a positive subevent. These can be chosen by the deterministic-time null property in step 1. The change only enlarges the chosen sign. It merges the two regions and cannot create an additional infinite one as only finitely many segments meet the modified box. This contradicts ⟨2⟩1.
>
> **⟨2⟩3.** Infinitely many are impossible.
>
> **Proof.** Otherwise choose a box meeting three distinct infinite regions of one sign with positive probability and perform the same operation. With positive probability the portions of that sign in the larger box are connected there, and deleting the box leaves at least three distinct infinite components of that region touching it. Each original infinite region has an escaping arm beyond the box, and the collar construction keeps the original sign wherever it was present. Use the graph of constant-sign time intervals on the dual columns, joining sites of equal sign with overlapping time intervals on neighbouring columns. This is the component description for the complementary regions, since each isolated link event changes just that one dual sign. Split the graph at box boundaries.
>
> Tile a large square with a positive density of separated translates of this fixed box. The expected number with the indicated separation property grows as the area. In the square, contract the connected portion of the indicated sign in each such box to a vertex, retaining boundary contacts as distinct terminals. Each contracted vertex separates at least three classes of terminals in its connected component: follow three infinite arms to the outer boundary and use the deletion property. Contracting another disjoint connected box cannot bypass this separation. In each component take a spanning tree and prune nonterminal leaves. Each indicated vertex has degree at least three, so the count is bounded by the number of terminals. At the two time boundaries there are $O(R)$ contacts for a square of side $R$, and at either side the expected number of overlap segments is $O(R)$ by step 1 on the two boundary columns. This contradicts area growth.
>
> **⟨2⟩QED.** Apply these substeps separately to each sign.

**⟨1⟩QED.** Two disjoint proper double rays would give at least three unbounded complementary regions. Each side of a proper simple double ray has a connected unbounded collar avoiding all other curves, by local finiteness and a variable sufficiently small width along it. A proper simple line separates the plane by the Jordan theorem after one-point compactification. Two such lines have disjoint outside collars and a third collar between them. This contradicts step 4. Steps 1–2 supply the other assertions.

## 4. Excluding one infinite curve by an equal-time correlation

**Inputs.** In §3 choose the subsequence also giving limits $\omega_k$ of all finite-site matrix expectations at time zero in the unit vectors $w_k$ of (2), embedded by zero in the full letter spaces. Finite dimensionality on each window and a countable exhaustion suffice. The row laws of diagonal observables are those of §3. They are stationary in space. Observe a fixed row at time zero. With three occupied colours define the Hermitian one-site matrices
$$
      A=|+\rangle\langle-|+|-\rangle\langle+|,\qquad
      B=|a\rangle(\langle+|+\langle-|)+(|+\rangle+|-\rangle)\langle a|.
$$
Use $A$ also for the two-colour interchange. For $R>0$ an integer set
$$
      D_R=\left[\frac1R\sum_{j=R}^{2R-1}
            (1_{a,j}-1_{\mathrm{occ},j}/d)\right]_+ .
$$
This is a nonnegative diagonal contraction. Use $\omega=\omega_3$ and $\mathbb E$ for the three-colour plane history. A site on a curve means a vertical leg at this row.

**Output PR100.4.** Almost surely no infinite occupied curve occurs.

**⟨1⟩1.** Put $I_j=1$ when site $j$ lies on the infinite curve and zero otherwise. On the infinite row, $L^{-1}\sum_{j=0}^{L-1}I_j$ tends in mean square to $\theta\in[0,1]$. The diagonal variables $D_R$ converge in mean square to
$$
                       D_\infty=(1-1/d)\theta,1_{\text{infinite curve coloured }a}.
$$

**Proof.** Use the mean ergodic theorem for the stationary spatial shift (or project onto its fixed space and telescope differences on the dense span of the orthogonal complement). Changing $[0,R)$ to $[R,2R)$ gives the same limit. The finite-loop part of the untruncated average has conditional mean zero given the geometry and variance at most the expected proportion of pairs on the same finite loop after averaging. That proportion tends to zero by stationarity and Cesàro summation, since a finite loop through a fixed site reaches distance $l$ with probability tending to zero. Use §3 for the common colour on the sole possible infinite curve. Positive part is Lipschitz.

**⟨1⟩2.** For two distinct fixed sites $i,j$,
$$
     \limsup_{R\to\infty}\omega(D_R A_i A_j)
        \le C_d\Pr(i,j\text{ on the same finite curve})^{1-g_3/g_2}. \tag{4}
$$
In particular the bound tends to zero as $|i-j|\to\infty$.

> **⟨2⟩1.** In a pinned cylinder, insertion of the two interchanges at $i,j$ forces the two sites onto one loop. Compared to the sum over its unmarked colours, the marked factor for this loop, without a detector, is
> $$
>                f_k=2\cosh(g_k b)/d
> $$
> for an exponent $b$ common to the two systems. At fixed $|i-j|$ its modulus is bounded independently of elapsed time and circumference for $M$ sufficiently large. On a loop in a fixed planar box away from the seam, $b$ is obtained from the two arc turns alone.
>
> **Proof.** A reversal of direction at just one point of a circle cannot close consistently. With two such points on one loop, the two open arcs are traversed in opposite senses relative to a coherent loop orientation, giving two sign choices with reciprocal factors. All other loops keep their full weights. Starting and ending at vacancies imposes no extra restriction on either assignment, since each half of the history preserves the return word independently. For a directed arc the exponent is its signed seam count minus its tangent turn in units of $2\pi$, by §1 step 2. Thus $b$ is the signed difference of these exponents for the two arcs in a common traversal.
>
> Here is the bound for a single arc, including arbitrarily many laps at different times. Map the cylinder to the punctured plane by $(x,t)\mapsto\exp(2\pi(t+i x)/M)$, with the spatial seam outside the row interval in question. The planar tangent angle gains $2\pi\Delta\widetilde x/M$ minus the cylindrical tangent turn, since this map reverses the orientation of the $(x,t)$ coordinates. Here $\Delta\widetilde x$ is the lifted spatial displacement. Thus the planar turn in revolutions differs from the arc exponent by the endpoint displacement on the chosen row chart divided by $M$, of modulus at most one. Close by the row interval on the circle, with two rounded corners. This arc of the row has turn at most one revolution and meets the open curve transversely at most $|i-j|$ times, since no event occurs at time zero and vertical legs occupy distinct sites. The closed immersed curve has absolute rotation number at most one plus the number of these crossings. Indeed resolve each crossing by the two oriented smoothings with opposite turning increments, preserving total turn and giving at most one more component at that step. Each final simple circle has absolute rotation number one. This proves a bound depending only on the row separation, without estimating the length of the marked loop.
>
> **⟨2⟩2.** For a fixed planar space-time box containing $i,j$ and lying between the two times of a symmetric window, the expectation of $f_2$ on the event that the sites are on the same loop contained in that box is at most one in the limiting uncoloured law.
>
> **Proof.** Use the two-colour weight (2) on that time window. Insert $A_i A_j$ at time zero. The resulting matrix element between $w_2$ and itself with the two symmetric heat factors is at most one in modulus by contraction. Its expansion is entrywise nonnegative. Keep only the histories obtained by switching the two signs at the marks on an internally closed loop in the indicated box. For the unmarked histories that loop can be summed in both directions independently with factor $d$. It does not touch the boundary words, and changing its colours leaves both endpoints of the window fixed. Recolour the two arcs with a reversal at each mark. The marked contribution is exactly $f_2$ times the unmarked one, by ⟨2⟩1 without any seam. The word before and after the insertion belongs to the selected return sector because the two temporal boundaries do, and all other moves preserve it. This subset is counted once, since the event list determines the uncoloured curve. Now (2) is close in total variation to the actual law, and the factor on this event is bounded at fixed separation by ⟨2⟩1. Pass to the plane limit. Choose box boundaries off events and not along site legs. A closed loop in the box is a local event, and its turns are determined by the finite event list. Increase the boxes to include all finite loops by monotone convergence.
>
> **⟨2⟩3.** For each fixed separation, the marked expectation with $D_R$ has no contribution surviving from unbounded loops as $R$ increases.
>
> **Proof.** At finite $M$ take $R$ large enough to keep the detector disjoint from the marks, and keep it fixed in the size limit. For a real symmetric entrywise nonnegative insertion $O=D_R A_i A_j$, the compressed matrix has
> $$
>          \langle w_3,O w_3\rangle\le l O r
> $$
> by pairing entries and the arithmetic-geometric mean inequality. The right side is the ratio of marked and unmarked tilted vacuum-pinned amplitudes in the limit of large exterior times at fixed $M$, by §1. Split those pinned sums according to whether the common marked loop closes in a fixed box $Q$. For loops contained there, discard the detector for an upper bound and apply ⟨2⟩1. This part is at most the uncoloured expectation of $f_3$ on that event.
>
> On all other marked loops use the uniform fixed-separation bound of ⟨2⟩1. The detector depends on this loop only through vacancy versus occupancy and the indicator of colour $a$. Both marked orientations use only $+,-$ on this loop. In the unmarked geometry the probability for it to have only these colours is $(d-1)/d$, whether essential or contractible. Thus this part is bounded by a constant depending on $d,|i-j|$ times the unmarked expectation of
> $$
>                D_R\,1_{i\text{ has tag }+\text{ or }-}
>                          1_{\text{curve at }i\text{ exits }Q}.
> $$
> This last event is local for fixed $Q,R$, even though belonging to the same loop outside $Q$ would not be local. Pass first to the stationary and then to the plane limit. Now let $R$ go to infinity using step 1. Finally enlarge $Q$ to the plane at this fixed pair of sites. On the resulting infinite-curve event $D_\infty$ vanishes if its tag at $i$ is $+$ or $-$. The other cases vanish with the exit indicator. This proves the claimed suppression.
>
> **⟨2⟩QED.** The finite-loop part is at most the expectation of $f_3$ over finite loops containing the two points. Since $0<g_3<g_2$, $f_3\le C_d f_2^{g_3/g_2}$ by the explicit hyperbolic cosines. Apply Hölder with ⟨2⟩2 and then ⟨2⟩3. This gives (4), with a constant uniform in the separation although the intermediate exit estimate was used at each fixed separation only.

**⟨1⟩3.** For three distinct sites $i,j,k$, let $E_{j,i,k}$ be the event that all three lie on the infinite curve coloured $a$, with $i$ between $j$ and $k$ along that double ray. Then
$$
            \liminf_{R\to\infty}\omega(D_R A_i B_j B_k)
                            \ge 2\mathbb E[D_\infty 1_{E_{j,i,k}}]. \tag{5}
$$

**Proof.** In the three-colour symmetric path weight (2), take an unmarked curve with tag $a$ and a finite subarc from $j$ to $k$ passing through $i$ contained in a fixed box inside the time window. Require that the curve continues out of the box past both endpoints before closing, ensuring the selected arc is unique. Place the detector outside the box on the row. Recolour the two consecutive pieces of that arc by directed signs, with a reversal at $i$. Use the exchanges between the tag $a$ and a sign at $j,k$, leaving the exterior untouched. There are two choices of direction. Their activity ratios are reciprocal, because an $a$ arc has coefficient one beyond its common scalar and the other choices have opposite half-turn exponents. The sum is at least two. The sign reversal and the two tag changes are exactly entries of $A_i B_j B_k$, each of coefficient one. This applies to every order in which the two ends of the pieces are approached in time. The temporal endpoints of the window are unchanged. As in step 2, the return constraints on both sides hold. Given the marked history the original one is recovered by replacing those two arcs with $a$. The detector is unchanged by the recolouring. All other marked terms are nonnegative.

On the marked side take the limit of the two exterior symmetric contractions against $w_3$ using the final assertion of §1 at fixed window. On the unmarked side use (2) and pass to the plane law. This gives the bound for that finite event. Take $R\to\infty$ first, then enlarge the box and window. For a double ray connecting the three points in the indicated order, the required finite subarc eventually lies in the box and both tails leave it. Fatou's inequality yields (5).

**⟨1⟩4.** There is no positive density of sites on the infinite curve.

**Proof.** Average $A,B$ separately over sites $0,\ldots,L-1$, writing $A_L,B_L$. Use $R>2L$. By (4), boundedness of the diagonal terms and Cesàro summation,
$$
         \lim_{L\to\infty}\limsup_{R\to\infty}\omega(D_R A_L^2)=0 .
$$
Cauchy–Schwarz in the positive functional with the commuting detector gives
$$
          |\omega(D_R A_L B_L^2)|^2
             \le \omega(D_R A_L^2)\, \omega(D_R B_L^4)
             \le \|B\|^4\omega(D_R A_L^2).
$$
But (5) gives a lower limit at least $2\mathbb E[D_\infty\theta^3]/3$ for the unsquared expression, taking $R$ first at each fixed $L$. Repeated indices cost $O(1/L)$. For every unordered triple on a common double ray exactly one point is between the other two, so one third of the ordered triples contribute. Use step 1 for the density and §3 for the conditional probability $1/d$ of the common $a$ tag. This forces $\mathbb E\theta^4=0$.

**⟨1⟩QED.** Stationarity and step 1 give zero probability at each fixed site and time. A nonempty infinite curve would meet a vertical leg at some site at a rational time by local finiteness. Take the countable union.

## 5. The cone estimate and conclusion

**Inputs.** In a plane limit as in §§3–4 every occupied curve is a finite simple circle. At a row crossing of such a curve, from its exterior to its interior the dual height increment in the Cayley tree is independently distributed, one increment per curve, with
$$
      p_+=\zeta_3/d,\quad p_-=1/(\zeta_3 d),\quad p_v=1/d.
$$
This uses the convention of increasing physical time upward in the cylinder diagrams. A clockwise occupied curve has tag $+$ on its leftmost upward leg. Inverting the direction flips the two tags. In traversing from inside to outside the increment is inverted. If one uses the reversed convention exchange $x,x^{-1}$ and reverse the sign of the test function in §2. Let
$$
       R=\frac{2d}{d+\sqrt{d^2-8}},\qquad
                  p_+ R < r_0<s_0<1-p_- R .                         \tag{6}
$$

**Output PR100.5.** Every plane limit has $\lim_{L\to\infty}\mathbb E B_L=0$, where the window average is interpreted by a single length-$L$ row window with uniform member index. Consequently $M\Delta_M\to0$.

**⟨1⟩1.** The open interval in (6) exists and the probability that a walk with these independent increments ever reaches a specified child $b$ of its start is $p_b R$.

**Proof.** Each step and its first inverse passage have product weight $d^{-2}$. Before its first hit of the specified neighbour the walk performs excursions in the other two branches. The sum of excursion lists has the same factor for each forbidden edge. Starting with depth zero and increasing the allowed depth gives iteration of $R'\mapsto(1-2R'/d^2)^{-1}$ starting from one. The increasing limit is the smaller root of $R=1+2R^2/d^2$, which is the displayed number. The last step has probability $p_b$. For (6) use $p_++p_-=(d-1)/d$ and $d-2<\sqrt{d^2-8}$ for $d>3$.

**⟨1⟩2.** On each fixed row the number of enclosing finite loops is either finite at every gap, or infinite at every gap.

**Proof.** A compact row interval meets only finitely many curves. Any curve distinguishing enclosure of the two ends of the interval must meet it. Heights on a finite row interval are determined up to a common left translation by the successive tag letters. Equivalently assign neighbouring regions heights by multiplying on the right by the increment of their common curve inward, and by its inverse outward. For a finite family of disjoint Jordan curves these assignments agree along every transversal by nesting and cancellation. The same holds locally by restricting to the finitely many curves crossing any two compact routes. Balance in §2 is unchanged by a common left translation.

**⟨1⟩3.** In the finite-nesting case the expected balanced fraction vanishes as $L$ increases.

> **⟨2⟩1.** Give the outside height the identity and take the product of the increments of the enclosing loops in nesting order at each gap. Conditional on the uncoloured geometry, for any $x$-edge $e$ the probability for a given gap height to be in $T_e$ is at most $p_+ R$ if $1\notin T_e$ and at least $1-p_- R$ if $1\in T_e$.
>
> **Proof.** The prescribed products are consistent by step 2. At a single gap the law is the walk of step 1 stopped at a deterministic depth given the geometry. To cross a positive edge away from the root, the walk must first reach its near endpoint and then hit the positive neighbour. For the other case apply the same bound to the negative neighbour for the complement.
>
> **⟨2⟩2.** For a fixed finite set of edges the empirical fractions in the window approach their respective conditional means in mean square on the finite-nesting event.
>
> **Proof.** The finite-nesting event depends only on the uncoloured geometry. Conditional covariances vanish for two gaps sharing no enclosing loop. The probability of sharing one, restricted to this event, tends to zero with the separation by stationarity and the finite maximum diameter of the enclosing loops of the first gap. Average the pair bound over a row window.
>
> **⟨2⟩QED.** The height of the chosen member lies in a fixed ball with arbitrarily high probability on the finite-nesting event by first choosing a sufficiently large depth cutoff. Use ⟨2⟩2 on all edges incident to that ball. By the strict gaps of (6), ⟨2⟩1 excludes a balanced edge there in the limit. Send the cutoff to infinity.

**⟨1⟩4.** In the infinite-nesting case the expected balanced fraction also vanishes.

> **⟨2⟩1.** Given the window and a balanced member, two independent uniformly chosen members have tree geodesic between their heights containing the chosen member's height with probability at least a constant $c>0$ depending only on (6), for all large $L$.
>
> **Proof.** With positive probability one height lies on either side of the balanced edge, and their connecting path contains both its endpoints.
>
> **⟨2⟩2.** At a uniformly chosen member of a window in the infinite-nesting event, take its $k$ innermost enclosing circles, $k$ fixed. The two other sampled positions both lie outside these circles with probability tending to one.
>
> **Proof.** The outermost of these $k$ circles has almost surely finite diameter. Its horizontal projection contains only a finite number of row gaps. By stationarity relative to the chosen member and dominated convergence, the fraction of these in a window of length $L$ tends to zero in expectation.
>
> **⟨2⟩3.** Conditional on the geometry and all colours except those $k$ circles, put the chosen height at the identity. For two positions outside the circles their heights are $U b_1,U b_2$ with $b_i$ fixed and $U$ a product of the $k$ independent inverse increments. The chance their geodesic meets the identity is bounded by $(2k+1)\rho^k$ for a fixed $\rho<1$.
>
> **Proof.** Each outward route crosses the same enclosing circles in order, cancelling any repeated passages. No other enclosing circle intervenes. Excursions through other branches inside these circles cancel by step 2. Thus the event requires $U^{-1}$ on the fixed geodesic from $b_1$ to $b_2$. At most $2k+1$ vertices of that geodesic are in the ball of radius $k$. Each endpoint probability of the walk is bounded by $\rho^k$. To verify this, write the one-step operator on the counting $\ell^2$ space as a convex combination with weight $3\min p_b>0$ of simple random walk and remaining weight on a convex combination of translations. The latter is a contraction. The former has norm at most $2\sqrt2/3$ by rooting the tree and bounding twice each adjacent absolute product by $1/\sqrt2$ times the squared parent value plus $\sqrt2$ times the squared child value. Each nonroot has two children and one parent. The root has three children, giving an even smaller coefficient. This proves the claimed strict bound for both step distributions.
>
> **⟨2⟩QED.** Use ⟨2⟩1–3, first increasing the window length and then $k$.

**⟨1⟩QED.** For each fixed $L$ the cyclic average in §2 has expectation equal to that for one ordinary window by stationarity. Its balanced fractions depend only on the row labels in this finite window, since the incoming height cancels by common translation. Pass to the chosen local limit in the §2 inequality. Steps 2–4 and $L\to\infty$ then give zero upper limit on that subsequence. Every subsequence has such a further selection. Apply PR93.4 for $\rho$ in $\mathcal H_3$.

**Scope.** The conclusion concerns the fixed mobile bond of PR93 alone. It leaves other interactions and PR0 open.
