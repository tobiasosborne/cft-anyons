# Independent review of A100

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [winding-transfer.md](../winding-transfer.md) at SHA-256 `7a194680335e241b2e9c7dfc96fea5e882445f8a64c5ef9d24c1cfe6b204afa3`.*

**Verdict.** A100.1 and A100.2 are accepted on this revision as stated, conditional on A95.1, A95.2 and Delmas, Lefki and Zitt, Theorem 4.2. No numbered step needs repair. Three clarifications are recommended below. I tried to break the strict positivity of every allowed rate, the trace formula for the pair transfer, the bridges across the twisted seam, strict positivity on the covered pair space $\mathcal P_{\rm w}$, the peripheral spectrum, the Perron remainder and the half-time comparison. No step fails.

## Inputs

Accepted. Under strict (2), $c<b/\eta$ and $c>\eta b$ give $k_0,k_2<0$, and $y<0<z$ gives $k_1>0$. Also $a>bz>0$ gives $C_1,C_2>0$ and $a>bx+c$ gives $C_0>0$, so the entries $C_j/\sqrt d$ and (1) of A95.1 are strictly positive. *Clarification.* The commutation of $C$ with $L$ is true but never used. $Z_1=Z_2$ needs only $L^T=L$ and $C^T=C^{-1}$, and the transfer needs only that $C$ preserves the neighbour graph.

## Findings by step, A100.1

- **⟨1⟩1.** Accepted. Edge $(j,j+1)$ is covered exactly when site $j$ or $j+1$ changes, and covering intervals for consecutive edges share the site circle between them. This $W$ contains the event of A99.2 for any choice of vertical segments, because both require every edge to be covered.
- **⟨1⟩2 / ⟨2⟩1.** Accepted. Two distinct invertibles have no common neighbour. The bound $6e^{5b_*T}$ already suffices.
- **⟨1⟩2 / ⟨2⟩2.** Accepted. If $y$ jumps while $x$ or $z$ is invertible, both values of $y$ would be the unique neighbour $r_i$, so compatibility forces noninvertible outer heights, where every change is allowed with positive rate. $R$ itself has no integral kernel, since it is diagonal in $y$, but the Cauchy–Schwarz bound and the stated kernel of $R^2$ are correct.
- **⟨1⟩2 / ⟨2⟩QED.** Accepted. For $N\ge4$, $R^{N-2}=R^2R^{N-4}$ is Hilbert–Schmidt, so $R^N$ is trace class and its trace is the integral of the cyclic product by Fubini on nonnegative integrands. The $N$ ordered simplices interleave into one time-ordered Dyson series with simultaneous changes null. At the seam no weight enters, and compatibility at time $T$ is that of the final values.
- **⟨1⟩3 / ⟨2⟩1.** Accepted. I checked the twisted seam in every case. If $y$ is invertible at both ends the prescribed values $r_i$ and $r_{i+k}$ already satisfy the twist. Otherwise an end interval of $y$ is noninvertible and a jump placed there sets $u(T)=C^ku(0)$. For $k\ne0$, $y$ is never constant. For $\mathcal P_{\rm w}$, a constant invertible $y$ forces $x$ constant, so the pair is deleted.
- **⟨1⟩3 / ⟨2⟩QED.** Accepted. With $r$-valued intermediates $z,u$ every jump of $y,z,u,p$ in the four weights sees noninvertible outer heights. In the stated notation the second intermediate must be compatible with the first entry of the target pair, which is what is written. The constraints $(y,z),(z,u),(u,p)\in\mathcal P_{\rm w}$ hold because $z$ and $u$ jump.
- **⟨1⟩4.** Accepted. I checked the source. Theorem 4.2 on PDF p. 21 of the cited preprint states (i) Krein–Rutman, (ii) de Pagter positivity of $\rho(T)$ for irreducible $T$ and (iii) Perron–Jentzsch with $\rho(T)$ simple and $v_T>0$ a.e. "Simple" means algebraic multiplicity $m(\lambda,T)=1$ by (17) on the same page, and the text after the proof states that the theorem applies to $T^*$. An a.e. positive kernel has no nontrivial invariant set, which is irreducibility in their sense. The theorem does not exclude other peripheral eigenvalues. The study supplies that argument itself, and it is correct. Every generalised eigenvector of $R$ at $\mu$ with $|\mu|=r$ lies in the generalised eigenspace of $R^4$ at $r^4$, which is the span of the positive eigenfunction.
- **⟨1⟩QED.** Accepted. The Riesz projection $Q$ has trace one and commutes with $R$, and $R^4(1-Q)$ is trace class. One may take $\eta$ as the minimum over $j$.

## Findings by step, A100.2

- **⟨1⟩1.** Accepted. Pairs of two constant noninvertible trajectories are atoms of $\nu_0\otimes\nu_0$, hence of positive measure, and $h_{\rm w}>0$ a.e. on $\mathcal P_{\rm w}$ by Theorem 4.2 (iii) for $R_{\rm w}^4$. Pairing $R_0\tilde h\ge r_{\rm w}\tilde h$, strict on that set, with the a.e. positive left eigenfunction of $R_0$ gives $r_0>r_{\rm w}$.
- **⟨1⟩2 / ⟨2⟩1.** Accepted. $P(s,u)=K_{su}^2/Z_0$ is a probability since $K$ is symmetric and entrywise nonnegative.
- **⟨1⟩2 / ⟨2⟩2.** Accepted. The weights $e^{T\ell_a}|D_{ab}|^2/Z_0$ sum to one, and $DLD^*-L=DB_jD^*-B_j$ for the selected site $j$, of norm at most $2J_0$. Jensen gives $e^{-TJ_0}$.
- **⟨1⟩3.** Accepted. $\mathbb E_{P'}f=\omega\,\mathbb E_Pf$ for $f(s,u)=\overline{D(s)}D(u)$, so $\|P-P'\|_1\ge|1-\omega|e^{-TJ_0}$. The Hellinger bound and $F=Z_1/Z_0$ are correct. *Clarification.* This step uses neither strictness of (2) nor A100.1, so $Z_1/Z_0\le\sqrt{1-\tfrac34e^{-2TJ_0}}$ holds for all $N\ge4$, $T>0$ on the closed region (2). The study could record this.
- **⟨1⟩QED.** Accepted. Hölder gives $Z_1\le Z_0$, which excludes $r_1>r_0$, and step 3 excludes $r_1=r_0$.
- **Scope sentence.** Accepted. The inclusion in ⟨1⟩1 above shows that $\Pr(W)$ bounds the winding of any subgraph in A99.2.

## Diagnostic

On rings of $N=4,5,6$ with $a,b,c$ strictly inside (2), the rebuilt height chain gives a half-time correlation above $e^{-TJ_0}$ and a ratio $Z_1/Z_0$ below $\sqrt{1-\tfrac34e^{-2TJ_0}}$ at $T=0.2,1,3$, with $Z_1=Z_2$. This is a sanity check only and was not used in the verdict.

## Scope of acceptance

A100.1 is accepted for $j=0,1,2,\mathrm w$, every fixed $T>0$ and strict (2), with $\eta$ depending on $T$ and the bond. A100.2 is accepted with $\sigma_{\rm w}(T),\sigma_{\rm t}(T)>0$ at each fixed $T$ and no claim of uniformity in $T$. Nothing is rejected. The study's limits stand. The radii are not computed, the support graph is the maximal one and not a fusion diagram, the twist is the height shift and not a double charge, and the regime $T\propto N$ is untouched. The theorem was checked in the local copy of the preprint supplied for this review. I did not compare it with the version at the linked URL.
