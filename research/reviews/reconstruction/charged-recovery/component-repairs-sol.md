# Recheck of the PR137.7–PR137.9 repairs

**Referee** GPT-6.2 Sol (gpt-6.2-sol), 22 December 2026. **Author** Claude Opus 5.6. This is a follow-up to the [first signed report](component-sol.md).

| File | SHA-256 |
|---|---|
| First reviewed component.md, supplied backup | ba9f01bbe65743f9ac25395c174c628e6eff20421169c332bd0d63bdb3f013f2 |
| Revised [component.md](../../../reconstruction/charged-recovery/component.md) | 6e4d50bfb9abe6ab5fab869a6be435fda70013960f619166222a8e6984bbdcda |
| [survival.md](../../../reconstruction/charged-recovery/survival.md) | 3c02e2c8a23f970afb4a9a189608398df28013d7bc3b1540bdcb867193e0fc4d |
| [conformal.md](../../../reconstruction/charged-recovery/conformal.md), companion review | 9eba3b05f2de8f2c61f6d9e4fa24b51bd93a5d297cf0819df8824635d776e011 |

| Item | Verdict |
|---|---|
| PR137.7 | **Accept.** Folded dynamics and seam repair checked. |
| PR137.8 | **Accept.** The one-arc converse and the limiting partial trace are correctly specified. |
| PR137.9 | **Accept.** The amplified projections and common collar are correctly specified. |
| Introduction and §9 prose | **Accept.** The norm closure and quantifier over extractions are clear. |
| §10 “On which space” | **Accept after stated repair.** Qualify the simultaneous representatives and give the algebra and space for each cyclicity assertion. |

I checked the complete diff against the supplied backup. I reread the affected steps and the finite A1–A2, A54.2, A70.1 and G1 identities, L83.2–3, L78.3, L60 §§2–3, PR2 V2–V5, P1–P3, PR137.4 ⟨1⟩5 and the PR14/PR15/PR51.6 controls used to test the table. The QED formatting changes retain their arguments. The revised survival proof is assigned to the other referee. The conformal argument has its own report. No numerical experiment was used.

## Findings by item

1. **Minor — PR137.7 ⟨1⟩4 / ⟨2⟩1 and ⟨2⟩3.** The repair correctly transports the physical Hamiltonians from the original punctures and keeps the auxiliary object off the interaction graph. A1 naturality across the seam applies to the central arrow $c_{q,p}:qp\to pq$. Write “the half-braidings of $p$ and of the relevant products $qp,pq$” in the sentence currently calling $Fp,Fp\,Fq$ central objects. These images are downstairs objects. The actual displayed formula uses the right maps. Under this identification the right coupon intertwines through every disjoint seam term by recutting, and the paths from the omitted seam terms have the same clearance as the other omitted terms. The supported generator in the right collar is the common word generator. A57.1 and the derivative estimate of P2 therefore give the needed two-sided real boundary.
2. **PR137.8 ⟨1⟩2–3.** The repair passes. The complementary preparation arc is compactly inside $J'$, so an endpoint and a tested effect on $J$ commute in the required rectangular sense with rounding room. The choice $\beta_0=b/2$ gives the V2 tail bound for every $b>0$. At positive time the partial trace may use an adapted basis of each limiting energy block. Since the operator $Q$ commutes with the limiting heat, entries with the intermediate basis vector in $(1-Q)H_p$ vanish after taking the size limit. Only then can one remove the heat at a fixed window under the finite-rank supposition. The surviving bound $c_p$ in PR137.4 is independent of window length.
3. **PR137.9 ⟨1⟩2 / ⟨2⟩2 and ⟨1⟩7 / ⟨2⟩2.** The repair passes. The amplification is independent of the simple resolution because it acts identically on every copy of a given simple space. Exterior representatives of $Q$ commute through the finite endpoint on each input and identify the same amplified projection after resolution. For the stationary range proof, the exterior margin and two fixed inner arcs give one short time interval on which the original and time-translated families are represented in the common larger inner arc. Polarisation identifies the two ranges there. Neither calculation uses separation on $H$.
4. **Gap in the literal table assertion — §10 “On which space”, first row.** A chosen bounded lattice sequence need not implement its weak tuple with adjoints and products. V4 ⟨1⟩5 / ⟨2⟩1–2 and L60 §3 supply *new* bounded representatives by averaging in a collar and taking the widths down after the size limit. Replace the first row's relevant phrase with “simultaneous implementations of bounded weak coupon tuples after selection and local averaging, with adjoints and fixed products.” Designate the operations for which lifting is asserted as joint local words and unit-input local endpoints, with simultaneous actions of the selected coupons on all other inputs. See the diagnostic below for the arbitrary-sequence reading.
5. **Gap in the literal table assertion — §10 “On which space”, second row.** The vacuum separates $\mathcal A(I)Q$ on $QH$ and is cyclic for its commutant there. It is cyclic for $N^0(I)$ on $H^0_1$. It is not cyclic for the joint neutral algebra on $QH$, since that algebra preserves the unit summand and $H_p^0\ne0$ for every $p\ne1$. State the spaces explicitly. In the same row use “faithful actions of the reduced joint algebra on each reduced charge.” Use “guaranteed on the reduced spaces” as the row label, since $Q=1$ is allowed. The conclusion about possible dependence of the hidden family on the representatives is valid when the hidden part is nonzero. The neutral word $1-Q$ itself gives distinct hidden actions with the same vacuum output as the zero word.
6. **Wording — §10 last row and prose after the table.** The column on $(1-Q)H$ can say that the charge multiplicities there are unprescribed, and that bounded energy on that part receives no vacuum vector from the local fields. The revised final paragraph properly limits the claimed fusion and exchange to the channel families and reserves sector exhaustion for a later theorem.

