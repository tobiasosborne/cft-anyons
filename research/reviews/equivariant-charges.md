# Writer's check of W59 (not an independent review)

*Opus 5.5, 15 December 2026. This file holds the writer's own check, limits and a proposed register row. Under AGENTS.md the proof is accepted only after review by a different model. The independent verdict should be added below.*

## Writer's check

- **W59.1.** I checked the A1 formula for $L_Y$ by hand with the standard duals of $\operatorname{Rep}(G)$ and the half-braiding $e_B=\mathrm{flip}\circ(1\otimes z_B^a)$. Postcomposition by "first cell to the end, times $z^a$" results. The sign comparison $(-1)^{rp}$ between the tensor rotation and $\Gamma(s_-)$ agrees with the W50 review. With the lift it becomes $(-1)^{r(p+a)}=1$ on $p\equiv a$. The tests confirm both parities, the unlifted periodic seam, the full turn and the rotated-bond Hamiltonian at small sizes. The test implements the lifted rotation from the derived permutation-with-sign, not from the raw A1 contraction. A test that contracts $R_Y$, $e$ and $\mathrm{ev}$ directly would remove that gap.
- **W59.2.** Positivity is immediate because every puncture uses the same Fock Hamiltonian and its ground sea is invariant. The convergence of sector minima uses only $\frac2\pi x\le\sin x\le x$ and finiteness of low configurations. The $\mathbb Z_4$ minima at $n=8$ match $0,\varepsilon,2\varepsilon,\varepsilon$.
- **W59.3.** This is the W50 proof restricted to isotypic parts. I rely on the W50 review's statement that its arguments run on the full Fock space before averaging, including odd vectors. The review itself lists the odd-vector intertwining check for $h>1$ as a further diagnostic not run. That check is still not run here.
- **W59.4.** Self-contained from weak density of the field algebra and normality of the finite average.
- **W59.5.** The finite multiplet, the halving and the unitary $\Phi$ are proved here. The equivalence $\pi_1\circ\lambda_\psi\cong\pi_{\bar\rho}$ uses $\Phi\Phi^*=(\psi_i^*\psi_j)$, which is exact. Hypothesis (T) is cited, not proved. The supporting chain (Reeh–Schlieder injectivity, chiral fixed-point net Möbius covariant, [GF] type III$_1$) is sketched and the proposition number in [GF] is unchecked. A reviewer should check the claim $C\subset\mathcal F_R(I)$ for $f_k\in L^2(I)$ in the W24 polarisation dictionary.
- **W59.6.** Fusion intertwiners and the sign $(-1)^{a_\rho a_\sigma}$ are direct. Full faithfulness of $T\mapsto\hat T$ onto the DHR intertwiner spaces is not claimed. Fusion multiplicities are realised, but the statement that the DHR category generated is exactly $\operatorname{Rep}(G,z)$ needs Haag duality of the two-dimensional net and the irreducibility in W59.4. It is plausible and not written out.
- **Not done.** Completeness of the sectors. Twisted punctures with non-central flux. Identification of W18's bend with the W50 vector step. No external source was opened during this study.

## What fails and the next exact test

- Without the lift, odd punctures see the periodic seam and their limit is a Ramond-type twisted sector, not a DHR charge of the W50 net.
- At finite $n$ no local isometry carries the charge. Only partial isometries with the arc-vacancy initial projection exist, and halving requires the type III limit.
- The DHR category obtained is the symmetric category $\operatorname{Rep}(G,z)$. The input's centre $Z(\operatorname{Rep}G)$ is not recovered, and its non-central-flux objects appear, if at all, as solitons.
- **Next exact test.** Take a non-central flux $g$ with centraliser representation $\pi$. Compute A1's $L_Y$ on $\operatorname{Hom}_G(\operatorname{Ind}\pi,\mathcal F_n)$. Show it is $\Gamma(s_-\otimes g)$ on the moved cell up to the induced-representation bookkeeping. Then check whether the ground energy of the twisted one-body problem is at least $E_n$ for every flux, and whether its scaled gap equals the orbifold twisted-sector weight $\sum_\lambda\frac12\alpha_\lambda(1-\alpha_\lambda)$, with $e^{2\pi i\alpha_\lambda}$ the eigenvalues of $-g$ on $V$, up to the sea's convention. This is a finite free-fermion computation.

For the current status of W59 see the [claim register](../README.md).

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept items 1–4 and the localized charge and fusion statements of 5–6 with the packet input now proved in [W59′](../charge-packets.md). The dependency runs through §1 and W50 for packets. W59′.1–2 use no conclusion on sectors.

I contracted the A1 bend with the dual basis, getting the grading sign on the moved factor. The Fock permutation and antiperiodic twist then give the parity of the total degree times that moved degree. Equivariance cancels the two signs. I checked the W50 construction before group averaging, including odd vectors. Occupying a group of details on the right intertwines the retained creation operators and their adjoints. The determinant character is trivial at the given sizes. The isotypic Hilbert limit follows by the finite character projection. I checked the finite energy cutoff and addition of half-integer spins. The global commutant follows already from invariant polynomials on arcs avoiding any one point.

I removed the unnecessary type III premise and the incorrect exclusion of all finite charged unitaries. The trace inner product needs a factor $d_\rho^{-1/2}$ when sending a unit vector to the finite multiplet in the Hom space. I rechecked the conjugation of the represented charge under $\Phi$, and the Cuntz product decomposition. For disjoint supports the ordinary tensor flip is represented by a sign. The geometric exchange is the identity there, hence corresponds to the graded flip. I included the transport computation to make this distinction explicit.

The added finite tests contract the bend itself and exercise the odd-vector sign for determinant order four. They do not prove any limit. Completeness, general flux sectors, and W18 agreement on the entire field algebra were not used or inferred.
