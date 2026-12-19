# Independent review of the stress modes under the Ising cup refinement

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Independent review of [PR96](../../reconstruction/wavelet-stress.md), argument by Sol.*

**Verdict. Accept PR96.1–PR96.5 at the pin below, every numbered step included. No mathematical step needs repair.** The wording and citation repairs listed below should go in before publication. They change no proof.

**The direct answer.** Yes. The actual local cup circuit, and not only the exactly routed bank, transports the stress modes built from its own bonds. For each fixed product the error is $O(N^{-2})$ in the full output norm on a fixed energy band, and it is summable along the chain. This holds on the even NS unit ring and fails in operator norm on the whole coarse space.

| File | SHA-256 |
|---|---|
| PR96, reviewed | `4a3cc9ecde195e1098fcaace0362f51eb1be9bafacd99f2309aed2c6937face8` |
| [F3](../../ising-wavelet.md), input | `956b776cf805dd74c5287f8f50d6778516d2d1c5aba7ac131656c118beed7a7b` |
| [F4](../../ising-ring.md), input | `8b6f35dd0fb29891dc67fc19aa7662394511444a032afdaee990788e124c62e5` |
| [F5](../../ising-limit.md), input | `904c6365746ebd042f81d8ffa21f8dcac087a9f7b804d55401fa8793e71abe89` |
| [W43](../../variable-circuit.md), input | `abb138acbff6efb2a6471c17722edc9637009f493dcc4efe0d92f9ec69f81294` |
| [W34](../../dimer-stress.md), Lemma T | `570c1ef9f5a849ce776f2433f0163130c0900f8d0d2379bc9dd65e4fc640dc58` |
| [R10](../../chiral-energy.md), input | `cb75c73d6a231c890908c4748342451b91ec26ecce79ab1841f18364777c1306` |
| [R11](../../integration.md), input | `8ca93c351959c8bc5ac2e9202514215310812473c34147c91ebab133f48c285e` |

I took the reviewed results F3–F5, W43, R10 and R11 as inputs, checked that they say what PR96 uses, and do not sign them again. F4 and F5 were written by an earlier Opus 5.5 session and refereed by Astra. I reread the proof of Lemma T and it applies.

## The steps

**§1, PR96.1. Accept.**

- **⟨1⟩1.** Correct, seam included. The sign of $[H_n,\gamma(f)]$ and the reindexing give $2\sin(\theta_np)$. The vacuum is the full Fock ground state by the proof of F4.2 item 3.
- **⟨1⟩2.** Correct. $[h_x,h_{x+1}]=-\tfrac12\gamma_x\gamma_{x+2}$. The symbols are $\frac n{4\pi}\sin u$ and $\frac n{8\pi}\sin2u$, summed over ordered pairs. The current has zero vacuum value at every $k$, also at $k\in n\mathbb Z$.
- **⟨1⟩3.** Correct. The multiplier is $\frac n\pi\sin(\pi k/n)\cos u$, and it vanishes exactly where a scalar contraction can occur.
- **⟨1⟩QED.** Correct. Adjoints, the sum of the zero modes and the bound $Cn^2$ hold for every integer $m$.

**§2, PR96.2. Accept.**

- **⟨1⟩1.** Correct. There are at most $2q$ ordered terms that hit an occupied mode and at most $|m|$ ordered pair creations. The size condition keeps every output below $3n/16$.
- **⟨1⟩2.** Correct on both branches and for both chiralities. The own branch has $\frac n{8\pi}\sin z(1+\cos z)\to\frac12(r+m/2)$. The opposite branch has $\frac n{8\pi}\sin z'(1-\cos z')=O(n^{-2})$, including at $m=0$. The creators have the same order at every size, so no sign enters.
- **⟨1⟩3.** Correct. $B_nT_n=T_nb_n$ is an identity on $\mathcal D_R$, so the estimate covers the whole lattice output and not a compression of it.
- **⟨1⟩4.** Correct, and this is the step that answers the question. F5.4 bounds $V-c'\widetilde V$ on **all** of $\mathcal F_N^+$. The global bound $O(N^{2s})$ on the modes is therefore harmless once $A\ge2s+3$. The circuit can be fixed first. Its layers in W43 item 3 depend on $\ell=\lceil(\log N)^2\rceil$ and not on $A$, and only the threshold moves with $A$. The ratio bound makes the errors summable.
- **⟨1⟩QED.** Correct. The band $1_{[0,E]}(K_N)$ lies in $T_N\mathcal D_{\pi E/2}$, and $T_N$ is isometric there. The transfer to the direct limit uses F5.5 item 1 twice and loses nothing in the rate.

