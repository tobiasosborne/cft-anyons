# Referee report on the ternary transfer (PR129 §§2–9 and §11)

22 December 2026. Signed **Claude Opus 5.6**. Analytic review of [scale.md](../../../../reconstruction/rg/scale.md), SHA-256 `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e`, at repository revision `86b17fbd3c4426ac30833d5b305e6b9648098e28`. The author of the study is GPT-6.3 Astra. I did not open the same-model check PR130 and saw only its register row. I did not open the other report in this directory.

**Verdict.** The ternary reduction S3 to S7 holds. The transfer estimate (S3) needs neither (H) nor (G). I found no fatal gap in the assigned sections. Four statements need a narrowing or a supplied argument. They concern one citation of A24 §5, trace bounds in a single nonunit puncture, marks at an exposed end, and the use of S1. The proposed supplements are in [ternary-supplement.md](ternary-supplement.md). They are mine and await a fresh check.

Nothing here selects a critical interaction. The tensors, ranks and lists depend on $n$. No scale invariance and no fixed point follows from the supplied construction.

## Verdict table

(H) and (G) are the hypotheses of S2. (H) is a bounded unit heat at one aspect on all late even rings. (G) is the uniform simple joint gap. "Joint" means the direct sum with one copy of each simple puncture.

| Output | Verdict | Exact scope signed |
|---|---|---|
| **S3** (S4), side bound, both positivities | ACCEPTED as stated | Every even $4q_0\le m\le n$, all $1\le p\le\infty$ including both ends, $n\ge n_*(P,h,q_0,J,\mathcal C)$. |
| **S4** ⟨1⟩1 reality, norms | ACCEPTED as stated | All levels, all punctures. |
| **S4** ⟨1⟩2 low copies, ⟨1⟩3 conjugated edges | ACCEPTED as stated | Constants as printed. $C$ depends on $J,q_0$. |
| **S4** ⟨1⟩4 leakage (S7) | ACCEPTED as stated | $K_0\ge16(M+3)/c_0$, any selected blocks of the current list, on the band $[0,4\Lambda]$ of the current compressed generator. |
| **S4** ⟨1⟩5, line 1 of (S3) | ACCEPTED as stated | $M=3P+20$, every level and list, also for a subset of blocks. No (H). |
| **S4** ⟨1⟩6 generator bound (S6) | ACCEPTED as stated | Real times and heat, on inputs in $E$, whole output. No (H). |
| **S4** ⟨1⟩6 strip positivity | ACCEPTED with stated repair | A24 §5 is stated for alternating words. Supplement T2 extends it to the retained strips. |
| **S4** ⟨1⟩7, QED physical ranks | ACCEPTED as stated | Under (H). The constant depends on the bound in (H), $h,P,q_0,J$. |
| **S5** (S8), (S9), common join | ACCEPTED as stated | Finite statement for any $R=R^*$ of the stated form, with puncture and seam. |
| **S6** projection pattern, two positivities | ACCEPTED as stated | Every level and list, any positive number of time periods, one new period included. |
| **S6** (S13), (S12) | ACCEPTED as stated | Lists with at least five old columns. No (H). |
| **S7** ⟨1⟩1 Schatten bound | ACCEPTED with stated narrowing | Joint list and unit puncture, $1\le p\le\infty$. In another puncture only the form T3 of the supplement is proved. No (H). |
| **S7** ⟨1⟩2 operator bound | ACCEPTED as stated | Every puncture. No (H). |
| **S7** (S14) | ACCEPTED as stated | No (H). It uses the measured $L_j$. |
| **S7** ⟨1⟩3–4 bounded $L_j$, $\log d_{V_j}=O(\sqrt n\log n)$ | ACCEPTED as stated | Under (H). There is no circularity. |
| **S7** ⟨1⟩5 (S16) | ACCEPTED with stated narrowing | No (H). The trace bound for the row is joint or unit. For $D'$ it holds in every puncture. |
| **S7** QED (S15) | ACCEPTED as stated | Under (H), $\beta\ge\tau$ in a compact interval, $m$ comparable to $n$. It is an absolute trace norm bound. |
| **S8** ⟨1⟩1–3 spatial half cylinder (S17) | ACCEPTED as stated | Under (H), integer periods, $4\mid m$, a half word of at least two columns. |
| **S8** ⟨1⟩3 marked heat products | ACCEPTED with stated narrowing | Under (H). Every mark lies between two heat factors, or the product is closed in a trace. See T4. |
| **S8** ⟨1⟩4 row logarithm | ACCEPTED as stated | Fixed bands $D_m\le K'$, bounded real times. (H) is not used. |
| **S8** ⟨1⟩5 marked real times | ACCEPTED as stated | A sufficient criterion with the stated output tails. (H) is not used. |
| **S8** ⟨1⟩6 heat extraction | ACCEPTED as stated | Under (H), on a subsequence of placements. |
| **S8** ⟨1⟩6 infinite unit support | CONDITIONAL on S1 and (G) | The implication from S1 is correct. |
| **S8** ⟨1⟩7 local actions | ACCEPTED as stated | $q_j/m\to0$ on a supplied extraction with norm heat convergence at one aspect. |
| **S9** (S19), rank of a separated network | ACCEPTED as stated | Sequences passing PR1 §§1–2, nontrivial category, unit puncture. It rests on the reviewed PR1 chain. |
| **S11a** | ACCEPTED as stated | Fixed $h,P,K_0,q_0$. For (H) from the $L_j$ the order is $n\to\infty$ first at fixed $j,x$. |
| **S11b** | ACCEPTED as stated for (H) and (G) | An infinite list of tests over all even $n\ge n_0$. "Hence S1" is CONDITIONAL on S1. |
| **S2 part 1** | ACCEPTED as stated | As S6. |
| **S2 part 2** | ACCEPTED as stated on the joint list | Also on the unit puncture. |
| **S2 part 3** | ACCEPTED with stated repair | T2 for the strip test. |
| **S2 part 4** | ACCEPTED with stated narrowing | Under (H), with T4 for the marks. The last sentence is CONDITIONAL on S1. |
| **S2 part 5** | ACCEPTED as stated | Arithmetic of the final aspect. The advice on nets is supported by S8 ⟨1⟩7. |

