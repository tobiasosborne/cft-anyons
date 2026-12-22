# Independent referee report on PR150.11–12

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the word and height operations](../../../reconstruction/branching-return/operations.md), all of §§1–2, at SHA-256
`60d2e58195ee145dd410ef6af3c10e268efea1c74e2b5d3274ebbf6c944adf53`. The verdicts apply to those bytes only.

## Verdict by output

| Output | Verdict | Actual assumptions |
|---|---|---|
| PR150.11, three nets from one set of marks, with strong-star representatives on the whole sequence $4\mid n$ | **Accepted.** | PR150.1–6, PR150.8 ⟨1⟩3 and ⟨1⟩5, PR150.9 ⟨1⟩1–4, L3 items 1–3. Arcs shorter than one turn (finding 1). |
| PR150.11, cyclic and separating vacuum, faithful restriction of the joint words | **Accepted.** | The same |
| PR150.12, two stresses of charge $D=2\lvert G\rvert$ on every seam, with the actual time and momentum | **Accepted.** All scalars were rederived, including ties. | PR150.1–2, (9), (20), CAR |
| PR150.12, compactly supported flows lie in the joint word algebras | **Accepted.** | PR150.11, R10, R11 |
| PR150.12, Haag dual conformal nets on the cylinder for the three rows | **Accepted.** | R31.2 and W36 §1 N1–N5 and V1–V3, all verified on the three spaces |

I found no counterexample, no circular step and no blocking gap. The findings ask for statements of scope and one citation. **None of this uses an extraction, the PR1 theorem or conditions (I)–(III).** The conclusions are unconditional for the listed group input, given the reviewed inputs. The PR150.8–10 review appeared during this work and [accepts](readout-opus.md) the bytes used here.

## Numbered steps

| Step | Verdict | Note |
|---|---|---|
| PR150.11 ⟨1⟩1 | **Pass** | For rows with $\lambda>0$ cite the proof of (20), see finding 2 |
| ⟨1⟩2 ⟨2⟩1, equation (24) | **Pass** | Norm, intertwining, multiplicity and convention recomputed |
| ⟨1⟩2 ⟨2⟩2, equation (25) | **Pass** | Also with a preceding word |
| ⟨1⟩2 ⟨2⟩QED | **Pass** | The projection onto invariants is exact at finite size |
| ⟨1⟩3 | **Pass** | Checked on paths and again algebraically |
| ⟨1⟩4, ⟨1⟩QED | **Pass** | Needs a complement with interior |
| PR150.12 ⟨1⟩1 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | Signs, central term and constant rederived |
| ⟨1⟩2 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | One multiplier for all blocks |
| ⟨1⟩3 ⟨2⟩1, ⟨2⟩2, ⟨2⟩3, QED | **Pass** | The scalar was rederived by Euler–Maclaurin |
| ⟨1⟩4 | **Pass** for the three vacuum nets | Its sentence on represented words belongs to PR150.13 (finding 3) |
| ⟨1⟩QED | **Pass** | |

## The questions put to this review

### One identification for all three spaces

**Yes, on the full sequence.** The flip coordinates give one isometry of the finite physical space into $\mathcal H$. The other two spaces are cut out by the grade projection and the simultaneous group average. Both act on the slots exactly as in the limit, because a group element carries the seam eigenspaces of $g$ to those of $kgk^{-1}$ with the same $\alpha$, and the paired references carry no phase. No further choice or subsequence is needed for the spin row, the word row or the height row.

The translation is exact as well. On a finite box the positive shift equals $e^{2\pi iP/n}$, since a particle contributes $e^{ik}$, a hole $e^{-ik}$ and the reference nothing.

### Are these the actual height operations?

**Yes.** I checked four points.