**§3, PR96.3. Accept.**

- **⟨1⟩1.** Correct. The two contractions add to $s-m/2$, the displayed identity holds, and the remainder commutes with every mode, so it is a scalar.
- **⟨1⟩2.** Correct. $\|L_{-m}\Omega\|^2=(m^3-m)/24$, so $c_0=c_\pi=\frac12$. The zero modes are the offset number operators of the two branches and sum to the $K$ of F5.5 with no constant.
- **⟨1⟩3.** Correct. The form bound, applied to $\eta=L_m\xi$ on one eigenspace, gives the linear bound. Orthogonality of the images sums it. R10 (A), (V), (H) and (B) hold with $H=K\ge0$, and $\mathcal D$ is a core.
- **⟨1⟩4.** Correct. Beyond $|m|=n/32$ the global bound is at most a multiple of $n^{-2}(1+|m|)^4$, and rapid decay sums both ranges. Only a **single** smearing is claimed, as the output says.
- **⟨1⟩QED.** Correct. Lemma T applies to self-adjoint $\Theta_n^\beta(f)$ and the contractions $T_n$. Replacing $t$ by $-t$ gives the adjoints. The samples are $f(-\theta_nx)$ and $f(\theta_nx)$, with the offsets in (1). Locality follows from $\pi(A_n)J_n=J_nA_n$, strong convergence of the range projections to $1$, and the shrinking collars of F5.6.

**§4, PR96.4. Accept.**

- **⟨1⟩1.** Correct. One unordered pair contributes, with the coefficient in (6). Its norm tends to $\frac12$, in agreement with $\|L_{-2}\Omega\|^2=\frac14$.
- **⟨1⟩2.** Correct. The pair is an exact eigenvector with energy $2(\sin\frac\pi n+\sin\frac{3\pi}n)<8\pi/n$, and its rescaled energy tends to $2$.
- **⟨1⟩3.** Correct. The entry is $a_n(p_N)$, the spectator and vacuum terms drop out, and the exact step carries both labels with one phase. The limit constant is positive because $\frac{\sin u}u(1+\cos u)$ decreases between $\pi/8$ and $\pi/4$.
- **⟨1⟩QED.** Correct. The circuit changes the entry by $O(N^{3-A})$, so (5) holds for the actual circuit.

**§5, PR96.5. Accept.**

- **⟨1⟩1.** Correct. $\lambda$ is the only even label of limit energy $1$, and every other excited label has finite energy at least $4/\pi$. The distance from $e_N(\lambda)$ to $\operatorname{spec}K_{2N}$ is $\pi^2/(8N^2)+O(N^{-4})$. It bounds $\|(K_{2N}U-UK_N)T_N\lambda\|$ below for **every** isometry $U$, so no better circuit can beat $N^{-2}$ with the original bond.
- **⟨1⟩2.** Correct. $\phi(u)=\sin u(1+\frac16\sin^2u)=u-\frac3{40}u^5+O(u^7)$. Positivity on $(0,\pi)$ keeps the vacuum and all labels. The term $h_x^{(3)}$ is $\frac12s_xs_{x+1}s_{x+2}$ in the bond signs $s_x=2P_x-1$, so it is a Hermitian word on four strands with the same translate through the seam.
- **⟨1⟩3.** Correct. The three coefficients in (8) follow from the product formula, $\kappa(u)=1-\frac38u^4+\cdots$ and $\kappa(\pi-u)=-\kappa(u)$. Both branches have error $O(n^{-4})$ at fixed radius and harmonic, and $A\ge2s+5$ suffices for the circuit.
- **⟨1⟩QED.** Correct. Both dispersions are at least $2E/\pi$, so the trace-norm comparison on one ring is $O_t(n^{-4})$. No rate is claimed in the tower, and none should be inferred.

