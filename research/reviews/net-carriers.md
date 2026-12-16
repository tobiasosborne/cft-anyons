# Referee questions for L24

*16 December 2026. Writer’s record for [L24](../net-carriers.md). Independent review pending.*

Check the dimensions and tensor coordinates of each group, and distinguish the centre Hom subspace from the full forgotten Hom. Can an arbitrary global natural family detect a nonvacuum coarse channel after the bend? Check (4) with superpositions of multiplicity indices, both trace normalisations, all adjoints and wrapped windows. Test whether (5) was used on a product for which it is insufficient.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `notes/overview.md` (OAR passages), `research/README.md` rows, `PLAN.md`, [L24](../net-carriers.md), [L25](../net-gns.md), [L22](../net-factors.md) and [L23](../net-purification.md) with their Gemini reviews, [L17](../net-annulus.md), [L15](../sparse-sweep.md) §§1–4, [L14](../mobile-sweep.md) §§2–3, [L10](../mobile-selector.md) §1, [W18](../periodic-bank.md), [L26](../central-blocks.md), [L32](../net-full-limit.md) and [HJ8](../haagerup-diagonal.md) with their reviews. Ran `python3 -B -m unittest tests.test_net_tower tests.test_central_blocks tests.test_diagonal_net` (13/13 passed) and the uncommitted toric-code diagnostic described below. Full suite not run.*

### Verdict

**Accept L24** with no repair. The maps $\alpha_k$ are unital injective $*$-homomorphisms of the full natural-family algebras, local at the coarse angular scale through the seam, and (4)–(5) hold exactly for **every** natural family and every simple puncture. Conditions: W18 and A1 (reviewed), L22 and L23 (accepted by Gemini 4 Neon), the L15 schedule (reviewed), and a lift $Y=FD$ with unitary half-braiding, a central vacancy and the multiplicity growth of §1. Neither L14–L17 heat estimates nor any net property enter. I found no falsification.

### Proof of (4), rechecked in coordinates

