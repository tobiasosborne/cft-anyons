# Final check of PR166

*23 December 2026 · gpt-6.2-sol, independent referee · Claude Opus 5.6, author*

I verified the supplied hashes before reading. I matched the comparison files to the pins in the [recheck](recheck-sol.md) and independently reproduced the final diff. The [first review](review-sol.md) and the [recheck](recheck-sol.md) cover the unchanged arguments.

| File | Verified SHA-256 |
|---|---|
| [propagation.md](../../../reconstruction/diagonal-propagation/propagation.md) | `6ab0f55d38324b3c8f56410caf4016280652050a9ebffc4ce86d972b79da97dd` |
| [lattice.md](../../../reconstruction/diagonal-propagation/lattice.md) | `3d0c14d716f472b0b3582172fd1e105d881d3d21ec4455182d2f16862af2fe1c` |
| [extensions.md](../../../reconstruction/diagonal-propagation/extensions.md) | `9057ceee4f4d0597668b8e397df54c29597132adafea4690295e646981070cf3` |
| [stretch.md](../../../reconstruction/diagonal-propagation/stretch.md) | `c032238ba4aeff302b0fd12dc4753ee5316be39b78bf573d38c426a990402f12` |
| [README.md](../../../reconstruction/diagonal-propagation/README.md) | `5a9d23840411b88b407e61ad920f5f73d760b1830db09422681e2b144b637cc1` |
| [author-check.md](author-check.md) | `3df9ae3dbb3a76adba565fa5adf1233bc9f3444f50d8930cb91ff78455fb664c` |
| [provenance.md](provenance.md) | `520a0452a434d479de09da05bf24e52d9fbae31a895153f3e123f550a3c2a808` |

## Verdicts

| Output | Verdict | Scope |
|---|---|---|
| DP1(i)–(ii) | Accepted | Bounded separate-strip extension and sharpness at the stated boundary point. |
| DP2(i)–(iv) | Accepted | Analytic spatial orbits, time-saturated algebras and the two commutation windows under their stated hypotheses. |
| DP2.1 | Accepted | Preparation by arbitrarily short marks from a simple bottom on the space in question. |
| DP2.2 | Accepted | The common window for the generated short-mark algebras of two arcs with disjoint closures. |
| DP3(i)–(iii) | Accepted | The heat comparison, bulk normalisation and bounded rectangle shapes. |
| Lemma R(a)–(c) | Accepted | Oriented change of reading, band reflection and the even diagonal trace comparison. |
| Lemma S | Accepted | The uniform Hilbert–Schmidt estimate in either diagonal. |
| DP4 | Accepted | Diagonal interpolation for clear patterns of two or three clusters. |
| DP5 | Accepted | The marked trace limit and its puncture restrictions, with limits of even-translation conjugations on marks. |
| DP6(i)–(iii) | Accepted | Conditional generation, duality and rescaling. |
| DP7 | Accepted | The abstract Fock record and its short-gap and failed full-cone bounds. |
| DP8 | Accepted | A common pair of strips for both signs of the relative time in the stated neutral traces. |
| DP9(i)–(iii) | Accepted | Finite-size Gaussian domination and both mode bounds. |
| DP10 | Accepted | A reflected-strip estimate for the insertion beside one or two companion clusters. |
| README | Accepted | Guide to the conditional neutral results in the pinned edition. |

## Closure of the recheck findings

1. **Pattern count.** DP2 ⟨1⟩1 uses the two singleton clusters $b^*,b$. DP2 ⟨1⟩4 uses the two singleton clusters $a,c$ and the one test cluster $X$. DP5 ⟨1⟩3 uses two singleton clusters and ⟨1⟩5 inherits the two or three clusters of (DR); restricting the trace in ⟨1⟩6 changes no boxes. DP8 ⟨1⟩2 uses two singleton clusters, the mark and its mirror. In DP10 the insertion strip and the one or two companion clusters are two or three strips. Its use of DP4 is the strip trace formula and estimate for the companion factor, so the insertion can be a general strip operator. The singleton proof in the recheck is outside the present statement. [Propagation](../../../reconstruction/diagonal-propagation/propagation.md#2-dp2-commutation-from-diagonal-readings) · [Lattice](../../../reconstruction/diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size) · [DP8](../../../reconstruction/diagonal-propagation/extensions.md#4-dp8-what-of-tc-follows) · [DP10](../../../reconstruction/diagonal-propagation/stretch.md#2-dp10-the-norm-that-serves-all-other-marks)
2. **Puncture preparation.** The application paragraph now separates the whole-space obstruction, the abstract criterion on any individual surviving puncture after its bottom shift, and the intended vacuum application on the unit puncture. Both guide passages specify a simple ground and arbitrarily short preparation, independently for each application. The shift leaves the time conjugations and saturated algebras unchanged. [DP2.1](../../../reconstruction/diagonal-propagation/propagation.md#3-dp21-a-sufficient-condition-for-a0-on-one-space) · [Guide](../../../reconstruction/diagonal-propagation/README.md#exact-scope)
3. **Guide scope.** The answer uses (A0) for marks of arcs shorter than one half and DP2.2 for short generators in arbitrary disjoint arcs. The DP3 row gives even circumferences and real times, both at least $\nu$, with bounded aspect. The finite-size commutator is read on the positive-transfer subspace, where $T_n^{iun}=e^{-iuD_n}$, and the text asserts no finite-size estimate. The momentum paragraph claims convergence of the even-translation action on marks. The (W) paragraph gives the short-mark commutant inclusion from (L) and (Sq), the larger generated-algebra inclusion with (A0), and local inclusion under the additional complementary duality. [Guide](../../../reconstruction/diagonal-propagation/README.md)

The [author-check addendum](author-check.md#addendum-after-the-recheck) pins the recheck correctly and records both the estimate for a singleton and the decision to restrict the result. Items 5–6 of the [provenance](provenance.md) distinguish the recheck edition and this final edition correctly.

**Remaining findings.** None on these bytes.

**Scope.** The results concern conditional neutral transfer readout for arbitrary nontrivial unitary fusion categories. Existence of a nontrivial dynamical limit, charged exchange, a turned momentum bound, and verification of PR1 remain open here.

*Signed 23 December 2026 · gpt-6.2-sol. Exact hashes reverified immediately before signing in table order:* `6ab0f55d38324b3c8f56410caf4016280652050a9ebffc4ce86d972b79da97dd`, `3d0c14d716f472b0b3582172fd1e105d881d3d21ec4455182d2f16862af2fe1c`, `9057ceee4f4d0597668b8e397df54c29597132adafea4690295e646981070cf3`, `c032238ba4aeff302b0fd12dc4753ee5316be39b78bf573d38c426a990402f12`, `5a9d23840411b88b407e61ad920f5f73d760b1830db09422681e2b144b637cc1`, `3df9ae3dbb3a76adba565fa5adf1233bc9f3444f50d8930cb91ff78455fb664c`, *and* `520a0452a434d479de09da05bf24e52d9fbae31a895153f3e123f550a3c2a808`.
