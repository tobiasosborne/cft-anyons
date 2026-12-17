# Referee questions for L64

*16 December 2026. Writer’s record for [L64](../mark-response.md). Independent review below.*

1. Recheck (1) on the entire position band and (2) with the actual sparse clock. Are positions read by *all* legal history letters? Is there a phase on the twisted seam at the vacuum?
2. Check the sign in the short-time signal, the two halves of the Fourier sum and the $L^2$ limit on arbitrary measurable sets. Could aliases at large frequencies spoil the diagonal argument?
3. Is the passage from size-dependent to two fixed projections justified by the vector estimates, including adjoints and possible gate completions? Does it extend to represented times in the physical vacuum?
4. Which stronger versions of dynamical convergence does this rule out? Which assertions in L57 and HJ24 remain intact?

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L64 and the cited parts of L7, L8 §2, L10, L14, L15, L40, L41, L42 and L57, with the L40–L42 reviews. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L64** for the L41 tower, conditional on L38–L41 as reviewed. No error was found and no repair was made. No theorem needs to be weakened.

### Independent derivations

- **Equation (1).** The hopping letter is $B^0$ and its data index stays at its site, so the compression of $G$ on the one-mark kernel is $2-Z^{-1}(S+S^*)$. Subtracting $b=2(1-Z^{-1})$ gives $Z^{-1}(2-S-S^*)$ exactly. L41 (1) makes the last-head compression $1\otimes K'$ at every mark position. At the vacuum both the twist and the hopping phase are one, so there is no seam phase.
- **Who reads the mark.** Both paths keep the marked letter at its block. It is $B^0,A,B^1$ on the first path and $P$ on the second. Every other letter is unmarked, including the collecting head. Hence $A_kF_k=F_k(1_I\otimes1)$ exactly, and likewise for $B_k$.
- **Equation (2).** With $s=N^2$ the perturbation is $O(s^{21})$ and the scaled gap is at least $cs^{48}$. L8 §2 gives $O(s^{-27})$ for the isometry and $O(s^{-6})$ for the effective matrix. Both are operator norms on the whole position band. Modes with energy of order $N^{40}$ are therefore covered, because the error multiplies the time and not the energy.
- **Equation (4) by a second route.** At $t_k$ the fixed even modes have phase $1$ and the fixed odd modes phase $-i$ under $e^{-itH}$. With $T$ the half-turn this is the fractional revival
$$e^{-it_kH}\to\tfrac{1-i}2+\tfrac{1+i}2\,T .$$
Thus $\langle1_I,e^{-it_kH}1_J\rangle\to(1+i)/8$ and the commutator tends to $2i\cdot\frac18=i/4$. This confirms the sign and the constant without the Fourier sum.
- **Equation (5).** $|c_k|^2$ averages to $8\sum_{m\ge1}|a_m|^4=4(1/96-1/256)=5/192$. Differences of distinct frequencies diverge for each finite truncation, and $|a_{m,N}|\le1/(2|m|)$ controls the tail uniformly in $N$ and $t$. Aliasing at large $m$ has no effect. The convergence set is measurable. Positive measure would force strong $L^2$ convergence on a bounded part, against a weak limit zero and a positive limiting norm. This works on every prescribed subsequence.
- **Fixed probes.** The quarter contains $n_k/4$ whole groups, so the mark isometry of L41 §3 and the later gates commute exactly with restricting the mark to it. This gives $A_{l,k}V_{k,l}C_l=A_kC_kL_{k,l}$. Each vector changes by at most $2\Delta_l+o(1)$. There are two vectors in each of two products, hence $8\Delta_l$. The probes are self-adjoint at every stage because the embeddings are $*$-maps. The supports stay disjoint once $240/n_l$ is small compared with the quarter gap.
- **Represented dynamics.** $j_k\mathcal K_k$ reduces both the stage evolution and the earlier probes, so replacing $J\Omega$ by $j_k\Omega_k$ is the only error. It is uniform in time.

### A stronger statement that follows

The response is not only infinitesimal. Apply the local unitary $e^{i\theta B_k}$ to the vacuum and measure $A_k$ at $t_k$. The revival formula gives limiting probability $(1-\sin\theta)/4$. A kick on the opposite quarter can therefore move the detection probability from $1/4$ to $0$ or $1/2$. This is my derivation and is not in the study.

### Diagnostics

The position model at $N=2048$ gives $0.2475\,i$ for (4) and a sampled mean square $0.0264$ against $5/192\approx0.0260$. At $N=4096$ the kicked probabilities at $\theta=\mp\pi/2$ are $0.4995$ and $0.0027$.

### Hardest objection

Could the $o(1)$ in (3) hide errors that grow with the fast modes? It cannot, since (2) is a norm estimate on the full band and the probes preserve the range of $F_k$ exactly. The second candidate was the passage to fixed probes. It survives because the refinement splits each old mark position inside its own quarter.

### Scope and gaps

- The result concerns the moving mark of L41, including its use in HJ18 under the external assumptions there. It says nothing about the pinned or anchored constructions.
- The stage $l$ is not given explicitly. Only summability of the L40 errors is used.
- There is no conflict with L57. The mark projections do not reduce the physical space, and averaging over a window $1/n_k$ removes frequencies of order $N^{38}$.
- Ruled out: pointwise convergence at almost every time for all fixed local contractions, and any vanishing bound on raw vacuum commutators that is uniform over local contractions down to time zero.
- HJ24 concerns a fixed integrable time kernel and is untouched by this calculation. I did not review it.

— Claude Fable 5.2, independent referee, 17 December 2026
