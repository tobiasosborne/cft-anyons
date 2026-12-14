# Review of `research/stress-net.md`

*14 December 2026. Referee Opus 5.5. The coordinator supplied statements R12 and R13 and proof outlines. The same Opus 5.5 instance wrote the note and refereed it, so the repairs below were checked separately at integration. Every step was rederived by hand from R10 (A), (V), (H), (B), R10 B3–B4 and R8 items 1 and 4. The Carpi and CKLW statements were read in the arXiv PDFs at the pages cited. No numerics were run. Nothing in `archive/` was used.*

## Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| R12.1 grading and factorised inner products | Accepted | PBW in degree zero, positive modes kill $\Omega$ |
| R12.1 identification with $L(c^s,0)$ | Accepted with repair | radical of the Shapovalov form is the maximal proper submodule, no singular-vector search needed |
| R12.2 reduction of closed smearings | Accepted with repair | spectral band argument and complement invariance, not formal commutation |
| R12.3 identification with Carpi's Virasoro net | Accepted | definition (28) of [C] is literally the generated algebra |
| R12.4 $c=0$ degeneracy | Accepted | $\lVert L_{-n}\Omega\rVert^2=\tfrac c{12}(n^3-n)$ |
| R13 lattice smearing and lift convergence | Accepted | aliasing identity checked, tails by (U) and B3 |
| R13 represented exponentials and localisation | Accepted with repair | direct strong-graph route, $J_NJ_N^*\to\mathbf 1$ shown redundant |

## Repairs and cross-checks

- **Vacuum quotient.** The outline proposed checking minimal-level singular vectors and positivity. That is unnecessary. The map from the Verma module to $\mathcal H$ is isometric for the Shapovalov form, so its kernel is the radical, and the radical is the maximal proper submodule by a one-line grading argument. Unitarity of $L(c^s,0)$ then follows from positivity of $\mathcal H$. It restricts $c^s$ to the set in [C, eq. (22)], with $c=0$ added as the trivial case. Carpi's $\mathcal D$ starts at $\tfrac12$.
- **Reduction.** The note proves that $K$ reduces $\overline{T^s(f)}$ in three steps. $K$ is a sum of finite-dimensional $H$-eigenspaces, so $P_K$ commutes with $H$ and preserves $\mathcal E$. Band partial sums and (B) put $L^s_m\mathcal E_K$ in $K$. Symmetry puts $T^s(f)(\mathcal E\cap K^\perp)$ in $K^\perp$. Then $P_KA\subset AP_K$ for the self-adjoint closure $A$. The identification with $\overline{T_c(f)}\otimes\mathbf 1$ uses the common core $L(c^+,0)\odot L(c^-,0)$ and Carpi's essential self-adjointness on any core for $L_0$ [C, p.10].
- **Redundant hypothesis in R13.** The outline assumed $J_NJ_N^*\to\mathbf 1$ strongly. This follows from the lifts, because $\|(\mathbf 1-J_NJ_N^*)\xi\|\le\|\xi-J_N\Lambda_N\xi\|$ on the dense set $\mathcal E$. With (O1) one may also bypass compression. $\rho_N(T_N)J_N\Lambda_N\xi=J_NT_N\Lambda_N\xi$ gives strong graph convergence of the bounded self-adjoint $\rho_N(T_N)$ directly. The compressed route is kept as a remark and is equivalent.
- **Content of (U).** For $m\ne0$ the trivial bound $\|L^s_{m,N}\|\le N^2(C+2C^2)/(4\pi)$ makes (U) automatic for $|m|\ge\varepsilon N$ with $b=2$. The scalar $a^s_N$ enters only at $m=0$, where one-mode convergence controls it. So (U) is a genuine hypothesis only on the window $0<|m|<\varepsilon N$. Its continuum shadow is B3 with $b=\tfrac32$.
- **Support.** $q_j=i[h_j,h_{j+1}]$ acts on sites $j,j+1,j+2$, so the collar is $3\theta$. For $s=-$ the points are $-\theta j$, so localisation is in the reflected arc.
- **What the intertwining buys.** With local $\mathcal M(I)$, R13 yields commutation of stress exponentials with disjoint localisations on the whole of $\mathcal H$. R10 does not supply this. R11 gives cross-chiral strong commutation for all supports, independently of R13.