- **Space.** For an invariant vector $\sum_g a(g)\otimes v_g$ intertwines $a$ with $aY^{\otimes n}$. Its norm is right because $\sum_a d_a\chi_a(x)=\lvert G\rvert\delta_{x,1}$. In L3 the half-braiding gives $e_a(v_g\otimes w)=a(g)w\otimes v_g$, which is (24) with the cut label on the left. A puncture occurs only if its centraliser label is trivial, and then once. Both exterior parities are present, since parity is internal to $Y$ and is not a label of $\operatorname{Rep}G$.
- **Operations.** At the cut a mark sends $v_g$ to $Mv_g$ in grade $hg$. The average acts by $a(khk^{-1})$ on the height and by $X(k)MX(k)^*$ on the word. This is (25). A preceding word $W$ adds $W(khk^{-1})$, which is the same formula on $aW$. Both endpoint heights of the segment stay fixed.
- **Exhaustion at finite size.** For arbitrary $M\in\operatorname{End}(X)$ formula (25) gives **every** tuple in $\bigoplus_a\operatorname{End}_G(aX)$. The map $\sum_h h\otimes M_h\mapsto(\sum_ha(h)\otimes M_h)_a$ is injective by Fourier inversion, and invariants on both sides have dimension $\lvert G\rvert^{-1}\sum_k\lvert C_G(k)\rvert\,\lvert\chi_X(k)\rvert^2$. It agrees with formula (1) of PR7 C1 at the punctures $([h],1)$.
- **Products.** With $\overline X$ the group average, $\overline X\,\overline Y=\lvert G\rvert^{-1}\sum_m\overline{X\,(m\cdot Y)}$. The grades $h\,mh'm^{-1}$ run over several classes. The multiplicities of flux fusion are thus retained. The conjugate of a listed mark is a listed mark, so the averaged spans are star algebras.

**Limit of the statement.** PR150.11 *defines* the nets by the smooth marks. It shows that their elements come from spin, word and height matrices. The converse, that all bounded local limits lie in these algebras, is PR150.13.

### Locality and the cut

For separated marks the exchange (11) gives $\overline X\,\overline Y=\overline Y\,\overline X$ after the substitution $m\mapsto lhl^{-1}m$ in the double average over conjugations $l$ of $X$ and $m$ of $Y$. This holds on all of $\mathcal H$ and confirms the argument with disjoint path indices.

A full turn acts on grade $g$ as the simultaneous action of $g$. It is trivial on each of the three spaces and commutes with all joint words. Different real lifts therefore define the same generators in the three rows. For unaveraged charged products on $\mathcal H$ a full turn does act, and PR150.11 makes no contrary claim.

### Separation and faithfulness

Grade-$h$ products in one arc, applied to $\Omega$, are dense in the whole grade, including its odd physical sector. Averaging projects these vectors onto invariants. A joint word that kills $\Omega$ commutes with all grade-$h$ products of a separated arc, so it kills $\mathcal H$. The vacuum space reduces the joint word algebra, so its restriction is again a von Neumann algebra. No step needs $\Omega$ to be cyclic for the words on the charged spaces.

### Normalisation of the stress and the ties

Write $\ell=\varepsilon(r+\alpha)$.

- **Bracket.** The double commutator with a creator gives $(m-j)(\ell-(m+j)/2)$. The difference of the two sides commutes with all fields, is a scalar on each unrestricted seam and shifts energy unless $j=-m$.
- **Central term.** The raised pairs have squared weights $(l+\tfrac12-\varepsilon\alpha-\tfrac m2)^2$ for $0\le l<m$. Reversing the index gives the displayed sum, $(m^3-m)/12+m\alpha^2$. The constant $\alpha^2/2$ removes exactly the last term. At $\alpha=\tfrac12$ one of the two zero lines is filled, and the opposite mode still kills the reference.
- **Agreement with the row.** The constants of the two rays add to $\sum\alpha^2=\Delta_T/(2\pi)$. The rows module obtained $\Delta_T$ from the finite bulk sum with one common subtraction. The stress therefore needs **no charge-dependent scalar**.
- **Second route.** With the unit expectation subtracted, the smoothed bilinear leaves $\tfrac12\bigl(B_2(\delta)-B_2(\tfrac12)\bigr)h_0=\tfrac12\alpha^2h_0$ per line, where $B_2(\delta)=\delta^2-\delta+\tfrac16$. The endpoints $\delta=0,1$ are covered, since the summand vanishes at zero. The error is $O(\eta)$.
- **Time.** $L_0^++L_0^-=E/(2\pi)$ and $L_0^+-L_0^-=P$. Creators on both rays move by $+2\pi t$ in $\theta$. This is $+t$ in space for $\varepsilon=+$ and $-t$ for $\varepsilon=-$, as (20) requires.

