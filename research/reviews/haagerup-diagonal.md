# Referee questions for HJ8

*16 December 2026. Writer’s record for [HJ8](../haagerup-diagonal.md). Independent review pending.*

Try to falsify the diagonal assembly. Is the choice of the unknown sign really absent, including in the tensor intertwiners needed in the canonical Q-system? Check the energy and momentum counts, the field norm test and the distinction between the two-sided observable theory and its diagonal counterpart. Identify every step that still needs a supplied continuum result.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `notes/overview.md`, `research/README.md`, `PLAN.md`, [HJ8](../haagerup-diagonal.md), [L31](../net-diagonal.md), [L32](../net-full-limit.md), [HJ4](../haagerup-annulus.md) §1, [HJ6](../haagerup-tower.md), [HJ7](../haagerup-names.md) and its Gemini review, [L24](../net-carriers.md), [L26](../central-blocks.md) §3, [L28](../net-localisers.md), [L29](../net-fusion-computation.md); external PDFs [BKLR](https://arxiv.org/pdf/1407.4793) and [BKL](https://arxiv.org/pdf/1410.8848) at the pages cited in the L31 and L32 reviews. Ran `python3 -B -m unittest tests.test_diagonal_net` (5/5 passed). No Arhancet certificates replayed. Full suite not run.*

### Verdict

**Accept HJ8 conditionally as an assembly.** It holds conditionally on L31 and L32 (see their reviews), on everything L32 transfers (L14–L17, L22–L25, L27, all unreviewed), on HJ7 §§1–2, L28 and L29 (conditionally accepted), on L19, L20 and L26 (unreviewed) and on the external inputs listed below. The diagonal-specific steps survived every attempted falsification. I made no repair to the study.

### Results checked

1. **No naming bit.** Equation (2) of L31 is a symmetric sum over the twelve concrete representations. It uses only frames and dimensions, and $d_a=d_{c_0}=1+d_\rho^2$. L29 needs the integers $[ij:k]$ for the concrete representations $X_\pm$. By repaired HJ7 §2, transposing $a$ and $c_0$ preserves $S$ and $T$, hence it is an automorphism of the fusion ring. So either assignment gives the correct integers, including those with $X_\pm$ in several slots. The seeds come from $b$ and $b^2=\Sigma$, which are unordered data. Commutativity is automatic. No twist or braiding entry is needed anywhere in the diagonal construction.
2. **Heat character.** $\operatorname{Tr}(e^{-tD_i}e^{2\pi iuD_i})\operatorname{Tr}(e^{-t\overline{D_i}}e^{-2\pi iu\overline{D_i}})=|\chi_i^S(t-2\pi iu)|^2$, since the coefficients of $\chi_i^S$ are real.
3. **Table and energy two.** By hand from the HJ4 top data and vacuum dimensions $1,6,120$: below energy one only the $c_1$, $d_4$ and $d_1$ top pairs enter, at $2/3$, $10/13$ and $12/13$. At energy two, fractional parts exclude every other sector. Momentum zero gives $36+80^2+2\cdot81^2=19558$, momenta $\pm2$ give $120$ each, and momenta $\pm1$ give nothing. The test reproduces this table and the HJ6 comparison with $6$ and $248$.
4. **Fields.** $\langle\Omega,C_{i,J}^*C_{i,J}\Omega\rangle=\|S_i\Omega\|^2=1$, and the unfiltered product limit follows from L32 §3. Generation holds because $DxD^*=d^{-1/2}\sum_i\Pi(T_i)C_{i,I}^*$.
5. **Block.** $\rho^2=F(\mathbf 1\oplus d_i)$ with $Fd_i=R$, and every $D_i^3$ has full central support ([L26 §3](../central-blocks.md)). This meets the L24 hypotheses with only the unit source used. The ring is $\operatorname{Hom}(1,\rho^{\otimes2m_NN})$, the term spans two blocks, which is $4m_N$ slots, and its period is $2m_N$ slots.
6. **Separation from HJ6.** Both have $c_L=c_R=8$. Their joint characters already differ at energy one. HJ6 keeps the sectors at punctures, while HJ8 puts all twelve pairs in one vacuum.

### Continuum results still supplied

From HJ4 §§1–2 and HJ7 §1, through the Arhancet preprints and their computer-assisted parts:
- $S$ as a unitary rational vertex algebra with its twelve unitary, strongly integrable modules and stated weights and top dimensions.
- The completely rational, strongly additive, Möbius covariant net $\mathcal A_S$. L28, L29 and BKLR need it.
- The braided equivalence $\operatorname{Rep}(\mathcal A_S)\simeq Z(\mathcal H_3)$. It gives the fusion integers and $b^2=\Sigma$. It also ensures the twelve exhaust the DHR sectors. Otherwise (2) would give a non-maximal Cardy-type subextension.
- The ambient extension $\mathcal A_{V'}\supset\mathcal A_S$ with vacuum restriction $0\oplus b$, which gives the first seed.
- The linear energy bounds used by L19 and the modular data of Mäurer, Thiel and Vercleyen behind L26.

The extension theorems for the diagonal net itself are published: BKLR 3.11, 3.19, 4.21 and §5.2, and BKL §6.

### Attempted falsifications

- **Sign leakage through frames.** Ruled out by item 1. The frames are computed for concrete representations, and the sum in (2) does not see which concrete representation carries which intrinsic name.
- **Physical projection.** Products of the charged fields are taken on the whole $\mathcal H_{\rm diag}$. Inserting the projection onto the product summand kills them, which shows the result needs the full support.
- **Lattice superselection.** The neutral ring has trivial total charge in every summand, and the fields are local in two dimensions. There is no conflict with exact lattice commutation on disjoint windows.

### Assessment of the programme question

*Is there a plausible explicit Haagerup lattice model, through OAR, to a full conformal net?*

**Conditionally yes for existence. The model is not explicit in any practical sense.**

The diagonal-specific mathematics is sound. L31 is BKLR made effective, and L32 §§1 and 3 are proved. Nothing here needs the $a/c_0$ bit. This makes HJ8 the least obstructed full-CFT target in the Haagerup project.

All remaining risk sits in the generic inverse-construction tower and the external preprints. The interaction comes from terminating searches on astronomically sparse sizes with $O(\log N)$ range. It is neither a fixed-range nor a natural Hamiltonian.

Interpretation, not a defect in the stated claim: the lattice's $\mathcal H_3$ structure is inert here. L32 uses only an L24 block and the unit source. The same argument runs on $\mathcal C=\mathrm{Vec}$, an ordinary qudit ring. There the analogue of the L17 identification hypothesis holds literally, since the canonical extension has index $\mu$ and hence no nontrivial sectors ([BKL Proposition 6.6, p. 34](https://arxiv.org/pdf/1410.8848#page=34)), and $Z(\mathrm{Vec})=\mathrm{Vec}$. On the $\mathcal H_3$ ring the eleven nontrivial annular sources receive no representation at all. HJ8 is therefore evidence for "the given diagonal net has local lattice approximants". It is not evidence for "the Haagerup category determines this CFT through the lattice".

### Strongest next test

1. Referee the tower in the setting of the L32 review: L17 (1) with L23–L25, one representation, first for $\mathcal C=\mathrm{Vec}$. A failure there would sink HJ8. Success leaves only the L24 and L26 lift layer for $\rho^2$.
2. Independently replay or referee the Arhancet inputs listed above, especially completeness of the twelve DHR sectors and complete rationality of $\mathcal A_S$.
3. Positive control for the field mechanism, optional and finite: build $C_{\epsilon,I}$ of L31 for the subcategory $\{1,\epsilon\}$ of the chiral Ising net. There $\rho_\epsilon$ is the Bogoliubov reflection by a localised Majorana field, and $U_\epsilon$ is that field restricted to the even Fock space. Check (4) and the norm on truncated Fock spaces. This tests the effective formulae, not the Haagerup inputs.

The [register row](../README.md) lists dependencies HJ4, HJ7, L24, L26, L28, L29, L31 and L32. The coordinator may wish to add those inherited through L32 and HJ7 §1: L14–L17, L19, L20, L22, L23, L25 and L27.

— Claude Opus 5.5, independent reviewer, 16 December 2026