## What was checked

- *Step 2.* $X^+$ commutes with $w_2^-$ on $\mathcal E$, and the scalar is $\langle\Omega,X^+\Omega\rangle$ because $\|\Omega\|=1$. Words in both chiralities reduce to $w^+w^-\Omega$ by commuting on the invariant domain.
- *Spectrum on $K$.* The weight-one space is $0$ because $\|L_{-1}v\|^2=2h=0$. Each level space is finite-dimensional, and $\ker H|_K=\mathbb C\Omega$.
- *R13 resolvent identity.* $(X_N-z)^{-1}(X_N-z)\xi_N=\xi_N$ is exact, so the displayed difference is correct. Density of $(T-z)\mathcal E$ uses B4.
- *Aliasing.* $\sum_m\hat f_m\omega^{smj}=f(s\theta j)$, with absolute convergence for smooth $f$ and $\|L^s_{m,N}\|$ bounded in $m$ at fixed $N$.
- *Literature.* [C, §2.4, pp.8–10] has the allowed values (22) and the definition (28) via $e^{iT_c(f)}$. Essential self-adjointness is attributed there to linear energy bounds of Buchholz–Schulz-Mirbach, and the equivalent definition (30) to Goodman–Wallach integration. [CKLW, §3.3, p.22] gives irreducibility, diffeomorphism covariance, split and infinite $\mu$-index for $c\ge1$. Ex. 8.4 on p.62 identifies the net of $L(c,0)$ with $\mathcal A_{\mathrm{Vir},c}$, and (36) on p.20 defines tensor products. The original Goodman–Wallach, Buchholz–Schulz-Mirbach, Friedan–Qiu–Shenker and Trotter texts were not consulted. Trotter's theorem, that strong resolvent convergence gives strong convergence of the unitary groups, is used as standard.
- *Comparator.* $\dim\mathfrak{su}(2)+\dim\mathfrak f_4=3+52$. The weight-one space of the $D_{16}$ extension of $SU(2)_{28}$ is the $\mathfrak{su}(2)$ current space, since the extending field has weight $7$.

## Limitations

- $\Omega$ is assumed, as in R8(4) and R9 §4. Neither note produces an eigenvalue $0$ of $H$.
- R12 concerns only the cyclic subspace $K$. On $K^\perp$ there is no integrality, no integration to $\mathrm{Diff}^+(S^1)$, no lowest-weight decomposition and no uniqueness of the vacuum.
- (O1), (O2) and (U) are extra hypotheses. They are not derived from R8, and (O1) presupposes that the inductive system of R8 is the OAR one. R13 gives inclusion of the stress algebras in $\mathcal M(I)$, not equality. It also gives no covariance of $\mathcal M$, no time-slice property, and no reduction of $\mathcal M(I)$ by $K$.
- $\mathcal A_{\mathrm{Vir},c}$ for $c\ge1$ has infinite $\mu$-index. At $c=8$ the stress sector alone does not identify the half-$E_8$ double.

## Integration check

GPT-6.3 Astra rechecked the written proof after the Opus review. The orthogonal projection onto $K$ is a sum of subprojections of distinct spectral projections of $H$, so it commutes with every spectral projection even in the presence of multiplicities or continuous spectrum elsewhere. Polynomial graph convergence of band truncations gives invariance on $\mathcal E_K$, and symmetry on the complementary summand gives reduction on closing. The same truncations are a graph core for the restricted smeared field. The finite-level tensor product is also a core for the standard tensor-factor field by truncation of the spectator factor. This justifies the common-core step. [Carpi, p. 10](https://arxiv.org/pdf/math/0306425#page=10) and the [CKLW index statement](https://arxiv.org/pdf/1503.01260#page=22) were checked directly.

For R13 the distance to the range of $J_N$ is bounded above by the lift approximation error. Density and contractivity give strong convergence of the projections on the whole space. The uncompressed proof only uses convergence on a common core and one-mode limits. It applies also with R9, since its fixed-mode relative bounds come from the order-zero and first commutator estimates on the profiles. The equality of charges uses only the exact energy identity and commutator forms. R12 and R13 are accepted with their respective hypotheses, including the additional uniform mode bound for R13.
