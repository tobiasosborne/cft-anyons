# Review of `research/vacuum-bond.md`

*Referee Sonnet 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra), so the model differs. The referee rederived every step from [virasoro.md](../virasoro.md) §5 and §3 and [half-e8.md](../half-e8.md) H1, then wrote the note. Nothing in `archive/` was used.*

## Verdict

**B1, B2 and B3 are correct and accepted under the stated hypotheses.** B3 is conditional: it says nothing about whether any family satisfies (V), (O), (W) with a ground-vector vacuum, and it concludes $c^\pm=0$, not a contradiction.

## What was rederived

- **Vanishing lemma.** $X\otimes X=\bigoplus_{b,b'}b\otimes b'$ orthogonally and $\mathrm{Hom}(1,b\otimes b')=0$ unless $b'=\bar b$, so $v^*\pi_{bb'}=0$ for $v\in\mathrm{Hom}(1,X\otimes X)$. A unit-block $T=\sum M_{ik}v_iv_k^*$ then kills every vector with non-dual site labels at the bond. Positivity of $T$ is not used here.
- **Word and path.** The path $(a_j)=(1,1,a,a)^k$ has vertex spaces $\mathrm{Hom}(1,1\otimes1)$, $\mathrm{Hom}(a,1\otimes a)$, $\mathrm{Hom}(a,a\otimes1)$, $\mathrm{Hom}(1,a\otimes\bar a)$, all nonzero (the last by evaluation). It closes since $4\mid N$. With only these sector labels the bonds are all killed, **including $j=N-1$** (pair $(\bar a,1)$, outer labels $a_{N-1}=a$, $a_1=1$).
- **Ground space.** $\langle\psi,H\psi\rangle=\sum\|e_j^{1/2}\psi\|^2=0$ forces $e_j\psi=0$ for each $j$, using only $e_j\ge0$.
- **Modes.** $\ell_j\psi=0$ since every term of the density ends with an $e$ acting on $\psi$. Hence $L_m\psi=\delta_{m,0}a\psi$.
- **Half-$E_8$.** $N=2m$: $x^m\ni1$ by $x^m\ge x^{m-2}$ and $x^2,x^3\ni1$. $N=2m+1$ with $m\ge2$: $x^my\ni1\iff y\in x^m$, true by $x^2,x^3\ni y$ and the same recursion. $N=4$ is the case $m=2$. Adjacent labels differ (and self-duality gives dual $=$ equal) in $(x,1)^m$ and in the word with $y$ inserted, seam included.

## Objections and repairs

1. **The brief's phrase.** "No adjacent pair contains 1" is literally false for $(1,a,1,\bar a)$. It was read as: no adjacent pair $(b,b')$ has $1\subset b\otimes b'$, equivalently $b'\ne\bar b$. The note says so in that form.
2. **Exact lift versus limit.** The natural proof needs $\Lambda_N\Omega=\psi_N$ exactly, because $\|L_{m,N}\|=O(N^2)$ makes closeness of $\Lambda_N\Omega$ and $\psi_N$ useless against $L_{m,N}$. Step 6 repairs it. Move $L_{m,N}$ onto the *test* vector $\eta_N$, whose $J_N$-image converges in norm, and pair it with $J_N(\Lambda_N\Omega-\psi_N)$, which is weakly null. So **weak** convergence $J_N\psi_N\rightharpoonup\Omega\ne0$ suffices. The brief's norm limit is a special case. The unit norm is dropped, and R1 Step 7 is used in the homogeneous form $\tfrac c2\|\Omega\|^2=\|L_{-2}\Omega\|^2$.
3. **Scalar shifts.** $a^s_N$ drops out of commutators, yet (W) with $i=1,n=-1$ fixes $L_0=\tfrac12[L_1,L_{-1}]$ on $\mathcal D$. So the shift is not free, and Step 6 obtains $L_0\Omega=0$ from $L_{\pm1}\Omega=0$ without any assumption on $a^s_N$. Without that identity the conclusion would read $c=-8a$ with $a=\lim a_N$. Whether $a_N$ converges is then forced by (V) at $m=0$.
4. **Subsequence.** R1's proof of [virasoro.md](../virasoro.md) Steps 1–7 was reread for sequence dependence. Only limits $N\to\infty$ and the identity $\omega^N=1$ appear, so everything runs along any infinite $\mathcal N$. Fixed $m\ne0$ has $N\nmid m$ eventually, but $m\equiv0\pmod N$ is also killed because the shift sits only at $\delta_{m,0}$.
5. **Dyadic tower.** The refinement $N=2^n$, $n\ge2$, lies in $4\mathbb Z$. "Rules out" means: no family satisfying R1's hypotheses along it can have $c>0$ with a ground-vector vacuum. It does not exclude families whose vacuum is not such a limit.

## Strengthening found by the referee (not in the brief)

A second, shorter criterion works. By Step 1's argument, $(1_a\otimes v_k^*)F\in\mathrm{Hom}(c,a)=0$ unless $c=a$, so $e_j$ acts only on label sequences with $a_j=a_{j+2}$. Any vector in sectors with $a_j\ne a_{j+2}$ for all $j\in\mathbb Z/N$ is a zero vector. Since $X$ contains every simple, **every** cyclic label sequence has a nonzero vertex space ($a_j\otimes\bar a_j\otimes a_{j+1}\ni a_{j+1}$). For half-$E_8$ a proper colouring of the cycle $j\mapsto j+2$ with four colours exists for every $N\ge3$. For a category with two simples, $4\mid N$ is exactly the condition. This is a diagnostic remark, not used in the note. An exact count gives $3080$ of $\dim\mathcal H_4=11519$ dimensions in such sectors at $N=4$, with $\dim\mathcal H_N=\mathrm{Tr}\,M^N$ and $M_{ab}=\sum_cN_{ac}^b$.

## Not verified

- Existence of **any** family satisfying (V), (O), (W) with ground-vector vacuum, including trivial ones.
- Hypotheses of R1 for a given $T^{(j)}$: $\Lambda_N$, convergence, irreducibility of the coarse algebra.
- That the natural seed has $e_j$ a rank-one cup. Only its positivity and unit-block support were used. The negative sign $-\sum_je_j$, a regularised or mode-dependent density, approximate ground vectors, and a vacuum realised in a different representation are **untouched**. For the last, convergence of states $\langle\psi_N,\cdot\,\psi_N\rangle$ on local algebras need not give a nonzero weak limit of $J_N\psi_N$ in the space carrying $L_m$. If $J_N\psi_N\rightharpoonup0$ Step 6 gives nothing.
- Any literature. No priority is claimed.

## Diagnostics

A scratch exact-integer script (not committed) verified: associativity of the half-$E_8$ ring from H1 on all $64$ triples; $x^m\ni1,y$ for $2\le m\le40$; the multiplicity of $1$ in the words of Step 5, for $N=4,\dots,12$, equal to $1,1,1,3,3,10,7,30,20$; $\mathrm{Tr}\,M^4=11519$ and $3080$ for the $a_j\ne a_{j+2}$ sectors at $N=4$. These count dimensions and test no hypothesis of R1. No numerical eigenvalue computation was run.

## Final proof of R6

The coordinator checked the shorter argument independently and adopted it for the final note. The path labels here are the charges *between* sites. At fixed endpoints a unit-channel morphism factors through $\mathrm{Hom}(a_{j+2},a_j)$. Nonzero paths exist for every sequence of endpoints by full support. The step-two graph is one cycle for odd $N$, two for even $N$, and it is bipartite whenever $4\mid N$. Thus the refinement of B2 to $N\ge3$ is valid for at least three simple labels. The original ground-state and weak-limit arguments apply unchanged. The earlier numbering refers to the first proof.

## Check of R6′ (the small site $Y=1\oplus x$)

*Referee Sonnet 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra), so the model differs. The referee rederived it from [virasoro.md](../virasoro.md) §5 and the words of [densities.md](../densities.md) §1. Nothing in `archive/` was used.*

**Verdict.** R6′(a) and (b) are correct under the stated hypotheses, and the note adds them with a continuum implication that is conditional exactly as §3.

**Rederived.**

- *Blocks.* $Y^{\otimes2}=2\cdot1+3x+y$ and $Y^{\otimes3}=5\cdot1+9x+6y+t$ agree with [generator.md](../generator.md) H10, the blocks $00,xx\to1$ / $x0,0x,xx\to x$ / $xx\to y$ with [densities.md](../densities.md) H11, and the powers of $Y$ with `tests/test_half_e8.py` ($\mathrm{power}(\mathrm{site},2)=(2,3,1,0)$, $\mathrm{power}(\mathrm{site},3)=(5,9,6,1)$). A rebuilt integer ring from the H1 table gave the same. In the test file `Y` names the simple $y$, not the site.
- *Letters.* The summand of $\mathcal H_N$ with site letters $(b_j)$ is $\bigoplus_a\mathrm{Hom}(a,a\otimes\text{word})$, since $Y=1\oplus x$ is orthogonal. A bond with letters $(0,x)$ or $(x,0)$ acts on a vector through an isometry $x\to Y^{\otimes2}$, whose image lies in the $x$-isotypic part, so $T$ kills it when $T$ kills $x0,0x$. This also covers the seam, where the cut puts $(0,x)$.
- *Tiles.* $x\subset x^{\otimes2}$ gives an isometry $\iota$ with $T\iota=0$, unique up to phase because $N_{xx}^x=1$. The map $G\mapsto(1\otimes\tau_1\otimes\dots\otimes\tau_m)G$ is isometric, so injective. No two $0$ are adjacent cyclically, and the only $xx$ pairs sit inside tiles $xx0$. The positions of $0$ decode the composition, so words are orthogonal. Each word contributes exactly $\mathrm{Tr}\,M_x^m$, at least $\dim\mathrm{Hom}(x,x^{\otimes m+1})\ge1$. This is a little stronger than the brief, which fixed $a=x$.
- *Positivity.* $\sum_j\|e_j^{1/2}\psi\|^2=0$ forces $e_j\psi=0$. Positive penalties on the $1$ and $y$ blocks are used only here.
- *(b).* In $0^N$ every bond has letters $(0,0)$ and the path labels are constant.

**Reading of the brief.** "A purely positive penalty in the unit block is special" was read as follows. A penalty confined to the unit block has zero $x$-block and falls under (a), for every $N\ge3$ and not only $4\mid N$. No separate claim is made.

**Not verified.** R1 hypotheses for any such family, a nonzero weak limit of $J_N\psi_N$, the converse (a nonzero $x$-block, the opposite sign, or approximate ground vectors), and whether the kernel is larger than the tile images. No statement about criticality in another representation. No F-symbols were used, so nothing was tested on a model Hamiltonian.

**Diagnostics.** A scratch script (not committed) checked, from the H1 table, that $Y^{\otimes2},Y^{\otimes3}$ match, that the compositions of $N$ into $2$s and $3$s number $1,1,2,2,3,4,5,7,9,12,16,21,28$ for $N=3,\dots,15$ and decode from the positions of $0$ without adjacent $0$, cyclically included, and that $\sum_w\mathrm{Tr}\,M_x^{m_w}=3,11,22,38,81,160,343$ for $N=3,\dots,9$. For even $N$, $\dim\mathrm{Hom}(x,x^{\otimes N/2+1})=3,7,20,57$ for $N=4,6,8,10$, consistent with the remark. These count dimensions only.