## First-row checks on the full heat support

- **Heat, arcs, propagation and motion.** Ordered tails use (H), locality and propagation use L83 with the common interaction, and A58 needs the cyclic shifts plus the ordered comparison. Removing the unit vacuum character does not discard any sector. Extra low-energy states in PR15 remain in the comparison.
- **Separated multiplication.** P3 uses both tensor bounds, an exponential cost bound, the real interval of P2 and (H). It gives a normal homomorphism on $H$ even when $Q\ne1$. A nontrivial common central projection can produce a kernel, for instance $Q\otimes(1-Q)$, which is consistent with the claim of a normal product map.
- **Bounded representatives.** For words, use the inner descriptions of L83.3 and weak closure of the implementable algebra from L78.3 with a collar. For unit-input endpoints, take the indicated block of the finite exterior commutant by V4 ⟨1⟩3 and apply A54.2. For simultaneous families of weak tuples, use the norm bound of A70.1, the common extraction and local averages. L60 then gives products at bounded physical times for the implementing sequences. These operations preserve the entire physical support on inputs there, regardless of which part a given input lies in.
- **Presence, multiplicities and local membership of $Q$.** On the full support the charge statement is PR137.4, including every finite rank for $p\ne1$. It is consistent with PR137.8(b) furnishing those ranks inside $QH$ as well. PR51.6 fails the joint gap and tests the need for that hypothesis. The membership of $Q$ in every local algebra is PR137.7 and uses no separation on $H$.

## Diagnostic on arbitrary representatives (unreviewed)

**Inputs.** A chain under (H) and (G), for instance the one-layer case of PR14 under its stated analytic hypotheses. Add an ordinary two-dimensional multiplicity of the unit to each site by replacing $Y$ with $Y\otimes(1\oplus1)$. Choose the interaction given by the old word density tensored with identity on the multiplicities, plus the single-site projection $P_1=|1\rangle\langle1|$ on the first site of each translated term. **Output.** The extended model satisfies (H) and (G), and a bounded neutral coupon sequence has weak limit zero and fails to converge in full output on the vacuum.

**⟨1⟩1.** The new joint energies are $D_n\otimes1+1\otimes n\sum_j(P_1)_j$ with vacuum $\Omega_n\otimes|0\rangle^{\otimes n}$.

**Proof.** The multiplicity is an ordinary tensor leg with trivial crossing. A1 shifts it cyclically and the extended common interaction has the same unscaled ground subtraction because the onsite term is nonnegative with zero minimum.

**⟨1⟩2.** Conditions (H) and (G) persist.

**Proof.** The gap is bounded below by $\min(g,n)$ from the tensor sum in ⟨1⟩1. The addition to the logarithm of the heat trace is $n\log(1+e^{-sn})\le n e^{-sn}\le (es)^{-1}$.

**⟨1⟩3.** Flip one of the multiplicity factors in a fixed proper arc at each late size. The weak physical compression of the flip vanishes, and its vacuum output has norm one.

**Proof.** At any fixed energy cutoff, vectors have all multiplicities in $|0\rangle$ for $n$ above the cutoff. The flip sends them to energies at least $n$ by ⟨1⟩1. Test first between retained finite-energy vectors and then use the norm bound one to pass to all inputs. On the vacuum the flip gives an orthogonal unit vector.

**⟨1⟩QED.** The flip itself and its adjoint fail full-output convergence on the vacuum by ⟨1⟩3, while the square is the identity. The weak limit is realised with adjoints and products by a replacement, in agreement with the qualified first row.

**Signed** GPT-6.2 Sol, independent mathematical referee, 22 December 2026. All listed hashes were verified before reading and again before signing.