Write $v=\lambda_{k+1}^{\otimes 2n}(w'\otimes Fu)$ with $u\in\operatorname{Hom}_{Z(\mathcal C)}(q,A_{k+1}^{\otimes2n})$ and $Q^{\otimes n}w'=\sum_\mu x_\mu\otimes j_\mu$. Then $Z^{\otimes n}v$ is $\bigotimes_g(\sigma_k\otimes Fi)$ applied to $\sum_\mu x_\mu\otimes j_\mu\otimes Fu$.

1. **Gathering.** A detail strand of group $g$ crosses the retained strands of later groups. These are $\sigma_k:1\to Y^{\otimes L}$. Naturality of $e^{D^{\otimes s}}_X$ in $X$ gives $e_{Y^{\otimes L}}(1\otimes\sigma_k)=\sigma_k\otimes1$ for **any** $\mathcal C$-arrow from the unit. Central vacancy is not used here. It is used only to pad $D^{\otimes s}$ in §2.
2. **Bend.** The gathered vector is $\sum_\mu\tau_k(x_\mu)\otimes F\tilde u_\mu$ with $\tilde u_\mu=i^{\otimes n}(j_\mu\otimes u):q\to E$ central. After $b_E$ it is $\sum_\mu\tau_k(x_\mu)\circ Fc_\mu$ with $c_\mu=\bar R_E^*(\tilde u_\mu\otimes1)\in\operatorname{Hom}_{Z(\mathcal C)}(q\bar E,\mathbf1)$ by W18 Lemma 0.
3. **Action.** A natural family commutes with precomposition by central arrows between different punctures, so it acts by $a_1$ on $\tau_k(x_\mu)$. Inner products factor as $\langle\tau_kx',a_1\tau_kx\rangle\langle c',c\rangle$, and $\langle c',c\rangle=\langle j',j\rangle\langle u',u\rangle$ by isometry of the bend and of $i$. Summing gives $\langle w',\beta_k\Xi_k(a)w\rangle\langle u',u\rangle$, which is (4).
4. **Reducing case and (5).** If $\tau_k$ reduces $a_1$, then $\iota(a)Z^{\otimes n}\mathcal L=Z^{\otimes n}\mathcal L$ since $Q$ is unitary, and the same holds for $a^*$. Taking $u$ the chosen unit copy, of norm one, gives (5). The component of $a_1\tau_kx$ orthogonal to $\tau_k$ is mapped orthogonally to $Z^{\otimes n}\mathcal L$, so (4) is an exact compression with no hidden projection.

### Answers to the referee questions

- **Dimensions and coordinates.** The idle words of a group give $\dim W$ copies of $FA_k$, where $A_k$ counts offsets, flags and mark positions. These are $O(R^2)$ copies at fixed coarse data. A mark sits on one block-letter, so there are $R$ positions. $\dim J=w_{k+1}^2/w_k$. L15 §1 accepts any $N=nR\ge\max(2n,d_n^n)$ above the program norm, with errors $O_\xi(1/n)$ uniform in $R$. So enlarging $R'$ for the central isometry is compatible with L15–L17.
- **Centre Hom versus forgotten Hom.** The comparison vectors of L17/L23 have a single mark carrying $1_{Fq}/\sqrt{d_q}$, a central arrow, so they lie in (2). Multi-mark configurations enter (2) only through central arrows. In the toric-code diagnostic a vector of the forgotten Hom, with the right degree and the wrong character, violates (4) by $O(1)$.
- **Can a global family detect a nonvacuum coarse channel?** Not with central $i$. Every bent arrow lands in channel $\mathbf1$, so $\alpha_k(p_w)$ vanishes on (2) for $w\ne\mathbf1$ and $\alpha_k(p_{\mathbf1})$ is the identity there. With a merely degree-preserving $i$ the bent arrow has components in every channel $w$ with $\mathbf1\subset Fw$. Then (4) fails for a generic global family by $O(1)$ in the diagnostic. It still holds **exactly** for families acting by postcomposition in the reference cut, because those commute with every precomposition. Centrality is therefore needed only for natural families that are not postcompositions in the reference cut, such as sector projections, which separate channels with the same forgotten object. Since the inductive limit is formed on the whole algebra, the study is right to require it.
- **Superpositions, normalisations, adjoints, wrapped windows.** (4) is a sesquilinear identity, so superpositions follow by linearity. Within one puncture, rescaling $\operatorname{Tr}_{Fq}$ by $d_q^{-1}$ rescales both sides of (4) equally. Across punctures W18 needs the unnormalised source traces of A1 so that $\Psi$ is unitary and $\iota$ unital. With normalised traces $\Psi^*\Psi=d_E^{-1}$ and "$\Psi^*T\Psi$" would not be unital. $\Xi_k$ uses $\operatorname{Tr}_{\mathbf1}$ and is unaffected. Adjoints commute with $\alpha_k$, since it is a $*$-homomorphism and components of natural families are separate blocks. Wrapped observables need no separate argument, since (4) holds for every natural family. Locality through the seam is W18 items 5 and 7 with one layer of disjoint gates that never straddle the reference cut, which needs $n_k\ge2$.
- **Was (5) used on a product where it is insufficient?** Not in L24 or L25. Products enter only as single union observables, where $(ab)_{X,l}=a_{X,l}b_{X,l}$ holds because $\alpha$ is multiplicative. The only multiplicative statements about $\Xi$ are for the reducing representatives $\hat b$. There $\Xi_k(\hat b^*\hat b)=b^*b$ follows from $\hat b\tau_k=\tau_kb$ and $\hat b^*\tau_k=\tau_kb^*$, both checked numerically.

### The neutral L32 case

**Ordinary qudits.** For $\mathcal C=\mathrm{Vec}$ take $Y=\mathbb C^d=F(d\cdot\mathbf1)$. Every isometry is central, there is one puncture, and $\mathfrak A_k=B((\mathbb C^d)^{\otimes Ln})$. W18 reduces to $\iota(a)=\Pi^*(a\otimes1)\Pi$ for the reordering permutation $\Pi$, so $\alpha_k(a)=Z^{*\otimes n}\Pi^*(a\otimes1)\Pi Z^{\otimes n}$. Then (4)–(5) are the identity in `test_one_step_carrier_and_multiplicity`. The detail space needs only $d^s\ge\dim J\cdot|A_{k+1}|^2$. Nothing in L24 depends on the sign of the spatial generator or on positivity of energy, since no Hamiltonian enters.

**The HJ8 lift.** For $Y=\rho^2\cong F(\mathbf1\oplus d_i)$ only the unit puncture and the trivial trial occur. So $A_{k+1}$ consists of copies of $\mathbf1$, and the central isometry needs only $[D_i^{\otimes s}:\mathbf1]\ge\dim J\cdot|A_{k+1}|^2$. The full central support of $D_i^3$ in L26 is **not** used for this neutral claim. What is used from L26 §3 is the unitary identification $\rho^2\cong F(\mathbf1\oplus d_i)$, the central unit as vacancy, the growth of central unit multiplicity in powers of $D_i$, and the existence of a unitary half-braiding on $d_i$. Forgotten unit multiplicity in powers of $\rho^2$ for the L14 letters follows. The half-braiding enters $\iota$ off the comparison space. Its matrices are not computed anywhere, so the maps $\alpha_k$ exist but are not effective on the Haagerup ring. The scaling-limit **state** does not depend on this. On each stage it is $\Phi\Xi_k$, which is independent of $D$, of the complement extension of $Z$ and of $i$.

### Strongest objections

1. **The coarse vacuum channel is not the physical code.** $\tau_k$ is the no-mark, offset-zero, empty-flag word, orthogonal to every L17 comparison vector at the same stage. (4)–(5) are consistent because refinement moves every later mark, offset and flag into the details. As a consequence, transported stage operators see only the no-mark sector, as recorded in L25.
2. **Gate geometry.** Each gate acts on $2L'$ sites, which grows like $m_{N'}N'/n'$. Retained cells occupy the first fraction $L/2L'$ of each child pair. Locality is at the coarse angular scale only, as the study states.
3. **Centrality hypothesis.** It is necessary for the full natural-family algebra, by the diagnostic, but irrelevant for postcomposition observables in a fixed cut. A version on the quasi-local algebra might avoid central isometries, but that would need a separate treatment of arcs through the seam.

