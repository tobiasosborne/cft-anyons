# Referee report on FR3, FR3a, FR4 and FR5

*23 December 2026. Referee: Claude Opus 5.6 (`claude-opus-5-6`). Author of the reviewed text: GPT-6.3 Astra.*

*Curated copy. The verdicts refer to the original texts at the hashes below, in their notation. The [translation of symbols](provenance.md#notation), the present locations and the omissions are recorded in [provenance.md](provenance.md). This edition has a separate verdict in this directory.*

**Reviewed file.** *Can two unit squares detect summability, including coexistence?*, now [squares.md](../../../reconstruction/finite-collapse/squares.md) and [families.md](../../../reconstruction/finite-collapse/families.md), original SHA-256
`a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab`.

**Explicit dependency, not refereed here.** FR1 and FR2 in the seed study, now [seed.md](../../../reconstruction/finite-collapse/seed.md), original SHA-256
`249ea42a4f6160527b7af4829d8cde5da02e92f3be0602589888702301edaa03`. I read this file to check that the interface matches. I give no verdict on it.

No numerics. I did not open the separate review of FR1–2.

## Verdicts

| Output | Verdict | Condition |
|---|---|---|
| FR3 | **Accepted, conditional on FR1–2** | None on the proof. Amend the wording in finding 1 before registering. |
| FR3a | **Accepted** | Does not use FR1–2. As an implication (5) ⇒ (2) it is unconditional on data (F). |
| FR4 | **Accepted, conditional on FR1–2** | Add the one-line repair R1 on $n_*$. |
| FR5, parts 1 and 2 | **Accepted, conditional on FR1–2** | None. |
| FR5, part 3 | **Accepted** | Does not use FR1–2. Add repair R2 for the local realisation and the wording in finding 6. |

No step is false. No output needs its statement weakened. R1 and R2 supply missing justification for statements that are correct.

**What survives if FR1–2 fail their review.** These parts do not use them.

- FR3a, and FR3 up to the bound $\epsilon(q)\le\epsilon_*$. The number $\epsilon_*$ is then only a positive constant.
- FR4 ⟨1⟩1 and ⟨1⟩2, the implications 1 ⇒ 3, 4, 5, and 1 ⇔ 2. The last holds directly: if $\mathcal O$ is summable and $\mathcal O'$ is another orbit, the sizes $m_j\in\mathcal O$ with $m_j\le\nu'2^j<2m_j$ satisfy $m_{j+1}=2m_j$ and $\kappa_{\nu'2^j}\le2\kappa_{m_j}$, so the sum over $\mathcal O'$ is finite.
- FR5 part 3, which needs only HF0, HF4, PR158 S, VR3, VR3.1 and the parts of FR4 just listed.

These parts fall with them: FR3's later bounds, 3, 4, 5 ⇒ 1, every exponential rate in FR4, and FR5 parts 1 and 2.

## Findings by importance

1. **The comparison with PR162 omits HF3 (attribution, essential for the register).** PR162 HF3 already has a one-size decision that reads only the sizes $m$ and $2m$: $\log q_m(m)+\gamma_m\le\bar w$ and $\gamma_m\le\theta_1(\mathcal C,\bar w)$ give bounded heat and decay faster than every power on the orbit. It needs the turn on one orbit only. So a two-size test as such is not new. FR3 adds an **explicit** threshold, an **exponential** rate, conclusions on the **whole** progression, and a test number that needs no $\lambda_{2q}$. It pays with the turn on the full progression. State this in the paragraph *Difference from PR162*.
2. **"With no heat assumption" (FR3, wording).** The first half of (2), $q_q(q)\le H$, is itself a bound on the unit heat at aspect one at the size $q$. Write "with no heat bound beyond $q_q(q)\le H$ at the one size $q$". No bound at any other size is used, see the audit below.
3. **The constant $n_*$ in FR4 (6) (repair R1).** The statement fixes $n_*$ before the interval $[s_0,s_1]$. The proof in ⟨1⟩5 ⟨2⟩4 works only when $s_0n/2$ is past the start of the chosen orbit. The gap closes by enlarging $C''$.
4. **Two different strands in FR5 ⟨1⟩5 ⟨2⟩3 (repair R2).** PR140 §3 treats two copies of **one** strand $u$. Here the supplied faces may live on different strands $u_A\not\cong u_B$. The same calculation works, and R2 writes it out.
5. **Late sizes only (introduction, wording).** The sentence on exponentially small splittings and an unscaled gap should say "at all sufficiently large sizes". The first such size and both constants depend on the family and are not computed.
6. **The ends of the crossing (FR5 part 3, wording).** The members at $t=\pm1$ are the direct sums $T(\pm1)$. They have the limit vectors $v^A$ and $v^B$. They are not the supplied rules $T^A$ and $T^B$. Say also that both rules must be given on the same $\mathcal C$ and the same progression.
7. **Citation.** PR158 S is cited by the hash of the first edition. The repository copy is [charged-fold/square.md](../../../reconstruction/charged-fold/square.md), SHA-256 `110e3385afd41995dba9bfe278d38166471b3ab42a3fec63bc82d045a82f91c8`. The argument of S ⟨1⟩1–2 is the same in both. Cite the repository copy on integration.

## FR3, step by step

Direction of the turn. From VR0(i), $Q_n(m)=\mathcal D\,e^{n\Lambda_m-m\Lambda_n}q_m(n)$. I used this one formula throughout. All sizes used are $q$, $2q$ and $iq$ with $1\le i\le M$. They lie in $\mathcal N$ because $q=bj$ gives $iq=b(ij)$ with $ij\ge j_0$.

| Step | Finding |
|---|---|
| (1) | Correct. $Z_1(2q,2q)=\lambda_{2q}^{2q}q_{2q}(2q)$ and $2q\Lambda_{2q}-4q\Lambda_q=-2\gamma_q$. |
| ⟨1⟩1 | Correct. $Q_{2q}(q)=\mathcal De^{\gamma}q_q(2q)$, then $q_q(2q)\le s$. So $d\ge s(1-e^{-\gamma})\ge0$ without (2). |
| ⟨1⟩2 ⟨2⟩1 | Correct. $1-e^{-\gamma}\le d/s\le\frac12$. Substituting $q_{2q}(2q)=e^{2\gamma}(s-d)$ gives $e^\gamma q_q(2q)-q_{2q}(2q)\le e^{2\gamma}d+(e^\gamma-e^{2\gamma})s\le e^{2\gamma}d\le4d$. The unit difference is one of the nonnegative terms of the joint difference, with weight one. |
| ⟨1⟩2 ⟨2⟩2 | Correct expansion. |
| ⟨1⟩2 ⟨2⟩3 | Correct. The moment inequality is $x^2(1-x^{M-2})\le(M-2)x(1-x)$ on $[0,1]$. The variable is $x=(\mu/\lambda_{2q})^q$, so the moments are $q_{2q}(q),q_{2q}(2q),q_{2q}(Mq)$. In the last term $q_{2q}(Mq)\le q_{2q}(2q)\le e^\gamma s$ needs $M\ge2$, which holds. In fact $K_H$ could use $2(M-2)$ in place of $2(M-2)H$. |
| ⟨1⟩3 (4) | Correct for both pairs $(iq,q)$ and $(iq,2q)$. The exponent of the second is $iq\Lambda_{2q}-2q\Lambda_{iq}=-2s_i'-i\gamma$. At $i=2$ it reduces to $Q_{2q}(2q)=\mathcal Dq_{2q}(2q)$, as it must. |
| ⟨1⟩3 ⟨2⟩1 | Correct. $-s_i'=i\kappa_q-\kappa_{iq}/i$ and $\kappa_{iq}\ge0$. From (3), $s(1-e^{-(M-1)\gamma})\le K_Hd\le\frac12$ and $s\ge1$, so $e^{(M-1)\gamma}\le2$ and $e^{M\gamma}\le4$. The bound is uniform in $i\le M$, and no separate estimate for each multiple is assumed. |
| ⟨1⟩3 ⟨2⟩2 | Correct. The bracket is $q_q(iq)-e^{-s_i'-i\gamma}q_{2q}(iq)$. Use $q_q(iq)\le s$, $e^{-s_i'}\ge1$, $e^{-i\gamma}\ge e^{-M\gamma}$ and $q_{2q}(iq)\ge q_{2q}(Mq)$. |
| ⟨1⟩4 | Correct. This is how two adjacent squares control the weights on the finite interval $1\le i\le M$. The two readings of $T_{iq}$ at times $q$ and $2q$ are traces at the sizes $q$ and $2q$. Their difference is $\sum d_p\,y(1-y)$, which forces every weight near $0$ or $1$. The count is at most $8\mathcal DH\le R$. |
| ⟨1⟩5 | Correct. The entries are $e^{s_i'}y\le y$. Among $R+1$ positions one has $y\le\frac12$. The bound $e_R\le(\sum y)^R/R!$ and the definition of $\delta_H$ give $\epsilon(q)\le\epsilon_*$. |

Interface with FR1–2. $h_p=R+1$ for every $p$ and $R_1\ge1$ hold. The definitions of $x_{p,i}$, of the range $i\le M$ and of $\epsilon_*\le1/(2A)$ agree with the dependency. The choice is not circular: $H$ fixes $R$, then $M$, $\epsilon_*$, then $K_H$, $\delta_H$. The final constants depend on $\mathcal C$ and $H$ only.

## FR3a, step by step

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $V=\sum y_i^3-P^2=\sum y_i(y_i-P)^2$ since $\sum y_i=1$. By VR0(ii) the unit maximum is $\lambda_q$, so $x=1/q_q(q)$. |
| ⟨1⟩2 | Correct. $V\ge x(x-P)^2$ and $x\ge P\ge1/H$. Also $x^3-P^3\le3(x-P)$ for $0\le P\le x\le1$, and $d(q)=x^{-1}-Ux^{-4}$. The positive part is needed, because $P^3<U$ is possible although $x^3\ge U$. |

The four-trace version is not overstated. It uses exactly four unit traces and no eigenvalue. At given $(H,q)$ it is only sufficient for (2). The equivalence in FR4 is between the existence of **some** $H$ and $q$ for (5) and for (2), and it is stated that way.

## FR4, step by step

| Step | Finding |
|---|---|
| ⟨1⟩1 ⟨2⟩1 | Correct. HF4(iii) gives one vector at all **dyadic** aspects on $\mathcal O$. Monotonicity in the time and equal limits at the two dyadic ends give uniformity on a compact interval. |
| ⟨1⟩1 ⟨2⟩2 | Correct. $\kappa_n=na_n\le2ma_m$. This uses that $a_n$ is nonincreasing on the **progression**, which is PR158 S and not HF0. |
| ⟨1⟩1 ⟨2⟩3 | Correct. The exponent is $n\Lambda_l-l\Lambda_n=(n/l)\kappa_l-(l/n)\kappa_n$. The turned trace is at the size $l\in\mathcal O$ and time $n$, with $n/l\in[1/(2s_1),2/s_0]$. The limit is $(Cv)_p=v_p$, so other orbits get the same vector. $C^2=1$ is not used. |
| ⟨1⟩2 | Correct. The $k$th power sum is $\lambda_q^{-ikq}Z_p(iq,kq)$ with the stated factor. Both tend to $v_p$, and the count is an integer. Only the finitely many $i\le M$ are needed. |
| ⟨1⟩3 ⟨2⟩1 | Correct, including $v_p=0$, where $e_1$ is the whole sum. $P,V,U\to1/v_1,0,1/v_1^3$. Every fixed $H>v_1$ works. |
| ⟨1⟩3 ⟨2⟩2 | Correct. FR2 (6) bounds $\kappa_n$ at all $n\ge q$ in $\mathcal N$, also at sizes that are not multiples of $q$, so every orbit is summable. |
| ⟨1⟩4 | Correct. $q_{2m}(2m)\le e^{\gamma_m}q_m(2m)\le e^{2\kappa_m}q_m(m)$ is iterated upwards from $m$. The result is a **lower** bound on $q_m(m)$, which is the direction needed in ⟨1⟩5 ⟨2⟩2. |
| ⟨1⟩5 ⟨2⟩1 | Correct. Each small entry times the $v_p$ large ones is a distinct term of $e_{v_p+1}$. The exact count is used, and it holds by ⟨1⟩2. |
| ⟨1⟩5 ⟨2⟩2 | Correct. $\sum_pd_pv_p=\mathcal Dv_1$ is the first row of $v=Cv$. The deficit is $\mathcal Dv_1-Q_{q_j}(q_j)$ plus the tail. Both are bounded above by exponentially small terms. |
| ⟨1⟩5 ⟨2⟩3 | Correct. The factor $\sum x^{s_0/2}$ is a trace at the aspect $s_0/2$, bounded by ⟨1⟩1. |
| ⟨1⟩5 ⟨2⟩4 | Correct for large $n$ depending on $s_0$. See R1. |
| ⟨1⟩6 | Correct. With $x=(\mu/\lambda_n)^n$ one has $E=-\log x$. By convexity $-\log x\le2(1-x)$ on $[\frac12,1]$. For the tail $x\le Ce^{-c'n}$ gives $E\ge c'n-\log C$, which is linear at late $n$. The deficit $\Lambda_n-\log\mu=E/n$ is then bounded below. |

**The cluster.** The step treats a group of $v_p$ levels in each puncture and allows ties. It uses no isolation, no simplicity and no ordering inside the group. It does not say how the levels inside the group split.

### Repair R1, to be added after ⟨1⟩5 ⟨2⟩4

**[Text moved by the editor.]** R1 is now [FR4 ⟨1⟩5, steps ⟨2⟩5 and ⟨2⟩6](../../../reconstruction/finite-collapse/squares.md#3-equivalence-and-the-separation-of-levels).

## FR5, step by step

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $q_q(q)$ and $d(q)$ are continuous because $\lambda_q>0$ is continuous. The number $H_x$ stays fixed on the neighbourhood, so $\delta_{H_x}$ does too. The late unit square bound comes from FR2 (6) at $t=n$. |
| ⟨1⟩2 | Correct. One $H\ge1$ above the common bound exceeds every $v_1(x)$, so FR4 supplies a late $q\in\mathcal O$ for each $x$. Strict (5) is also open and implies strict (2). On the finite initial segment $\kappa_n\le\gamma_n$ is bounded by continuity. |
| ⟨1⟩3 | Correct for $\mathcal N$ and for $\mathcal O$. $\sup_{\mathcal X}\kappa_n\le\sup_{\mathcal X}\gamma_n<\infty$. |
| ⟨1⟩4 | Correct. $Q_n(n/2)/\mathcal D\to v_1=1$ enters the VR3 threshold, and VR3.1(iii) makes the vector locally constant. |
| ⟨1⟩5 ⟨2⟩1 | Correct. The extra factors $e^{nm(\cdot)}$ are symmetric in $n,m$, so the turn persists. The top logarithm and the bulk term $\lvert t\rvert$ are as stated. For $t\ge0$, $\kappa_n(t)=\max(\kappa^A_n,\kappa^B_n-2tn^2)$. |
| ⟨1⟩5 ⟨2⟩2 | Correct. The factors at time $sn$ are $e^{s(\kappa^A_n-\kappa_n(t))}$ and $e^{s(\kappa^B_n-\kappa_n(t))-2tsn^2}$ for $t\ge0$. The other sign is symmetric. |
| ⟨1⟩5 ⟨2⟩3 | Correct claim, incomplete citation. See R2. |

**The subexponential threshold is not overstated.** If all members are summable, the upper limit in (9) is at most $e^{-c_0}<1$. So witnesses with $\frac1n\log\kappa_n(x_n)\to0$ along infinitely many sizes suffice. The upper limit in (9) is never above one, since $\kappa_n\le na_{bj_0}$ and $a_{bj_0}$ is bounded on $\mathcal X$, so (9) is an equality when it holds. This weakens the witness hypothesis $\kappa_n\ge n^{-r}$ of PR162 HF5(iii) but strengthens the data from one orbit to a progression. **It must not be quoted for data on one orbit.** The member obtained is non-summable and nothing more, as the text says.

### Repair R2, to replace the proof of ⟨1⟩5 ⟨2⟩3

**[Text moved by the editor.]** R2 is now [Lemma R2](../../../reconstruction/finite-collapse/families.md#2-lemma-r2-the-direct-sum-of-two-self-turned-faces).

## Hidden assumptions that I looked for

| Possible assumption | Result |
|---|---|
| Convergence | FR3, FR3a and FR5 part 1 (the direction from a cover) use none. FR4 imports it from HF4 on one orbit at dyadic aspects and **proves** the extension to all sizes and real aspects. |
| Uniform heat | None. FR3 uses $q_q(q)\le H$ at one size. The bound at the sizes $iq$, $i\le M$, is derived in ⟨1⟩3. FR5 assumes no common bound and derives it from compactness. |
| A bound on the number of nearly degenerate levels | None is assumed. In FR3 the count at most $R$ is derived, explicit and uniform in $p$ and $i\le M$. In FR4 the exact count $v_p$ holds only from a size that depends on the family and is **not** effective as proved, because HF4 is not. |
| A spatial return | None is used or claimed. The arguments involve eigenvalue lists with puncture labels. No marks, retained variables, locality or products occur. The local statement in FR5 ⟨1⟩5 concerns closed traces of a supplied face. |
| A turn at real times | None. Real times enter only through monotonicity between two sizes. |

## Caveats for the register

- **The turn is needed on a full progression.** FR3 tests two sizes, but the hypothesis concerns all multiples. No statement here holds for one doubling orbit alone.
- **The test detects collapse only.** Passing implies $\kappa_n\to0$. Failure at finitely many sizes, or at every size for one fixed $H$, does not prove non-summability, since a summable member may have $v_1\ge H$. The final reading states only the correct direction.
- **Explicit does not mean usable.** $\delta_H$ is computable from $C$, $(d_p)$ and $H$, but it is extremely small. The constants of FR4, and $H$, the sizes, $C_0$ and $c_0$ in FR5, are not effective as proved.
- **No existence.** No non-summable member is exhibited for any category, and none is shown to have bounded heat, a floor or a simple joint vacuum. FR5 part 3 is conditional on two supplied summable rules with different vectors. PR151, PR156 and PR0 are not advanced beyond this diagnosis.
- **Scope.** The argument holds for every nontrivial unitary fusion category. No special class is used.

## Dependencies checked

| Input | Hash or location | Use | Status |
|---|---|---|---|
| FR1–2 | `249ea42a…301edaa03` | FR3 last step, FR4 ⟨1⟩3–5, FR5 parts 1 and 2 | **Reviewed separately, pending here** |
| PR151 VR0 | [closed.md](../../../reconstruction/vacuum-return/closed.md), `88a4203b…e66d49b` | Turn, unit maximum | Reviewed |
| PR151 VR3, VR3.1 | [doubling.md](../../../reconstruction/vacuum-return/doubling.md), `85eb44c4…a20d103f` | FR4 ⟨1⟩4, FR5 ⟨1⟩4 | Reviewed |
| PR158 S ⟨1⟩1–2 | `fc871568…d66707adf` | $f$, $\Lambda_n/n$ and $a_n$ on the progression | Reviewed |
| PR162 HF0, HF4 | [proof.md](../../../reconstruction/heat-windows/proof.md), `1ac065db…ad9a2aa` | $\kappa_n\le\gamma_n\le2\kappa_n$, limit vector | Reviewed |
| PR162 HF7.1 | [local-rules.md](../../../reconstruction/heat-windows/local-rules.md), `b4f35e2b…fb2c6342` | Example of an input class for FR5 | Reviewed |
| PR140 §3, A1 §§1–3 | [PR140 §3](../../../reconstruction/gap-heat/README.md#3-doubling-the-strand), [A1](../../../annulus-lattice.md) | FR5 ⟨1⟩5 ⟨2⟩3, extended by R2 | Reviewed, extension proposed here |

These files do not differ from base revision `783615e8`. HF1 is listed as an input but enters only through HF4. PR156 is read for context and is used only through HF4.

R1 and R2 are written by this referee. By the project rule they need a check by a different model, for which the author qualifies.

**Signed.** Claude Opus 5.6, 23 December 2026, on SHA-256
`a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab`. FR3a and FR5 part 3 accepted. FR3, FR4 and FR5 parts 1 and 2 accepted conditional on FR1–2 at `249ea42a4f6160527b7af4829d8cde5da02e92f3be0602589888702301edaa03`. R1 and R2 are to be added, and findings 1, 2, 5 and 6 are to be amended in the wording.