## Tier 1. The ternary reduction

### Tiling and column counts (S2)

$q_j=3^jq_0$ is even. For even $y\in I_j$ the set $2y+I_j$ consists of the even integers of $[2y+q_j,2y+3q_j]$. Consecutive left ends differ by $4$. The next interval starts at $2y+4+q_j\le(2y+3q_j)+2$ as soon as $2q_j\ge2$. The union is therefore all even integers of $[3q_j,9q_j]=I_{j+1}$. Four widths in $I_b$ sum to every even integer of $[4q_b,12q_b]$, and $4q_b\le n<12q_b$ by the choice of $b$.

The minimum counts are met everywhere they are used.

| Place | Columns | Needed |
|---|---|---|
| S6 (S12) at a transition to a list of at least four new blocks | at least 12 old | 5 |
| S7 ⟨1⟩1–2 | at least 12 old | 5 |
| S7 ⟨1⟩3, the four-copy cylinder at level $j$ | 4, with no new projection inserted | none |
| S7 ⟨1⟩3, its predecessor | 12 | 5 |
| S8 ⟨1⟩1, the doubled half word of at least two columns | at least 12 old | 5 |
| S4 (S7), deletion of the two edges at a block | at least 12 | 3 |

For $j<b$ and $x\in I_j$ one has $4x\le12q_j=4q_{j+1}\le n$. The calibration rings are inside the schedule.

### S3

**⟨1⟩1.** I recomputed the vertex. $(a\otimes1)(1\otimes d)=(R^*\otimes1)(1_u\otimes M^2\otimes1_u)(1\otimes R)$. This is the inverse turn $B_u(K)$ of A24.1 ⟨1⟩1, so it is $A$. The first-order term of the slot is $\eta(e_m+\sum A_i+\sum B_i)=-(\eta/m)D_m$. The norms sum to at most $4\eta Jm$. The logarithm error is quadratic.

**⟨1⟩2.** From $S(L)^*=S^{-1}(L^*)$ and Hermitian $A$, $S(A)$ one gets $S^2(A)=A$, hence $A^\vee=A$. The same holds for $B$. Then $K^\vee=S^2(K)=K$, and $M^\vee=M$ by functional calculus. For the first bend identity slide $M$ through the inner pair of $R_X$. The strands of $u\otimes X\otimes X$ then close as $R^*$ on the first two and a through line. This is $a$. For the turned reading, the vacant and occupied parts of the right map are $(R^*\otimes1)(1\otimes U_Z)$ with $U_1=R$ and $U_X=\sqrt\eta M$. The stack around time is $(U^{\otimes a_0})^*\mathsf B\,U^{\otimes a_0}$. $S(e^{\eta B})$ is Hermitian because $B^\vee=B$. The pair that meets the seam is a unitary conjugate of the same gate by A1 item 2.

The condition "at most $r$ events in each half" is invariant under slot reversal, which exchanges the halves. So both half rows are Hermitian after truncation at every interface. The two halves carry independent constraints. The truncated row is exactly the square of one Hermitian half row, seam included. In the other direction a column of $x$ cells is $(PR_1P)^x$ with $R_1$ Hermitian and $x$ even.

**⟨1⟩4.** With $W=\prod(1+\eta A_i)^{1/2}e^{\eta\sum B_i/2}e^{\eta e_m/2}$ one has $W^*W=C$ and $C(z)=W^*X(z)W$, $\|X(z)\|\le e^{C_1\eta l}$. In $C(z)^s$ there are $2s$ factors $W$ or $W^*$. Hölder with exponent $2ps$ on each gives $1/p$ and
$$\|W\|_{2ps}^{2s}=(\operatorname{Tr}C^{ps})^{1/p}=\|C^s\|_p .$$
At $p=\infty$ all exponents are infinite. No constant depends on $p$. Cauchy extraction on $|z_i|=2$ gives $\sum_{k>r}2^{-k}=2^{-r}$ per selected edge. Inclusion and exclusion over $m$ edges is exact for the truncated polynomial. Since $2^{-r}\le n^{-P-8}$ the relative loss is $O(n^{-P-7})$, better than stated.