### Local implementation and commutants

The matrix (27) has entries $h_m(\ell-\tfrac m2)j(\eta\ell)j(\eta(\ell-m))$. It is trace class, so its second quantisation is bounded before normal ordering. It is an integral of products $c^*(v)c(w)$ with tests in one branch near $\operatorname{supp}h$. The flavour sum is invariant under $G$ and under the seam. Each term is thus a joint local word. An arc through the cut is reached by rotation.

The domain step is complete. Finite flip vectors are a core. For $Z$ in the commutant, the bounded self-adjoint approximants give $\langle\overline L\xi,Z\zeta\rangle=\langle\xi,Z\overline L\zeta\rangle$ on the core. Hence $Z\zeta$ is in the domain of the adjoint, which is $\overline L$ by essential self-adjointness. The closed operator is affiliated with the joint word algebra on **all** of $\mathcal H$. Restriction to the three reducing spaces keeps this.

### The geometric theorems

| Hypothesis | Spin space $\mathcal H_1$, word vacuum $\mathcal H_1^G$, height space $\mathcal H^G$ |
|---|---|
| R10 (A), (V), (H), (B) and R11 | On the full physical sum, with central charge $D$ in every block. The same multiplier applies on all sectors. |
| One simple invariant vector, positive rays, finite multiplicities | PR150.2. The kernel of $E$ on $\mathcal H$ is $\mathbb C\Omega$. |
| Honest Möbius action | Modes $0,\pm1$ kill $\Omega$. Generators commute with grade and group, so the action restricts. |
| R31.2, isotone, local, inner continuous, standard vacuum | PR150.11 |
| R31.2 and W36 V3, local flows on both rays | Step ⟨1⟩3, with $\theta_\pm=t\pm x$ and support $-I$ on the minus ray |
| W36 N2, N3 | Outputs of R31.2 |
| W36 N5, V1, V2 | $R(s)=e^{isP}$ in radians. The full turn is one on each space, so $P$ has integer spectrum. |

R31.2 and W36 therefore apply to all three spaces with the **same** projective action. I found no use of the special decomposition in W36 outside its Remark 9, which the study excludes.

## Attempts to break the proof

1. **A height matrix that depends on the total exterior parity.** The string and the left plateau cancel in (21), so none occurs.
2. **Averages that fail to commute after a product of noncommuting fluxes.** The substitution above restores the order exactly.
3. **A hidden phase in the group action on the odd or tied seams.** The reference has $nD$ particles in conjugate pairs, so all phases cancel.
4. **A zero mode that spoils the bracket or the energy bound.** At most one line per eigenline has $\lvert\ell\rvert<\tfrac12$, and it has no singular coefficient.
5. **A stress that is local only up to a sector scalar.** The common unit subtraction fixes the scalar, as computed above.
6. **A full spatial turn that acts on the height net.** It is the identity on invariant vectors.

## Findings

None is blocking.

