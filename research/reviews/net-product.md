# Referee questions for L27

*16 December 2026. Writer’s record for [L27](../net-product.md). Independent review pending.*

Check the product local input, the sector decomposition used from T19 and the sign of the reversed light ray. Try to find a step of L16–L17 or L22–L25 using positivity of the spatial generator, or confusing the program energy with momentum. Check that the argument covers nonzero and negative momenta, the periodic seam and the stated time-slice reconstruction. Keep any result conditional on its unreviewed dependencies.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `PLAN.md`, the register rows, [L27](../net-product.md), [L14](../mobile-sweep.md) §§1–3, [L15](../sparse-sweep.md), [L16](../net-matrices.md), [L17](../net-annulus.md), [L18](../net-search.md) §1, [L22](../net-factors.md), [L23](../net-purification.md), [L24](../net-carriers.md), [L25](../net-gns.md), [T19](../exceptional-double.md) §1, [L31](../net-diagonal.md), [L32](../net-full-limit.md), [HJ6](../haagerup-tower.md), [HJ8](../haagerup-diagonal.md), the Muse reviews of L16 and L17 and my earlier reviews of L25, L31 and L32. External: [KLM, Corollaries 32 and 39 and Theorem 33](https://arxiv.org/pdf/math/9903104v2#page=25) and the abstract of [Kapustin and Spodyneiko](https://arxiv.org/abs/1904.05491). Ran a private scratch check of the rotation phases (Diagnostics). Full suite not run.*

### Verdict

**Accept L27 conditionally** on the studies it transfers (see Scope). The substitution "energy $H_X$ for cutoffs, programs, heat and time, momentum $P_X$ for every rotation" is consistent throughout L14–L17 and L22–L25. I found no step that uses positivity of the spatial generator. I made **one narrow repair** in §2. L18, which L22 uses for its computable bases, states its integrality hypothesis as $h-t_X\in\mathbb Z$ for chiral energies. In the product this must read $p-t_X\in\mathbb Z$ for momenta, since $e-t_X=2h_j+\text{integer}$ is not integral. With that reading, nothing else changes.

### Results checked

1. **Signs.**
   - A time-zero arc $I$ has light-ray projections $I$ on $x^+$ and $-I$ on $x^-$.
   - Rotation by $u$ is $e^{2\pi iuD^A}\otimes e^{-2\pi iuD^B}$, which takes $B(-I)$ to $B(-(I+u))$.
   - Time translation is $e^{2\pi iv(D^A+D^B)}$, which takes the legs to $I+v$ and $-I+v$.
   - In $\operatorname{Rep}(A)\boxtimes\operatorname{Rep}(B)^{\rm rev}$ the twist of $(i,j)$ is $\theta_i^A\bar\theta_j^B=e^{2\pi i(h_i-h_j)}=e^{2\pi iP_X}$, so the full turn of A1 matches.
   - The joint spectrum satisfies $|p|\le e$ and $p-t_X\in\mathbb Z$.
2. **Local input.** In the vacuum, Haag duality follows from the commutation theorem and $(-I)'=-(I')$. Strong additivity holds legwise. Split comes from the product of the two type I factors, and the type III factor property from the tensor product. Localisation uses $U^A\otimes U^B$ off an arc containing both charges. Completeness of the product sectors follows legwise, as in T19 §1 steps 2–3. The restriction to each leg is a locally normal chiral representation and decomposes by KLM Corollary 39. The reflected leg is antiunitarily equivalent to $B$ through its PCT operator, which preserves sectors and indices. For holomorphic $B$ this is immediate. The $B$ leg is a multiple of its vacuum by KLM Corollary 32. Its image generates $B(H_0^B)\otimes1$, and the $A$ leg acts on the multiplicity space. The time-zero circle net has rotation generator $P_X$, which is not positive. As stated, the L22 hypotheses do not ask for positivity once the cutoffs are whole $H$-grades.
3. **Audit of where each generator enters.**
   - **L16 §§2–5 via L22.** Cell rotations and the rotated localisers use $R_X(u)=e^{2\pi iuP_X}$. These preserve $H$-cutoffs since $[H,P]=0$. Haag duality enters only in the vacuum, in §4.
   - **L23.** (2) is periodic because $R_X(1)=e^{2\pi it_X}$, and $ST_X=e^{-2\pi it_X/n}T_XR_X(1/n)$. The program $T_XH_XQT_X^*$ commutes with $S$.
   - **L14–L15.** These use positivity of the program, gaps and heat, all of which come from $H\ge0$. L15 §3 takes the $R$th root by spectral calculus on $S_n$ with branch $(-\pi,\pi]$. On a label of momentum $p$ the phase $2\pi(p-t_X)/n$ is principal once $n>2|p-t_X|$, and the mark supplies $e^{2\pi it_X/N}$. That gives $e^{2\pi ip/N}$ for either sign of $p$. The Muse review of L17 states $n>2|p|$, which is the $t=0$ case. For $t_X\ne0$ the condition is $n>2|p-t_X|$, covered by "sufficiently large $k$" here.
   - **L17.** The heat comparison (1) and real time use $H$. The ground state is simple because $h_i+h_j>0$ off the vacuum pair. The upper inclusion uses exterior flags, local normality and localisation only.
   - **L24.** It uses neither generator.
   - **L25.** It uses global irreducibility, which holds for products of irreducibles, the heat and real time of $H$, and sampled rotations of $P$.
   - **L19, L21.** L19 is applied legwise to each chiral net, where its energy bounds are chiral and legitimate. L21 is not used.