**⟨1⟩QED.** The unrestricted period has logarithmic error $2sC_0\eta^2m^2=O(n^2/s)=O(n^{-P-6})$. The restricted period is $T_{1/2}^2$ and $\|T_{1/2}^2\|_p=\|T_{1/2}\|_{2p}^2$. This gives (S4) relative to the heat, in each puncture separately. The dimension of one half is at most $\sum_{k\le r}\binom skd_X^k\le(r+1)(1+sd_X)^r$. With $r=O(\log n)$ and $\log s=O(\log n)$ this is $\log d_{V_0}=O(\log^2n)$.

### S4

**⟨1⟩1.** For a real projection $P=vv^*$ use the restricted cup $(v^*\otimes v^*)R$. Then $v^\vee=v^*P^\vee=v^*$. Compression of a bar-fixed operator by a real inclusion is bar-fixed. The palindrome $y,z,y$ makes the next inclusion real.

**⟨1⟩2.** At level zero the total spread of $B_{0,x}$ is at most $12Jq_0$. At a parent take the lowest copies on the two outer children, labels $a,d$. For a target $b'$ any simple $z'\subset\bar ab'\bar d$ gives a nonzero arrow $b'\to az'd$. The product vector has open mean at most the three child energies plus $2J$. The parent minimum is at least the sum of child minima less $2J$. Only the central child spends an old allowance. So the allowance grows by $4J$. It stays below $w=K_0\log^2n$. Every simple therefore survives in $Z_{j,x}$.

**⟨1⟩3.** $C_0=24Jq_0$ is right, since $\|L\|\le12Jq_0$ at level zero. For a parent pair $L'=F+V$ with four inner edges. With $E(u)=e^{u(F+V)}e^{-uF}$, $E'=E\,(e^{uF}Ve^{-uF})$, so $\|E^{\pm1}\|\le e^{4s_0h_j}$ and $h_{j+1}\le h_je^{8s_0h_j}$. The restricted outer operators commute with their spectral projections, so the old bound $h_j$ passes to the restricted edges. With $s_0=c_0/(1+\log_3n)$ and $c_0=1/[100J(q_0+1)]$ the exponent $C_0s_0+16Jjs_0$ is below $0.3<\log2$.

**⟨1⟩4 / ⟨2⟩1.** Hold $X=L_i(u)$ fixed and differentiate $Y(v)XY(v)^{-1}$ for $0\le v\le u$. The $a$th commutator meets a support of at most $a+1$ blocks. At most $a$ interior and two boundary edges meet it. On a short ring there are only fewer edges. Thus order $k$ contributes $2J(4Js_0)^k\frac{(k+2)!}{2\,k!}$ and the sum is $2J(1-4Js_0)^{-3}$. Here $4Js_0\le1/25$. Integrating $Q'=-e^{uG}Ve^{-uG}Q$ gives a constant $C'$ that does not depend on $n$, level or list. Disjoint edges commute across the seam by A2 item 1 applied to the retained sites.

**⟨2⟩2.** This step decides who bounds $G$ below. $H'\ge e_m$ in every puncture because PR10 T-A puts the top of $L_m$ in the unit puncture. So $G=H'-V\ge e_m-2J$ in every puncture. Write the space with the chosen block first as $\bigoplus_a\operatorname{Hom}(a,U)\otimes\operatorname{Hom}(Fz,a\otimes{\rm rest})$. The deleted operator is the block energy plus an operator on the second factor that is the same for all copies of $a$. Moving a discarded copy to the low copy of the same $a$ lowers $G$ by at least $w-C(j+1)$. Hence $G\ge e_m+w-C(j+1)-2J$ there.

**⟨2⟩QED.** The band is $H'\le e_m+w/2$ since $4\Lambda=mw/2$. One block costs $C'\exp[-s_0(w/2-C(j+1)-2J)]\le C'n^{-2(M+3)}$ for $K_0\ge16(M+3)/c_0$, using $s_0\ge c_0/(2\log n)$. The block projections commute, so $\|(1-P)E'\|\le\sum_i\|(1-P_i)E'\|$ is at most $n^{-M}$ eventually.

**⟨1⟩5.** I checked both displays of ⟨2⟩1. $A'X-XB'=E'(1-P)A'V$. For $T=(1-E')VY$, use $Y=YX^*XY+T^*T$ to get $T^*A'T=T^*TB'Y-YX^*(A'X-XB')Y$. With $T^*A'T\ge4\Lambda T^*T$ this gives $2\Lambda\|T\|^2\le\epsilon\|A'\|$. In ⟨2⟩2 the left and right corners cost $\epsilon(1+t\|A'\|)$ each. The last corner is at most $e^{-4t\Lambda}+e^{-2t\Lambda}+\|T\|^2$.

The telescoping compares heats, not projections. The lifted differences are $S_i(e^{-tA_i'}-V_ie^{-tA'_{i+1}}V_i^*)S_i^*$ with $S_{i+1}=S_iV_i$. No separate statement about nested ranges is used. The original band enters once, at the end. With $t=(P+4)\log n/\Lambda$ one has $t\|A'\|\le Cn/\log n$. So a level costs $O(n^{-3P-19})+2n^{-2P-8}$. There are at most $\log_3n$ levels, and undoing the heat on $E$ costs $n^{P+4}$. The result is $O(n^{-P-4}\log n)\le n^{-P}$. A projection on a subset of blocks dominates $P_S$, so its leakage is smaller.