**§6. Accept after the citation repair below.** The comparisons with W32, W34, PR1 and L94 are accurate.

## Repairs to make before publication

1. **§3 ⟨1⟩4, last sentence.** `\|Theta_n(f)\|` should read `\|\Theta_n^\beta(f)\|`.
2. **Output PR96.3.** Say "compactly supported in an open proper arc". This is what the proof treats and what F5.6 supplies.
3. **§2 ⟨1⟩4.** Name $c'$ as the unit phase of F5.4. It is used without introduction.
4. **Answer, last sentence.** Add "along doublings", as in PR96.4.
5. **§6, Osborne–Stottmeister.** "Their nonzero-$c$ operator theorem" omits a second one. [Theorem 4.16 and Corollary 4.17, pp. 52–53](https://arxiv.org/pdf/2107.13834v3#page=52), treat smeared modes and their unitaries in $\pi_\pm$. They use the wavelet map on the smearing functions and the momentum cutoff on the fermions. Their error estimates begin on p. 53. Cite both, since PR96.3 is the closest analogue. The other locations are right, as are Koo–Saleur (3.4)–(3.20) on pp. 15–17.

## Scope to keep visible

- **What is already solved.** PR96.1 uses the CAR and the ground state alone. PR96.2 uses the F5 labels, the known normalisation $n/4\pi$, exact routing and the F5.1 dispersion. The step to the circuit is an estimate on gates. The limiting algebra follows from the CAR with $K$ taken from F5. The gap estimate uses only the F4 vacuum, its simplicity and one commutator.
- **The gap bound is an upper bound.** It follows from the stress vector and not from the wavelet. The matching lower bound comes from F5.1 and not from PR96. The constant is not sharp, since offset $\frac12$ on each branch gives energy $4\sin(\pi/n)<4\pi/n$.
- **Fixed bands only.** The constants in (4) depend on the band and the product. By (5) they cannot be uniform over all energies, because the witness has energy of order $N$. The growth rate between $N$ and $N^2$ is not determined.
- **Unit puncture only.** Nothing here covers the periodic Majorana ring, its zero modes or the other Ising punctures. F7 transports those states, but the stress calculation would have to be redone there.
- **(8) is a proxy and not the current of (7).** PR96 says "separate representative", and that qualification is needed. With $v=\pi k/n$ the commutator $[\widehat K_n,\widehat E_{k,n}]$ has symbol $\frac n\pi\sin v\cdot\frac n{4\pi}\phi(u)\big(\kappa(u)+\frac16\sin^2v\cos3u\big)$. With the normalisation of PR96.1 the actual current thus differs from (8) by $O(n^{-2})$ at fixed harmonic and radius. No continuity identity or fourth-order claim should be attached to the pair (7)–(8). This remark is a check and no step uses it.
- **No priority is claimed in PR96, and none should be.** The fixed-offset mode limit is Koo–Saleur's. The new content is the whole-space comparison with the F5 gates, the product and band estimates, the obstruction (5) and the fourth-order density. Nothing here tests PR1 for another bond.

## Diagnostics

These are separate from the proof. All matrices are small and use no repository code.

- Jordan–Wigner matrices at $n=8,12$ reproduce (2), both symbols, the continuity identity and (6) to rounding for harmonics including $n/2$, $\pm n$ and $n+1$. At $n=12$ they also reproduce the symbols of $D^{(a)}$ for $a\le6$, the symbol of (8), the common vacuum, the dispersion of (7) and the current correction above.
- Label algebra at $n=256$ to $2048$ on four labels and five words of length up to three, with both chiralities, gives errors whose products with $n^2$ and with $n^4$ settle to constants. The Virasoro relations and the cross-chiral commutators hold exactly for harmonics up to $3$.
- The entry of ⟨1⟩3 divided by $N$ tends to $0.0211$, and $N^2(e_{2N}-e_N)(\lambda)$ to $\pi^2/8$.
- No circuit was simulated. The passage from the exact bank to the gates rests on F5.4. The six tests in `tests/test_ising_wavelet.py` pass. They check the bank and the dictionary and do not test PR96.
