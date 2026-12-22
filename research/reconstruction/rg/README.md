# Reflection positivity, scale and the multiplicative domain

*22 December 2026 · PR124–PR134 and PR139*

The studies develop transfer constructions for a supplied reflected Hamiltonian, with error tests on the physical and spatial cylinders. The main conditional scale criterion compares normalized unit Gibbs roots on rings at ratios two and three. PR124–133 and [PR139](../crossing-maps/crossing.md) have independent reviews in stated scopes, with verdicts on [geometry](../../reviews/reconstruction/rg/geometry/local.md), [transfer](../../reviews/reconstruction/rg/transfer/README.md), [dilation](../../reviews/reconstruction/rg/dilation/verdict.md) and [crossing maps](../../reviews/reconstruction/crossing-maps/final.md). The [published editions](#reviewed-editions) are pinned. PR134 awaits review. The checks inside the studies by GPT-6.3 Astra concern the [submitted texts](#source-provenance). The [claim register](../../README.md) records status.

[Reading order and checks](#reading-order-and-checks) · [Earlier mobility and branching studies](../clock/README.md)

## 1. What survives projection?

For a positive fine transfer $T$, let $V$ embed the retained states into the fine space, $P=VV^*$, $Q=1-P$ and $\Phi(X)=V^*XV$. The product defect is
$$
 D_\Phi(A,B)=\Phi(A^*B)-\Phi(A)^*\Phi(B)=V^*A^*QBV.
$$
The multiplicative domain requires zero diagonal defect for both an operator and its adjoint. For self-adjoint $T$ this means $QTV=0$, so $P$ reduces $T$ and powers of $\Phi(T)$ reproduce the compressed powers. In general keep $G_k=V^*T^kV$. The generating function $G(x)=\sum_{k\ge0}x^kG_k$ obeys
$$
 1-G(x)^{-1}=xG_1+x^2V^*TQ(1-xQTQ)^{-1}QTV
$$
near zero. The $x^2$ term records excursions into discarded space and begins with $D_\Phi(T,T)$. A closed trace can also have a contribution entirely inside $Q$. Under another isometry $W$ and time blocking by $q$, retain $W^*G_{qk}W$ and the associated closed traces. The separate correction terms can fail spatial positivity. [PR127 §§6.1–6.3](wilson.md#6-spatial-elimination-memory-and-the-two-readings)

[Transported product defects](../../filter-defect.md) and [the heat overlap identity](../../annulus-overlap.md) measure distinct errors. The [solved spin example](../../spin-multiplicity.md) retains products for operations transported from a fixed scale while bare matrices repeated on shrinking sites have only a scalar limiting multiplicative domain. Local access, products, adjoints and heat support have their own tests. [A23](../../joint-heat.md) · [L60](../../thermal-probes.md) · [L78](../../local-reconstruction.md)

## 2. Three fixed-point equations

- **Rotate one face.** The quarter-turn obeys $S^4=1$ and $S(1)=rr^*$ for the self-dual cup $r$. Its four-term average preserves positivity when all four readings are positive. Exact self-duality of $e^{-t h}$ along $t\downarrow0$ would force $S(1)=1$. All-time reflection positivity for a given Hamiltonian has a separate criterion. [A24 §5](../../turned-strip.md)
- **Double the time width.** On the balanced interior $F=F^*>0$, $SF=F$, $Fr=r$, $F\ge m1$, the reviewed bound for $\Pi=(1+S+S^2+S^3)/4$ is $\|F-(1+rr^*)/(d+1)\|\le 8(1+\sqrt d)m^{-2}\|\Pi(F^2)-\lambda F\|$. Different powers have additional hypotheses. The tuned fractional-width branching example can be massive. [PR124 §§2–4, 9 and 11](local.md)
- **Change space and time.** On a $2\times2$ diamond the uncompressed block is $F_{23}(F_{12}F_{34})F_{23}$. The physical powers use staggered cuts with half-diamonds joined. In a $3\times3$ block the side isometry can be adjusted analytically so that each turn-invariant face near $1+rr^*$ is fixed up to scalar. PR126 obstructs summably accurate comparisons back to a fixed ancestor by products across one persistent spatial cut, under its spectral and preparation hypotheses. It is no lower bound for a single step. [PR125 §§4–6](spatial.md) · [PR126 §§1–5](physical.md)

## 3. Concrete integration in both orientations

Use [PR10 (R)](../pressure.md) on all large even sizes with a symmetric strand $u$ generating in the cell $uu$ and heat bonds $A,B$. The common generator is $D_n=n(\Lambda_n-L_n)$, where $L_n=\sum(A_j+B_j)$ and $\Lambda_n$ is the unit maximum.

1. Keep ordered histories at a cut through count $r_0$ and time-polynomial degree at most $r_0-k$ in count $k$. At fixed small microscopic width $\delta$, the finite row $J$ satisfies $\|\log J-\delta L_n\|\le 4n(C\delta)^{\min(r_0+1,n)}$ on every puncture. The auxiliary categorical dimension is $(1+d_u^2)^{r_0}$. Logarithmic cutoffs give inverse-power accuracy in the scaled generator. Under (R) the spatial reading is Hermitian with positive even powers. Single-step positivity has an additional condition. The attracting time-merger family also exists for massive inputs. [PR127 §§1–5](wilson.md)
2. Compress physical words as well as time histories on the actual binary network. The alternating interfaces between merged pairs carry the range projections. Intervening interfaces carry identities. [PR128](wilson-check.md) · [PR129 §10 correction](scale.md#10-adversarial-check-of-the-binary-proposal)
3. In the separate ternary construction keep the middle strip. Choose physical projections using open-block energies, and time projections using the two-slot spatial transfer and finite four-copy cylinders. Compare the compressed transfer and $V^*D_nV$ on physical bands at a fixed physical time. Local operations on proper arcs require intermediate levels with shrinking angular collars. Under a uniform unit heat bound, the S2 boundary dimension bound is $\exp(O(\sqrt n\log n))$. The row trace and Schatten bounds are for the joint list or the unit puncture. PR130 gives sharper ranks in a narrower band, interval entropy and lower rank bounds with their own restrictions on marks and time. [PR129 §§2–8](scale.md) · [PR130 §§B–E](scale-check.md)

## 4. A physical fixed-point criterion

The first strict weighted purity test of PR10 supplies (H), a uniform unit heat bound at one positive aspect, and (G), a simple unit ground with a uniform positive **joint** scaled gap. Fix $b>0$. On unit spaces put $G_n=e^{-bD_{1,n}/2}$, $Z_n=\operatorname{Tr}G_n^2$ and $B_n=G_n/\sqrt{Z_n}$. For $m=qn$, $q=2,3$, choose isometries $V_{n,q}$ between unit spaces and write $f_{n,q}=\operatorname{Tr}(B_nV_{n,q}^*B_mV_{n,q})$.

The SC1 criterion is that the lower limit of the mean of $1-f_{n,q}$ vanish over expanding samples, for example $n=n_0 2^a3^k$ with $0\le a,k<L$, $L\to\infty$, using both outgoing edges and positive weights for both ratios. The signed D2 test suffices. It uses the coarse Gibbs expectation of $V_{n,q}^*D_{1,qn}V_{n,q}-D_{1,n}$ with lower mean at most zero. Relative entropy controls the squared Gibbs-root distance, and the log partition functions telescope to the boundary. The signed test is sensitive to high-energy tails. [PR133 SC1](synthesis-check.md#1-what-one-temperature-fixes) · [PR131 §2](dilation.md#2-a-signed-trial-energy-estimate-on-the-actual-rings) · [PR132 D2](dilation-check.md#d2-a-signed-trial-test-using-only-the-physical-unit-ring)

For $F=B_m$, $C=B_n$ and $\Phi$ as in §1, the three nonnegative terms in the overlap identity are
$$
 2(1-f_{n,q})=\|\Phi(F)-C\|_2^2
       +\operatorname{Tr}[\Phi(F^2)-\Phi(F)^2]+\operatorname{Tr}(Q F^2).
$$
They measure retained-root mismatch, the multiplicative-domain defect and missing thermal weight. SC3 bounds returns at fixed positive width. Insertions and their adjoints need full-output convergence, and singular derivatives need their own estimates. The divergence from a fixed ancestor in SC3 also needs joint local preparation. SC2 compares the best blocked product-contraction overlap with the original product-isometry optimum on matched intermediate blocks at error $O_b(n^{-1/4})$ as printed. With the reviewed rows the error improves to $O_b(n^{-1/2})$, under (R) and (H), for the unit or joint list in one run of upper size $qn$. Use the [checked repair](../../reviews/reconstruction/rg/dilation/repairs.md) of one step of its proof. Showing that the optimized losses tend to zero in mean remains open. [PR133 §§2–3](synthesis-check.md#2-matched-blocks-give-a-compact-test-on-the-two-axis-recursion)

If the test passes, SC1 gives one subsequence of actual rings with simultaneous scale-invariant bulk-normalized cylinder traces in each label and integer multiplicities. Some nonunit lists can be empty. Local and marked equivalences require extra hypotheses. Equivalence at each ratio leaves the coherence of a continuous dilation action open. The moving-grid average also leaves summable comparison back to one fixed ancestor open. [PR131 §§5–6](dilation.md#5-what-the-actual-maps-carry) · [PR132 §§B–C](dilation-check.md#b-a-charged-comparison-without-preparation)

## 5. A categorical consequence before the overlap test

Under (R), (H) and (G), DIL7a forces each label of a Galois conjugate of the dimension character of $Z(\mathcal C)$ to have bounded scaled energy at every fixed ordered level. For $K=\mathbb Q(d_i:i\in\operatorname{Irr}\mathcal C)$ and $\sigma:K\to\mathbb C$, its label $z_\sigma$ has character $w\mapsto\sigma(d_w)$ and dimension $\dim\mathcal C/\sigma(\dim\mathcal C)$. This set of labels tensor-generates the centre exactly when its only integral simple is the unit. Other labels may survive. [PR131 §7](dilation.md#7-charges-forced-before-proving-any-fixed-point-inequality)

## 6. What remains

[PR0](../principle.md#6-the-direct-reconstruction-conjecture) requires a passing fixed interaction selected from each category. The remaining estimates concern comparisons between different circumferences, preparation, propagation at one speed and, for the stronger branching proposal, a charged response involving the specified branch. The integration constructions start with a supplied Hamiltonian. This approach has connections to [tensor network renormalization](https://arxiv.org/abs/1412.0732) and its [imaginary-time construction of a MERA](https://arxiv.org/abs/1502.05385).

## 7. A second route from sparse physical data

PR134 is a proposal awaiting review. It keeps (R), (H) and (G) on all large even rings. On one unbounded even subsequence it assumes two tests.

- At one positive aspect the unit Gibbs and ground states agree asymptotically on the whole operator ball of a shrinking angular interval, taking the size limit first. Joint local preparation on the subsequence is an alternative input.
- The unit vacuum passes the single damped energy-profile test of PR1 §3 at one common speed along that subsequence.

The proposal obtains scale invariance of every simultaneous cylinder limit based at those sizes with all physical labels present. It compares unit nets after a coordinate correction for length ratios strictly between zero and one half and gives an overlap route for unrestricted isometries on moving windows. The two sparse hypotheses, local comparison maps, and marked convergence across all sizes remain open. The spatial reflection and the gluing argument across a cut await audit. [PR134](selection.md)

## 8. A comparison that crosses cuts

[PR139](../crossing-maps/crossing.md) replaces the product comparison excluded by PR126 with a one-step inequality on resolvents. For blocks $W$ from the open-energy construction, a unitary $U$ on the coarse ring and $V=WU$, the test is
$$
 (1+V^*D_nV)^{-1}\le(1+d)\big((1+D_m)^{-1}+\delta'\big).
$$
On a geometric predecessor schedule, polynomially small errors, growing blocks and a base test give the joint gap and heat growth. If the composed maps are also local on bounded energy bands, the whole chain has one word net and one time. Preparation, (II) and (III) remain. The **proposed next goal** is a local $U$ crossing the cuts for one fixed branching interaction. It is not constructed. Two results restrict it.

- **Width.** When the omitted local fraction satisfies hypothesis (9) of PR139, the errors needed for its heat bound force the omitted projection, or its light cone, to have width at least of order $n^\theta$.
- **High energies.** The untruncated inequality PR126 (53) also imposes a low-temperature pressure condition, which PR1 does not list. The test above truncates at the scale $\delta'$. Its ordered form is automatic at fine scaled energies of order $n^2$ when $d$ is bounded and $\delta'\gg n^{-2}$.

## Reading order and checks

| Start with | Use for | Qualification |
|---|---|---|
| [PR133 §§1–3](synthesis-check.md) | Gibbs roots and the fixed-spectrum criterion | Read SC2 with its [repair](../../reviews/reconstruction/rg/dilation/repairs.md). §4 is not reviewed. |
| [PR127 §§1–6](wilson.md) and [PR128](wilson-check.md) | Integrating cut events, positive transfer and memory | Apply the [PR129 §10 correction](scale.md#10-adversarial-check-of-the-binary-proposal) for projection placement. |
| [PR129 §§1–9 and 11](scale.md) and [PR130](scale-check.md) | Physical time, rank costs, entropy and thermal tests | Three narrowings are in the [transfer verdict](../../reviews/reconstruction/rg/transfer/README.md). PR130 G1 turns (H) into a count of joint levels just above a cutoff. |
| [PR131 §§1–3 and 5–7](dilation.md) and [PR132 §§A–D](dilation-check.md) | Two spectral readings, signed energy tests, Galois labels and marks | PR132 adds a unit-only test. Transport in other sectors requires separate control. See the [dilation verdict](../../reviews/reconstruction/rg/dilation/verdict.md) for three repairs in PR131. |
| [PR124](local.md), [PR125](spatial.md) and [PR126](physical.md) | Rigidity, flexible fixed faces and persistent cuts | [PR125 S3 and S6b](../../reviews/reconstruction/rg/geometry/spatial-repairs.md) have checked scope repairs. PR124 uses two [checked repairs](../../reviews/reconstruction/rg/geometry/local-repairs.md). PR126 P12 is conditional. |
| [PR139](../crossing-maps/crossing.md) | Maps that cross cuts | No map is constructed for a new category. |
| [PR134](selection.md) | The sparse local route | The full study awaits review. |

Labels such as S1, S2 and R belong to their individual studies. Use the file and section to resolve them.

## Reviewed editions

These are the hashes of the published files read in the reviews. The files are unchanged since.

| Study | SHA-256 of the reviewed edition |
|---|---|
| [PR124 · local.md](local.md) | `84fc4526097d71b26ee1ae6358d2dd92a0f4e848cd0488f66175d078cbea606a` |
| [PR125 · spatial.md](spatial.md) | `5d8e743ba93d729c272f6a9d1b8899090d8fa1fa543bc75685af362f2a0773ab` |
| [PR126 · physical.md](physical.md) | `06bd87175d930cfaff022f6f27175d463d85fea3dbb0863ae6b0096efb0e981f` |
| [PR127 · wilson.md](wilson.md) | `596ea08eea34d75be08bfb22d28b033bad1bd0154bf70ec494ba9a70b7052406` |
| [PR128 · wilson-check.md](wilson-check.md) | `ed2849cc7eebb8c82f413a52b83c7eb5fabeaf38598451c544e09174f641bf3f` |
| [PR129 · scale.md](scale.md) | `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e` |
| [PR130 · scale-check.md](scale-check.md) | `b00cb25c3cb1ff2ba25bc7cf2ee55ec94548368cf65c1f9dcaa7d44f815aae98` |
| [PR131 · dilation.md](dilation.md) | `c75eb5cd9278b8c9bf212c52fff4e4ecded90a53f936e4b48a65c227eebc3d52` |
| [PR132 · dilation-check.md](dilation-check.md) | `93f2b913837905d9fba1a7f971f77580341c2165301fbb204517aa720684148a` |
| [PR133 · synthesis-check.md](synthesis-check.md) | `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed` |
| [PR139 · crossing.md](../crossing-maps/crossing.md) | `e9d81d2d02047cfbcd70efcf983207267e1ad80eb89f9e24662b928cde8d7b97` |

| Report | SHA-256 |
|---|---|
| [PR124, Opus 5.6](../../reviews/reconstruction/rg/geometry/local.md) | `773d5d6f3b0d2a4522537b42506756847ee2b4e1a9446105b0c64cd54fe1c75a` |
| [PR124 repairs, GPT-6.2 Sol](../../reviews/reconstruction/rg/geometry/local-repairs.md) | `a5c76ea09e2b0cfe2351c00e98bb4dc64b3b100bc9ad2e6d8bebf9e7745798ab` |
| [PR125, GPT-6.2 Sol](../../reviews/reconstruction/rg/geometry/spatial.md) | `225835dd14a2aab9b1a300a5cfa0fe5eadcd7612eb51868b8d29b6ad6e089481` |
| [PR125 repairs, Opus 5.6](../../reviews/reconstruction/rg/geometry/spatial-repairs.md) | `3825aea314d42fa5b966c55bd9baa7a6debfd5edb12d2fab44499b7ec55b6748` |
| [PR126 P1–P5 and P12, Opus 5.6](../../reviews/reconstruction/rg/geometry/physical.md) | `205de0be52f11ee179635a411ede0f215134a2413fe6a15831a02741c9d45286` |
| [PR126 P6–P12, GPT-6.2 Sol](../../reviews/reconstruction/rg/geometry/physical-spectral.md) | `51e1b87ccc65b26d5e322aac268641a4ee81b771750527f5b73a9b14a242a5fb` |
| [PR127–130, transfer verdict](../../reviews/reconstruction/rg/transfer/README.md) | `df250ce11e854366074036dd963ce69f08c653433dbaa99b40f4ef141de6a4c4` |
| [PR131–133, dilation verdict](../../reviews/reconstruction/rg/dilation/verdict.md) | `0714fa56eba9841f7df35037cffa89be67d03301fdc0a08841996c7eec0d4d5a` |
| [PR139, final review](../../reviews/reconstruction/crossing-maps/final.md) | `b4986d6bf2bec8f7afb9255fd1bc27686109313415801109120795232c9fe738` |

The transfer and dilation verdicts pin their component reports. Three notes apply.

- The transfer verdict lists PR133 as proposed, having read only its interface. The later dilation verdict replaces that entry.
- The text of PR139 calls PR126 proposed. PR126 has since been reviewed in the scope that PR139 uses.
- The [check of the PR124 repairs](../../reviews/reconstruction/rg/geometry/local-repairs.md) also contains a new argument for the period exchange at the smaller sizes. It awaits a check by another model, so the register keeps the restriction $n,m\ge3$.

## Source provenance

The submissions used repository revision `ec61d4bb6b8ecfb5d64f2be3de688800abb9de18`. The study hashes below identify the submissions dated 22 December 2026. This edition uses relative links and revised introductions. It preserves the numbered proofs and normalises trailing whitespace. Every signed line citation still points to the same numbered line in its study. The digests describe the submitted files and will differ when computed on this edition. The source guide is recorded under its submission name.

| Study | SHA-256 of the submission |
|---|---|
| Source guide (`GUIDE.md`) | `a476598a2fed55dddbaf92a65e5110aa1e2375b65ce843f6bee65a0f780c2a75` |
| [PR124 · local.md](local.md) | `100c46a49bf32484be3f9b76d2d2dab21937a0cc053950b7791b6f7c62430a8d` |
| [PR125 · spatial.md](spatial.md) | `be1ebf3b0957f457a29f38e881bc2f98fd817fe4af8a90727e17acd29eae244c` |
| [PR126 · physical.md](physical.md) | `692fde0699c8fb37edc5e4f5bca4024988d8340a73ed9e8ac384bddf78adc2c4` |
| [PR127 · wilson.md](wilson.md) | `a4d4798a966c2622b82e05d2145eb3d84e439460cbb24e707767b52ca687315e` |
| [PR128 · wilson-check.md](wilson-check.md) | `ec298ec830b21cf5a52f4f64a230bbe0e1461b4a5e46b633d22157764f0e807c` |
| [PR129 · scale.md](scale.md) | `0e96c34225cde97495d92f0276f14057a028c2b39245963b75670faa2dd948f9` |
| [PR130 · scale-check.md](scale-check.md) | `446d70bab41307e3be5633f08bf4097a7e1716224bc503a737db46570b851b42` |
| [PR131 · dilation.md](dilation.md) | `83d013c20841cc00589718f864d34de5971511c52c2684e0ea68858e8281f839` |
| [PR132 · dilation-check.md](dilation-check.md) | `f1b9ad016def51d9413780cc2aff91874011c2d542c8ed9d32444f23288da117` |
| [PR133 · synthesis-check.md](synthesis-check.md) | `29d8e60d7708689fe1ccd6af0bb356757dc008fff877f05b8499344fb66e1ae2` |
| [PR134 · selection.md](selection.md) | `c07e831a3ee999702de675972a6108866b73b9c9809eff319ffbd0dfda15ae9d` |