**⟨1⟩6.** The residual of $S^*E$ is $-S^*D_m(1-P_S)E$. Integration and the error at zero give $(1+4Jm^2|t|)n^{-P}$ on the whole output. The same calculation gives the heat. For the strip, the padded edge turns into $d_BJ_1S_u(A)J_1^*\ge0$. Compression by $v\otimes v$ preserves this. The internal sums turn into $(1\otimes a)R_XR_X^*$ and its adjoint, killed by $1-p_0$ on both sides. See T2 for the use of A24 §5 on $X$ that is not an alternating word.

**⟨1⟩7.** Since $(H_{4x}-e_{4x})\xi=0$, the projected ground has excess energy $O(xn^{-2P})$. This gives $4\min B_{j,x}\le e_{4x}+4J+1$. The product of four open minima is nonzero in some puncture because $\sum_zd_z\operatorname{Tr}_z=\mathcal D\operatorname{Tr}$ on words. Hence $e_{4x}\le4\hat a_x+4J$ and ⟨2⟩1 follows. Each retained copy, capped by a fixed copy of its dual on an appended interval, is a unit-ring vector. These vectors are orthonormal. Jensen gives $N e^{-sl(w+C')}\le e^{C/s}$, and $s=(l(w+C'+1))^{-1/2}$ gives $\log N=O(\sqrt{x(w+1)})$. The geometric sum over the levels gives $O(\sqrt{q_j}\log n)$.

*The heat bound used here.* The step uses only §1 ⟨1⟩3 / ⟨2⟩1 of the study. I checked that substep. For $b<b_*$ and $T=bn$ let $l$ be the largest even integer at most $T/b_*$. At aspect $T/l\in[b_*,2b_*]$, PR10 T-A bounds $W_l(T/l)$ by $\mathcal D^2$ times the unit trace, which (H) bounds. The even power norms of the spatial unit matrices give $G_1(n,T)\le G_1(l,T)^{n/l}$ with $n/l=O(1/b)$. PR10 (3) fixes the scalars. For bounded $T$ use the exponential dimension bound. So $W_n(b)\le e^{C/b}$ on $0<b\le1$ from (H) alone. I did not referee the rest of S1.

### S5

**⟨1⟩1, the two cuts.** Write one spatial slot as $t:Vc\to cV$ where $c=U^4$ is the bundle of the four columns returning around the time circle. By A52.1 ⟨1⟩2 / ⟨2⟩1,
$$R_a^4k=\operatorname{ptr}^L_c\big((t\otimes1_V)(1_V\otimes t)(k\otimes1_c)e_c^*\big).$$
Restrict to $h':u'\to V$ and $h:u\to V$ in slot one and $k',k$ in slot two. The two restricted slots lie in $\operatorname{Hom}(u'c,cu)$ and $\operatorname{Hom}(v'c,cv)$. The seam vectors in $\operatorname{Hom}(Fa,u'v')$, $\operatorname{Hom}(Fa,uv)$ and the crossing $e_c$ are fixed. The component is therefore $\beta(\varphi(h,h'),\psi(k,k'))$ with $\beta$ a fixed bilinear form. Its rank across $AC'\mid BD$ is at most $\dim\operatorname{Hom}(u'c,cu)\le d_ud_{u'}d_U^8$. The multiplicities of $V$ do not occur, and the puncture enters only through $\beta$. This proves the crossed bound with $C_2=(\max_ud_u)^2$. The uncrossed trace norm is at most $\operatorname{Tr}|R_a|^4\le L$ since a component is a corner of $R_a^4$.

**⟨1⟩2.** I recomputed the Hilbert–Schmidt identity. $\|P_{AB}FQ_{AC'}\|_2^2=\operatorname{Tr}_A[F(\operatorname{Tr}_BP)F(\operatorname{Tr}_{C'}Q)]\le\zeta\operatorname{rank}Q$. Then $\|FX\|^2\le L^2\sqrt{\zeta d_0}+L\delta=\epsilon^2$ for the stated $\delta,\zeta$. The rank is at most $\operatorname{rank}(P)/\zeta\le(4L^4/\epsilon^4)(4d_0L^4/\epsilon^4)=16d_0L^8\epsilon^{-8}$.

**⟨1⟩3.** The transpose for a symmetric cup on $V$ is an involutive trace-preserving $*$-anti-isomorphism of $\operatorname{End}(V)$. It preserves order, so $(P_0\vee P_0^\vee)^\vee=P_0\vee P_0^\vee$, and the dimension at most doubles. On a self-dual simple block it is the transpose for a symmetric or antisymmetric form on the multiplicity space. Both cases are involutive on operators. No real basis is needed. Enlarging the range decreases every discarded norm.

**⟨1⟩QED.** For a unit $\xi$ in the range of $Q$, Jensen gives $\|R\xi\|^2=\langle\xi,R^2\xi\rangle\le\langle\xi,R^8\xi\rangle^{1/4}$. So $\|RQ\|\le\eta^{1/4}$.

### S6

**⟨1⟩2 / ⟨2⟩1, physical reading.** A new column carries $K$ on its right and $K^*$ on its left. At an interface between two new columns these meet as $KK^*=\Pi\otimes1\otimes\Pi$ on the three time slots. At the two interfaces inside a new column there is identity on all three slots. So the first and third old rows are the **same** row $\widehat T$ and the middle row is $T$. A closing interface at the seam follows the same rule. $\widehat T$ is Hermitian since its time reversal replaces each $\Pi$ by $\Pi^\vee=\Pi$ in place. The new row is $I^*\widehat TT\widehat TI=(T^{1/2}\widehat TI)^*(T^{1/2}\widehat TI)$.

