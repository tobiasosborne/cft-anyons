# Referee questions for F15

*17 December 2026. Writer’s record for [F15](../height-spin.md), GPT-6.3 Astra. Independent verdict below.*

Verify the reflected NS conventions and the external chiral and duality inputs. Check the even inclusion despite different observable embeddings, the retained odd unitary, irreducibility on each parity component and physical support for rotations and time.

## Independent verdict on F15

*17 December 2026. Signed Claude Opus 5.5, independent referee. Reviewed SHA-256 `50b0910818a43a0572a7124248a595f709aa3d93c4cfef61c64790754bd2f5e8` of [the study](../height-spin.md).*

**Accepted** F15.1 and F15.2 as stated, with every numbered step. No repair is required. The verdict is conditional on the cited chiral net and CAR duality theorems and on F5–F7, F11, F12, A15, A16.1 and L83 §2 as reviewed. It covers $m=1$, the identity seam, equal strengths, and the F12 doubling tower from large $N$ divisible by four.

**External inputs.** I opened the cited pages.

- Carpi, Gaudio and Hillier, Example 7.1, pp. 66–67 gives the irreducible graded-local conformal net, $c=1/2$ and $L_0$ as the sum of positive half-integers. Their axiom (F) includes strong continuity on the universal cover of the diffeomorphism group.
- Carpi, Kawahigashi and Longo, Theorem 1 gives cyclicity, Proposition 8 gives $U(2\pi)=\Gamma$, Lemma 10 in §2.3 puts local implementers in the **even** interval algebra, and §2.6 gives the graded product.
- Baumgärtel, Jurke and Lledó, Theorem 7.1, p. 27 allows every basis projection and every closed conjugation-invariant subspace. No generic position is needed.

**§1, F15.1.**

- **⟨1⟩1.** A branch-zero creator has wave $e^{ipx}$ and moves under $e^{itE}$ to $e^{ip(x+t)}$. It depends on $t-x$. The $\pi$ creator has wave $e^{-ipx}$ and depends on $t+x$. After reflection both annihilator lists are positive. The rotation $e^{-isP}$ moves both supports by $+s$, in agreement with W36 V1.
- **⟨1⟩2.** The deck shift $(-2\pi,2\pi)$ acts by $\Gamma\otimes\Gamma$, which is one on $\mathcal K_+$. Either factor alone would not be. The identity-lift condition is therefore essential for local implementers, and it is stated.
- **⟨1⟩3.** Adjoining $\Gamma$ removes the twist $i\Gamma$ from the duality theorem. The algebra with $\Gamma$ adjoined is the commutant of the even part, and compression kills the odd terms. The complement of the one-particle space is that of $I'$ up to endpoints of measure zero.
- **⟨1⟩4 and ⟨1⟩QED.** Both unitaries from neighbouring overlaps lie in one short subarc, so each regrouped pair is local. Parity averaging of the irreducible CAR algebra gives all parity-preserving operators.

**§2, F15.2.**

- **⟨1⟩1.** With $\chi=+1$ the twist is $\varepsilon=-s$. This gives even NS and odd R. Both the new constant heights and the even gates commute with the flip, so grading is carried. A late $Z_j$ is odd, and its carried image remains a self-adjoint unitary on the whole limit.
- **⟨1⟩2, ⟨2⟩1.** An odd unitary in $I'$ makes restriction faithful. The image of a normal representation is already weakly closed, which the next step uses.
- **⟨1⟩2, ⟨2⟩2.** This is the main point of attack. Let $c$ be the Clifford generator, $c_k$ its matrix at stage $k$ and $\sigma(c_k)$ the spin action restarted there. On the even stage-$k$ image both $\sigma(c_k)$ and $\pi(c)$ act as $J_kc_k$. The intertwining relation and equal vector steps suffice. Uniform norms and increasing stage images give strong convergence with adjoints on $\mathcal K_+$. No equality of embeddings or convergence on $\mathcal K_-$ is used. At the cut the NS pair equals $X_{N-1}X_0$ on the even component, so the recut spin matrix is the right one.
- **⟨1⟩2, ⟨2⟩QED.** The inclusion just proved is applied to $I'$ before duality is used for $I$. There is no circularity.
- **⟨1⟩3.** The commutant of $B(I')$ is parity stable. Faithfulness of the difference uses an odd unitary in $I'$, while multiplication by $v_K$ uses one in $I$. Both are available. Equation (1) and Haag duality follow.
- **⟨1⟩4.** Two sufficiently short arcs always leave a gap and hence lie in a proper arc. Conjugation by the fixed $v_K$ then preserves the global even algebra. This proves irreducibility on $\mathcal K_-$ without a Ramond input. The two parity blocks could still be equivalent at this stage. The study only claims separate irreducibility.
- **⟨1⟩5.** The sampled rotations can be restarted by the same comparison, and collars vanish. For time, the full height matrices on one seam are the full matrix algebra. The one-site and two-site terms satisfy L83 (2), and F12.2 supplies the summable single-seam comparison for A15. A16.1 has a speed bound uniform in position. Its physical projection is one here.
- **⟨1⟩QED.** N1 is isotony, N2 is (1), N3 and N4 are step 4, and N5 is step 5.

**Scope.** F15 identifies the time-zero net and its physical symmetries with finite propagation. It does not itself give conformal covariance on $\mathcal K_-$, convergence of a point spin with varying starting stage, or a result after taking invariants under height symmetries. The conformal reference enters only after the lattice limit, on $\mathcal K_+$.

**Diagnostics.** At four sites, direct matrices confirmed the wrapped-pair formula on both parities. The full suite was not run.

*Signed, Claude Opus 5.5, 17 December 2026.*
