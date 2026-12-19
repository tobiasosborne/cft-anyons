# Cross-check of the joined descent theorem (PR52, PR54, PR55, PR44)

*19 December 2026. Signed by the independent **Claude Opus 5.5** red team (`claude-opus-5-5`). The author of all four studies is GPT-6.3 Astra.*

**Pinned by SHA-256.** None of the files below moved between my first and last hash (06:38 to 06:51 UTC). `HEAD` moved from `523f78e` to `2b350bf` meanwhile and is not used.

| study | SHA-256 | role |
|---|---|---|
| [PR54, dominant-descent.md](../../reconstruction/dominant-descent.md) | `f84facd919cd4daf61284f74430d975b4b39c0601953b1282d5e463ae43dbf74` | reviewed, every numbered step |
| [PR55, twisted-descent.md](../../reconstruction/twisted-descent.md) | `ff345877f1ef8df53890c2cb55e9b3e6c668865e97705cfe663957b90ed0c3ff` | reviewed, every numbered step |
| [PR52, group-transport.md](../../reconstruction/group-transport.md) | `bc6e560e8cd662f94052f56c65ca74dc652e577b079aa137d4b53eb95b5a7675` | audited at the load-bearing steps listed below |
| [PR44, annular-controls.md](../../reconstruction/annular-controls.md) | `5ae12bbf45e26bf74fc092298368acbe3e6234d7885e0e45882fba98b4320f57` | audited at the load-bearing steps listed below |
| [PR43, annular-preparation.md](../../reconstruction/annular-preparation.md) | `7b9d1820b59e5f59bcc58b9ddcc4c8bd7c2c801a89da2fc65cc5234631c06414` | §4 (8) only |
| [PR1, principle.md](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` | interface only |

**Independence.** I read the existing [PR54 review](dominant-descent.md) and the reviews of PR43, PR44 and PR52 for scope. I did not read the separate PR55 review. All mathematical checks were by hand. After reaching the verdict I ran the repository tests. The exact $S_3$ test of the PR55 cover passes. One unrelated module could not be imported here because `flint` is not installed.

## Verdict

**I found no counterexample and no failing step.**

| case | verdict |
|---|---|
| Arbitrary dominant unitary tensor functor $J:\mathcal C\to\mathcal E$, $\mathcal E$ nontrivial, source passing PR1 (PR54.1–54.3) | **Accepted as written.** |
| Every nontrivial unitary pointed input, every $\omega$ (PR55.1, pointed part of PR55.2, PR55.3) | **Accepted as written**, conditional on the crossing input under F1. |
| Morita partners (last clause of PR55.2) | **Accepted as written**, for a *supplied* PR14 context. The phrase "all group-theoretical categories" is **not** proved in PR55. S2–S3 below propose the missing step. They are unreviewed. |

PR0 itself stays open. By S4 below this method, started from finite groups, cannot leave the group-theoretical class.

## What must change before any external use

1. **F1. The analytic input is external and very recent.** Test (I) rests on PR52.3 ⟨1⟩4, hence on PR43.4 and [A44 (R)](../../critical-rectangles.md) at $d=\sqrt2$. The source is [Evans, Lemma 8.1(2), p. 25](https://arxiv.org/pdf/2611.27892#page=25), a preprint dated 20 November 2026. I read the lemma. It covers $q\in[2,4)$, so $q=2$ is inside its range, and both long directions. Its proof cites [Duminil-Copin, Li and Manolescu, §5.2, pp. 55–56](https://arxiv.org/pdf/1711.02338#page=55), which calls the last transfer "standard". I did not check that transfer. The numbered [Theorem 1.5, p. 8](https://arxiv.org/pdf/1711.02338#page=8) displays only horizontal crossings. State this hypothesis in any claim.
2. **F2. Prior work is not cited in PR55.** The finite cover and the functor are known ideas. What appears new here is the transfer of the four lattice tests and the bound on target measurements.
   - Existence of a finite extension with abelian kernel that kills any class is [Evans and Gannon, Proposition 3, p. 36](https://arxiv.org/pdf/1804.11145#page=36), and also [Tachikawa, §2.7, p. 15](https://arxiv.org/pdf/1712.09542#page=16) and [Wang, Wen and Witten](https://arxiv.org/pdf/1705.06728#page=9).
   - The functor $\mathrm{Vec}_H\to\mathrm{Vec}_G^\omega$, its right adjoint, the algebra $I(1)$ in the untwisted centre and its local modules are in Ostrik's argument, sketched on the same [p. 36 of Evans and Gannon](https://arxiv.org/pdf/1804.11145#page=36). This is the categorical content of PR54.1 in this case. Chiral nets for every twisted double are their [Theorem 3](https://arxiv.org/pdf/1804.11145#page=20).
3. **F3. "Nothing uses a continuum Hamiltonian" is true but easy to misread.** The dynamics is $m$ copies of the critical Ising chain, with the self-dual coupling put in by hand. The output has ray charges $m/2$. For the default cover and the left regular action of $H$ on coordinates, $m=N^N$. The physics one expects is an orbifold of $m$ Ising layers by $\ker\pi$, possibly with discrete torsion. That identification is not proved in the study.
4. **F4. The category is selected through the observables.** As in [O1 of the earlier cross-check](cross-check.md), the dynamics fixes the neutral net and its centre. The representative in the Morita class comes from the chosen regular heights. Say "recovers $\mathcal E$ from the oriented height inclusion", and do not say that the Hamiltonian singles out $\mathcal E$.
5. **F5. The tensor order now matters.** $\mathrm{Vec}_G$ and $\operatorname{Rep}G$ are each equivalent to their tensor opposites, so PR52 could not detect an error in orientation. $\mathrm{Vec}_{\mathbb Z_3}^{\omega_1}$ is not (see the diagnostic). The distinction rests on [PR8 D5](../../reconstruction/inclusion.md#5-fixing-the-tensor-order), which answered objection G1 of the [sectors review](sectors-review.md). PR1 is applied afresh on the target, so no step here changes it.

## PR54, step by step

**§1.**

- **⟨1⟩1 ⟨2⟩1–2, QED. Correct.** The matrix $\sum_j[ij:k]$ is strictly positive, and $i\mapsto d_{Ji}$ and $d_i$ are positive eigenvectors equal at the unit. The image cups have squared norms $\operatorname{Tr}T^*T$ and $\operatorname{Tr}(T^*T)^{-1}$, both $d_{Jc}$, so $T$ is unitary. Frobenius–Schur signs do no harm, since each bend uses a cup together with its own adjoint, or a cup and cap related by $T$. Example: for the semion the target simple $g$ has sign $-1$. No lift of order two exists, since $\delta\beta(h,h,h)=1$ when $h^2=1$, while $\omega(g,g,g)=-1$.
- **⟨1⟩2 ⟨2⟩1–2, QED. Correct.** A resolution of $c$ followed by resolutions of each $Jc_i$ resolves $Jc$. The bracket loses nothing by L6 item 2. The L6 item 3 and 4 computations use only naturality, multiplicativity and the zigzags, so they hold for arbitrary sides.
- **⟨1⟩3 ⟨2⟩1–2, QED. Correct.** The corner at $U$ meets every source block because $M_p^U=\operatorname{Hom}(U,a_p)\ne0$. The multiplicity is therefore independent of $X$. Zero *columns* are excluded by dominance. Zero *rows* occur (see the diagnostic).
- **⟨1⟩4 ⟨2⟩1–2, QED. Correct, and this is the step on which uniqueness of the vacuum rests.** Equality in Cauchy–Schwarz forces $e^z_{Jc}(\xi\otimes1)=1\otimes\xi$ for all $c$, then on every target simple by dominance. Without dominance this fails: a functor onto a proper fusion subcategory leaves a nonzero relative centre. So $m_{1z}=\mathbf1_{z=1}$ needs the hypothesis, and has it.

**§2.**

- **⟨1⟩1–2. Correct.** The A1 bend has side $V$ and identity disk, and its image has side $Y=JV$ and identity disk. Terms across the seam are covered because the shift goes with the words. The unit module for the time action is irreducible and has multiplicity one, so its range is exactly the old unit summand.
- **⟨1⟩3, QED. Correct.** I rederived $E_l(B)_i=d_i^{-1}\sum_{a,\mu}d_aB_{a;i\mu,i\mu}$. It is unital because $\sum_an_{ia}d_a=d_i$. The two factors of $C_0$ involve only the two finite simple lists. The vacuum identity uses that the traced exterior of $J(gf^*)$ lies in the image algebra. This is where the cut could have failed. It does not, because $E_l$ is the trace-preserving expectation on the same $l$ cells and $J$ commutes with the partial trace on the others. The proof never needs $E_l$ to respect products, or different cuts to be compatible.

**§3.**

- **⟨1⟩1. Correct.** Target sectors other than the unit vacuum may contain several source sectors. Even the target unit contains charged source sectors, and all of them start above the joint gap $g$. Every column holds a source label with bounded lowest energy by [V5](../../reconstruction/vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound). V5 is needed because that label may lie outside the source generator list.
- **⟨1⟩2. Correct.** The order is right: lift, take $E_l$, use the source test, transport the joint band norm, then apply (3). V2 and M2 are used in both directions with the heat bound at half the time.
- **⟨1⟩3, QED. Correct.** The band compressions carry over with the same constant. Test (III) involves the unit ground only, and that vector stays in $\iota_nK_1(X)$.

## PR55, step by step

**§1. Correct in every line.** I recomputed the following.

- **⟨1⟩1.** The product of (1) over $x$ gives $\omega^N=\delta w$ with the stated signs. The chosen roots keep $u$ normalised.
- **⟨1⟩2.** $(g\cdot f)(x)=f(xg)$ is a left action. Equation (1) gives $(\delta t)(g,h,k)(x)=\alpha(g,h,k)$, which is constant in $x$.
- **⟨1⟩3.** Associativity is $c(g,h)c(gh,k)=(g\cdot c(h,k))c(g,hk)$. The order is $N\cdot N^{N-1}$.
- **⟨1⟩4, QED.** $\delta v$ has class $c^{-1}$, so $\pi^*t\,\delta v$ is scalar. Then $\delta\beta=\pi^*\alpha\cdot1\cdot\pi^*\delta u=\pi^*\omega$, and $\beta$ is normalised because $v(1_H)=1$. Other sections or roots give another valid pair $(H,\beta)$. No later step needs a canonical choice.

**§2.**

- **⟨1⟩1. Correct.** With associators from $(gh)k$ to $g(hk)$ the coherence equation is $\omega=J_2(a,b)J_2(ab,c)/\big(J_2(b,c)J_2(a,bc)\big)$, which is $\delta\beta$ for $J_2=\beta^{-1}$. The inverse is needed and is there.
- **⟨1⟩2. Correct.** $U$ is unitary in the left bracketing. The full matrix blocks of size $r|\ker\pi|$, which mix lifts of one grade, act on the source as disorder-type operators. They are controlled by PR54 (3) and are not assumed to be source words.
- **⟨1⟩3. Correct.** The target must be nontrivial, so $N>1$ and $H$ is nontrivial, as PR52 requires.
- **QED. Correct in the stated scope.** PR44 needs the schedule step $q=2$ and padding to $\max(k,2)=3$ cells.

**§3. Correct.** With $q(b+c)-q(b)-q(c)\equiv\lfloor(\bar b+\bar c)/N\rfloor$ the coboundary of $\beta$ is $\pi^*\omega_t$. At $N=2$, $t=1$ the value at three nonidentity elements is $-1$ and a normalised coboundary is $1$ there. The map $(x,y)\mapsto(-y,x)$ is a single four-cycle, so $r=1$, $m=2$ and $Y=2(1\oplus g)$. The general construction also gives $\mathbb Z/4$ in this case, since $c(g,g)\ne1$.

## Load-bearing steps audited upstream

- **PR52.1 (3) and (2).** The bond weights and the split into $W_s$ and $W_{s+M/2}$ are right. The squared limits sum to $(b^3-b)/24$ per layer. With (7) this gives $2(m/24)(8-2)=m/2$.
- **PR52.2 ⟨1⟩2–3.** The three-cell word fixes $a_j,a_{j+3},t_j$ and acts freely on the two interior sites $w_{j+1},w_{j+2}$.
- **PR52.3 ⟨1⟩3.** At most $2a$ bonds of norm $2m$ are lost, so $4m+1$ leaves $a$ per configuration. The subset sum is bounded by $\dim W/(es)$.
- **PR52.3 ⟨1⟩2.** The charges that generate the centre really are a faithful representation and all flux bundles with trivial stabiliser character.
- **PR43.4 (8).** Cauchy–Schwarz and Hölder give the exponent $(1-a)/(40-4a)$ as stated. Lengths add to $20n$.
- **PR44.2 ⟨1⟩3.** I recomputed the penalty. The surplus is $r+r\|h\|(2s_0+2k+1)-(2s_0+2k-2)\|h\|\ge r$.
- **PR44.3 ⟨1⟩2.** The compression uses $s+1$ unit insertions and is the same word in every puncture.

## Attacks that failed

- **A second vacuum.** It would need a nonzero $\xi:1\to b_z$ that commutes with all crossings of $\mathcal C$. Dominance excludes it.
- **Hidden use of charged simplicity.** PR54–55 use only V5. V5 cites A72.1 only to exclude a one-dimensional unit space. For the PR52 source that case is excluded independently by (2) at $|u|=2$.
- **Dropping a source sector.** Zero rows only remove sectors. No test asks for a lower bound on a removed sector.
- **Enlarged local algebra.** Finite index alone would give a constant. Here the constant is explicit and independent of $l$ and $n$.
- **Failure of time transfer.** Every term of every mode is an image word at the same lattice index. No phase, shift or speed is introduced.
- **Comparison with the continuum.** The expected target is the extension of the source net by $I(1)$, with local modules $Z(\mathcal E)$. Its index agrees with S1.

## Diagnostic: the double semion by hand

This is a consistency check, not evidence for the analytic tests. Take $\mathbb Z_4\to\mathbb Z_2$ with $\beta(a,b)=(-1)^{\bar a q(b)}$. A target label is $(b,\varepsilon)$ with $\varepsilon=\pm1$ at $b=0$ and $\varepsilon=\pm i$ at $b=1$. The restricted source character at $a$ over $b$ is $\chi(h)=\varepsilon^{\bar h}\beta(a,h)/\beta(h,a)$. Let $\sigma(h)=(-1)^h$ and $\chi_{\pm i}(h)=(\pm i)^h$.

| target | source labels $(a,\chi)$ | target twist | source twists |
|---|---|---|---|
| unit | $(0,1),\ (2,\sigma)$ | $1$ | $1,\ 1$ |
| $(0,-)$ | $(0,\sigma),\ (2,1)$ | $1$ | $1,\ 1$ |
| $(1,i)$ | $(1,\chi_i),\ (3,\chi_{-i})$ | $i$ | $i,\ i$ |
| $(1,-i)$ | $(1,\chi_{-i}),\ (3,\chi_i)$ | $-i$ | $-i,\ -i$ |

Each $\chi$ is a genuine character of $\mathbb Z_4$, which fails at $a=1,3$ if the factor of $\beta$ is dropped. Here $\beta=\beta^{-1}$, so this example does not test the inverse in $J_2$. The associator computation under §2 ⟨1⟩1 does. The old unit occurs once. Eight of sixteen source rows are zero. With trivial $\beta$ the unit would contain $(2,1)$ instead, which is the toric code. So the cocycle does change the target theory.

For $\mathbb Z_3$ with $\omega_1$ the twists at nontrivial grade are $e^{2\pi i s}$ with $s\in\{1,4,7\}/9$. The tensor opposite has the reversed centre and $s\in\{2,5,8\}/9$. This is the inequivalence used in F5.

## Supplementary proofs (all proposed and unreviewed, not part of the verdict)

### S1. A weight identity for (1) of PR54

**Inputs.** $J:\mathcal C\to\mathcal E$ and $m_{pz}$ as in PR54.1, including its step ⟨1⟩1 and the corner argument ⟨1⟩3 ⟨2⟩1. $n_{ia}=\dim\operatorname{Hom}(a,Ji)$ for simple $i,a$. $\dim\mathcal C=\sum_id_i^2$.

**Output.** $\sum_pm_{pz}d_p=(\dim\mathcal C/\dim\mathcal E)\,d_z$ for every target central simple $z$.

**⟨1⟩1.** $v_a:=\sum_id_in_{ia}=(\dim\mathcal C/\dim\mathcal E)\,d_a$.

**Proof.** Let $R=\bigoplus_id_i\,Ji$ as a formal sum. Frobenius reciprocity gives $Jc\,R=d_cR$ for every $c$. Choose $c$ with $Jc$ of full support, possible by dominance. Multiplication by $Jc$ is a strictly positive matrix, so its positive eigenvector is unique up to scale, and $v\propto d$. The scale follows from $\sum_ad_av_a=\sum_id_id_{Ji}=\dim\mathcal C$.

**⟨1⟩2.** $\dim\operatorname{Hom}(Ji,b_z)=\sum_pm_{pz}\dim\operatorname{Hom}(i,a_p)$ for each source simple $i$.

**Proof.** Take the corner at the summand $i$ of $U$ in PR54.1 ⟨1⟩3.

**⟨1⟩3. QED.** Multiply ⟨1⟩2 by $d_i$ and sum. The right side is $\sum_pm_{pz}d_p$. The left side is $\sum_a\dim\operatorname{Hom}(a,b_z)\,v_a$, which is the claim by ⟨1⟩1.

### S2. A unitary two-object 2-category supplies the PR14 context

**Inputs.** A finite unitary rigid 2-category with two objects, simple units and the standard spherical traces required in [PR14 §2](../../reconstruction/families.md#2-a-change-of-heights). Corners $\mathcal C,\mathcal E$ and $\mathcal M\ne0$ with $\mathcal E\mathcal M\mathcal C\subseteq\mathcal M$. Fix $0\ne b\in\mathcal M$ with $R_b:1_{\mathcal C}\to\bar bb$, $\bar R_b:1_{\mathcal E}\to b\bar b$ and $d=d_b$. Half-braidings $e_X:aX\to Xa$ as in A1. ENO Proposition 8.12 and PR14 F-B ⟨1⟩1 for dimensions.

**Output.** A unitary braided equivalence $G:Z(\mathcal C)\to Z(\mathcal E)$ and unitary crossings $\gamma_x^p:F'p\,x\to x\,Fp$ that satisfy all requirements of PR14 §2, including (7).

**⟨1⟩1.** Let $u_x:wx\to w'x$ be natural in $x\in\mathcal M$, with $w,w'\in\mathcal E$ and $u_{xX}=u_x\otimes1_X$ for $X\in\mathcal C$. Then $u_x=v\otimes1_x$ for a unique $v:w\to w'$, unitary if $u$ is. The mirror statement holds for $u_x:xa\to xa'$ with $u_{cx}=1_c\otimes u_x$ for $c\in\mathcal E$.

**Proof.** Fix $x\ne0$. For $y\in\mathcal M$ apply naturality to $\bar R_x\otimes1_y:y\to x(\bar xy)$, where $\bar xy\in\mathcal C$. Composing with $\bar R_x^*$ gives $d_xu_y=[(1\otimes\bar R_x^*)(u_x\otimes1_{\bar x})(1\otimes\bar R_x)]\otimes1_y$. If $v\otimes1_x=0$ then a partial trace gives $v=0$, which proves uniqueness and transfers unitarity. Use $R_x$ for the mirror.

**⟨1⟩2.** For $p=(a,e)$ put $T_x=(\bar R_b^*\otimes1_{xa})(1_b\otimes e_{\bar bx}):ba\bar bx\to xa$ and $P_0=(T_b\otimes1_{\bar b})(1_{ba\bar b}\otimes\bar R_b)$ on $ba\bar b$. Then $T_xT_x^*=d\,1$, $T_x(P_0\otimes1_x)=d\,T_x$, and $P=P_0/d$ is a projection of trace $d_a$.

> **⟨2⟩1.** The first two identities hold.
>
> **Proof.** The first uses $e_{\bar bx}e_{\bar bx}^*=1$ and $\bar R_b^*\bar R_b=d$. In the second the two crossings compose to $e_{\bar bb\bar bx}$. Naturality at $1_{\bar b}\otimes\bar R_b^*\otimes1_x:\bar bb\bar bx\to\bar bx$ moves the second cap onto the cup. The closed loop gives $d$.
>
> **⟨2⟩2.** $P$ is an orthogonal projection.
>
> **Proof.** ⟨2⟩1 at $x=b$ gives $P_0^2=dP_0$. Also $\|P_0\|\le\|T_b\|\,\|\bar R_b\|=d$. An idempotent of norm at most one in a C*-algebra is self-adjoint.
>
> **⟨2⟩3.** $\operatorname{Tr}P=d_a$.
>
> **Proof.** By (P) of A1 trace the last strand $\bar b$. The zigzag turns the result into $T_b(1_{ba}\otimes R_b)$. Naturality $e_{\bar bb}(1_a\otimes R_b)=R_b\otimes1_a$ and another zigzag give $1_{ba}$. So $\operatorname{Tr}P_0=d\,d_a$.
>
> **⟨2⟩4. QED.** Combine ⟨2⟩1–3.

**⟨1⟩3.** Choose an isometry $s:a'\to ba\bar b$ with $ss^*=P$ and put $\gamma_x=d^{-1/2}T_x(s\otimes1_x)$. This is unitary, natural in $x$, and $\gamma_{xX}=(1_x\otimes e_X)(\gamma_x\otimes1_X)$.

**Proof.** ⟨1⟩2 gives $T_x(P\otimes1)=T_x$, so $\gamma_x\gamma_x^*=d^{-1}T_xT_x^*=1$. Then $\gamma_x^*\gamma_x$ is a projection on $a'x$ of trace $d_xd_a=d_xd_{a'}$, hence $1$ by faithfulness. Naturality and the last identity come from those of $e$.

**⟨1⟩4.** There are unique unitaries $e'_c:a'c\to ca'$ with $\gamma_{cx}=(1_c\otimes\gamma_x)(e'_c\otimes1_x)$. They form a half-braiding, so $Gp=(a',e')\in Z(\mathcal E)$ and (7) holds.

**Proof.** Apply ⟨1⟩1 to $u_x=(1_c\otimes\gamma_x^*)\gamma_{cx}$. It commutes with the right action of $\mathcal C$ by ⟨1⟩3, whose factors $e_X$ cancel. Comparing $\gamma_{c(c'x)}$ with $\gamma_{(cc')x}$ and using uniqueness gives multiplicativity. Naturality in $c$ follows in the same way.

**⟨1⟩5.** $G$ extends to a unitary braided tensor functor, with $\gamma$ natural for central arrows and multiplicative in $p$.

**Proof.** For a central $f:p\to q$ apply ⟨1⟩1 to $\gamma_x^{q*}(1_x\otimes f)\gamma_x^p$. The resulting $f'$ is central by ⟨1⟩4 and uniqueness. For products compare $\gamma^{pq}_x$ with $(\gamma^p_x\otimes1)(1\otimes\gamma^q_x)$ by ⟨1⟩1. This gives a unique unitary tensorator, and uniqueness gives its coherence. Naturality of $\gamma^p$ at the arrow $\gamma^q_x:F'q\,x\to x\,Fq$ of $\mathcal M$, with (7), gives
$$(1_x\otimes e^p_{Fq})(\gamma^p_x\otimes1)(1\otimes\gamma^q_x)=(\gamma^q_x\otimes1)(1\otimes\gamma^p_x)(e^{Gp}_{F'q}\otimes1_x),$$
which says that the braidings correspond.

**⟨1⟩6.** $G$ is an equivalence.

> **⟨2⟩1.** $G$ is fully faithful.
>
> **Proof.** If $f'=0$ then $1_x\otimes f=0$ and $f=0$. Given a central $f':Gp\to Gq$, the family $\gamma_x^q(f'\otimes1_x)\gamma_x^{p*}$ commutes with the left action of $\mathcal E$ by (7) and centrality. The mirror part of ⟨1⟩1 gives $1_x\otimes f$. The right part of (7) makes $f$ central.
>
> **⟨2⟩2. QED.** Distinct simples go to distinct simples and $d_{Gp}=d_p$ by ⟨1⟩3. Both centres have squared dimension sum $(\dim\mathcal C)^2=(\dim\mathcal E)^2$. No simple of $Z(\mathcal E)$ is left over.

**⟨1⟩7. QED.** Combine ⟨1⟩3–6.

### S3. Every nontrivial unitary group-theoretical category satisfies the existence clause of PR0

**Inputs.** PR55.2 with its analytic inputs, and S2. $\mathcal E$ is a nontrivial unitary fusion category whose underlying fusion category is group-theoretical in the sense of [ENO, Definition 8.40, p. 39](https://arxiv.org/pdf/math/0203060#page=39), that is, the $A$-bimodules in $\mathrm{Vec}_G^\omega$ for a twisted group algebra $A=\mathbb C_\psi[L]$, $\delta\psi=\omega|_L$. [Reutter, Theorem 1, p. 1](https://arxiv.org/pdf/1906.09710#page=1): every monoidal equivalence of unitary fusion categories is isomorphic to a unitary one. [BKLR §3, Propositions 3.32–3.38, pp. 34–37](https://arxiv.org/pdf/1407.4793#page=34) for the unitary bimodule 2-category of a Q-system. I read these statements and did not re-prove them.

**Output.** There are a site, a range-three density and the schedule of all sufficiently large even rings on which $\mathcal E$ passes the four PR1 tests. The choice uses a presentation $(G,\omega,L,\psi)$ from a finite list of classes.

**⟨1⟩1.** One may take $\omega$ and $\psi$ unitary and normalised.

**Proof.** $|\omega|$ and then $|\psi|$ are positive real cocycles. Averaging over the finite group makes these coboundaries of positive cochains. Divide by them, and normalise as usual. [ENO, Remark 8.39, p. 39](https://arxiv.org/pdf/math/0203060#page=39) says the category does not change up to equivalence.

**⟨1⟩2.** $A$ with the basis $L$ orthonormal is, up to the scale $|L|^{1/2}$, an irreducible Q-system.

**Proof.** The product has phase coefficients, so $mm^*=|L|\,1$. The Frobenius identity compares two phases at each matrix entry, and they agree by associativity. $\operatorname{Hom}(1,A)$ is one-dimensional since only the identity has trivial grade.

**⟨1⟩3.** The unitary bimodule 2-category of $A$ meets the inputs of S2, and its $A$–$A$ corner is $\mathcal E$ as a unitary fusion category.

> **⟨2⟩1.** Every algebraic $A$-bimodule is isomorphic to a unitary one.
>
> **Proof.** By separability it is the image of an idempotent in the finite-dimensional C*-algebra of endomorphisms of a free bimodule $AxA$. Such an idempotent is similar to a projection.
>
> **⟨2⟩2. QED.** So the corner has underlying fusion category $\mathcal E$. Apply Reutter's theorem. The units are simple because bimodule maps $A\to A$ embed in $\operatorname{Hom}(1,A)$. The other corner is $\mathrm{Vec}_G^\omega$, and the left $A$-modules form $\mathcal M\ne0$ with the action order of S2.

**⟨1⟩4.** The list of candidate presentations is finite up to the equivalence in ⟨1⟩1.

**Proof.** $|G|=\dim\mathcal E$ by [ENO, Remark 8.41, p. 40](https://arxiv.org/pdf/math/0203060#page=40). Each $G$ has finitely many subgroups, and the relevant classes lie in finite cohomology groups. No efficient search is claimed.

**⟨1⟩5. QED.** $\mathcal E$ is nontrivial, so $\dim\mathcal E=|G|>1$ and the source is nontrivial. Apply S2 to ⟨1⟩3, then the Morita clause of PR55.2.

### S4. What this method can and cannot reach

**Inputs.** PR52, PR54.3, PR44.3. [ENO, Propositions 8.42 and 8.44(ii) and the closure remarks before 8.44, p. 40](https://arxiv.org/pdf/math/0203060#page=40). Their surjective functors are the dominant functors of PR54.

**Output.** Starting from $\operatorname{Rep}G$ and $\mathrm{Vec}_G$, any finite sequence of PR54 and PR44 steps ends in a group-theoretical category, with integral simple dimensions.

**⟨1⟩1.** The starting categories are group-theoretical, and so is the output of each step.

**Proof.** The starting categories are pointed or dual to pointed. A dominant image of a group-theoretical category is group-theoretical by 8.44(ii). The two corners of a Morita context are dual, up to the opposite, and the class is closed under both operations.

**⟨1⟩2. QED.** Induct on the number of steps and use [ENO, Corollary 8.43](https://arxiv.org/pdf/math/0203060#page=40) for integrality.

So Fibonacci, half-$E_8$, Haagerup and any category with a nonintegral simple dimension need a different source. PR54 and PR44 remain useful there once such a source exists.

## Register dependencies to record

- **PR54:** A1, A2, L6, A52, A85 (with review Lemma R1), PR1, PR2 (V2, V5), PR3 (M2). Scope: supplied dominant unitary functor, nontrivial target, passing source.
- **PR55:** PR1, PR43, PR44, PR52, PR54, A44, A49, and PR14 for the Morita clause. Scope: the external Evans lemma at $q=2$, all sufficiently large even rings with no effective threshold, and repeated labels in the site.
- **Missing references in PR55:** those listed in F2.

## Strongest claim that is safe to make externally

For the reviewed studies as they stand, subject to acceptance of PR55 and citation of F2:

> *For every nontrivial finite group $G$ and every unitary three-cocycle $\omega$ we give an explicit Hermitian three-site interaction on an anyon chain with $\mathrm{Vec}_G^\omega$ as its fusion category. Assume the buffered Russo–Seymour–Welsh bounds for the quantum random-cluster model at $q=2$. Then, on all sufficiently large even rings, the same interaction in every topological sector satisfies four uniform estimates: spectral control, local preparation from the vacuum, energy regularity and propagation at one speed. By our conditional reconstruction theorem every sequence of sizes has a subsequence along which the chain converges to conformal nets on the cylinder with equal left and right central charges $m/2$. The neutral net has localised sectors $Z(\mathrm{Vec}_G^\omega)$, and its oriented inclusion in the height net recovers $\mathrm{Vec}_G^\omega$. The four estimates pass along any dominant unitary tensor functor and across any supplied compatible unitary Morita context.*

If S2 and S3 pass review by a different model, the first sentence extends to **every nontrivial unitary group-theoretical fusion category**.

**Do not claim** any of the following.

- That PR0 is proved, or that the result reaches arbitrary fusion categories.
- Convergence along the whole sequence of sizes.
- A multiplicity-free site, minimal central charge, or a new CFT.
- That the Hamiltonian alone determines the category.
- Priority for trivialising $\omega$ on a finite cover.
- That the chain of proofs has had human or formal verification. The reviews in this repository are by language models.

## Not checked

- The internal proofs of PR1 and its modules. I used PR1 §2, V2, V5 and M2 as stated. The exhaustion join flagged as O4 in the [earlier cross-check](cross-check.md) is inherited unchanged.
- PR43.1–43.3 and PR43.4 ⟨1⟩1, ⟨1⟩3–4. I checked only the transfer estimate (8). A83, A84, A58, L78, L83, F6, F7 and F11 were taken from their reviews.
- The transfer argument behind Evans Lemma 8.1(2).
- PR52.4 for general 2-groups and PR52.3 ⟨1⟩6. PR55 does not use the half-turn bound.
- Novelty. I checked the four references in F2 and made no systematic literature search.

Signed, **Claude Opus 5.5**, 19 December 2026, at the hashes in the table above.