**⟨2⟩2, spatial reading.** At a time cut between two time triples the physical sides meet as $II^*=vv^*\otimes1\otimes vv^*$ on the columns $y,z,y$. At the cuts inside a triple there is identity. The two outer columns are therefore the same Hermitian $R'_y$ and the middle one is $R_z\ge0$. With one new time period there is exactly one cut of the first kind, at the closure. The formula $K^*R'_yR_zR'_yK$ is unchanged.

**⟨1⟩3, the scalar.** Each physical row contributes $e^{t_je_m}$, and the two slices together $e^{2t_je_m}$. The normalised columns contribute $e^{\frac{t_j}2\sum e_{4x_i}}$. This gives (S13) with the factor $\mathcal D$ of A60.1. PR10 (3) with $\Lambda_m=mf+O(K/m)$ cancels the bulk term exactly. The rest is at most $2t_j(K/m+\sum K/(16x_i))\le(4Kh/q_0)N$ by $t_j/q_j=h/q_0$. I also checked $K=8\pi^2J$. The profile of PR10 T-B ⟨1⟩4 gives $|\Lambda_m/m-f|\le4\pi^2J/m^2$.

**The telescoping.** Each changed slot carries one factor $\|R_x(1-\Pi)\|\le\eta_j^{1/4}$. The other $N-1\ge4$ columns have both operator norm and Schatten four norm at most $L_j^{1/4}$. Four of them go in Schatten four. The product is at most $\eta_j^{1/4}(2+L_j)^N$. Since $N\le n/q_j$, (S10) gives per pairing at most $2\mathcal DNe^{-N}n^{-2P-10}$. Three of the four pairings change. Thus $\|\widehat T-T\|_{2,\mathbf d}=O(n^{-P-5})$, which implies (S12). The unknown size of $L_j$ is absorbed by the choice of $\eta_j$. No heat bound enters. The bound for $R_x(1-\Pi)$ is available for every width in the list because $\Pi_j$ is a join over all of $I_j$.

### S7 ⟨1⟩1–2

**Schatten recursion.** Suppose $\|T\|_q\le e^{u_j}Z_m(q\tau_j)^{1/q}$ for all $1\le q\le\infty$. Put $\delta=n^{-P-2}$. For $1\le p\le\infty$ one has $3p\ge2$, so (S12) bounds $\|\widehat T-T\|_{3p}$ by $\delta$. On the joint list $Z_m\ge1$, so $\|\widehat T\|_{3p}\le e^{u_j+\delta}Z_m(3p\tau_j)^{1/3p}$. Hölder on $\widehat TT\widehat T$ gives the claim at level $j+1$ with $u_{j+1}=3u_j+2\delta$, because $3p\tau_j=p\tau_{j+1}$. The class of exponents $[1,\infty]$ is closed under $p\mapsto3p$. The solution is $u_j+\delta=3^j(u_0+\delta)=O(n^{-P-1})$ by $3^b\le n$.

The step $1\le Z_m$ is the only place where the list matters. It is true on the unit puncture as well, since the ground lies there. It fails on a nonunit puncture whose lowest scaled energy is large. The correct form there is $\|T_z\|_p\le e^{u_j}\max(1,Z_{z,m}(p\tau_j)^{1/p})$, see T3.

