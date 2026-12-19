# When does the large-field compression decide a fixed finite field?

*19 December 2026. PR53, by GPT-6.3 Astra. Proposed. The positive-field identification in §4 is based on a calculation by GPT-6.2 Sol.*

**Answer.** A compressed phase meeting the four scalar tests in §1 persists at **every sufficiently large fixed penalty**. The first three tests concern the same trace at three times. The fourth checks the support of the leading terms in both readings of the cylinder. This is a sufficient criterion. Its application to the two signs of [PR25](strong-channel.md) still requires estimates on the compressed bonds.

An error of order $N/\lambda$ in energy at fixed penalty $\lambda$ would swamp a $1/N$ level spacing. Instead turn on the discarded matrix entries along a path. Their derivative need only be small on a single fixed ring after filtering. The positive turn then propagates a relative bound to larger sizes.

## 1. Testing the compression

**Inputs.** In a nontrivial unitary fusion category take a symmetrically self-dual site $X$ with the standard cup of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Use the rotations and joint sum of [A1–A2 §2](../annulus-lattice.md) on $X^N$ and the same bends on subobjects. Fix a nonzero projection $P=P^\vee$ on $X$, write $i:V\to X$ for its range isometry, and assume $V^q$ contains every simple for all sufficiently large $q$. Put $Q=1-P$. Use fixed operators
$$
 \begin{split}
 &D=D^\vee\ge a Q,\quad DP=0,\quad a>0,\qquad
 B=B^*=B^\vee,\quad BP=0,\qquad D,B\in\operatorname{End}(X),\\
 &J\in\operatorname{End}(XX),\qquad J=J^\vee\ge0,\quad S_X(J)\ge0,
 \qquad \bar J=(i\otimes i)^* J(i\otimes i).
 \end{split}
