# Sewing rules in Brehm–Runkel, a source study

*Research note, 14 December 2026. Rewritten after referee review (Sonnet 5.5, see `reviews/sewing.md`). Page anchors are PDF pages of the linked versions.*

**Question.** Which parts of the Brehm–Runkel vertex weights come from categorical data, which from geometry, and which from the original CFT? What would running the construction backwards require?

## 1. References

[BR-I] E. Brehm, I. Runkel, *Lattice models from CFT on surfaces with holes I*, [arXiv:2112.01563v2](https://arxiv.org/pdf/2112.01563v2). [BR-II] *… II*, [arXiv:2410.19938v1](https://arxiv.org/pdf/2410.19938v1).

**Construction.** A unitary CFT with $c=\bar c$ and discrete spectrum lives on a torus cut into equilateral triangles of side $d$. A hole of radius $R<d/2$ at each vertex carries the $\mathcal F$-cloaking boundary condition ([BR-II (2.1)–(2.5)](https://arxiv.org/pdf/2410.19938v1#page=6)). Cutting along the edges and inserting orthonormal bases of the strip spaces gives a honeycomb model with edge spins and clipped-triangle vertex weights ([BR-II (2.9)](https://arxiv.org/pdf/2410.19938v1#page=9), [BR-I (1.6)](https://arxiv.org/pdf/2112.01563v2#page=5)). For a fixed finite torus, taking the cutoff $h_{\max}\to\infty$ and then $R\to0$ recovers $Z$ ([BR-II p. 4](https://arxiv.org/pdf/2410.19938v1#page=4)). This is not the continuum limit, which keeps $R,h_{\max}$ fixed and enlarges the torus.

**Weights for A-series minimal models** ([BR-II (4.40)](https://arxiv.org/pdf/2410.19938v1#page=28)).

$$T^{\gamma(\delta)}_{d,R}(\kappa_{i\alpha},\kappa_{j\beta},\kappa_{k\gamma})=\frac{e^{A}\,\delta_0^{1/2}\,\mathcal N^{abc}_{ijk}}{(\dim a\,\dim b\,\dim c)^{1/3}}\,B\big(\Gamma|i\alpha\rangle,\Gamma|j\beta\rangle,\Gamma|k\gamma\rangle\big).$$

Geometry enters through a parameter $t$ with $R/d=1/(2\cosh\pi t)$ ([(3.20)](https://arxiv.org/pdf/2410.19938v1#page=20)). This $t$ is unrelated to $t=p/q$ in [(4.1)](https://arxiv.org/pdf/2410.19938v1#page=23).

| Ingredient | Pointer | What it needs |
|---|---|---|
| $X(t)$, $\phi_0$, uniformising map $E$ | (3.21)–(3.24), p. 20 | geometry only |
| $\Gamma$, local-coordinate change | (4.29), p. 27 | geometry and the action of $L_{n\ge0}$, no $c$ in the formula |
| anomaly $A$ | (3.31), p. 22 and (5.11), p. 33 | $c$ times a geometric Liouville functional |
| hole labels and $\dim^{1/6}$ weights | (4.36)–(4.39), p. 28 | simple objects and dimensions of $\mathcal F$ |
| $\mathcal N^{abc}_{ijk}$ | (4.35), p. 27 | $F$-symbols in Runkel's block normalisation ((4.4), p. 23), $S_{11}$ of the whole modular category, and the real weights through $3^{(h_i+h_j+h_k)/2}$ |
| edge spaces $\mathcal H_{ab}=\bigoplus_i N_{ib}^{\,a}\mathfrak R_i$ | (4.38), p. 28 | multiplicities from fusion, modules from $(c,h_i)$ |
| block $B$ | (4.31)–(4.33), p. 27 | Virasoro representation theory at $(c,h_i,h_j,h_k)$ |
| cloaking projection $\widetilde{\mathcal J}$ | (4.42), (4.49), pp. 29–30 | $S$-matrix columns in $\mathcal J$ over all bulk sectors, and real $h_x$ |

The identification of boundary structure constants with $F$-symbols is Runkel's solution for A-series minimal models ([BR-II (4.4)](https://arxiv.org/pdf/2410.19938v1#page=23), citing [hep-th/9811178](https://arxiv.org/abs/hep-th/9811178)). BR do not treat other rational CFTs. The weights need the chiral data of the original CFT, namely $c$, real $h_i$, $S$ and the block fusion matrices. They need no bulk correlators beyond those.

**Truncation and symmetry.** BR argue that integrated stress-tensor insertions along the cuts, which are transparent to topological lines, give polynomials in $L_0$ that approximate spectral projections, so truncation preserves $\mathcal F$ ([BR-I §2.3](https://arxiv.org/pdf/2112.01563v2#page=18)). This is a physics-level sketch. They add that a truncated model may carry extra defects.

**Apparent typo.** The second identity in [BR-II (3.15)](https://arxiv.org/pdf/2410.19938v1#page=17) as printed would force $L_m\zeta=\pm L_{-m}\zeta$. The usable form is $\langle L_mu|v\rangle=(-1)^m\langle u|L_{-m}v\rangle$ in [(4.14)](https://arxiv.org/pdf/2410.19938v1#page=25).

## 2. Results and proofs, with hypotheses

**R1 (BR, physics level).** Under the standing assumptions of [BR-II §3.1](https://arxiv.org/pdf/2410.19938v1#page=15) and that $\mathcal F$ is transparent to the chiral algebra ([p. 11](https://arxiv.org/pdf/2410.19938v1#page=11)), the untruncated lattice sum equals the holed-torus amplitude, and cloaking holes are transparent to $\mathcal F$ ([(2.5)](https://arxiv.org/pdf/2410.19938v1#page=7)). Both rest on the sewing rules (i)–(iv) ([pp. 16–17](https://arxiv.org/pdf/2410.19938v1#page=16)).

**R2 (Lemma (4.43), [p. 29](https://arxiv.org/pdf/2410.19938v1#page=29)).** For $\mathcal J\subset I$ closed under fusion in an A-series minimal model, $\sum_{j\in\mathcal J}\dim(j)\,S_{xj}/S_{x1}=\mathrm{Dim}(\mathcal J)\,\delta_{x\in\widetilde{\mathcal J}}$. The proof applies Schur's lemma to characters of the fusion algebra $A_{\mathcal J}$. I read it line by line and found no gap. This is one independent review, by a different model from the author of the note.

**R3 (lowest cutoff, [(7.19)](https://arxiv.org/pdf/2410.19938v1#page=43)).** For $M(p,p+1)$ with $\mathcal F$ the first Kac row and $h_{\max}=h_{(1,2)}$, the partition function equals an $A_p$ RSOS model, hence a loop model with loop weight $n=\dim f=2\cos\frac\pi{p+1}$ and edge weight $x(R)=(4/(3\sqrt3X))^{2h_f}$. All vertex weights in [(7.8)](https://arxiv.org/pdf/2410.19938v1#page=40) are positive when $\delta_0>0$. For $\mathbb Z_2\subset$ Ising the same step gives triangular Ising with $\beta=-\frac12\log x(R)$ ([(6.14)](https://arxiv.org/pdf/2410.19938v1#page=37)).

**R4 (counterexample inside BR).** For $\mathbb Z_2$ the cloaking state contains $\epsilon$ ([(6.1)](https://arxiv.org/pdf/2410.19938v1#page=36)) and the model is critical only at a tuned $R$. For $M(4,5)$ with $\mathbb Z_2$ the range of $x(R)$ misses the critical point altogether ([p. 38](https://arxiv.org/pdf/2410.19938v1#page=38)). So criticality depends on the conformal weight $h$ of the cutoff field, not on the category alone.

## 3. What is not established

- The stability condition is proposed ([BR-II p. 12](https://arxiv.org/pdf/2410.19938v1#page=12)). Its support is first-order perturbation theory and the replacement of a lattice sum by an integral ([BR-I (1.9)–(1.11)](https://arxiv.org/pdf/2112.01563v2#page=9)). BR state they do not attempt a systematic perturbative treatment.
- The phase diagram ([(2.15)](https://arxiv.org/pdf/2410.19938v1#page=13), and [BR-I Fig. 9](https://arxiv.org/pdf/2112.01563v2#page=13), called highly speculative) is conjectural. The loop-model input of §7.3 is Nienhuis' conjectured $O(n)$ diagram, with an overview cited as Peled–Spinka [1708.00058](https://arxiv.org/abs/1708.00058). I did not check which parts are rigorous at these parameters.
- The infrared theory at lowest cutoff is identified only by central charge. BR examine neither spectrum nor correlators ([p. 13](https://arxiv.org/pdf/2410.19938v1#page=13)).
- Open and closed channels agree numerically ([Figs. 11–12](https://arxiv.org/pdf/2410.19938v1#page=35)). The corner anomaly term ([p. 15](https://arxiv.org/pdf/2410.19938v1#page=15)) and circle packings ([p. 11](https://arxiv.org/pdf/2410.19938v1#page=11)) are proposals. Correlators, growing lattice size and the $h_{\max}$ dependence are listed as future work ([p. 45](https://arxiv.org/pdf/2410.19938v1#page=45)).
- No positivity or reality statement for weights beyond the lowest cutoff appears in either paper. The bases are orthonormal for a bilinear form with $(-1)^m$ ([(4.14)](https://arxiv.org/pdf/2410.19938v1#page=25)), so for example $\langle L_{-1}i|L_{-1}i\rangle=-2h_i$ and factors of $i$ enter the level-one basis. Whether the resulting weights are real, positive or reflection positive is unchecked.

## 4. Limits on reversing the construction

**A single categorical symmetry can occur in several phases.** The same category appears as the first row of $M_p$ and as the first column of $M_{p+1}$ ([BR-II p. 13](https://arxiv.org/pdf/2410.19938v1#page=13)). In R3 the loop weight $n$ is categorical and fixes the pair of central charges $c_c,c_0$ ([(7.22)](https://arxiv.org/pdf/2410.19938v1#page=43)). Which one governs the model depends on whether $x(R)$ lies above the critical edge weight $x_c$. Here $h_f$ enters only through $x(R)$. The same category also arises for $C\otimes(E_8)_1^{\otimes n}$ ([BR-I (1.13)](https://arxiv.org/pdf/2112.01563v2#page=12)). Everything beyond the central charge is conjectural.

**What the category does not supply.** It gives twists, hence $h_i$ modulo 1, and $c$ modulo 8 (standard facts, not rechecked here). The stability test needs $h_x>1$ for real $h_x$, and the weights need $c$ and real $h_i$. The map from $(\mathcal F,c,h)$ back to a chiral algebra whose blocks have the given $F$ is open. BR only go forwards.

**Ambient data.** $\widetilde{\mathcal J}$ and $S_{11}$ need the modular category containing $\mathcal F$, not $\mathcal F$ alone.

## 5. Open claims

**Q1 (elliptic deformation, falsifiable, not derived).** Take the exact untruncated amplitude with $\mathcal F$ the full category (or $h_*>1$) and one circular cloaking hole of radius $r$ in a flat disc free of other insertions. Is the first variation of $\log Z$ under the boundary map $z\mapsto z+\varepsilon r^2/z$ equal, up to conventions and corrections suppressed by a positive power of $r$, to $\varepsilon r^2$ times the hole-free expectation $\langle T\rangle$ at the centre? Hypotheses to be examined are that the first-order Weyl anomaly of the non-circular boundary vanishes and that cloaking boundary conditions on curved boundaries are fixed by conformal covariance. BR treat only circular holes.

- The left side is an expectation value, a number. Treating it as a lattice operator needs a transfer matrix or Hilbert space, a time direction and positivity, none of which BR supply. Transfer matrices are deferred ([BR-I p. 12](https://arxiv.org/pdf/2112.01563v2#page=12)), and [BR-II p. 31](https://arxiv.org/pdf/2410.19938v1#page=31) reports a numerical diagonalisation by others at $R\to0$ for a square lattice.
- On BR's hexagonal torus with one hole ([BR-II §5](https://arxiv.org/pdf/2410.19938v1#page=31), $\omega_2=e^{i\pi/3}\omega_1$) the rotation by $\pi/3$ sends $\varepsilon\mapsto e^{2\pi i/3}\varepsilon$. The first-order response of the exact amplitude then vanishes for every $R$ and the test is empty.
- The rectangular torus $\omega_1=d$, $\omega_2=i\sqrt3\,d$ is an admissible BR geometry ([BR-I p. 4](https://arxiv.org/pdf/2112.01563v2#page=4)) but is not hexagonal. Its $\tau$ has discriminant $-12$ against $-3$ for $e^{i\pi/3}$. A test there compares with $\partial_\tau\log Z_C$ of the original CFT, so it checks consistency with the CFT and does not reconstruct it.
- A lattice version would need deformed clipped-triangle weights, which require uniformisation maps that BR give only for the symmetric triangle.

**Q2 (estimates, all unproved).**
- *Refinement.* Substituting $R=\rho d$ into [(1.11)](https://arxiv.org/pdf/2112.01563v2#page=9) gives a first-order coupling $\propto\rho^{2h_*}d^{2h_*-2}$. Hypotheses are first order, sum replaced by integral, and no other relevant couplings. This is a coupling, not a uniform estimate on correlators at fixed $h_{\max}$.
- *Time direction.* No lattice time direction or reflection-positive transfer operator is constructed.
- *Locality.* Nothing shows that a local change to the weights has an effect decaying away from it in the truncated model.
- *Higher-order holes.* Cross terms between different holes and second-order terms in the boundary-state expansion are not examined.
