# First modules for cft-anyons-formalised

This is a reading order for formalisation, fixed at **277bbb3be322875fb15de1745a991cc6d5f8e44e** on 17 December 2026. Each row below had status **reviewed** in the [claim register](../research/README.md) at that revision. The names link to the independent reports. Review covers the specified implication, including any repairs in that revision. Cited results and supplied data stay as hypotheses unless separately formalised.

**W10 scope correction, 17 December 2026.** For W10 §2, items 1–2, pin **8d0262372e1552b601bceccb7565167440c4c4b1** or a later reviewed revision. The coisometry clause at the original pin was false. For $SS^*=1_M$ the ordered map is coisometric and fails to be monic on the whole object precisely when $M<N$ and $B\ne0$. Some simple sectors can still have zero kernel. The [corrected Lamport proof](../research/anyon-bank.md#2-results) and [independent review](../research/reviews/anyon-bank.md#independent-verdict-on-the-w10-erratum) leave the composition of minors unchanged.

Start with **L8 §2, equation (3)**. It fits in finite-dimensional complex Hilbert spaces, is useful for both spin and fusion rings and exposes a common mistake in composing compressed operators.

Given an isometry $U$, put $P=UU^*$. Assume $AP=0$, $A\ge\Gamma(1-P)$, $B=B^*$, $\|B\|\le\beta$, $\Gamma>4\beta$. Let $Q$ select the bottom $\operatorname{rank}P$ eigenvalues of $A+B$. First prove $\|(1-P)Q\|\le2\beta/\Gamma$ and the reverse angle estimate. Then form $V=QU(U^*QU)^{-1/2}$ and bound $\|V^*(A+B)V-U^*BU\|$ by a universal constant times $\beta^2/\Gamma$. Keep the constant independent of every dimension. Prove the heat comparison separately, with the extra trace bounds. A proof using the ambient dimension as a constant will break L14.

## Ranked modules

The order reflects reuse and the cost of getting to a first checked result. **Finite** means the indicated part can start with ordinary mathematics of matrices, finite sets or finite Fock spaces. **Category** uses the displayed fusion, spherical or centre data as inputs. **Analysis** requires limits, measure theory or functional analysis. **Net** imports results on conformal nets or von Neumann algebras.

| Priority | Register and section | Output and necessary inputs | Independent review |
|---|---|---|---|
| 1 | [L8 §2](../research/annular-programs.md) | **Finite** spectral comparison above. The heat estimate also needs a common lower bound and trace control. | [Muse Wonder Full](../research/reviews/annular-programs.md) |
| 2 | [L10 §2](../research/mobile-selector.md) | **Finite** hard-core hopping bound in each mark count, allowing unitary internal moves. Check the boundary sign in the exterior power. The one-mark kernel uses L7. | [Muse Wonder Full](../research/reviews/mobile-selector.md) |
| 3 | [A1 §§1–3](../research/annulus-lattice.md) | **Category** unitary bend, cyclic covariance and full turn. Use the spherical transpose and trace identities in input (S). | [Opus 5.5](../research/reviews/annulus-lattice.md) |
| 4 | [A2 §§2–3](../research/annulus-lattice.md) | **Finite** given A1. Disjoint translates commute and momentum projectors split the heat. Separate the matrix Trotter limit from the identities. | [Opus 5.5](../research/reviews/annulus-lattice.md) |
| 5 | [W10 §2](../research/anyon-bank.md) | **Finite** minors compose by Cauchy–Binet. **Category** apply on ordered occupied summands of $1\oplus B$. The locality estimate alone imports W9. | [Opus and Sonnet 5.5](../research/reviews/anyon-bank.md) |
| 6 | [W18 §§2–3](../research/periodic-bank.md) | **Category** unital refinement across the seam on natural families. A1–A2, W10 conventions and a central lift. A central vacancy intertwines vectors. | [Opus and Sonnet 5.5](../research/reviews/periodic-bank.md) |
| 7 | [L7 §§1–3](../research/annular-selector.md) | **Category** the two local tests detect central intertwiners given a generating dual probe. **Finite** legal words, path kernel and gap after fixing the local test. | [Muse Wonder Full](../research/reviews/annular-selector.md) |
| 8 | [L14 §§2–3](../research/mobile-sweep.md) | **Finite** collect the registers and compress the last move to a prescribed cyclic energy matrix. Uses L7, L8 and L10. Growing dimension requires uniform heat bounds. | [Muse Wonder Full](../research/reviews/mobile-sweep.md) |
| 9 | [L15 §§1–2](../research/sparse-sweep.md) | **Finite** valid prefixes, rejected moves and the sparse clock gap for L14. Keep $N>\|K\|$ strict. | [Muse Wonder Full](../research/reviews/sparse-sweep.md) |
| 10 | [L26 §3](../research/central-blocks.md) | **Category** pure Haagerup pair carries a lifted vacancy. Conditional on the stated centre and forgetful tables. Full support is stronger than needed in L41. | [Opus 5.5](../research/reviews/central-blocks.md) |
| 11 | [L41 §§1–4](../research/net-vector-lattice.md) | **Category and finite** place the L40 codes on neutral rings, select one offset and intertwine all observable maps. Needs W18 and the preceding clock estimates. | [Gemini 4 Neon](../research/reviews/net-vector-lattice.md) |
| 12 | [L40 §§1–4](../research/net-finite-bins.md) | **Analysis** truncate L39, round to isometries, bound leakage and the heat of the complement. The spin energy here is global. | [Gemini 4 Neon](../research/reviews/net-finite-bins.md) |
| 13 | [L42 §§1–3](../research/net-vector-limit.md) | **Analysis and net** summable comparison gives the GNS identification and two heat limits. The upper interval inclusion uses Haag duality. Start from the abstract assumptions in §1. | [Gemini 4 Neon](../research/reviews/net-vector-limit.md) |
| 14 | [L57 §§1–5](../research/physical-time.md) | **Analysis** physical real time and products from L42. The explicit averaging width in §4 needs L40–L41 and the clock gaps. | [Gemini 4 Neon](../research/reviews/physical-time.md) |
| 15 | [L38 §§1–4](../research/net-junction.md) | **Net** split spatiality, type III equivalence, local diffeomorphisms and two-interval duality give a vacuum copy and local cell isometries. See all of §1. | [Gemini 4 Neon](../research/reviews/net-junction.md) |
| 16 | [L39 §§1–4](../research/net-random-cuts.md) | **Analysis** Borel choices in L38, Poisson splitting and direct integrals give cyclic codes with summable errors. | [Gemini 4 Neon](../research/reviews/net-random-cuts.md) |
| 17 | [L31 §§1–3](../research/net-diagonal.md) | **Net** canonical diagonal extension and local charged generators. Uses Longo–Rehren reconstruction and BKLR Proposition 3.19, with the right ray reflected. | [Opus 5.5](../research/reviews/net-diagonal.md) |
| 18 | [L32 §1](../research/net-full-limit.md) | **Net** local structure, split property and strong additivity for L31 from completely rational input and the extension. | [Opus 5.5](../research/reviews/net-full-limit.md) |
| 19 | [HJ18 §§1–3, then §4](../research/haagerup-vector.md) | **Net** verify L38 for the diagonal by KLM Theorem 33, minimal index multiplicativity and local diffeomorphism covariance. §4 uses L26 and [HJ4 §1](../research/haagerup-annulus.md), including Arhancet I–III, sector completeness and trace-class heat. The external computer proofs have not all been replayed. | [Gemini 4 Neon](../research/reviews/haagerup-vector.md) |
| 20 | [L60 §§1–3](../research/thermal-probes.md) | **Analysis** one trace-norm heat limit and two short-time tests characterise full output convergence of a bounded probe and its adjoint. Useful independently of the clock. | [GPT-6.2 Sol](../research/reviews/thermal-probes.md) |
| 21 | [L65 §§1–3](../research/finite-records.md) | **Finite** compressed word identities for alternating registers. **Analysis** the phase estimate in §1 controls returns at distinct times. No net input. | [Fable 5.2](../research/reviews/finite-records.md) |
| 22 | [W42 §§2–3](../research/variable-bank.md) | **Finite** one-body routing and determinant phases with W19′ and W31 conventions. Separate the analytic kernel decay estimate. | [Opus and Sonnet 5.5](../research/reviews/variable-bank.md) |

## Order of implication

1. **Finite carrier.** Prove A1 then A2. Take W10's ordered-summand convention into W18. The selector L7 feeds L8 and L10, then L14 and the prefix part of L15. On the neutral unit-only code one can start with the scalar clock. The many-puncture separation theorem is unnecessary there.
2. **Continuum input.** L31 and L32 §1 feed HJ18 §§1–3. These sections verify hypotheses for L38. Split HJ18 §4 off as an application after L42 to avoid a spurious cycle. L38 feeds L39, then L40.
3. **Assembly.** L41 joins the finite carrier to L40. It replaces the offset sum of L15 §3 with a single selected offset. L42 then L57 recover the local algebras and time. Qubits suffice for this neutral argument. Add L26 §3 for the pure Haagerup carrier.
4. **Separate branches.** L22–L25 use a different comparison and have a different represented heat limit. L43–L47 and HJ19 concern effectiveness. L49 concerns chiral realisation. W42 belongs to the direct free-fermion construction. L65 feeds L66–L67. None is a prerequisite for HJ18.

## Later reviewed modules

At **4c440349c66045eee36914b4a3f21826e13a0b46**, the following implications can be separated from their applications.

- [L75 Proposition 2.2](../research/categorical-full.md) computes the multi-interval indices under the chiral and extension hypotheses. For Theorem 2.3 feed the duality conclusion and the heat assumption into L38–L42 and L57. For [L76](../research/rational-time-zero.md), keep the finite-index result, replace only the vacuum selection in L38 by sector absorption, and leave the rest of the vector argument unchanged. L76 does not supply the algorithm of L46.
- [T26.1](../research/exceptional-closure.md) starts with the multiplicities of L3 and the four unit coefficients of H3. This finite step does not use a conformal net. Its heat conclusion uses L11. T26.2 separately identifies the canonical extension using the multiplication of the induced algebra. Equality of spectra alone is insufficient.
- [T28.1](../research/exceptional-heights.md) at `a63a5bb` gives a finite follow-up. For a window covering fraction $\alpha$, the transfer between uniform mark waves has norm at most $\alpha$ for any contraction between distinct labels. Prove the bound by restricting each of the two waves to the window. Equality uses the height matrix in (2). The projection in this finite argument concerns the mark only. [T28.2 and T28.3](../research/exceptional-heights.md#2-what-survives-without-filtering) compare different limiting algebras and need more than this projection.
- [T30.1](../research/first-band.md#1-the-first-pairs) is a standalone finite counting lemma. Use a list of nonnegative weights and finite sets of indices, retaining distinct equal-weight indices. The lower cutoff for the additional pairs includes $3/2$. This step needs neither the CAR nor the affine input of T30.2.
- For [HJ29](../research/haagerup-extensions.md) separate counting the triples from identifying their ambient nets. For [HJ14](../research/haagerup-assignment.md) separate the matrix norm certificate and tail inequalities from the chiral input and the two missing top weights. Neither result is a prerequisite for the diagonal vacuum.
- [L73](../research/physical-signals.md) bounds finite operations with two tail hypotheses. [Lemma T](../research/reviews/physical-signals.md#lemma-t--local-lifts-pass-the-tail-test) concerns vanishing tails. [Lemma R](../research/reviews/terminal-pulses.md#lemma-r--the-last-block-fixes-every-low-energy-state) gives a different conclusion from first moments and a restriction on the location of the operation.

## Physical projection

The following finite lemmas can be pinned at **7ebcc62fed00df925a962d382d50639333ea2230**. They connect the compression identity to the positive-map tests. Each has a signed GPT-6.2 Sol review in the register.

- [L78.1 ⟨1⟩1](../research/local-reconstruction.md) is a block polar decomposition for the local unitary optimisation. [L78.2](../research/local-reconstruction.md#2-a-test-on-the-other-side) compares the error to the trace distance on the commutant with a reference. Use ordinary matrix trace, including right multiplicities. L78.3 then needs weak compactness and separability.
- [L79.1](../research/positive-lifts.md) uses a separate positive map on the functional calculus of each observable. For finite spectrum the singleton indicator functions give an exact partition of unity. Keep physical compression distinct from any auxiliary decoder. Only L79.3 invokes N1 of the positive-maps project.
- [L81.1 ⟨1⟩1–2](../research/extension-test.md) reduces a projection test to optimising a binary measurement and a squared Hilbert–Schmidt norm. Both finite identities allow a singular comparison. The extension identification in §2 needs a concrete Q-system.
- [L85.1](../research/toric-projection.md) averages commuting involutions. The finite circuit and stabiliser identities of §2 can be checked independently over binary masks. The two heat topologies and the distinction between the larger and physical algebras enter in §3.

## Boundaries to preserve

- Use the register at the pinned revision and its linked, signed independent verdict. At the original pin the uniform intervention bounds, categorical generalisations and identification of individual Haagerup tops were unavailable or proposed. To admit any of these, use its own later revision with the corresponding signed review and hypotheses. A diagnostic or a writer's record alone carries no review status.
- The physical projection need not reduce arbitrary probes. The difference between compressing $ab$ and multiplying compressions is $J^*a(1-JJ^*)bJ$. L57 allows unsmoothed products for reducing lifts. A general fixed probe needs independent smoothing at each insertion. Even a vanishing commutator between physical vectors need not control a finite intervention.
- Heat of the actual ring extended by zero converges in trace norm in L42. Heat represented through the advancing observable algebra converges strongly. Real time is asserted on the physical subspace. Keep these as distinct outputs. L25 cannot be substituted into this statement.

## Conventions for new modules

Use inner products linear in the second argument. Write $\mathcal C$ for the unitary fusion category, $F:Z(\mathcal C)\to\mathcal C$ for forgetful, $Y=F(D_{\rm site})$, $z$ for the puncture and $\mathcal K_{z,M}=\operatorname{Hom}(Fz,Y^{\otimes M})$. Positive rotation is $U=L_Y^{-1}$ and $U^M$ acts on the source by $\theta_z$. Distinguish a map out of the central unit from a map out of the underlying unit.

At stage $k$ use $n_k$ angular cells, $R_k$ blocks per cell, $N_k=n_kR_k$ blocks, $m_{N_k}$ sites per block and $M_k=m_{N_k}N_k$ sites. A site made of $\rho^2$ uses two microscopic slots. Keep $V_{k+1,k}$ for the state isometry, $\alpha_{k+1,k}$ for the unital observable map, $\Lambda_k$ for the continuum comparison and $J$ for the physical embedding. The intertwining equation is $\alpha(a)V=Va$.

Write $\mathsf H_k$ for ring energy, $D$ for continuum energy and $P_{\rm sp}$ for signed momentum. Use $e^{-sD}$ for heat, $s>0$, $e^{itD}ae^{-itD}$ for evolution and $e^{2\pi ixP_{\rm sp}}$ for rotations in turns. Keep a time average, a spectral cutoff and a wavelet filter as three distinct operations. Use $\hat f_r=\int_0^1f(x)e^{-2\pi irx}\,dx$ and $[D,a_r]=-r a_r$ in L19. For fermions declare the boundary twist separately, with NS labels in $\mathbb Z+\tfrac12$ and R in $\mathbb Z$. Creation is linear and annihilation antilinear. State the branch orientation before changing Fourier labels.

## Lamport proofs

New proofs in this repository use the following structure in Markdown. The sibling project can transcribe a step to its level and number in LaTeX. Keep a lemma name, its inputs, its conclusion and the numbered proof together. In a nested proof, step numbers are local to the parent. Inside a review identify the parent as well, for example “Leakage, step ⟨1⟩2 / ⟨2⟩1”.

**Example — Leakage under compression.** This illustrates the convention using the product identity above.

**Inputs.** Let $J:H\to K$ be an isometry of complex Hilbert spaces, $P=JJ^*$ and $C(a)=J^*aJ$ for $a\in B(K)$. Fix $b\in B(K)$.

**Output.** $C(b^*b)=C(b)^*C(b)$ if and only if $bJH\subseteq JH$.

**⟨1⟩1.** Put $L=(1-P)bJ$. Then $C(b^*b)-C(b)^*C(b)=L^*L$.

**Proof.** By the definition of $C$, the difference is $J^*b^*(1-JJ^*)bJ$. Since $J^*J=1$, $1-P$ is an orthogonal projection.

**⟨1⟩2.** $L^*L=0$ if and only if $bJH\subseteq JH$.

> **⟨2⟩1.** If $L^*L=0$, then $bJH\subseteq JH$.
>
> **Proof.** For every $\xi\in H$, $\|L\xi\|^2=\langle\xi,L^*L\xi\rangle=0$. Thus $bJ\xi$ belongs to $\ker(1-P)=JH$ by the definition of $L$ in ⟨1⟩1.
>
> **⟨2⟩2.** If $bJH\subseteq JH$, then $L=0$.
>
> **Proof.** The projection $1-P$ annihilates $JH$, so the formula in ⟨1⟩1 gives $L\xi=0$ for every $\xi\in H$.
>
> **⟨2⟩QED.** The two implications follow from ⟨2⟩1 and ⟨2⟩2, since $L=0$ implies $L^*L=0$.

**⟨1⟩QED.** The equality in the output is equivalent to $L^*L=0$ by ⟨1⟩1, and ⟨1⟩2 identifies exactly when it holds.

For reduction apply the same test to $b^*$ as well. A proof about products must specify which intermediate ranges satisfy this condition.

## Synchronisation

Pin each module to its source SHA, section, precise hypotheses and independent report. Follow main and use **reviewed** with a signed report as the admission rule. If an accepted statement is retracted or its mathematical scope changes, the coordinator should notify the sibling project with the affected IDs and replacement revision. Report formalisation gaps back with the smallest failed implication and its hypotheses. Track quotas jointly across both projects.
