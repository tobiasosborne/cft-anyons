# Referee questions for HJ6

*16 December 2026. Writer’s record for [HJ6](../haagerup-tower.md). Independent review pending.*

Try to break the interfaces of L26, L27 and the Haagerup input, assuming the cited studies only within their precise scope. Check signs and multiplicities at the first positive grade, the coverage of all central probes and the bare turn. Check the use of holomorphicity and the distinction between the two-sided product net, a diagonal extension and a single chirality. Are the stated operations effective with the supplied data?

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `PLAN.md` (Haagerup row and dated notes), the register rows, [HJ6](../haagerup-tower.md), [L26](../central-blocks.md), [L27](../net-product.md), [HJ4](../haagerup-annulus.md) §§1–2, [HJ8](../haagerup-diagonal.md) and its review, [L7](../annular-selector.md), [L14](../mobile-sweep.md), [L15](../sparse-sweep.md), [L16](../net-matrices.md), [L17](../net-annulus.md) and their Muse reviews, [L22](../net-factors.md)–[L25](../net-gns.md), [L32](../net-full-limit.md) and its review. External PDFs at the cited pages: [Arhancet II, pp. 9–10 and Proposition 4.3(1), pp. 22–23](https://arxiv.org/pdf/2611.03560v2#page=22); [Dong and Xu, Corollary 3.19, p. 14](https://arxiv.org/pdf/math/0411499#page=14); [KLM, Corollaries 32 and 39 and Theorem 33](https://arxiv.org/pdf/math/9903104v2#page=25); [Mäurer, Thiel and Vercleyen, (3.2)–(3.4) and Remark 3.1](https://arxiv.org/pdf/2601.20012#page=13). No Arhancet certificates replayed. Full suite not run. I did not rely on any ongoing crossing calculation.*

### Verdict

**Accept HJ6 conditionally as an assembly.** The interfaces with L26 and L27 hold. L26 is accepted, and L27 is accepted conditionally, in their reviews. The $E_8$ inputs check at source. I found no error in the signs, multiplicities, bare turn or coverage of central probes. I made **two narrow repairs**. In §1, "the other ray" now reads "the ray of $S$", since the $E_8$ ray had just been discussed. In "Which problem is left?" I added that no lattice step tests the supplied assignment of $a,c_0$. Exactly what remains supplied is listed under Scope.

### Results checked

1. **Right-moving input.**
   - Arhancet II Proposition 4.3(1) gives strong locality, the identification with the level-one $E_8$ loop-group net, complete rationality and $\mu=1$. Dong and Xu give $\mu_{A_Q}=|Q^*/Q|=1$ for the unimodular lattice. KLM Corollary 32 turns $\mu=1$ into "no nontrivial sector", finite or infinite.
   - Completeness of the twelve products follows directly. A representation restricted to the $E_8$ leg is a multiple of the vacuum. That leg generates $B(H_0^{E_8})\otimes1$, and the $S$ leg acts on the multiplicity space by a sum of its sectors.
   - The lattice data are effective as stated. The $q$-expansion $\Theta_{E_8}\eta^{-8}=q^{-1/3}(1+248q+4124q^2+\cdots)$ matches $8+240$ at weight one.
2. **Signs and first grades.**
   - $e^{-tH_X}e^{2\pi iuP_X}=e^{-(t-2\pi iu)D^S_X}\otimes e^{-(t+2\pi iu)D^{E_8}}$, so the trace formula is right.
   - At the vacuum puncture, energy one has 6 states of momentum $+1$ and 248 of momentum $-1$. Energy two has $120$, $6\cdot248=1488$ and $4124$ states at momenta $+2,0,-2$, which is $5732$ in all. The diagonal HJ8 has $19798$ there.
   - In charged punctures, momenta of both signs occur with $t_X\ne0$. For example the $c_1$ puncture has $3\cdot248$ states at energy $4/3$ and momentum $-2/3$, with $p-t_X=-1$. The rotation analysis of the L27 review covers exactly this case.
3. **Block and probes.**
   - $\rho^2\simeq F(\mathbf1\oplus d_i)$, the cup is the central unit, $D_i^2\supset2\cdot\mathbf1$ and $D_i^3\supset\Sigma$. All of these hold by my L26 review.
   - All twelve trial labels can therefore be carried in the L24 idle words with central isometries.
   - $Y=\rho^2$ generates $\mathcal H_3$, since $\rho^4$ contains every simple, so $c=Y$ serves as the L7 probe.
   - Every $K_{X,N}$ is nonzero at large size.
4. **Bare turn.** The block rotation by $2m_N$ slots is the square of the slot rotation, using multiplicative standard solutions in A1. Its $N$th power is $\theta_X=e^{2\pi ih^S_X}$, which equals $e^{2\pi iP_X}$ on $H_X$ since $P_X\in h^S_X+\mathbb Z$.
5. **Limit.** L25 applies with the L27 substitution. With sampled rotations the trace formula is the limit. The heat converges in trace norm on the comparisons, and the rotations converge strongly on labels, so finite-rank approximation of the heat gives convergence of the trace.

### Attempted falsifications

- **The $a,c_0$ bit.** This is the main scope point. Both labels have twist one and pass the same central tests, and as far as I can see no step of L7, L14–L17 or L22–L25 uses the continuum braiding beyond the twist numbers $t_X$. So with the opposite assignment the construction runs, and every lattice-checkable conclusion holds with the representations at these two punctures exchanged. Arhancet p. 9 shows that every braided autoequivalence of $Z(\mathcal H_3)$ is trivial, so exactly one assignment is the braided one. HJ6 inherits it as data, from HJ4 §1 and through HJ7, HJ13 and HJ14. It cannot certify it. The repaired sentence records this.
- **Holomorphicity.** It is used only for three things: no new sectors, $t_X=h^S_X$, and $c_R=8$. It is used correctly.
- **Two-sided product against diagonal extension.** HJ6 is not the diagonal theory. Every puncture has the $E_8$ vacuum on the right, and there are no charged fields. Nothing moves charge between punctures, since the puncture is a global label of the annular space. So nothing is lost under the physical projection because no charged transition is claimed. The [L13](../mobile-endpoints.md) obstruction to changing an actual puncture is untouched.
- **Range.** HJ6 is balanced, so the theorem of Kapustin and Spodyneiko does not rule out a later fixed-range simplification, as recorded in the L27 review. It would rule one out for a chiral theory such as HJ4 on a qudit ring. HJ6 as stated still has growing range and couplings.

### What L26 and L27 supply: HJ8 and L32 against HJ6

| Needed from | HJ8 and L32: one neutral ring, full diagonal vacuum | HJ6: twelve actual punctures, product net |
|---|---|---|
| L26 | $\rho^2\simeq F(\mathbf1\oplus d_i)$, cup central, unbounded unit multiplicity. Full support only if unused trials are kept. | All of §3: $D_i^3\supset\Sigma$, $D_i^2\supset2\cdot\mathbf1$, central isometries for all twelve trials. |
| Crossing data | Unitary half-braiding of **one** $d_i$ on $R$. | Unitary half-braidings of **all twelve** simples, as trial crossings, plus that of $d_i$. |
| L27 | Stripped §2 with $t=0$ and one representation of the extended net, §1 dense list of the product subnet (L31), §3 subcones (L32). | Full multi-sector §2 with $t_X=h^S_X$, outgoing $X^\vee$, signed momenta. Completeness via KLM Corollary 32. |
| Continuum | $\mathcal A_S$, the twelve modules, $\operatorname{Rep}\simeq Z(\mathcal H_3)$ and the ambient extension (HJ7 §§1–2). **No** $a,c_0$ bit. | $\mathcal A_S$, the twelve modules and the identification. **Includes** the $a,c_0$ bit. Plus the $E_8$ net. |
| Annular sources used | Only the neutral one. The eleven others receive nothing. | All twelve, each with its supplied representation. |

### Scope and dependencies

HJ6 is conditional on the following inputs:

- the external HJ4 inputs: the Arhancet preprints and their computer-assisted parts, not replayed;
- the supplied $a,c_0$ assignment;
- unitary half-braiding data for $Z(\mathcal H_3)$, which MTV gives only in a nonunitary gauge (Remark 3.1);
- L16, L17 and L22–L25 as reviewed, and L14, L15, L7, L8, L10, A1, A2 and W18 as reviewed;
- L18, L19 and L20, which are still proposals;
- L26 and L27 as reviewed here.

The register row should add L16, L17 and L18. It need not depend on T19. The searches terminate but have no cost bound. It remains an inverse construction from a supplied continuum realisation.

### Strongest next test

HJ6 itself has little left to falsify internally. The decisive open items are external to it.

1. Compute unitary half-braidings for $Z(\mathcal H_3)$ from an exact unitary $\mathcal H_3$ associator. One $d_i$ already serves HJ8, and all twelve serve HJ6.
2. Independently review HJ13 and HJ14, or any other route, for the $a,c_0$ assignment that HJ6 consumes.

A cheap regression is the existing character comparison of HJ6 and HJ8 in `tests/test_diagonal_net.py`, extended to the energy-two counts above.

— Claude Opus 5.5, independent reviewer, 16 December 2026