4. **Effective list.** The rational $*$-polynomials in the two legwise lists, clipped by $a\mapsto af(a^*a)$, are strong-star dense in the unit ball by Kaplansky density. Their action on product energy vectors is computable legwise.
5. **Spacetime (§3).** Equal-width diamonds are exactly the time translates of time-zero arcs. An unequal rectangle is generated by equal-width subrectangles, using additivity on each leg. The time translation is the limiting unitary on the physical support. L27 rightly does not claim that lattice Heisenberg evolution of old observables converges, which is the failure recorded in L25 §4.
6. **Holomorphic $B$.** $\operatorname{Rep}(B)=\mathrm{Vec}$ by KLM Corollary 32. The sector category is unchanged. Suppose the twists fix the central charge modulo 8 through the Gauss sum, as for VOA inputs. Then the identification with a Drinfeld centre, whose Gauss sum is positive, forces $c_A-c_B\equiv0\pmod8$. L27 itself needs no such relation.

### Attempted falsifications

- **Negative momentum at the seam and in the offset root.** Passes. See item 3 and Diagnostics.
- **Program energy confused with momentum.** This occurs only in wording outside L27: in L18's integrality hypothesis (now repaired here) and in L17 §2's rotation sentence (already recorded by the Muse review). It does not occur in any proof step.
- **Reflected ray against the conjugate presentation of L31.** L27 uses $B(-I)$ on $B$'s own space. L31 uses $\overline{A(-J)}$ on the conjugate space, which is itself a completely rational chiral net. So L31 and L32 can take it as $B$. The braiding orientation then agrees with the L31 review.
- **Hidden chiral positivity in the type III or split input.** No. Both properties are legwise.

### Scope remark: unequal central charges

"Matching central charges is optional" is correct for this tower, but only because its range and couplings grow and its sizes are sparse. Kapustin and Spodyneiko prove that a 1d lattice system with finite-range interactions cannot flow to a CFT with $c_L\ne c_R$. That covers at least qudit rings, which is the setting of the stripped HJ8/L32 reading. I have not checked whether their argument extends to fusion-ring Hilbert spaces. So any fixed-range simplification of an unbalanced L27 instance, or of chiral HJ4, would face that obstruction. HJ6 and HJ8 are balanced and do not.

### What L27 must supply downstream

- **To [L32](../net-full-limit.md) and [HJ8](../haagerup-diagonal.md): one vacuum, one representation, $t=0$.**
  - The §2 substitution in its stripped form, which the Muse reviews of L16 and L17 accepted independently.
  - The repaired L18 reading.
  - §1's local properties and dense list for the product subnet, used in L31 §3.
  - §3's subcone generation, used in L32 §2 for spacetime.

  Not needed there: the braided identification, T19, nonzero spins, outgoing duals or sector completeness of the product.
- **To [HJ6](../haagerup-tower.md): twelve punctures.** HJ6 needs the full multi-sector version.
  - Spins $t_X=h_X^S\in\{0,1,1,1,\tfrac13,\tfrac23,\tfrac6{13},\ldots\}$ with $E_8$ descendants giving $p<0$, and outgoing $X^\vee$.
  - Completeness of the twelve products. This needs only the legwise argument of item 2 with KLM Corollary 32 on the $E_8$ leg. The full classification of T19 is not needed.

  My audit covers this version.

### Scope and dependencies

The result is conditional on L16 and L17 (Muse reviews), L14, L15 and L22–L25 (reviewed), and on L18 and L19 (proposals). It is also conditional on T19 §1 for a nonholomorphic $B$ on the line. The register row omits L14, L15 and L18. It is an inverse construction from supplied chiral nets with no rate.

### Strongest next test

Extend the phase checks of `tests/test_net_tower.py` to signed momenta with $t_X\notin\mathbb Z$, including negative $t_X$, as in $\operatorname{Rep}(\mathrm{Ising})\boxtimes\operatorname{Rep}(\mathrm{Ising})^{\rm rev}\simeq Z(\mathrm{Ising})$. Then restate the L18 search with momenta and check that its finite tests never compare an energy with a rotation phase.

### Diagnostics

In a private scratch script I tested $t\in\{0,\tfrac13,\tfrac23,\tfrac6{13},\tfrac{15}{13},-\tfrac57\}$, momenta $p\in t+[-12,12]$ and $n\le128$. The principal root composed with the mark phase equals $e^{2\pi ip/N}$ whenever $n>2|p-t|$, with no exceptions.

— Claude Opus 5.5, independent reviewer, 16 December 2026