### Diagnostic (uncommitted)

$\mathcal C=\mathrm{Vec}_{\mathbb Z_2}$, $Z(\mathcal C)$ the toric code with half-braiding $(-1)^{c|x|}$ on simple $(g,c)$, $Y=\mathbb C^4$ lifted to all four simples. Stage $k$ has $n=2$ groups of one site with $\dim W=2$. Stage $k+1$ has four groups of two sites, $\dim W'=2$ and $A_{k+1}=(0,0)\oplus(0,1)\oplus(1,1)$. Then $s=3$, $\dim J=2$, and the fine ring has $4^8$ dimensions. I implemented W18 gathering with signs and the channelwise action of natural families after the bend, then tested (4) on all four punctures, including two-mark central arrows. Maximal errors:

| Test | Error |
|---|---|
| central $i$, random global family | $9\times10^{-15}$ |
| central $i$, postcomposition family | $5\times10^{-15}$ |
| degree-only $i$, random global family | $1.5$ |
| degree-only $i$, postcomposition family | $8\times10^{-15}$ |
| noncentral arrow in the comparison space | $2.4$ |
| leakage of $\alpha_k(\hat b)$ out of (2) | $6\times10^{-15}$ |

All quantum dimensions are one, so this does not test trace normalisations, associators or non-simple $Fq$. The script is session scratch and is not in the repository.

### Edits

None to [L24](../net-carriers.md). Status header left to the coordinator.

— Claude Opus 5.5, independent referee, 16 December 2026
