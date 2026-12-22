# Independent referee report on PR124

**PR reviewed** [PR124, local.md §§1–11.1](../../../../reconstruction/rg/local.md)  
**SHA-256** `84fc4526097d71b26ee1ae6358d2dd92a0f4e848cd0488f66175d078cbea606a` (verified)  
**Repository base** `86b17fbd3c4426ac30833d5b305e6b9648098e28` (verified)  
**Reviewer** Claude Opus 5.6 (`claude-opus-5-6`)  
**Writer** GPT-6.3 Astra  
**Date** 22 December 2026

The reviewer is Opus and the writer is Astra. The strict-turn simplification in §8 overlaps an earlier proposal by an Opus instance ([clock packet, opus.md §4](../../../../reconstruction/clock/opus.md)). I did not use that text as evidence, but for §8 step 1 the two sources are less independent than elsewhere.

The verdict is on the exact hash above. The [guide](../../../../reconstruction/rg/README.md#source-provenance) lists a different hash for the originally submitted text, which I did not review.

## Verdicts

I found no false statement and no error in a constant. Two places need a small repair of citation or scope (R1, R2 below).

| Output | Verdict | Exact statement accepted |
|---|---|---|
| 1 (§1) | CORRECT | For $F=F^*>0$ in every simple block, $SF=F$ and $Fr\propto r$, one has $\Pi(F^2)\propto F$ if and only if $F\propto I+U$. Balance is a hypothesis. |
| 2 (§2) | CORRECT | For each sufficiently large $c$ some $s(c)\in(1,2)$ makes $F_c=I+U+cP$ a fixed ray of $F\mapsto\Pi(F^s)$ at that fixed $s$. The ray is repelling along the family. Formula (2.1), $S(e^{tT})>0$ for $t>0$ and the semidefinite strip statement hold for all $c>0$. |
| 3 (§3) | CORRECT | (3.1) with $\kappa=\alpha\eta\varepsilon_D-b>0$, for large $c$, uniformly in large even $M$, separately for the hop and the trivalent pair. $\eta$ and $\varepsilon_D$ depend only on $d$ and the choice of pair. |
| 4 (§4) | CORRECT, citation repaired by R1 | (4.2) for both readings of time and every integer $M\le T_0\le\lceil e^M\rceil$. (4.3) for the continuous sum at large even $M$, at one $c$ fixed by (4.1). The PR1 joint gap fails. (II) holds on large multiples of four. |
| 5 (§5) | CORRECT | For $F>0$ in $E$ with $\Pi(F^2)=\lambda F$ the full top is a simple unit line $[q]$, $q>0$. If $q^\vee=q$ then $q$ is scalar. Unconditional when $Y$ is multiplicity-free with self-dual summands. |
| 6 (§6) | CORRECT | Strict growth of $\operatorname{tr}F^{s+1}$, no strictly positive attractor of $\mathcal T_s$ for any $s>1$, the multipliers (6.1), and the statement for the $\Pi_{\mathscr B}$ rule at $s=2$ only. |
| 7 (§7) | CORRECT | Existence of the strictly positive, balanced, turn-invariant face with $S(\log F)>0$ and the listed nonzero entries. It solves no iteration equation. |
| 8 (§8) | CORRECT | For $T=T^*$, $S(T)>0$: simple joint unit top at even $M\ge6$, the PR103 §3 bound with $B_0=8$, and (II) for the literal density on large multiples of four, including unequal endpoint traces. |
| 9 (§9) | CORRECT | The PR66 band on large $4\mid M$ for each sufficiently large $c$ and on an open neighbourhood **depending on $c$**, the purity limits, the vanishing signal for $m_z=0$, and the persistence statements. |
| 10.1, 10.2 (§10) | CORRECT | As stated. 10.2 uses the strict complementary derivative. |
| 10.3 (§10) | CORRECT AFTER REPAIR | The exchange of periods for $n,m\ge3$ (R2). The nonproportionality at every even $M\ge8$ and every $t>0$, in some puncture that does not depend on $t$. |
| 11 (§11) | CORRECT | (11.1) with $C_D=8(1+\sqrt D)$ for every real $\lambda$, and the listed zero-error classifications. |
| 11.1 (§11.1) | CORRECT | (11.3) with the stated $\sigma_D$, under $\operatorname{tr}F=D$ and $\eta\le m/2$. |

## Findings on §1 and §11

I re-derived every line. The points most likely to hide an error are these.

- **Turn conventions.** Writing out A24.1 for one symmetric cup gives $S([b][c]^*)=c^*\otimes b^\vee$, $S(b\otimes1)=[b]r^*$ and $S(1\otimes b)=r[b^{\vee}]^*$ for Hermitian $b$. All later uses agree with these, including the order reversal in $S^2=\vee$ and the sign for $a^\vee=-a$ in §8.
- **§1 ⟨1⟩1 / ⟨2⟩1.** The PR103 coordinates give $S^{-1}(B)$ at the cut. Replacing it by $S(B)$ is exactly the hypothesis $B=B^\vee$. PR103's site count $N\ge3$ and its test (1) are not used in this identity. $\Phi(I)=\operatorname{ptr}^R S(B)\otimes1=kI$.
- **§1 ⟨1⟩1 / ⟨2⟩2, all simple channels.** The vector $(1\otimes Q\otimes1)(r\otimes r)$ has squared norm $\operatorname{tr}Q$, so a spectral projection in any nonunit block is seen in $\operatorname{Hom}(1,Y^4)$. The bound therefore covers every block, not just the unit one. The Hermitian eigenmatrix exists because $\Phi$ preserves adjoints.
- **§1 ⟨1⟩1, strict case.** $S(B-\varepsilon U)=S(B)-\varepsilon I$ and $(B-\varepsilon U)r=(k-\varepsilon D)r$, so the complement is bounded by $k-\varepsilon D<k$.
- **§1 ⟨1⟩3.** Step 1 gives $(1+\mu-2t)u-u^2\le\mu-2t+Dt^2$, which rearranges to the printed inequality. Here $S(B)=((F-tI)^2)^\vee=(F-tI)^2$. At $t=(1-u)/D$ this gives $(D-1)u\le\operatorname{tr}F^2-1$. Equality in the final weighted mean forces all complementary eigenvalues to equal $u$, using $F>0$.
- **§11 ⟨1⟩1.** Step 1 of §1 is applied to $F-mU$, with turn $F-mI\ge0$. Only semidefiniteness is available and only the weak bound is used.
- **§11 ⟨1⟩2.** $2\lambda=g(1)+\mu-2\operatorname{tr}(p_0R)$ and $|\operatorname{tr}(p_0R)|\le\epsilon$ since $\operatorname{tr}p_0=1$. Hence $\|R'\|\le4\epsilon$. No choice of $\lambda$ is assumed.
- **§11 ⟨1⟩3 / ⟨2⟩1, $r$ not an eigenvector.** With $Br=[c]$ the four-strand vector gives $\Phi_B(I)=c\otimes1_Y$ exactly. Writing $R'r=[e]$, one has $\|e\|\le\|e\|_2=\|R'r\|_2\le4\sqrt D\,\epsilon$, since simple dimensions are at least one. Then $0\le\Phi_B(I)\le(\cdots)I$ and the order-unit argument bounds every eigenvalue without using an eigenvector. $B^\vee=B$ is needed for the formula and holds because $B$ is the turn of a transpose-even element.
- **§11 ⟨1⟩3 / ⟨2⟩QED.** $(1-u)t-Db=(1-u)t-Dat+Dg(a)=Dg(a)$ and $Dg(a)/(1-u)=g(a)/a$. The two errors $4\epsilon$ and $4\sqrt D\,\epsilon$ add to the printed term.
- **§11 ⟨1⟩4.** The identity in ⟨2⟩1 is correct. The coefficient of $f(1)-f(u)$ is $1/D-u/(1-u)=-(u-a)/(1-u)$. The $g_0$ term is nonpositive because $a\le1/(D+1)$. The secant comparison uses $a\le u<1$.
- **§11 ⟨1⟩5.** $\sum w|x-u_*|=2\sum w(u_*-x)_+\le2\sum w(u-x)$, then $\Delta\ge m\ell_m\sum w(u-x)$ and $1-u\ge Dm$. The factor is $8D(1+\sqrt D)/(m\ell_m\cdot Dm)=C_D/(m^2\ell_m)$. For $g=x^s$, $s\ge2$, $\ell_m=(s-1)m^{s-2}$ is the minimum of $f'$ on $[m,1]$.
- **§11.1 ⟨1⟩1.** For Hermitian $b$, $S^2(Q_b)=Q_b$, so $\Pi(Q_b)=(Q_b+b\otimes1+1\otimes b^\vee)/2$ and $\Pi(Q_b)r=[(Db+2b^\vee)/2]$ on traceless $b$. At $D=2$ generation forces $Y=1\oplus g$ with $g\ne1$ invertible, so the odd sign is absent and $\sigma_2=2$ is right.
- **§11.1 ⟨1⟩QED.** $\|\Pi W\|\le\|W\|_2\le D\|W\|$ since $\operatorname{tr}I=D^2$. Using (11.1) at $m/2$ gives the factor $4$.

**Range in which (11.1) has content.** Always $\|F-F_*\|<1$ and $m\le1/(D+1)$. The first bound says something only when $\epsilon<m^2\ell_m/C_D$. For doubling this requires $\epsilon<1/\big(8(1+\sqrt D)(D+1)^2\big)$, about $1.4\times10^{-3}$ for $Y=1\oplus\rho$ in $\mathcal H_3$. This is a scope remark, not an error.

## Findings on §6 and §5

- **§6 ⟨1⟩2.** Correct for both projections, since $F$ lies in the projected space. Hölder is applied to the nonnegative overlaps with exponents $(s+1)/s$ and $s+1$.
- **§6 ⟨1⟩3.** $\lambda\|X\|_2^2=\operatorname{tr}(F^s\{P_a,X\})$ uses $\{P_a,X\}\in E$, which requires $a=a^\vee$. The entrywise difference is $2x_ix_j(x_i+x_j)(x_i^{s-1}-x_j^{s-1})/(x_i-x_j)|(P_a)_{ij}|^2$, as printed. $X=0$ forces $P_a=0$ and then $a=0$. The count $\dim\{a\}-1$ is at least one.
- **§6 ⟨1⟩4.** On $\Pi(Q_b)$ with $b^\vee=\pm b$ the unnormalised derivative is $2+(D\pm2)/2$. Division by $(D+3)/2$ gives (6.1). Tangents in $\mathscr B$ satisfy $Xr=0$, since $\operatorname{tr}X=r^*Xr$.
- **§6 ⟨1⟩5.** I expanded $2\operatorname{tr}(FX^2)-\lambda\operatorname{tr}(X^2)=(1-\lambda)(2D^2+2D-4D^2/a)$, which equals the printed $(D+1)(D-a)(a-a_0)/a$. The second-variation factors $s+1$ and $3$ are right.
- **§5 ⟨1⟩1–3.** The generator fixes $q\otimes1_Y$ and is self-adjoint, so boundedness excludes positive eigenvalues. $S(Z)=q\otimes q^\vee$ and $S^2(Z)=Z$, so $F-\varepsilon Z$ is admissible in step 1. Step 2 uses only $F>0$ and $SF=F$, as §10 requires.
- **§5 ⟨1⟩4.** The $x=1$ term removed from the sum contributes $(\mu-1)(s_0\cdot s_0-s_0^2)=0$. This gives $\operatorname{tr}H\le-s_0\operatorname{tr}(KA_{q^{-1}})+\operatorname{tr}(KU)$ and hence (5.1).
- **§5 ⟨1⟩5.** The cut representation of $S(R_+)$ needs $R_+^\vee=R_+$, true for a polynomial in $F$. The first term acts by $c\mapsto q^\vee c\,q^\vee$, diagonal on $[e_j]$ only because $q^\vee=q$. The author's orientation caveat is accurate.

## Findings on §10

- **⟨1⟩1.** $\operatorname{tr}((F-F^s)S(Z))=\operatorname{tr}((F-F^s)Z)=0$ against $S(Z)>0$ is a valid contradiction. The lazy-average example is correct, because $U$ and $[a][a]^*$ vanish on the mixed summands.
- **⟨1⟩2–3.** The ratio $e^{-(\delta-\delta')s_\ell}$ tends to a positive finite number while $s_\ell\to\infty$, so $\delta=\delta'$. The widths need not agree.
- **⟨1⟩4.** A97.2 is stated for one Haagerup face with $n,m\ge3$. Its geometry extends to any self-dual $F>0$. The size floor is missing from Output 10.3. See R2.
- **⟨1⟩5–6.** If the commutator vanished, $T=1_Y\otimes t$ and $S(T)=p_0S(T)$, contradicting invertibility. The two triples have a free cut for $M\ge8$. The trace identity also follows directly from $\sum_zd_z\dim\operatorname{Hom}(Fz,x)=\mathcal Dd_x$. The strict inequality and the determinant argument are correct for every $t>0$.

## Findings on §8

- **⟨1⟩1.** I went through PR103 §§1–3 and located each use of (1). They are §1 ⟨1⟩3 / ⟨2⟩3, §1 ⟨1⟩4 / ⟨2⟩2, §2 ⟨1⟩4 / ⟨2⟩2 and the bounds of §3 steps 2–4. With $S(T)\ge\kappa I$ the first power of the cut map suffices in the first and in §3. $S(T^\circ+I)=(I-p_0)S(T)+Dp_0$ is block triangular with invertible diagonal. The exponent $B_0=4(p+1)=8$ follows with $p=1$.
- **⟨1⟩2.** $T'-A$ has equal endpoint terms, so both groupings of $A$ and $2T'-A$ give the same sum. $S(A)=(I-p_0)S(T)(I-p_0)$ meets PR10 (R).
- **⟨1⟩3.** With $v'=\sqrt\rho[a]$ and $a^\vee=-a$, the product $W(x)W(y)^*$ gives the field $(x-y)\sqrt\rho(a\otimes1+1\otimes a)$ at cost $(x-y)^2/2$. The condition $S(T)R=0$ of PR61.3 is not needed for its inequality (4). The optimisation gives $\sqrt{K/\rho}$, and $|1+e^{-ik}|\ge\sqrt2$ on $|k|\le\pi/2$.
- **⟨1⟩QED.** The bound $O(|m|\sqrt K)$ is within $C(1+K+|m|)^2$ uniformly in $K\ge1$.

## Findings on §§2, 3 and 7

- **§2.** $S(P)=P$, the spectrum of $F_c$, $g_s$ and $g_2$ are correct. In ⟨1⟩4 the limits are $f\to k+1-D$ and $x\,\partial_xf\to k$, giving a root near $k=D-1$. A47.1 ⟨1⟩1 rests on G5 §1, which allows $u$ to be nonsimple.
- **§3 ⟨1⟩2.** The span of $l$, $z$ and the residual vector is invariant under $P$ and $P$ is rank one there. The deleted matrix has norm below one.
- **§3 ⟨1⟩3–5.** The closure of $uu^*$ by the two neighbouring dimers gives $d_a/d^2$. At $y_0<\varepsilon_D$ the lower bound on $y_1$ exceeds $(1-1/256-1/4)/D>1/(2D)$. The limits needed are $\alpha\to\infty$, $b\to0$ at fixed $d$, before $M\to\infty$.
- **§7.** $S(H)=H^*$ holds through the symmetric cup on $A$. For $Z=fl^*$ the single vacancy leg moves under each turn, so only the untouched term contributes. The bounds $\|\log(I+y)-y\|\le2\|y\|^2$ and $\|\log(I+y)\|\le2\|y\|$ hold for $\|y\|\le1/2$. The trivalent entries are $O(\varepsilon)$ with $2D\varepsilon\|X\|<D^{-1}\log(1+D)$, so this face has weak branching.

## Findings on §§4 and 9

- **§4 ⟨1⟩2.** A $P$ insertion changes the weight by at least $d^{-2}$ and a $V$ insertion by at most one. The conditional bounds hold for every exterior configuration, so successive conditioning gives $q_*^k$ despite the nonlocal loop weight.
- **§4 ⟨1⟩3.** The walk argument is correct, including U-turns at $P$ events. First passage of $\lfloor M/2\rfloor$ gives distance at least $\lfloor M/2\rfloor-1$ and steps cover at most two.
- **§4 ⟨1⟩5.** With (4.1) the error is $O(Me^{-3M}d^{-2M})$ for large $M$, within the stated $O(e^{-M})$. Small sizes are absorbed in the constant.
- **§4 ⟨1⟩4.** The citation of PR82 §1 steps 3–4 does not supply this setting. PR82 is stated for $\mathcal H_3$ and one specific two-orientation strand, and the comparable bound there is step 5. R1 replaces the citation.
- **§9 ⟨1⟩2.** The seed at $P$ meets the hypotheses of PR66.1. $S(P)=P\ge0$ gives (R) after centring. $Cm=m$ and twist-one support come from PR66 §4 step 1 and PR66.2. $\delta_0$ depends only on $(C,m)$, so continuity in the bond applies at the fixed seed. The constants $\eta,g$ and the neighbourhood depend on $c$.
- **§9 ⟨1⟩3.** $\|e^{-tD}E\|_2\le\|E\|\,\|e^{-tD}\|_2$ gives $O(M^4)Z_z(2t)$. The clock guide supplies only the definition of the signal.
- **§9 ⟨1⟩5.** $Z=\Pi(Q_a)$, so $Zr=(D+2)[a]/2$. The outer partial trace of $a$ is $d\,e$, nonscalar, so $F_c+tZ$ leaves the fine cup algebra.

## Repairs supplied by Opus

These are new text by the reviewer. Each **needs a fresh check** by a different model.

### R1. The winding evaluation in §4 ⟨1⟩4 (repair by Opus)

**Inputs.** The Output 4 setting: a history on $2M$ fine strands labelled $w,\bar w$, $d=d_w>1$, a simple central $z$ with $a=a_z$, $m_z=\dim\operatorname{Hom}(a,1)$. A1 §2, A52.1 ⟨1⟩1 and ⟨1⟩2 / ⟨2⟩1, and the curve classification cited in A47.2 ⟨1⟩4 / ⟨2⟩1.

**Output.** If the history has $\ell$ loops, $e$ of them essential, the ordinary trace of its loop diagram in puncture $z$ divided by $d^\ell$ is $m_z$ for $e=0$ and at most $d_zd^{2M}$ in modulus for $e>0$.

**⟨1⟩1.** Contractible loops contribute $d$ each, and for $e=0$ the quotient is $m_z$.

**Proof.** An innermost contractible loop bounds an embedded disk. Remove it by A52.1 ⟨1⟩1. The empty diagram acts as the identity on $\operatorname{Hom}(a,1)$.

**⟨1⟩2.** For $e>0$ the essential loops are isotopic to $e$ parallel straight curves of one primitive slope with time winding $\pm q$, $q\ge0$, and $eq\le2M$.

**Proof.** They are disjoint and simple, so the cited classification applies. Each meets an original generic time slice at least $q$ times, and that slice has $2M$ strands.

**⟨1⟩3.** If $q>0$ the trace of the essential loops has modulus at most $d_zd^{eq}$.

**Proof.** The straight diagram has no coupon or extremum. By A52.1 ⟨1⟩1 it acts on $\operatorname{Hom}(a,X)$, with $X$ a word of $eq$ letters $w,\bar w$, by a composite of bends and inverse bends, unitary by A1 item 1. The trace is at most $\dim\operatorname{Hom}(a,X)\le d_ad_X$, since simple dimensions are at least one.

**⟨1⟩4.** If $q=0$ the trace of the essential loops has modulus at most $m_zd^e$.

**Proof.** By A52.1 ⟨1⟩2 / ⟨2⟩1 with $X=1$, a loop with label $c$ acts on $k:a\to1$ by $R_c^*\big(1_{\bar c}\otimes(k\otimes1_c)e_c^*\big)(R_c\otimes1_a)$. The crossing is unitary and $\|R_c\|^2=d$. The trace Hilbert norm of $k$ is $(kk^*)^{1/2}=\|k\|$, since $kk^*$ is a scalar. Thus each loop has norm at most $d$ on a space of dimension $m_z$.

**⟨1⟩QED.** Divide by $d^\ell$. Step 1 handles the $\ell-e$ contractible factors. For $q>0$ use $eq\le2M$ and $d^e\ge1$. For $q=0$ the quotient is at most $m_z\le d_z\le d_zd^{2M}$.

### R2. Exchange of periods in Output 10.3 (scope repair by Opus)

**Inputs.** $F=F^*>0$ in $\operatorname{End}(YY)$ with $S(F)=F$, the common symmetric cup of §1, and integers $n,m\ge3$. Let $f_z(n,m)$ be the trace on $\operatorname{Hom}(Fz,Y^{2n})$ of $m$ periods of the alternating layers of $F$. A1–A2 and A52.1.

**Output.** $f(m,n)=Cf(n,m)$, with $C$ the matrix of A52.1 for the rightward turn.

**⟨1⟩1.** $f_z(n,m)$ is the evaluation of the diagram with coupon $F$ at each $(i,j)$, $i+j$ even, modulo $(2n,2m)$, joined to $(i\pm1,j+1)$.

**Proof.** Successive rows act on the two disjoint matchings. A2 applies to two-site terms since $2n\ge6$. Cyclicity removes the choice of starting layer.

**⟨1⟩2.** The map $(i,j)\mapsto(j,-i)$ carries this diagram to the one with periods $(2m,2n)$ and the same coupons.

**Proof.** It preserves the parity condition and the adjacency. Each coupon becomes $S(F)$ or $S^{-1}(F)$ according to the reading, and both equal $F$. The common cup identifies every strand with its dual. The new ring has $2m\ge6$ sites.

**⟨1⟩QED.** Apply A52.1 to the diagram of step 1 and identify the turned evaluation by step 2.

### Optional sharpening of $\sigma_D$ (remark by Opus, unreviewed)

If transpose acts trivially on $\operatorname{End}(Y)$, in particular for multiplicity-free $Y$ with self-dual summands, only the even sign occurs in §11.1 ⟨1⟩1. One may then take $\sigma_D=(D+2)/2$ at every $D$.

## Imported results

All results used in proofs are listed as reviewed: A1, A2, A24, A27, A47, A52, A60, A97, PR10, PR20, PR61, PR66, PR79, PR87 and PR103. PR1 supplies definition (II). PR68, A94 and A95 are context only.

- **Hypotheses that do not match as cited.** PR82 §1 in §4 ⟨1⟩4, repaired by R1. A97.2 is Haagerup-specific, and R2 states the general case. A27 §2 step 1 is stated for a simple strand, but its closure identity uses only the standard symmetric cup. PR20 §1 step 4 is likewise general. The trace isometry is PR79.1 step 1 with $X=v=Y$.
- **Hashes.** The current A47, A52, A60, A97, PR20, PR61, PR66, PR79, PR87 and PR103 match the hash in their reviews. The committed PR1 and PR10 do not, and the version of PR10 its referee saw is not in the history. I therefore re-read T-A and T-B at the present text for the uses here. PR82 changed by three lines after review. The reviews of A1, A24 and A27 record no hash.
- **Register dependencies.** The PR124 row omits A27, A97, PR1, PR61 and PR87.

## Diagnostics

These only tried to falsify steps. They prove nothing.

- $S(I)=U$, $S^4=1$, the trace identities and isometry, and $\Pi(Q_b)r=[(D+2)b/2]$ hold numerically for $Y=1\oplus\rho$ in $\mathcal H_3$ on real matrices.
- 4000 random balanced faces there, and 120 to 400 for each of five group-like or matrix sites with $D=2,3,4$, satisfy (11.1) at $s=2,2.5,3$. The worst observed ratio to the bound was $0.047$. (11.3) was tested on the group-like and matrix sites, with worst ratio $0.008$. The constants are far from sharp.
- The derivative spectrum at the cup ray equals (6.1) at $D=2,3,4$.
- Random Newton searches for strictly positive fixed rays of doubling found only the cup ray. They covered $\mathcal H_3$ and $\mathrm{Vec}_{\mathbb Z_2}$ on real matrices, and $\mathrm{Vec}_{\mathbb Z_3}$ on complex ones, where $q^\vee\ne q$ is possible. Other limits had least eigenvalue zero to solver accuracy.
- On six sites of $\mathrm{Vec}_{\mathbb Z_3}$ a random $S(T)>0$ bond had a simple unit top over all nine punctures. The field bound of §8 ⟨1⟩3 held with odd $a$ at twelve random profiles.
- On three sites with $w=1\oplus g$, all 234 sampled words whose evaluation was not affected by winding gave exactly $m_z$ after division by (4.4). The other 66 stayed below the bound.

## Not checked

- The internal proofs of A1, A52, A60, L6, PR66.1 and the mesh limits in PR61.3 beyond the steps used. I relied on their reviews.
- The Open paragraph of §10 and comparisons with the clock packet beyond the definition of the signal.
- Automatic balance when $q^\vee\ne q$. It remains open and nothing here settles it.
- Novelty and external literature.

## Recommended register wording

**Claim.** A balanced strictly positive turn-invariant face is fixed by quarter-turn averaging and doubling only on the ray $I+U$, with the explicit stability bound (11.1). No strictly positive ray attracts under the unbalanced rule. Tuned widths in $(1,2)$ fix branching faces with extensive activity whose sums have a massive band and fail the joint gap. A strictly positive turn suffices for the finite joint gap, short-word bounds and PR1 (II).

**Scope.** Symmetric cup on a generating site with the unit. Balance is a hypothesis, automatic for multiplicity-free self-dual sites. The stability bound degrades as $m^{-2}$ and concerns one face, with no spatial blocking. The §9 neighbourhood depends on $c$. Period exchange requires $n,m\ge3$.

**Depends on.** A1, A2, A24, A27, A47, A52, A60, A97, PR1, PR10, PR20, PR61, PR66, PR79, PR87, PR103.

**Status.** Reviewed, with R1 and R2 marked as repairs awaiting a check by a different model. R1 concerns Output 4 only and R2 the period exchange in Output 10.3 only. Output 9 gives the failure of the joint gap by a separate argument through PR66.

Signed, **Claude Opus 5.6** (`claude-opus-5-6`), independent referee, 22 December 2026.