1. **Proper arcs.** State that a proper arc is shorter than one turn, so its complement has interior. Separation and faithfulness use a second open arc. A circle without one point is excluded.
2. **Rows with $\lambda>0$.** PR150.8 states (20) for its packets, which come from $\lambda=0$. PR150.11 also claims the rows (1) for all $\lambda$. The proof of PR150.8 ⟨1⟩5 uses only the spatial waves and covers them. Cite that proof.
3. **The forward reference in PR150.12 ⟨1⟩4.** The sentence on represented words cites PR150.13. No output of PR150.12 depends on it. PR150.13 in turn uses only the vacuum rows, the flows and the lift, so there is no circle.
4. **The represented inclusion.** "The same holds for the represented word inclusion" should not include cyclicity. On $\mathcal H^G$ the orbit of $\Omega$ under $\pi\mathcal A_{\rm all}(J)$ closes to $\mathcal H_1^G$. The vacuum is cyclic there only for $\mathcal B(J)$.
5. **Scope of W36.** The register row of W36 names a particular chain. Say that only its §1 hypotheses N1–N5 and V1–V3 are used, as in PR7 C3.
6. **What produces conformality.** The stresses are the bilinears of $D$ free complex fermions on each ray. The proof does not use that $G$ is nonabelian. It gives no mechanism for another category.
7. **Guide.** [README.md](../../../reconstruction/branching-return/README.md) appeared while this report was being written. At `aa654c4b…` its six study hashes agree with the files. I compared only these and its status rows, which still list PR150.11–14 as proposed.

## Imports and what was not checked

| Import | Use | Status here |
|---|---|---|
| [PR150.1–6](../../../reconstruction/branching-return/return.md), `a309daff…`, `22a14e3f…` | Slots, marks, phases, heat | Accepted in [rows-opus.md](rows-opus.md) and [return-opus.md](return-opus.md). Interfaces compared. |
| [PR150.8–9](../../../reconstruction/branching-return/readout.md), `f19dd3cc…` | (20), (21), cyclicity, commutation | The steps used here were followed again and are correct. Status from [readout-opus.md](readout-opus.md), `e486d1f2…`. |
| [L3 §2 items 1–3](../../../tube-paths.md), `1105c2a1…` | Closed height space | Specialised to $\operatorname{Rep}G$ and recomputed. The general proof was read, not re-refereed. |
| [PR7 C1](../../../reconstruction/height.md), `a04f25c6…` | Fixed endpoints | Compared with (25). C2–C3 were not used. |
| [R10](../../../chiral-energy.md), `cb75c73d…`, and [R11](../../../integration.md), `8ca93c35…` | Energy bounds and integration | Statements and proofs read, hypotheses verified |
| [R31.2](../../../modular-arcs.md), `0dd42b80…` | Duality, additivity, covariance | Statement and proof read with [its review](../../modular-arcs.md), hypotheses verified |
| [W36](../../../dimer-conformal.md), `3d254e49…` | Cylinder net | §§1–4 read, N1–N5 and V1–V3 verified |
| [W68 §1](../../../flux-covariance.md), `75609b24…` | Comparison of modes | Conventions agree. No step rests on it. |

Not checked: the external sources behind R11, R31 and W24, namely Toledano Laredo, Longo, Dereziński–Pillet and Kawahigashi–Longo. I relied on the earlier reviews for them. PR150.7 and the convergence of the lattice modes $E_{m,n}$ to these stresses were not reviewed, and the study does not claim the latter. No numerics and no test suite were run. No source file was edited and nothing was done in git.

## Scope to carry forward

**Established.** For $\operatorname{Rep}G$ with the supplied free row, the marks of the fixed record define a word net, a regular height net and an auxiliary spin net. They act in one set of coordinates on the full sequence, with the actual time. Each is a Haag dual conformal net on the cylinder with $c_+=c_-=2\lvert G\rvert$. One local stress in the joint word algebra serves every puncture.

**Not established here.** Completeness of the inner limits, covariance of charged fields, index and sector statements, and any interacting or non-group-theoretical case.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for PR150.11–12 at the study hash above. Any later change to that file needs a new check.