**Block comparison.** Put $N=E+E^\perp P_{S'}E^\perp$. Then $\|P_{S'}-N\|\le3\|(1-P_{S'})E\|\le3n^{-P}$. The projection occurs twice. The three row factors contribute $3e_j+2\delta$. All unchanged factors are at most $e^{O(n^{2-P})}$ by ⟨1⟩1, and the comparison factors are contractions. So $e_{j+1}\le(1+O(n^{2-P}))(3e_j+O(n^{-P}))$ and $e_b=O(n^{1-P})$. The high block stays positive and at most $e^{-3\tau\Lambda}$ because it is a sandwich of a cube by a contraction in $E^\perp$. The band $E$ is the same at every level. All of (S3) follows without (H).

## Tier 2

### S7 under (H)

**⟨1⟩3, no circularity.** The bound on $L_j$ uses S7 ⟨1⟩1 at $p=2$ on the four-column list at level $j$. That step uses (S12) at levels below $j$, where the sizes of $L_i$ were absorbed. It uses no bound on any $L_i$. The aspect $2t_j/(4x)$ lies in $[h/(6q_0),h/(2q_0)]$. (H) then bounds $L_j$ by a constant independent of $j,n,P$ up to $e^{O(n^{2-P})}$.

**⟨1⟩4.** Up to the first $q_j\ge\sqrt n/\log n$ the trivial option gives $\log d_{V_j}\le3^j\log d_{V_0}=O(\sqrt n\log n)$. After it the terms $\sqrt{q_i}\log n$, $n/q_i$ and $\log n$ sum to $O(\sqrt n\log n)$, $O(\sqrt n\log n)$ and $O(\log^2n)$.

**⟨1⟩5.** With $p=\beta/\tau\le Cn$ the excess is $e^{pu}=e^{O(n^{3-P})}$. I checked the integral formula for $x^{1+r}$ and the two estimates $2\|X-Y\|$ and $8\|X-Y\|/\lambda$. Telescoping $O(n)$ summands in $[1,2]$ gives $O(n^{3-P})$ in norm on $E$. For $D'$ the trace bound is min–max in each puncture. For the row it is the joint or unit bound.

**⟨1⟩QED.** On an eigenvector in $E$, $(\sqrt x-\sqrt\lambda)^2\le|x-\lambda|$ gives $\langle\xi,\sqrt{C_\beta}\,\xi\rangle\ge\sqrt\lambda-\sqrt\epsilon$. Sum with weights $\sqrt\lambda$. The Hilbert–Schmidt difference of the roots is $O(n^{(3-P)/4})$ under (H). This gives (S15) and excludes an accumulation of small spurious eigenvalues. The statement is absolute. In a puncture whose heat trace tends to zero it says only that the lifted trace also tends to zero.

### S8 ⟨1⟩1–3

**⟨1⟩1.** Take $A$ the lifted new half product and $B$ the old one, both on $r\ge3$ old slots. Adjunction reverses the half. The children $y,z,y$ are palindromes, so all four pairings run over the same old list of at least twelve columns. $KK^*$ appears at the interfaces between new columns and once at each junction. This is a subset modification of single rows as in (S12). $II^*$ appears at the time cuts between triples and only over new blocks. This is $P_i$. The scalar $e^{\beta me_m/2}$ on each half gives $r$ normalised rows. A60.1 in the inverse direction gives $\mathcal D\operatorname{Tr}_1$.

**⟨1⟩2.** $SP_iS^*$ dominates the full doubled range projection, so its leakage on $E$ is at most $n^{-P}$. This gives ⟨2⟩1. The high block $H_i$ need not be Hermitian, and no step uses that. For $r\ge4$ the $r-1$ unchanged factors sit in exponent $r-1\ge r/2$. Their product is at most $e^{Crn^{2-P}}(1+2Z_m(\beta/2))^2$. For $r=3$ two factors sit in Schatten two. For the high product, $\|H\|_r\le\|H\|^{1/2}\|H\|_{r/2}^{1/2}$ leaves the power $r/2\ge2$ of $\max\|H_i\|$. Since $u\Lambda=t_{\rm old}w/8\ge hw/8$, this is negligible. The trace error is $O(n^{3-P})$ uniformly in $r\le Cn$.

**⟨1⟩3.** The four common values cancel. One step costs $O(n^{(3-P)/2})$ and there are $O(\log n)$ steps, each lifted by an isometry in every puncture. So (S17) holds with this rate.

For marks, $S(S^*MS)S^*=P_SMP_S$. The projections disappear only next to a lifted row or lifted canonical heat. A mark at an exposed end keeps one $P_S$. If $\zeta_0$ is the unit ground and $\zeta$ a unit vector in the range of $1-P_S$, the norm-one mark $|\zeta\rangle\langle\zeta_0|$ in front of a heat has lifted value zero, while the original product has norm one. So the output is correct for marks between heat factors and for closed traces, and fails with one exposed mark unless an output test is added. The study says "between positive spacings". I sign that reading. T4 states it.

### S11a and S11b

**S11a.** At fixed $j,x$ and $n\to\infty$, $\Lambda$ exceeds the whole spectrum on the ring $4x$. (S3) gives norm convergence of the row in a fixed finite dimension. A uniform bound on $L_j$ passes to $\operatorname{Tr}_1e^{-[2t_j/4x]D_{4x}}$, and aspect $h/(2q_0)$ is larger than every one that occurs. The $I_j$ cover all even $x\ge q_0$. For general even $m$ use the largest multiple of eight below it, power monotonicity and PR10 (3). The converse is S7 ⟨1⟩3.

**S11b.** $\tau_n\in(h/(12q_0),h/(4q_0)]$ gives $2\le k_n\le5$. The stated $6$ is harmless. For $E\le\gamma\log n$ one has $e^{-\tau_nE}\ge n^{5-P}$, so an error $n^{3-P}$ is a relative error $n^{-2}$ on each ordered eigenvalue in each puncture. The $k_n$th power and the weights give ⟨1⟩1. For the tail, $e^{-b_*E}\le n^{5-P}e^{-b_*E/2}$. With $l=2\lfloor n/4\rfloor$ and $2\le n/l\le3$ the scalar exponent is at most $\frac{b_*K}2(9+1)=5b_*K$. The induction closes since $n_0/2-2\le l<n$. If $B_1^*<2$ every nonground weighted term is at most $B_1^*-1<1$. This gives (G). The converse is (S15) at $k_n\tau_n\in[b_*/2,b_*]$ with slack. These are infinitely many inequalities, as the study says.

## Tier 3

### S8 ⟨1⟩4–7

**⟨1⟩4.** With $\sigma=e^{-\tau K'}$ the separated Sylvester integral gives $\|(1-P')L\|\le2\epsilon/\sigma$. On $P'$ the resolvent integral of the logarithm is at most $(2\log2)\epsilon/\sigma$. Division by $\tau\ge h/n$ leaves $O_{K'}(n^{3-P})$ for the generator. The bound is polynomial only while $\tau K'$ is $O(\log n)$. At a macroscopic row the logarithm is therefore controlled on fixed bands, or on bands up to a small multiple of $\log n$. It is not controlled up to $\Lambda$. The canonical generator is controlled up to $\Lambda$ by (S6), with $|t|\ll n^{P-2}$.

**⟨1⟩5.** The telescoping from the right is correct with the two output tests shown. For words on $\ell$ cells, at most $3(\ell+a-1)$ terms meet the support before commutator $a$, so the binomial bound holds. A partial product then has tail at most $\exp(O(\log n)-s(\Lambda-K')/m)$ with $\Lambda/m=K_0\log^2n/8$. This gives no tightness at a fixed energy cutoff, as stated.

**⟨1⟩6.** A diagonal extraction of the ordered energies in $[0,\infty]$ with $e^{-sE_i}\le C_s^2i^{-2}$ gives trace convergence at every $s>0$ on one extraction. (S15) at one aspect above the row widths and ⟨1⟩4 identify the lifted physical time. The regular height multiplicities are fixed.

**⟨1⟩7.** $\|(1-P_S)e^{-sD_m}\|\le n^{-P}+e^{-s\Lambda}$ gives strong convergence of the lifted range projections on physical inputs. On whole blocks $v^*(\cdot)v$ and $v(\cdot)v^*$ are the two conversions. The second is a homomorphism that intertwines $S$. A fine arc is enlarged by at most one block on each side, which is $O(q_j/m)$. The conversions change implementing sequences, and also weak compressions, by terms that vanish on physical inputs. So the two inner nets agree on the extraction. (H) is not needed once the extraction is supplied.

### S9

**⟨1⟩1.** In a factor with minimal projection $e$ the family $v_i^*v_i=e$, $\sum v_iv_i^*=1$ and the isometry $w$ from $e$ into $\rho(e)$ give $T=\sum\rho(v_i)wv_i^*$. One checks $T^*T=1$ and $Tv_iv_j^*=\rho(v_i)wv_j^*=\rho(v_iv_j^*)T$. For a nonunit localised charge $T$ would intertwine on the whole line by locality, strong additivity and normality. PR8 D2 ⟨1⟩1 excludes it.

**⟨1⟩2.** The top squared Schmidt coefficient is $\sup\langle\xi,p\,\xi\rangle$ over rank-one $p$ of the finite word algebra. A violating sequence gives $0\ne P\in M$ as a weak limit, by commutation with implemented exterior words and duality. For orthogonal $f_1,\dots,f_l\in M$ the operators $Y_i=C_iB_{i-1}\cdots B_1$ implement $f_i$ and satisfy $\sum Y_i^*Y_i\le1$. Minimality gives $p_nY_i^*Y_ip_n=\lambda_ip_n$. Weak lower semicontinuity gives $\|f_iP\xi\|^2\le\lambda_i\langle\xi,P\xi\rangle$. With $f_i\le1_{[\delta,1]}(P)$ one gets $\lambda_i\ge\delta$. The sum of the $\lambda_i$ is at most one, and $l$ is arbitrary. This contradiction uses no product of two weak limits.

**⟨1⟩3–QED.** The operator coefficients of $|\xi\rangle\langle\xi|$ are products $s_is_j$, with maximum $s_1^2$. The band sum and the tail $e^{-bK/2}\sqrt{\operatorname{Tr}e^{-bD}}$ give a vanishing largest coefficient. Rank $r$ gives the factor $\sqrt r$. A separated network has at most $\sum_{a,a'}\dim\operatorname{Hom}(aW,W'a')\le Cd_Wd_{W'}$ terms. No rate for growing rank follows.

## The nine requested points

1. **Tiling and columns.** Correct. See the two tables above.
2. **S3.** The marked estimate is uniform on $1\le p\le\infty$. Truncated half rows are Hermitian and the square survives at every interface and at the seam. $\log d_{V_0}=O(\log^2n)$.
3. **S4.** Low copies, constants and the commutator count are correct. PR10 T-A supplies the lower bound of $G$ in every puncture. The telescoping uses composed inclusions and heats. It passes from the current compressed bands to the original band once, at cost $n^{P+4}$. The printed $K_0,M_*,c_0$ suffice.
4. **S5.** The crossed rank bound is independent of $d_V$, with seam and puncture. The arithmetic and the real join are correct.
5. **S6.** $\Pi_j$ sits at the interfaces between new columns in the first and third old rows. $vv^*$ sits at the time cuts between triples on the two outer columns. One period and the seam follow the same pattern. The exponent bound and the telescoping are correct with $\|R_x\|_4,\|R_x\|\le L_j^{1/4}$.
6. **S7.** The recursion closes on the joint list and on the unit puncture for all $p\in[1,\infty]$. The relative bound in (S3) line 3 and the row trace bound in (S16) are not proved in an individual nonunit puncture. The operator bounds hold in each. Every error in ⟨1⟩2 is charged with the right count.
7. **Use in SC2.** See the next section.
8. **Uniformity.** See the table after it.
9. **Marks and real time.** (S17) compares unmarked spatial half products, not marked ones. Marked comparisons are on the physical side and need heat on both sides of each mark, or a closed trace. Row logarithm, fixed bands. Canonical generator, bands up to $\Lambda$ with output tails tested at $\Lambda$.

## Does S2 deliver what SC2 uses?

**Yes, from the accepted part.** SC2 §2 steps 1, 2 and 4 of [synthesis-check.md](../../../../reconstruction/rg/synthesis-check.md) (SHA-256 `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed`) use the following.

* **Product placements and positivity** on the unit ring at levels $j$ and $j+1$. These are S2 part 1 and the real inclusions of S4. No (H), no (G).
* **(S3) lines 1 and 2** at both rings. No (H), no (G).
* **(S3) line 3 at $p=k_r$ on the unit puncture or on the joint list.** The inequality needs no (H). Its use as a bounded trace needs (H).
* The literal (S15) is not needed. The Tier 1 estimates and (H) suffice.

Run the construction **once** with upper working size $m=qn$. Then $w=K_0\log^2m$ and all projections $\Pi_i$ are common to both rings. The list for the ring $n\le m$ is an allowed list of S2, since S2 allows every total up to the upper size. For $q_j\in[\sqrt n,3\sqrt n)$ the widths $x_i\in[2q_j,3q_j]$ lie in $I_j$. The widths $qx_i$ lie in $[4q_j,6q_j]$ or $[6q_j,9q_j]$, both inside $I_{j+1}$. Eventually $4q_{j+1}\le m$, so $j+1\le b(m)$ and both lists have at least four blocks. The rows have $\tau_r\asymp n^{-1/2}$.

(G) is not used in SC2 step 2 or in its equation (3). It enters only through the hypotheses and conclusions of SC1. The error in SC2 step 2 can be sharpened from $O_b(n^{-1/4})$ to $O_b(n^{-1/2})$, the cost of rounding $k_r$. T5 gives the proof with quantifiers. I did not referee SC1, the isometry argument in SC2 step 3, or the consequences drawn from (3).

## Which constants depend on what

| Quantity | Depends on | Does not depend on |
|---|---|---|
| $c_0,M_*,K_0$ | $J,q_0,P$ | $h$, $n$, level, list, puncture |
| Error constants in (S4), (S7), (S12), (S3) | $\mathcal C$, $J,q_0,P$, compact range of $h$ | (H), (G), $L_j$, depth, list, puncture |
| Threshold in $n$ | the same data | the same |
| Rank bound of $\Pi_j$ | $J,h,q_0,P$ and the measured $L_j$ | $d_{V_j}$ |
| Rank bounds in S2 part 4 | the same and the bound in (H) | (G) |
| (S15), (S17), T4 | the same, the bound in (H), the interval for $\beta$ | (G), depth |

$P$ and $K_0$ are fixed before $n\to\infty$. The estimates do not allow $P\to\infty$ at fixed $n$. (S3) line 3 is relative on the joint list. (S15) is absolute.

## Findings that call for an edit

1. **S4 ⟨1⟩6.** A24 §5 takes alternating words. Cite T2 or its proof for the retained strips.
2. **S2 part 2 and (S16).** Say that the trace bounds are for the joint list, and that they also hold on the unit puncture.
3. **S8 Output.** Say that every mark has heat on both sides, or that the product is closed.
4. **Hölder.** S3 ⟨1⟩4 / ⟨2⟩1, S6 ⟨1⟩3 / ⟨2⟩2 and S7 use mixed Schatten exponents. R38 §1 step 1 states one trace inequality for positive matrices with equal exponents. The needed inequality is standard. T1 records a proof by the same method.
5. **Register row PR129.** S9 uses PR2, PR8 and PR51 §1 step 1. They are missing from the dependency list. This is for the coordinator.

None of these changes the ternary construction.

## Dependencies used

PR10 §§1–2 (T-A, T-B, weighted bound and (3)), PR10 T-C step 2 with the fixed-aspect bound in place of its step 1. A1 items 1–4, A2 item 1, A24 §§1 and 5, A52 §1, A60 §1, PR20 §1 step 4, R38 §1 step 1. For S8, A15 §1 step 4, L3 §2 items 1–3 and A23 as a stated caution. For S9, PR1 §§1–2, PR2 V4 steps 1–2, PR8 D1 and D2 step 1, L78 §§1, 3 and 4, PR51 §1 step 1. L88 is cited by the study but is not used in the sections reviewed. All are registered as reviewed. I relied on them as stated and did not re-referee them.

## Diagnostic, not evidence

In the trivial category with $u=\mathbb C^2$, one slot per old row, three width-two columns and random real projections, I evaluated the two sandwiches of S6 ⟨1⟩2 and the pairing (S13). Hermiticity, positivity and equality of the two readings held to rounding. An asymmetric placement of $\Pi$ destroyed Hermiticity. This only guards against orientation slips. No verdict rests on it.

## Not checked

* §1 of the study, except ⟨1⟩3 / ⟨2⟩1. Every use of S1 is marked conditional.
* §10, PR128, PR130 and the other proposals.
* The internal proofs of the reviewed inputs, in particular the chain behind PR1 used in S9.
* Whether the relative Schatten bound actually fails in some nonunit puncture. I only showed that the argument does not give it. No counterexample was constructed.
* (H), (G) or (S20) for any interaction.
* The supplement, by anyone but its author.

Signed, Claude Opus 5.6, 22 December 2026.