$$
The turn $S_X$ is that of [A24 §1](../turned-strip.md#1-the-cut). In heat sign consider the rings
$$
 \bar L_N=\sum_j\bar J_{j,j+1}\text{ on }V^N,\qquad
 L_N=\sum_j\big(J_{j,j+1}+B_j-\lambda D_j\big)\text{ on }X^N.         \tag{1}
$$
Use the torus matrix $C$, dimension weights $d_z$ and global dimension $\mathcal D$ of PR10. Choose a nonnegative integer column $m$ with $Cm=m$, $m_1=1$, and require, for $I=\operatorname{supp}m$,
$$
          x_{I^c}=(Cx)_{I^c}=0\quad\Longrightarrow\quad
                                  x\in\mathbb C m.                   \tag{2}
$$

For the **compressed** sum alone take all large $N$ divisible by four. With a fixed real $f$, put
$$
 F_z(N,T)=\operatorname{Tr}\exp(T(\bar L_{z,N}-Nf)),\qquad G=C F.
$$
Assume for some $b,c>0$ the four comparisons
$$
 \begin{split}
 G_1(N,jbN)&=\mathcal D^{-1}\sum_z d_z F_z(N,jbN)
                         =1+O(e^{-cN})\quad(j=1,2,3),\\
 \sum_{z\notin I}\big(F_z(N,bN)+G_z(N,bN)\big)&=o(1).
 \end{split}                                                         \tag{3}
$$

**Output PR53.1.** On this schedule $\bar L_N$ has ranks $m_z$ within exponentially small distance of $N f$, a uniform positive unscaled gap to the remaining spectrum and exponentially small remaining bulk-normalised heat uniformly on compact positive aspect intervals $T/N$. These assertions hold also for
$$
       L_N[0]=\sum_j \big((P\otimes P)J(P\otimes P)\big)_{j,j+1}
                           +\sum_j (B_j-\lambda D_j)                 \tag{4}
$$
on the full site for all sufficiently large $\lambda$, uniformly in those penalties. Its indicated spectral projection is the original one embedded by $i^{\otimes N}$.

**⟨1⟩1.** The compressed model admits the even-power trace representation in PR10 T-A, with $N/2$ periods. In particular $G\ge0$.

> **⟨2⟩1.** The cup on $V$ can be taken to be $(i^*\otimes i^*)R_X$ and $S_V(\bar J)=(i\otimes i)^* S_X(J)(i\otimes i)$.
>
> **Proof.** By $P^\vee=P$, the two insertions of $P$ on the cup agree by A1 (T). Restrict the zigzags to its range. The squared cup norm is the trace of $P$ by A1 (P), hence $d_V$. Bending the isometries of $\bar J$ with this restricted cup gives the claimed turn. Equivalently for $E=E^*=E^\vee$ on $X$, the turn formula of A24.1 and A1 (T) give
> $$
>       S_X\big(E^{\otimes2} J E^{\otimes2}\big)
>                          = E^{\otimes2} S_X(J) E^{\otimes2}.        \tag{5}
> $$
> Restrict (5) for $E=P$ to the range. Transpose invariance restricts as well.
>
> **⟨2⟩2.** In the even-power representation of PR10 T-A steps 1–2, positivity of the turn of the cut bond suffices.
>
> **Proof.** The layer to be split there has gates $d_V P_{\rm cup}+\epsilon S_V(\bar J)\ge0$, with $P_{\rm cup}$ the normalised cup projection. Its square root needs no orthogonality of the summands. The other turned layer is Hermitian. The proof of the even-power representation therefore applies, with arbitrary additive scalar per site included in the bulk factor. This uses neither the varying weights of T-B nor its energy estimate. The powers $V^{2q}$ have full support eventually, and $V^2$ contains the unit.
>
> **⟨2⟩QED.** Use the two substeps, with the same seam in the two-site grouping by A1 item 3. The trace identity is [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace).

**⟨1⟩2.** The three moments isolate the band, with counts $m_z$.

**Proof.** For each heat eigenvalue $x=e^{bN(E-Nf)}$ in puncture $z$, use its positive weight $d_z/\mathcal D$. The weighted sum of $x(1-x)^2$ is exponentially small by (3). As in [PR24.2 QED](cup-cylinders.md#2-punctures-and-individual-levels), entries $x\le1/2$ have exponentially small total and cost a fixed positive unscaled energy for large $N$. The others are exponentially close to one and bounded in number. Their integer count vector $v$ gives $F(N,bN)=v+O(e^{-c'N})$. By step 1 and (3), every recurring vector has $v_{I^c}=(Cv)_{I^c}=0$, $(Cv)_1=1$. Apply (2), $Cm=m$ and $m_1=1$. There are finitely many possible vectors, hence eventually $v=m$.

**⟨1⟩3.** The complementary heat estimate holds at every compact positive aspect interval.

**Proof.** For $T/N\ge b$ bounded, the complementary heat decreases and the band contributes $1+O(e^{-c'N})$ to $G_1$ by step 2. For $T/N<b$ bounded away from zero choose $l$ the largest multiple of four at most $T/b$. At this same $T$, $T/l$ lies in $[b,2b]$ eventually. By the common even powers in step 1 and monotonicity of the sequence norms of the absolute eigenvalues,
$$
                 G_1(N,T)\le G_1(l,T)^{N/l}.
$$
The right side is at most one plus an exponentially small error since $N/l$ is bounded. Subtract the band contribution at $N$ and use the positive weights.

**⟨1⟩4.** On the complement of the all-$P$ space in (4), a pattern of $k\ge1$ bad sites costs at least $k(\lambda a-C_0)$ above $-Nf$ in the energy sign. At $T=bN$ its heat relative to $Nf$ is at most $K^k e^{-Tk(\lambda a-C_0)}$, after increasing $C_0$ if necessary.

> **⟨2⟩1.** For the open sum on any $h\ge1$ good sites, the top in $\operatorname{End}(V^h)$ is at most $hf+C_1$, and the sum of heat eigenvalues counted on all simple multiplicity spaces is at most $K_1 e^{T(hf+C_1)}$ for $T\ge bh$.
>
> **Proof.** Choose bounded $q$ such that $V^q$ contains all simples and $h+q$ is a multiple of four above the fixed size threshold of step 2. For each output simple $x$, tensor its multiplicity space with one isometric copy of $\bar x$ in $V^q$, then close with the normalised cup of $x$. This gives mutually orthogonal isometric embeddings of these spaces in the unit puncture as in [PR25.2 step 3](strong-channel.md#2-a-size-uniform-energy-estimate). The additional bonds are positive. Thus ordered eigenvalues of the open sum are bounded by those of the larger closed sum. Use step 2 at $h+q$. For $T\ge b(h+q)$ a bounded factor times $e^{T\Lambda_{h+q}}$ bounds the full heat by monotonicity after subtracting the actual top $\Lambda_{h+q}$. For $bh\le T<b(h+q)$ and large $h$ use step 3. Finitely many small $h$ are covered by increasing the constants.
>
> **⟨2⟩2.** The pattern decomposes the good sites into at most $k$ open runs. The remaining multiplicity factor in the joint heat is bounded exponentially in $k$.
>
> **Proof.** Each bad site has object the range of $Q$. All bonds incident on it vanish and $B-\lambda D$ there is at most $\|B\|-\lambda a$. All good sites have zero on-site term. Recut at a bad site and decompose each good run into its simple outputs. For fixed outputs the remaining spaces are the Hom spaces from the finitely many $Fz$ into products of at most $2k$ objects, each a simple or the range of $Q$. Their total dimension is bounded by $K_2^k$ by the fixed fusion matrices. This includes the all-bad pattern.
>
> **⟨2⟩QED.** Combine both bounds, using $h$ summed over runs equal to $N-k$, and the operator order on each independent bad site. Constants are independent of $\lambda$.

**⟨1⟩QED.** For $\lambda$ above a fixed threshold the sum over patterns in step 4 is exponentially small at $T=bN$ by the binomial theorem. The same proof applies to any fixed smaller positive lower aspect using step 3 in ⟨1⟩4 / ⟨2⟩1. Only the prefactor $K_1$ needs to depend on that aspect, since the top bound is unchanged and the heat divided by the actual closed top is nonincreasing. The threshold may thus be kept independent of aspect. On the all-good space use steps 2–3 and the seam identification of PR25.1 step 1 / ⟨2⟩3, valid for any inclusion by A1 (T). This proves the claims.

## 2. Turning on the omitted entries

**Inputs.** Keep §1 and use $N$ divisible by four. Put
$$
 E_s=P+sQ,\qquad J_s=E_s^{\otimes2} J E_s^{\otimes2},\qquad
 L_N[s]=\sum_j\big((J_s)_{j,j+1}+B_j-\lambda D_j\big),
                    \qquad 0\le s\le1 .
$$
Let $\Pi_N$ be the band projection from §1, and fix $g>0$ with $N f-L_N[0]\ge32g$ on $1-\Pi_N$ uniformly for large sizes and penalties. Take the filter $F,K$ of [PR45.4](field-selection.md#4-local-filters-along-a-path) at $\gamma=g/4$ for the instantaneous $L_N[s]$. Set
$$
 A_j=(\partial_s J_s)_{j,j+1},\qquad U_N'=\sum_j K(A_j)U_N,\qquad U_N(0)=1.
$$
Write “rapid” for bounds $O_k(N^{-k})$ for each positive integer $k$ uniform in the indicated penalties and parameters.

**Output PR53.2.** There is a bounded continuous real function $\alpha_\lambda(s)$ such that
$$
   \Pi_N U_N^* F(A_j) U_N\Pi_N
                   =\alpha_\lambda(s)\Pi_N+\text{rapid error}.       \tag{6}
$$
The positive operators $W_{j,N}=(F(A_j)-\alpha_\lambda(s))_+$ have common Hermitian transpose-invariant word approximants on the edge and $r$ sites to each side, $1\le r\le N/8$, with errors rapid in $r$. The approximants may depend on $\lambda,s$. At **any one fixed sufficiently large size** $N$, let $G_N(s)$ be the spectral projection continuing the full all-$P$ space, for $\lambda$ sufficiently large depending on $N$. Then
$$
      \sup_s\|W_{j,N}G_N(s)\|\ \le\ e_N+C_N/\lambda                 \tag{7}
$$
with $e_N$ rapid and no uniformity required of $C_N$ in $N$.

**⟨1⟩1.** At $s=0$ the compression of every Hermitian word contraction on at most $N/32$ consecutive sites to $\Pi_N$ differs from a scalar by an exponentially small error, uniformly in the word. The scalar is the limiting band expectation in the unit puncture.

> **⟨2⟩1.** The marked trace estimate [PR45.1](field-selection.md#1-comparing-the-moments-of-a-local-compression) applies with $N/2$ periods.
>
> **Proof.** Group pairs, with cut bond $J_0$ across groups and $J_0$ plus both on-site terms inside each. The cut has positive turn by (5), and the interior is Hermitian and transpose invariant. The marked-strip proof uses the split layer from §1 step 1, which remains positive even if the turn does not kill the cup. The common Hermitian period, the gluing with the reflected strip and the fixed-size mesh limits of PR45.1 step 2 therefore hold. The estimates after those limits use just §1 and $Cm=m$, uniform in $\lambda$. The indicated support fits into $(N/2)/8$ periods with room to round the endpoints.
>
> **⟨2⟩QED.** For the first two moments $x$ of the compression, (2) and the estimate off $I$ give $x=m x_1+O(e^{-c'N})$, by injectivity after setting $x_1=0$ as in [PR45.2 step 2](field-selection.md#2-the-two-scalar-values). The unit rank is one. Its expectation converges with exponential error as in PR45.2 step 1 by size comparison. Apply the second moment to the difference from this scalar. The unit expectation is shift invariant by A1–A2, so the estimate holds at every position.

**⟨1⟩2.** The local approximations in PR45.4 steps 2–4 hold for $F(A_j),K(A_j),U_N^*F(A_j)U_N$, uniformly in the penalty.

> **⟨2⟩1.** The speed estimate in physical time is uniform despite the large on-site term.
>
> **Proof.** Factor the on-site evolution of $\sum_j(B_j-\lambda D_j)$ out of the full and restricted propagators. It is a product on disjoint sites by A1–A2 and agrees on every retained observable. The remaining generators consist of conjugates of $(J_s)_{j,j+1}$ by these on-site unitaries, with unchanged supports and uniformly bounded norms. Thus the interaction-path iteration of [L83.2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) used in PR45.4 step 2 applies with time-dependent terms, taking suprema of their norms in the ordered integrals. Starting with an edge changes the distance by at most two sites. Integrating the two boundary commutators and using the filter tails gives the uniform approximations to both filters.
>
> **⟨2⟩2.** The additional conjugation by $U_N$ preserves uniform rapid approximation.
>
> **Proof.** In PR45.4 step 4 use the edge as centre and the radius-$R$ approximants to $K(A_j)$ from ⟨2⟩1. Here $R=\lfloor r^{1/4}\rfloor$. The supports have diameter at most $2R+1$. The norms are bounded by $\sup_s\|\partial_s J_s\|\int |t u(t)|dt$, with $u$ the PR45 kernel. The first overlap count at edge distance $D'>r/2$ is $O(D'+R)$ and each further count $O(R)$. To span the separation after truncating the distant edge at radius $\lfloor D'/4\rfloor$ requires at least $D'/(6R)$ overlaps for large $r$. Hence the bound $C(D'+R)e^{-D'/(6R)+C R}$ there still has rapid sum. The retained approximation errors are rapid as well. This gives common approximants by the same integrated commutator comparison.
>
> **⟨2⟩QED.** The open instantaneous generators on edge-centred intervals are fixed by transpose. The derivative $A_j$ has the same symmetry. The parity and conjugation arguments of PR45.4 steps 2 and 4 therefore hold. The filter $F$ and the conjugated observable have Hermitian transpose-invariant approximants. Step 3 there gives the same for positive parts after any bounded real scalar subtraction.

**⟨1⟩3.** Equation (6) holds.

**Proof.** Apply step 1 to the common conjugated approximants from step 2. As in PR45.4 step 5 take first a fixed radius to identify the limiting unit expectation, then radius $\lfloor N/128\rfloor$ for the rate against every larger size. This gives (6) uniformly. At fixed penalty, continuity follows by uniform convergence of the finite expectations. Their bounds are independent of penalty by the filter norm. Apply step 2 to obtain the assertion about $W_{j,N}$.

**⟨1⟩4.** For fixed $N$, denoting $\prod_j P_j$ by $\mathcal P$, one has
$$
 \|G_N(s)-\mathcal P\|=O_N(1/\lambda),\qquad
 G_N(s)=U_N(s)\mathcal P U_N(s)^*,\qquad
 \|F(A_j)G_N(s)\|=O_N(1/\lambda).
$$

> **⟨2⟩1.** The first two claims hold.
>
> **Proof.** The unperturbed comparison matrix $-\lambda\sum_jD_j$ has kernel $\mathcal P$ and the rest at most $-\lambda a$. The remaining matrix is bounded by $C N$ for all $s$. Take the spectral projection inside the circle of radius $\lambda a/2$ about zero. The resolvent identity on this circle gives the first estimate for $\lambda a>4CN$. At zero path time this projection equals $\mathcal P$ exactly by (4). The cluster separation exceeds $\gamma$ for large $\lambda$ at this fixed $N$. Use the derivative identity of PR45.4 step 1 and the separated-projection argument of [PR46.2 step 1](field-controls.md#2-continuing-just-the-separated-states), which depend only on $L_N'=\sum_j A_j$ and the filter.
>
> **⟨2⟩QED.** $\mathcal P A_j\mathcal P=0$ since $\mathcal P (J_s)_{j,j+1}\mathcal P$ is constant. Thus the compression of $A_j$ to $G_N(s)$ is $O_N(1/\lambda)$. Filtering on this spectral space costs at most $\int|u(t)|dt$ and kills off-diagonal entries to its complement by the separation.

**⟨1⟩QED.** Since $\Pi_N\le\mathcal P$, (6) and step 4 give $|\alpha_\lambda(s)|\le e_N+C_N'/\lambda$ for some rapid $e_N$. The projection $G_N(s)$ reduces $F(A_j)$, so step 4 now gives (7). No fixed-size convergence rate was used at increasing sizes.

## 3. A finite threshold

**Inputs.** Keep §§1–2. The dyadic comparison uses [PR45.3](field-selection.md#3-a-relative-bound-from-positive-local-terms), with the edge-centred modification below. Let
$$
      p_\lambda(s)=f+\int_0^s\alpha_\lambda(v)\,dv,\qquad
      H_N(s)=N p_\lambda(s)-L_N[s],\qquad
      \widehat H_N(s)=U_N^*H_N(s)U_N .
$$

**Output PR53.3.** For some $\lambda_0<\infty$ and all $\lambda\ge\lambda_0$ the full generator $L_N$ of (1) satisfies
$$
  e^{-TN p_\lambda(1)}\operatorname{Tr}\exp(T L_{z,N})
                     =m_z+\text{rapid error}                         \tag{8}
$$
on all large multiples of four, uniformly over these penalties and on compact intervals of positive aspects $T/N$. If the endpoint has a PR10 T-A representation with **one** period per $X$ site, the formula holds on all large even sizes. On dyadic sizes the band has ranks $m_z$ and a uniform positive unscaled gap to the remaining spectrum. On the full indicated schedule the same ranks have rapid deficits and the remaining deficits times $N$ diverge faster than $\log N$.

**⟨1⟩1.** On dyadic rings continue the band $R_N(s)=U_N\Pi_N U_N^*$ as long as it is spectral with the complement of energy at least $2g$ for $H_N(s)$. On this interval
$$
      H_N|_{R_N}\ge-e_N,\qquad [W_{j,N},R_N]=0,\qquad
      \|W_{j,N}R_N\|\le e_N
$$
for some rapid $e_N$. The norm of $H_N$ on the band is rapid.

**Proof.** Compress $\widehat H_N'=N\alpha_\lambda-\sum_j U_N^*F(A_j)U_N$ to the initial band and integrate (6) from the exponentially accurate initial energies. The gap to the complement exceeds $\gamma$ on this interval, so each $F(A_j)$ reduces $R_N$. Apply (6) again to the positive part there. As in PR46.2 step 1 the projection of the separated cluster stays fixed in the $U_N$ frame while the bounds hold.

**⟨1⟩2.** On a common such interval up to an arbitrary finite dyadic ceiling one has, for all dyadic $N$ starting at a sufficiently large $N_0$,
$$
             H_N(s)\ge \tfrac12\sum_j W_{j,N}-(1+N)e_N\,1 .           \tag{9}
$$
Here $N_0$ is chosen first, then $\lambda_0$ independently of the ceiling.

> **⟨2⟩1.** If the initial coefficient at $N_0$ can be taken to be one, the iteration preserves a coefficient of at least $1/2$.
>
> **Proof.** Use PR45.3 steps 1–3 with $h=2^{\lfloor(\log_2 N)/2\rfloor}$ and $r=\lfloor N^{1/4}\rfloor$. Now the $h$ sites of a tile are $X$ sites. The cut bond is $J_s$ with positive turn by (5), padded to the two halves of the adjacent tiles by A24.1. As in §1 step 1 the proof of the even-power bound needs only positivity, and the tile interior is fixed by transpose. Retain all edge centres with $r$ additional sites on both sides inside one tile. There are $h-1-2r$ such edges. Thus the coefficient factor in PR45.3 step 3 is now $(1-1/N)(1-(1+2r)/h)$. The error to absorb there is at most $2(1+N/2)e_{N/2}+2N e'_r$, for the uniform approximation errors $e'_r$ from §2. Choose $N_0$ large enough that this is at most $2g/N$ at each doubling, and the product of the factors over the doublings is at least $1/2$. This works uniformly in $\lambda$ by steps 1 and PR53.2. Increase $N_0$ also to make $(1+N)e_N<g/10$ throughout.
>
> **⟨2⟩2.** Coefficient one works at this fixed $N_0$ for every sufficiently large penalty.
>
> **Proof.** First enlarge $N_0$ if needed so that $N_0$ times the rapid part of (7) is below $g/2$. At this size the high-energy separation of §2 step 4 applies for all $s$ by choosing $\lambda_0$ large. Now $R_{N_0}\le G_{N_0}$ and both reduce every $W_{j,N_0}$. On $G_{N_0}-R_{N_0}$ the sum of those positive terms has norm at most $g$ by (7), increasing $\lambda_0$ once more. Use the assumed complement lower bound there. On $1-G_{N_0}$ the energy is at least $\lambda a-C' N_0$ by §2 step 4 and the uniform bound on $p_\lambda$. The sum of the positive terms has norm at most $C'' N_0$, hence is dominated for large $\lambda_0$. On $R_{N_0}$ use step 1 with the allowed error $(1+N_0)e_{N_0}$.
>
> **⟨2⟩QED.** Apply the iteration in ⟨2⟩1 from ⟨2⟩2. This is the one use of a penalty threshold that can depend on the starting size.

**⟨1⟩3.** The continuation reaches $s=1$ and
$$
               \widehat H_N(s)\ge e^{-2s} H_N(0)
                                          -(1+N)e_N\,1 .             \tag{10}
$$

**Proof.** By (9), $\widehat H_N'\ge-2(\widehat H_N+(1+N)e_N)$ as in PR46.2 step 4. Integrate with factor $e^{2s}$. On $1-\Pi_N$ the right side of (10) is at least $32g e^{-2}-g/10>3g$ by the choice of $N_0$. Step 1 and continuity therefore extend every common interval to the full duration, first for a finite ceiling and then with arbitrary ceiling. The lower bound keeps strict slack, and the separated-cluster argument of step 1 prevents rotation out of the prescribed projection.

**⟨1⟩4.** Formula (8) holds on dyadic sizes.

**Proof.** The band contributes the indicated ranks up to rapid errors by step 1. Compare the remaining ordered eigenvalues by (10), and sum at time $e^{-2}T$ in the starting model using §1. The factor $\exp(T(1+N)e_N)$ stays bounded. Step 3 gives the gap.

**⟨1⟩QED.** Turn the dyadic formula by $C$ using $Cm=m$. Apply [PR46.3 and PR46.4 step 2](field-controls.md#3-interpolating-the-turned-traces) with reference masses $m_z,0$, using $N/2$ periods by §1 step 1 for the endpoint on the full site, or $N$ periods under the additional hypothesis. The same Hermitian matrices in the mesh comparison are used across all lengths at fixed $T,\lambda$. Invert $C$ for (8). As in PR46.4 QED, use times $N,2N,3N$ in (8) to recover the counts and the stated bound on the remainder. The unit has a top in the band since $m_1=1$. The common top is attained in the unit by the even-power turn and the first-row bounds of PR10 T-A step 3.

## 4. The two order-four bonds

**Inputs.** Use the [PR20](cut-bonds.md) trial with $X=Y^2$, $Y=1+\rho$, and the shifted heat of [PR25 §§1–2](strong-channel.md). Take $P$ to project onto the favoured summand $V_+=r_2$ or $V_-=r_1+r_3$. In (1) use the positive magnitude $\lambda$ and $D=2/3-Z$ or $D=1/3+Z$ respectively. Let $B$ be the sum of the three internal fine cups and $J$ the single fine cup across each boundary. Take the strict endomorphism realisation of [Grossman–Izumi, §2.4, pp. 12–14, especially (2.18)](https://arxiv.org/pdf/1501.07679#page=13) as in PR25. Use [G5 §2](../alternating.md#2-results), the path conventions of [PR32 §1](four-arms.md) and [L3 §2](../tube-paths.md#2-results). Put $d=2+\sqrt5$, $\delta=\sqrt{d+1}$, $k=1/(d-1)$.

**Output PR53.4.** For either sign, if its compressed bond $J_\pm$ in PR25.1 satisfies (3) for $m=n$ or $m=w$ in [PR45 (1)](field-selection.md#1-comparing-the-moments-of-a-local-compression), every sufficiently large fixed field of that sign fails [PR31 (C)](closed-test.md#1-before-assuming-a-gap-on-all-punctures) on the original chain. The purity tends to $1/8$ or $1/5$ respectively and the lowest odd deficit is rapid on all even sizes.

Independently of (3), the **positive** compression on even $N>4$ is equivalent in every puncture to the cyclic sum on $\rho^N$ of
$$
      J_+=\frac{d+3}{8\delta}1+k^2 T,\qquad
      T=\frac{dP_1+(d-1)P_\rho}{\delta}.                             \tag{11}
$$
Here $T$ is the fine cup between two $Y$ sites compressed to $\rho\otimes\rho$. On ordinary closed heights this generator has an entrywise nonnegative irreducible matrix invariant under all permutations of the arms. The finite top is simple.

**⟨1⟩1.** The hypotheses on the operators in §1 hold, and (2) holds for each candidate column.

**Proof.** PR25.1 step 1 gives the spectral ranges, full support from the third power and $BP=0$. The projection onto each favoured range and the penalty are transpose-invariant by [PR19 §3](testbed.md#3-first-whole-cell-interactions). Here $a=2/3$ or $1/3$. The fine cup is positive and its turn padded to halves $X$ is positive by A24.1 as in PR20.1 step 3. Transpose fixes the boundary cup and the sum of the internal cups. For (2) use PR45.2 step 2 on the larger support of $n+w$. The support of just one column omits the other column's distinguishing rank-one coordinate, forcing its coefficient to vanish.

**⟨1⟩2.** Under (3) the stated fixed-field conclusions hold.

**Proof.** PR25.1 identifies $\bar J$ with the respective $J_\pm$. At the endpoint PR20.1 gives the additional one-period representation after restoring a scalar per site. Use (8) on all large even sizes. L3 and [PR31.3](closed-test.md#3-the-four-arm-graph) give closed counts $n\cdot n=8$ and $n\cdot w=5$ and odd counts 4 and 2, respectively. All these states have rapid deficits by §3. Apply (8) at the two times in the purity and cancel the bulk.

**⟨1⟩3.** Formula (11) gives the same bond action, including at the seam.

> **⟨2⟩1.** In the strict realisation $r_2^2=\rho^2$ and $r_2^N=\rho^N$ for even $N$. The two-site operator is (11).
>
> **Proof.** $\alpha_2^2=1$ and $\alpha_2\rho=\rho\alpha_2$ by the chosen action. Use $8d k^2=d-1$, $(d-1)k^2=k$ and PR25.1 (1). Its step 2 identifies the indicated compression $T$.
>
> **⟨2⟩2.** The unwrapped copies agree.
>
> **Proof.** By (2.18) of Grossman–Izumi, $\alpha_2$ fixes $ss^*$ and $t_0t_0^*$, the projections $P_1,P_\rho$ in $\rho^2$. Thus tensoring the bond on the left by $p$ identity factors gives $r_2^p(J_+)=\rho^p(J_+)$ in endomorphism notation. Tensoring by identities on the right leaves this operator unchanged.
>
> **⟨2⟩QED.** The rotations by two sites agree by A1 item 3 since the two-site objects agree. If using different standard solutions, their unitary change on the dual leg cancels in the bend by naturality of the crossing and A1 (T). Rotate the seam bond by two sites to an unwrapped bond and apply ⟨2⟩2. L3 items 1–5 transfer this equivalence to ordinary heights with the same tube eigenspaces.

**⟨1⟩4.** In the $\rho$ path basis the matrix in (11) is nonnegative and commutes with the four-arm permutation action.

> **⟨2⟩1.** Write $\xi_{xy}(s)$ for the real coefficient at intervening odd vertex $s$ on the $\rho$ step from $x$ to $y$. On $b_i\to b_i$ these are the two coefficients of $h_{ii}$ in PR32.1. On $b_i\to b_j$ with $i\ne j$ and on $a_i\leftrightarrow b_i$ the single coefficient is one. All other coefficients vanish. With endpoints $x,z$ the matrix is
> $$
>    T_{y',y}^{x,z}
>      =\sqrt{d_{y'}d_y}
>         \sum_s\frac{\xi_{xy'}(s)\xi_{y'z}(s)\xi_{xy}(s)\xi_{yz}(s)}{d_s}.
> $$
>
> **Proof.** The steps are the complements to the internal cup lines by PR32.1 step 1. Insert the fine backtrack matrix of G5 between the two steps, then compress on both sides. By L3 the cyclic path rule includes the seam.
>
> **⟨2⟩QED.** For $x=z$ each product is a product of squares. Two distinct inner endpoints share only the central vertex $o$, where the nonzero coefficients are positive. If an endpoint is a tip, the middle height is forced and the compression is a nonnegative scalar. The formulas use only equality of arm labels and the common Perron weights on each type of vertex.

**⟨1⟩QED.** Any middle tip $a_i$ can be changed to $b_i$ between neighbours $b_i,b_i$ through $l_i$, with amplitude $(d-1)/(\delta\sqrt d)>0$ for $T$ by step 4. After removing the tips, the term through $o$ permits changing each middle vertex to any inner vertex. This connects all paths. The top eigenvalue is simple by Perron–Frobenius and its positive unit eigenvector is permutation invariant. Combine with steps 1–3.

**Remaining decision.** Test (3) for the positive matrix in (11), including the puncture contributions in the four comparisons, or for the negative matrix of PR25.1 (2). The ordinary matrix alone only gives a finite-size simplicity statement. The finite-field positive path obstruction of PR32.2 still applies. A two-column compressed band would require further control of the two slopes in (6). The scalar estimate there used (2), and we make no such application to coexistence.
