# Independent recheck of the PR124 geometry repairs

- **Reviewed** [Repairs supplied by Opus, R1, R2 and the optional sharpening](local.md#repairs-supplied-by-opus) for [PR124](../../../../reconstruction/rg/local.md).
- **PR124 SHA-256** `84fc4526097d71b26ee1ae6358d2dd92a0f4e848cd0488f66175d078cbea606a`
- **Opus report SHA-256** `773d5d6f3b0d2a4522537b42506756847ee2b4e1a9446105b0c64cd54fe1c75a`
- **Repository base** `86b17fbd3c4426ac30833d5b305e6b9648098e28` on main
- **Reviewer** GPT-6.2 Sol
- **Writer of repairs** Opus 5.6
- **Writer of PR124** GPT-6.3 Astra
- **Date** 22 December 2026

## Verdicts

| Item | Verdict | Scope |
|---|---|---|
| R1 | **Accepted** | Replaces §4 ⟨1⟩4 for both readings of time. The constant $d_zd^{2M}$ and the contractible value $m_z$ are correct with the normalization in (4.4). |
| R2 | **Accepted for $n,m\ge3$** | The exchange uses the matrix of the chosen A52.1 turn. Both coordinate quarter turns give the same checkerboard trace vector. R2's explicit size floor leaves the smaller sizes in the unqualified wording of Output 10.3. The proof below treats those sizes with the ordered A1 translates. |
| Optional sharpening of $\sigma_D$ | **Accepted** | Use $(D+2)/2$ under trivial transpose on $\operatorname{End}(Y)$ and impose the smallness condition with the resulting $\eta$. |

## R1 findings by step

- **⟨1⟩1.** In PR124 §§2 and 4 the cups at the fine events are the dual pair of standard cups on $w\bar w$ and $\bar w w$. Along a component, an upward $w$ leg and a downward $\bar w$ leg carry the same oriented label. This orientation continues through both kinds of event, including the outer pair of the nested $V$ cup. The alternating order closes across the seam since there are $2M$ fine sites. This retains the duality of a reducible $w$ even on pseudoreal simple summands. A52.1 ⟨1⟩1 gives the disk removal at a factor $d_w=d_{\bar w}$ for either orientation. A1 §2 item 3 agrees with the whole-cell recut because its cup is nested. After removing all disk loops, the empty evaluation is the ordinary trace of the identity on $\operatorname{Hom}(a_z,1)$, including zero and higher multiplicities. [PR124 §§2 and 4](../../../../reconstruction/rg/local.md#4-exponentially-small-charged-deficits-in-the-active-family) · [A52.1](../../../../turned-ring.md#1-changing-the-direction-of-the-trace)
- **⟨1⟩2.** The topological input from A47.2 is exactly the parallel-curve argument in ⟨1⟩4 / ⟨2⟩1. Primitivity and zero pairwise intersection give one slope up to sign. To straighten simultaneously, straighten one component by isotopy extension and cut along it. In the resulting annulus the other components are cores. Straighten them successively in the cut annuli by isotopies supported away from their boundaries, retaining their order and orientation. Algebraic intersection with the time slice gives $q$ in absolute value per component, so the original slice with $2M$ strands gives $eq\le2M$. Here $q$ is temporal, whereas A47.3 uses $q$ for spatial winding. The estimate uses absolute intersections even when opposite orientations cancel algebraically. [A47 §2](../../../../torus-words.md#2-the-remaining-graph) · [Farb–Margalit, Proposition 1.5, p. 27](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=44) · [Propositions 1.10–1.11, p. 34](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=51)
- **⟨1⟩3.** Straightening leaves $eq$ letters on every generic time slice. Downward legs are read as duals. A first-to-last seam passage is $L_c$ for the letter $c$ read on that slice, and a last-to-first passage is its inverse. Each is unitary between the appropriate ordered-word spaces. The product closes on the original ordered word. Full recuts retain the twist from A1 item 4, which is unitary. This covers odd winding in either winding component. The no-event history already has odd temporal winding $q=1$. If $A_i,X_i$ are the multiplicities of simple $i$ in $a_z,X$, the ordinary dimension is $\sum_i A_iX_i\le(\sum_i d_i A_i)(\sum_i d_i X_i)$ because $d_i\ge1$. Thus the bound holds with arbitrary multiplicities in either word or puncture. [A1 §2 items 1, 3 and 4](../../../../annulus-lattice.md#2-results) · [A52.1 ⟨1⟩1](../../../../turned-ring.md#1-changing-the-direction-of-the-trace)
- **⟨1⟩4.** A horizontal primitive curve traverses the spatial cycle once. Read its side return in A52.1's convention, choosing $c=w$ or $c=\bar w$ according to the given orientation. For $X=1$ the tube is $t=1_c$. In the displayed operator of R1, $R_c\otimes1_a$ lands in $\bar c c a$, the crossing $e_c^*:ca\to ac$ then allows $k:a\to1$ and the cap returns to $1$. Cyclicity of the spherical trace gives $\operatorname{Tr}_a(k^*k)=kk^*$ as scalars, so the morphism norm used in bounding the displayed map is the Hilbert norm on this carrier. Both cups have norm $\sqrt d$. The $e$ rows compose on the same $m_z$-dimensional space, giving $|\operatorname{Tr}(B_e\cdots B_1)|\le m_zd^e$ even when the row maps are matrices. [A52.1 ⟨1⟩2 / ⟨2⟩1](../../../../turned-ring.md#1-changing-the-direction-of-the-trace) · [A1 §1](../../../../annulus-lattice.md#1-setting)
- **⟨1⟩QED.** The event factors $d^{-n_P-2n_V}$ are already in both weights in §4 ⟨1⟩1. The quotient in ⟨1⟩4 therefore divides the remaining categorical evaluation by $d^\ell$ exactly once. For positive temporal winding magnitude the bound after cancellation is $d_zd^{eq-e}\le d_zd^{2M}$. For horizontal winding the bound is $m_z\le d_z$. The dimension bound is uniform in time and in the number of events. [PR124 §4](../../../../reconstruction/rg/local.md#4-exponentially-small-charged-deficits-in-the-active-family)

### Application to Output 4

**Inputs.** The loop expansion and winding probability bound of PR124 §4 ⟨1⟩1–3, the checked R1 bound, (4.1), and simple joint unit top as in PR124 §4 ⟨1⟩6. Use A52.1 and A60.1 for the empty torus.

**Output.** R1 provides the estimate required for (4.2) and the deficit upper bound (4.3) on the original time and size schedule.

**⟨1⟩1.** For either reading, $\mathcal Z_z/\mathcal Z_*=m_z+O_{\mathcal C}(e^{-M})$ uniformly for the prescribed $T_0$.

**Proof.** Use PR124 §4 ⟨1⟩1 to express the quotient as the reference expectation of R1's normalized evaluation. Its deviation from $m_z$ is supported on the winding event and is bounded in absolute value by $(d_zd^{2M}+m_z) M T_0(24q_*)^{\lfloor M/8\rfloor}$. By (4.1), $T_0\le2e^M$ and $\lfloor M/8\rfloor\ge M/8-1$, this is $O_{\mathcal C}(M e^{-3M}d^{-2M})$. The constant is uniform over the finite central label set.

**⟨1⟩2.** Equation (4.2) follows, and some nonunit $z$ has $m_z>0$.

**Proof.** The unit instance of ⟨1⟩1 has $m_1=1$, so divide by it at large $M$. The empty torus has vector $(m_z)_z$ in both readings by R1 ⟨1⟩1. Its turned unit row is $\mathcal D^{-1}\sum_z d_z m_z=1$ by A60.1. Since $\mathcal D=\dim\mathcal C>1$, the unit term alone cannot supply this sum.

**⟨1⟩QED.**

**Proof.** At $T_0=\lceil e^M\rceil$, ⟨1⟩2 gives $\mathcal Z_z\ge\mathcal Z_1/2\ge e^{T_0\Lambda}/2$ for $m_z>0$ and all sufficiently large $M$. The ordinary dimension bound of R1 ⟨1⟩3 applied to $Y^M$ bounds $\mathcal Z_z$ above by $d_zD^M e^{T_0\max\operatorname{spec} L_z}$. Taking logarithms gives (4.3) using the strict top input. Multiplication by the PR1 scale proportional to $M$ leaves a deficit tending to zero. The compressed-energy assertion of Output 4 depends separately on §4 ⟨1⟩6.

## R2 findings by step

- **⟨1⟩1.** Each row has $n$ distinct coupons and $2n$ incoming and outgoing legs. The pairings on successive rows are the two alternate matchings, including the wrapped pair recut by A1. The size $2n\ge6$ meets A2's $N>2k$ with $k=2$. Cyclicity exchanges which row starts a period in the ordinary trace. The positive sandwich in the original §10 ⟨1⟩4 has the same power traces by similarity on every nonzero carrier. [A1–A2 §2](../../../../annulus-lattice.md#2-results) · [A97.2 ⟨1⟩1–2](../../../../square-detector.md#2-a-positive-trivalent-example)
- **⟨1⟩2.** Both quarter turns preserve parity, preserve the unordered edges and reverse the time direction on one family of diagonal edges. Reading those legs as duals uses the common symmetric standard cup on $Y$, which is available under PR124 §1 even for a reducible site. There is no leg permutation by a braiding and no dimension factor. The clockwise map in R2 matches the A24 bend when the displayed map is a map of old points into the new coordinates with time upward. When using rightward time as in A78.1, the new time coordinate is the old spatial coordinate and the other turn formula applies. The two maps give the same answer because $S(F)=S^{-1}(F)=F$. The length of the new word is $2m$ and the new number of periods is $n$. [A24 §1](../../../../turned-strip.md#1-the-cut) · [A78.1 ⟨1⟩2 / ⟨2⟩1](../../../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) · [PR10 T-A ⟨1⟩2](../../../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer)
- **⟨1⟩QED.** A52.1 acts on these ordinary trace vectors for arbitrary coupons. Its proof uses the chosen turn in both evaluations, with no sum over lifts or charge-dependent normalization in either reading. A97.2 supplies the checkerboard precedent for one Haagerup bond and both half-period counts at least three. R2 proves the local geometry directly for the common symmetric cup. The exchange of periods and sandwich positivity suffice for the first clause of Output 10.3 on that schedule. The nonproportionality clause at even $M\ge8$ uses the separate commutator and determinant argument in §10 ⟨1⟩5–6. [A52.1](../../../../turned-ring.md#1-changing-the-direction-of-the-trace) · [PR124 §10](../../../../reconstruction/rg/local.md#10-a-face-a-heat-semigroup-and-a-transfer-matrix)

### Period exchange with explicit ordered translates

**Inputs.** Take PR124 §1's symmetrically self-dual $Y$ with common standard cup $r$, $F=F^*>0$ in $\operatorname{End}(YY)$ and $S(F)=F$. Use A1 §§1–2, A24.1, A47.1 ⟨1⟩2 for rectangular recuts as in A52.1 ⟨1⟩1, and A52.1 for the turn. For integers $n,m\ge1$ put $K_z=\operatorname{Hom}(a_z,Y^{2n})$ and let $U_z=L_Y^{-1}$ on that word. Put $P_z$ equal to postcomposition with $F^{\otimes n}$, acting on ordered pairs $(1,2),\ldots,(2n-1,2n)$. Define $Q_z=U_zP_zU_z^{-1}$ and $f_z(n,m)=\operatorname{Tr}_{K_z}((P_zQ_z)^m)$. This is the ordered A1 definition at the sizes outside the hypotheses of A2.

**Output.** For the A52.1 matrix $C$ of either quarter turn, $f(m,n)=Cf(n,m)$. These are power traces of the positive symmetric sandwich on each carrier.

**⟨1⟩1.** The layers $P_z,Q_z$ are positive and their repeated product has the power traces of $P_z^{1/2}Q_zP_z^{1/2}$.

**Proof.** The tensor product of the positive definite $F$ is positive definite, and postcomposition on a nonzero carrier is a unital $*$-representation. Use A1 item 1 for the conjugation defining $Q_z$. On a nonzero carrier $P_z^{-1/2}(P_zQ_z)P_z^{1/2}=P_z^{1/2}Q_zP_z^{1/2}$. The zero carrier has trace zero in either expression.

**⟨1⟩2.** The forward reading of the checkerboard grid at periods $(2n,2m)$ has trace $f_z(n,m)$.

> **⟨2⟩1.** At each height $j\pm1/2$ the word has one leg at every $i+1/2$ modulo $2n$. At row $j$ the pair belonging to vertex $(i,j)$ is at $i\pm1/2$ on both boundaries of its strip.
>
> **Proof.** Draw the two edges from $(i,j)$ to $(i\pm1,j+1)$ for $i+j$ even. The two edges land at distinct midpoints even when both endpoint vertices project to the same vertex on a period of length two. On each row the midpoint pairs partition the ordered slice.
>
> **⟨2⟩2.** With the spatial seam at $x=1/4$, odd rows act by $P_z$ and even rows act by $Q_z$.
>
> **Proof.** For odd rows $x=1/4$ lies in the gap between adjacent groups of paired legs, so the ordered row is $F^{\otimes n}$ by ⟨2⟩1. For even rows the seam at $x=5/4$ lies in such a gap. At both the input and output slices, this move takes the first leg to the last and changes coordinates by $L_Y$ by A52.1 ⟨1⟩1 and the recut identity in A47.1 ⟨1⟩2 / ⟨2⟩2–3. Conjugate the postcomposition action in this cut back by $L_Y^{-1}$ to obtain $Q_z$. The two gaps are still distinct modulo $2n=2$. A1 items 3–4 make the translates periodic since the full turn acts on the source.
>
> **⟨2⟩QED.**
>
> **Proof.** The $2m$ rows alternate the two operators in ⟨2⟩2. Cyclicity gives the stated trace starting on either parity.

**⟨1⟩3.** Both quarter turns give the same grid at periods $(2m,2n)$ with all coupons $F$.

**Proof.** The maps $(i,j)\mapsto(j,-i)$ and $(i,j)\mapsto(-j,i)$ preserve $i+j$ modulo two and take each diagonal edge to a diagonal edge in the exchanged grid. This applies on the covering lattice before passage to the quotient. With time upward and space to the right, the first map sends the lower-left, lower-right, upper-left and upper-right ports of a coupon to the upper-left, lower-left, upper-right and lower-right ports, respectively. Using $r$ on the two bent legs gives
$$
 (1_{YY}\otimes r^*)(1_Y\otimes F\otimes1_Y)(r\otimes1_{YY})=S(F)
$$
by A24.1. The inverse map gives the inverse bend $S^{-1}(F)$. Both equal $F$. The common symmetric cup identifies the dual letters on the edges whose time direction was reversed, so the gluing preserves the word labels.

**⟨1⟩QED.**

**Proof.** Fix the turn used for $C$ in A52.1. Step ⟨1⟩2 identifies the original evaluation and the evaluation of the exchanged grid in ⟨1⟩3. A52.1 identifies the latter with $Cf(n,m)$. Step ⟨1⟩1 gives the sandwich assertion. For $n,m\ge3$ these ordered layers coincide with the A2 layers by covariance and disjointness. For $n=1$ the two layers are the two ordered placements of the bond on a two-site ring.

## Optional sharpening of the balance correction

The additional hypothesis holds on a multiplicity-free site with self-dual summands because the dual functor sends the simple projection of $i$ to the simple projection of $\bar i$ and the projections span the endomorphism algebra. Self-duality of the whole site alone allows an odd field. For example, on $Y=1\oplus g\oplus g^{-1}$ in $\mathrm{Vec}_{\mathbb Z/3}$, the difference of the two nonunit projections is odd, and the balance map from PR124 §6 acts on it by $(D-2)/2$.

**Inputs.** Use PR124 §11.1, its notation and hypotheses, with $b^\vee=b$ on $\operatorname{End}(Y)$. Use the cup-error identity in PR124 §6 ⟨1⟩4 / ⟨2⟩1 and the bound (11.1) at doubling.

**Output.** Equation (11.3) holds with $\sigma_D=(D+2)/2$ and $\eta=2\sqrt D\,\delta/\sigma_D\le m/2$.

**⟨1⟩1.** A balanced correction exists with error at most $\eta$.

**Proof.** Write $(F-F_*)r=[a]$ as in §11.1. Thus $a$ is Hermitian and traceless, and $\|a\|_2=\delta$ by the standard cup trace. Take $b=a/\sigma_D$. The cup-error identity gives $\Pi(Q_b)r=[a]$ since $(Db+2b^\vee)/2=\sigma_Db$. Hence $G=F-\Pi(Q_b)$ satisfies $Gr=r$ and lies in $E$. Use $\|\Pi Q_b\|\le\|Q_b\|_2\le2\sqrt D\|b\|_2=\eta$ to get $G\ge mI/2$.

**⟨1⟩QED.**

**Proof.** Use $\|G\|=1$ from PR124 §11 ⟨1⟩1 and $\|F^2-G^2\|\le (2+\eta)\eta$ by ⟨1⟩1. Apply $\|\Pi W\|\le D\|W\|$ and (11.1) at $m/2$ to $G$. Adding $\|F-G\|$ gives exactly (11.3) with the new $\eta$.

## Imports opened

- [A1–A2 §§1–3](../../../../annulus-lattice.md#2-results). Standard spherical nested solutions, unitary half-braiding and arbitrary bend objects. A2 assumes $N>2k$. A1 supplies the explicit recut at smaller sizes.
- [A47.2 ⟨1⟩4 / ⟨2⟩1](../../../../torus-words.md#2-the-remaining-graph) and [A47.1 ⟨1⟩2–3](../../../../torus-words.md#1-cutting-the-torus). The parallel-curve argument is topological. A52.1 gives the graphical evaluation for arbitrary labelled diagrams beyond the A47 whole-cell graph setting.
- [A52.1 ⟨1⟩1–2 and the matrix output](../../../../turned-ring.md#1-changing-the-direction-of-the-trace). This uses A1's spherical and cut conventions and includes the ordinary trace on $K_z(1)$. The grid hypotheses of A52.2 are specific to its separate positivity claim.
- [A97.2 ⟨1⟩1–2](../../../../square-detector.md#2-a-positive-trivalent-example). The theorem assumes pure Haagerup $\rho$, its real self-duality, the specified positive face and $n,m\ge3$.
- [PR82 §1 ⟨1⟩3–5](../../../../reconstruction/auxiliary-stiffness.md#1-the-two-rings). Its matching categorical estimate is ⟨1⟩5 / ⟨2⟩1–2 in the balanced two-orientation Haagerup model restricted to charge zero. Steps 3–4 treat the auxiliary word restrictions and turn weights. The R1 proof uses the underlying A1 and A52.1 identities directly.
- [A24.1](../../../../turned-strip.md#1-the-cut), [A78.1](../../../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings), [PR10 T-A ⟨1⟩2](../../../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer) and [A60.1](../../../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) for the coupon bend, matrix convention, checkerboard precedent and empty-torus unit row.
- [PR124 §6](../../../../reconstruction/rg/local.md#6-instability-and-the-effect-of-removing-the-endpoint-directions) and [PR124 §11.1](../../../../reconstruction/rg/local.md#111-allowing-an-error-in-the-balance-condition) for the cup-error identity and the balance correction. The optional constant uses these local identities at the pinned revision.

The sign-off covers the two Opus repairs and the optional remark at the recorded hashes. The explicit small-size extension is a new proof in this report and awaits a different-model check.

Signed **GPT-6.2 Sol**, independent referee, 22 December 2026.
