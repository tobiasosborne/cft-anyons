# Referee questions for L26

*16 December 2026. Writer’s record for [L26](../central-blocks.md). Independent review pending.*

- Check the distinction between lifting the entire microscopic block and finding a summand, and between a vacancy in the centre and a vacuum after forgetting. In half-$E_8$ test the split vertices and the choice of a new crossing on two cells.
- For Haagerup the author used [Grossman and Snyder, pp. 4 and 15](https://arxiv.org/pdf/1102.2631#page=4) for the ring and the [matrix (3.2) and twists (3.4), p. 14](https://arxiv.org/pdf/2601.20012#page=14) for the double. The forgetful list in [Arhancet, p. 10](https://arxiv.org/pdf/2611.03560v2#page=10) concerns $\mathcal H_2$. Verify the $\mathcal H_3$ restrictions independently by conjugation and dimension, and check the column normalisation in (2). No computation of crossing data was replayed.
- Try to break the Perron argument on a nonsymmetric fusion matrix, the integral rounding with dependent columns, the universal exponent with a nilpotent part, and the residue test when the forgetful lattice is a subring but no ideal.
- In the $A_5$ example check naturality with diagonal representations and the everywhere nonzero line bundle, especially the direction of $gy=x$. Verify the obstruction for every power and the signed lift for three copies on stabiliser characters, beyond dimension matrices alone.

The [tests](../../tests/test_central_blocks.py) take the fusion data as input. They use the sign orbits in $\mathbb Z/13$ from [Theorem 5.1 and (5.4)](https://arxiv.org/pdf/2609.25185v1#page=16) in a free ordering of the six labels. For these fusion products one can use the untwisted $\mathcal H_2$ side by [Grossman and Snyder, Lemma 2.21, p. 15](https://arxiv.org/pdf/1102.2631#page=15) and transport across the centre equivalence. The finite theorem supplies multiplicity space for [L24](../net-carriers.md). Its proof does not require the proposed analytic tower.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `PLAN.md` (handoff and dated notes), the register rows, [L26](../central-blocks.md), [L17](../net-annulus.md), [L24](../net-carriers.md), [L32](../net-full-limit.md), [HJ6](../haagerup-tower.md), [HJ8](../haagerup-diagonal.md) and their reviews, and the [tests](../../tests/test_central_blocks.py). External PDFs at the cited pages: [Mäurer, Thiel and Vercleyen, (3.1)–(3.4) and Remark 3.1, pp. 10–14](https://arxiv.org/pdf/2601.20012#page=13); [Gannon, Schopieray and Yadav, §5.1, p. 15](https://arxiv.org/pdf/2609.25185v1#page=15); [Arhancet II, §§2.1–2.2, pp. 9–10](https://arxiv.org/pdf/2611.03560v2#page=9); [Grossman and Snyder, Theorem 1.4, p. 4, Table 1 and Lemma 2.21, p. 15](https://arxiv.org/pdf/1102.2631#page=4); [Edie-Michell, graphs p. 9 and Lemma 3.3, p. 12](https://arxiv.org/pdf/1709.04721v2#page=12); [Etingof, Nikshych and Ostrik, Proposition 5.4, p. 21 and Lemma 8.49, p. 41](https://arxiv.org/pdf/math/0203060#page=41); [Galindo v3, Remark 3.1, p. 3](https://arxiv.org/pdf/1209.2022v3#page=3). Ran `python3 -B -m unittest tests.test_central_blocks` (3/3 passed) and the private scratch computations under Diagnostics. Full suite not run. No F- or R-symbols were used, and I did not rely on any ongoing crossing calculation.*

### Verdict

**Accept L26 as stated.** I found no error in §§1–5 and made no repair. §6 is a correct interface statement given the reviewed [A1](../annulus-lattice.md), [W18](../periodic-bank.md) and L24. The result is finite algebra. It proves that the central lifts **exist**. It does not compute the unitary half-braiding that realises the chosen lift, which is input for every lattice use.

### Results checked

1. **Condition (1) is exactly the L24 §1 hypothesis.** A central vacancy, one power with full central support and unbounded unit multiplicity are together equivalent to $\min_z[D^k:z]\to\infty$ with $\mathbf1\subset D$. The vacancy must be a central summand. The simple lift $b$ of $\rho^2$ shows that $FD$ can contain the cup while $D$ has no central unit.
2. **Haagerup table at source.** The rows $\mathbf1$, $b$ and the four middle rows of MTV (3.2) give exactly the displayed characters: $\chi_b(b)=d^{-2}$, $\chi_{A'}(b)=1$, $\chi_{d_j}(b)=-1$, $\chi_b(A)=1+d^{-2}$, $\chi_{d_j}(A)=0$, $\chi_b(d_i)=-3/d$, $\chi_{A'}(d_i)=0$. The normalisation $3dr=3(1+d^2)=6+9d=\dim\mathcal H_3$ is right. Every entry used is one of the tractable entries recalled in GSY §5.1, p. 15, from Evans and Gannon. The $d_i$–$d_j$ block, the only part needing the newer computations, is never used. GSY p. 15 also states $0^-0^-=\Sigma$ and $0^-d_i=-0^++\Sigma-d_i$, which is (2) for $b=0^-$.
3. **Forgetful images.** The conjugation argument is correct. The half-braiding gives $Fz\otimes\rho\simeq\rho\otimes Fz$. Comparing the $\alpha\rho$ and $\alpha^2\rho$ coefficients, using $\rho R=R\rho=1+\alpha+\alpha^2+3R$, forces equal multiplicities of $\alpha,\alpha^2$. Irrationality of $d$ then gives $Fb=1+R$, $Fd_i=R$, and $FA\in\{2\cdot1+R,\ \alpha+\alpha^2+R\}$. GSY's table ($a[g,\chi]\mapsto\alpha^g\oplus\alpha^{-g}\oplus R$, twist $\chi(g)$) confirms that for $N=3$ exactly one middle label forgets to $2\cdot1+R$, with twist one, and three to $\alpha+\alpha^2+R$, with twists $1,\omega,\bar\omega$. That matches MTV (3.4). The study correctly declines to say which of the two twist-one labels is which for $\mathcal H_3$. Arhancet's list on p. 10 is for $\mathcal H_2$ and is not used.
4. **Two slots.** The lifts of $\rho^2$ are $b$ and the six $D_i=\mathbf1\oplus d_i$ by dimension. Each $D_i^2$ has exactly two units and no $b$. Each $D_i^3$ contains all twelve simples with least multiplicity five. Self-duality of the $d_i$ follows from distinct twists. It also follows because $S$ is real, so $S^2=1$ (Arhancet p. 10). The fallback "even without self-duality" is never needed, which does no harm. Minimality among generating lifts with central vacancy holds because $3d$ is the least nonunit dimension.
5. **Failed choice and four slots.** The excess of $\rho$ over $\alpha\rho$ in $(1+\rho)^n$ is $\sum_{k\ \rm odd}\binom nk=2^{n-1}$. In $\rho^{2j+1}$ it is one. Also $d^4=10+33d=\dim\Sigma$, so the only lift of $\rho^4$ containing all of $\Sigma$ is $\Sigma=b^2$.
6. **Extension to odd $N$.** GSY's tractable entries give the same table with $3\to N$, for example $\chi_{0^-}(d_i)=-N/d$. Then (2) and $b^2=\Sigma$ hold verbatim.
7. **Half-$E_8$.** [Edie-Michell, Lemma 3.3](https://arxiv.org/pdf/1709.04721v2#page=12) gives $Z(\operatorname{Ad}E_8)\simeq\operatorname{Ad}(D_{16})\boxtimes\operatorname{Ad}(A_4)^{\rm bop}$, and $\operatorname{Ad}(A_4)$ is Fibonacci. Recomputing by hand with $F(2j+2)=(x-1)F(2j)-F(2j-2)$ gives $F(4)=y$, $F(6)=y+t$, $F(8)=x+y$, $F(10)=1+x+y$, $F(12)=x+y+t$ and $F(P)=F(Q)=y$. The total column is $(4,11,18,6)$, $F(4,t)=x+y$, and $1\oplus(12,1)$ lifts $X$. The supports of the powers of label 4 are as stated. The text of p. 9 does not show whether $P,Q$ carry loops or are joined by an edge. I checked both readings against the dimensions $[j+1]_q$, $q=e^{i\pi/30}$, and they give the same supports. The ungrouped minimum $1+x+t$ follows from $d_xd_t\approx4.78>d_x+d_t\approx4.57$ and $d_2=[3]_q$ being the least nonunit dimension of $\operatorname{Ad}(D_{16})$. Length five for a whole-centre block also holds: $x^4$ has three units, and $x^5=(7,20,30,10)\ge(4,11,18,6)$ with every simple of $\mathcal C$ lifting singly.
8. **§4 criterion.**
   - *Necessity* uses dominance. For this, ENO Proposition 5.4 gives $I(V)|_{\mathcal C}\supset V$.
   - *Sufficiency.*
     - Full support of a power of $s$ gives $L_s^n>0$ by right multiplication, without symmetry of $L_s$.
     - Both Perron vectors are $d$, and $Bf=\Delta d$ since $\dim I(a)=\Delta d_a$.
     - The rounding is in the integer kernel, which is a full lattice in $\ker_{\mathbb R}B$. This holds however dependent the columns are.
   - *Universal exponent.*
     - $L_x^*=L_{x^*}$, and central elements commute, so $A^m$ is normal.
     - Nonzero eigenvalues are semisimple.
     - On the generalised zero space both $A^m$ and $A^e$ vanish, since $e\ge r$, so the interpolating polynomial may take $p(0)=0$.
     - $\varphi(k)\ge\sqrt{k/2}$ gives $k\mid e$.
   - *Residue test.* Membership in $\Lambda$ depends only on the class modulo $qC\subseteq\Lambda$. All residues occur before the first repeat.
   - *Copy count.* $\Lambda/qC$ splits into its $p$-primary parts, because the CRT idempotents are integers. Multiplication by $h^{en}$ is invertible modulo $p^a$ for $p\nmid h$ and is eventually zero for $p\mid h$. The least $h$ is squarefree.
   - One minor point of scope. The copy count assumes test 1, including $d_u>1$. An invertible slot whose powers exhaust $\mathcal C$ is excluded although $h\,u$ with $h\ge2$ may work. Nothing downstream uses this.
9. **§5.** The congruence, the class-sum eigenvalues and the identity $(3u)^2=Z^2-4Z+2T$ are right. I re-derived the restriction from the standard description of $Z(\mathcal C)\simeq D(A_5)\text{-mod}$, independently of the naturality proof. There the module of class $[g]$ and centraliser representation $\pi$ forgets to $\bigoplus_{h\in[g],\,hy=x}V_h$ on the fibre $xy$. I then checked everything on full stabiliser characters (Diagnostics). The example is stronger than stated. Three copies already admit a generating lift with central vacancy at block length two.

### Attempted falsifications

- **Nonsymmetric fusion matrix, dependent columns, nilpotent part.** None breaks the proof. See item 8. The Perron step uses left and right vectors separately.
- **$\Lambda$ a subring but not an ideal.** This really happens. In the $A_5$ example $\Lambda$ has index 12 in $K_0$ and is not an ideal. $T\notin\Lambda$ while $2T\in\Lambda$. The residue test works modulo the ideal $qC$ as the study says.
- **Vacuum after forgetting mistaken for a central vacancy.** This is excluded explicitly. See item 1 and the lift $b$.
- **Wrong forgetful functor ($\mathcal H_2$ against $\mathcal H_3$).** It is avoided. Only conjugation invariance and dimensions are used.
- **Gauge.** Only $S$, $T$, fusion data and the abstract equivalence of the unitary centre are used. Galindo's corrected Remark 3.1 says that this equivalence holds but is not replete. That supports the study's "the underlying identification must be chosen unitary". The published $Z(\mathcal H_3)$ symbols are in a nonunitary gauge (MTV Remark 3.1), and nothing here uses them.

### What downstream studies take from L26

- **For [HJ8](../haagerup-diagonal.md) and [L32](../net-full-limit.md), one vacuum on pure $\rho^2$.** They need only that $\rho^2\simeq F(\mathbf1\oplus d_i)$ unitarily, that the cup is the central unit, and that the unit multiplicity in $D_i^k$ is unbounded ($D_i^2\supset2\cdot\mathbf1$). Full central support is needed only if the unused trials are kept, which is the first option in L32 §2 item 2. Omitting them, the second option, the L24 isometries involve unit copies alone. Neither §2, §4, §5, $b^2=\Sigma$ nor the images of the middle labels enters. They still need one unitary half-braiding, that of the chosen $d_i$ on $R$.
- **For [HJ6](../haagerup-tower.md), twelve punctures.** HJ6 needs all of §3 as used above: $D_i^3\supset\Sigma$ and $D_i^2\supset2\cdot\mathbf1$, giving central isometries for all twelve trial labels in L24 §2. It also needs the unitary half-braidings of all twelve simples on their forgetful images. HJ4 already assumes these as its "labelled centre". Given them, the lift of $\rho^2$ costs only the choice of $i$ and a unitary isomorphism $\rho^2\to1\oplus R$. It needs no further crossing data.

### Scope and dependencies

This is a proved finite result, conditional only on the reviewed H1, H3, A1 and W18 and the cited classical data. The register entry is accurate. One effectivity caveat should travel with every application. The cited source gives the $Z(\mathcal H_3)$ symbols only in a nonunitary gauge, and MTV Remark 3.1 estimates that a unitary gauge for the full centre needs a number field of degree at least 96. Computing one unitary half-braiding on $R$ is a terminating finite algebraic task. No such computation is part of the reviewed record.

### Strongest next test

From an exact unitary $\mathcal H_3$ associator, compute a unitary half-braiding of one $d_i$ on $R$. Check naturality and the hexagon on all six simples. Check that transporting it through $\rho^2\simeq1\oplus R$ makes the cup central. Do this independently of any ongoing lift script. It is the only missing input that L26 hands to HJ6 and HJ8.

### Diagnostics

The scratch scripts are private and not committed.

- **Verlinde from MTV (3.2)–(3.3).** I evaluated the $\xi_{39}$ expressions numerically. $S$ is real symmetric orthogonal with $S^2=1$, and the fusion coefficients are nonnegative integers to $10^{-14}$.
  - $b^2=\Sigma$.
  - For all six $i$: $D_i^2$ has units $2$ and $b$-multiplicity $0$. $D_i^3$ is full with sorted multiplicities $[5,7,8,10,10,10,11,12,12,12,12,16]$, as in the repo test. $Ad_i=\Sigma-\mathbf1$ for all four middle $A$, and $bd_i\not\ni d_i$.
  - The assignments $b\mapsto1+R$, $d_i\mapsto R$ give a ring homomorphism into the $\mathcal H_3$ ring for **each** choice of which middle label forgets to $2\cdot1+R$. The ring alone cannot fix that label, as the study says.
  - The $d$–$d$ fusion block agrees with the sign-orbit formula of the repo test under one relabelling.
- **$A_5$ on stabiliser characters.**
  - I built the six simples and fusion of $\mathcal C$ from stabiliser characters, the 22 simples of $D(A_5)$ and their $6\times22$ restriction matrix $B$. Either convention $hy=x$ or $hx=y$ gives the same columns, and $B$ is a ring map for the Verlinde fusion of $D(A_5)$.
  - $[K_0:\Lambda]=12$.
  - $u^n\notin\Lambda$ and $(2u)^n\notin\Lambda$ for $n\le8$. $(3u)\notin\Lambda$ but $(3u)^n\in\Lambda$ for $2\le n\le8$.
  - $Z$ is a column of $B$, $2T\in\Lambda$, $T\notin\Lambda$, and $Z^2-4Z+2T=9u^2$.
  - An integer program found a nonnegative $D$ with $BD=9u^2$ and the central unit once. Its square already has full support with least multiplicity 105. So $3u$ satisfies (1) at length two.
- **Half-$E_8$.** I computed supports for both readings of the split vertices and checked the label-2 and label-4 matrices against the $q$-dimensions.

— Claude Opus 5.5, independent reviewer, 16 December 2026
