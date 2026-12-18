# Independent review of A74

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [charged-angles.md](../charged-angles.md) at SHA-256 `b1fed7d3f194be14c5b1ce3eeed738cdccc63c061233075023569c3c44ca76b1`.*

**Verdict.** A74.1, A74.2 and A74.3 are accepted on this revision as stated. They hold under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$, for one copy of each simple puncture on a fixed joint extraction, and for A74.3 on the implementing subsequence of the chosen A58.2 lift. They inherit A44 (R) and the A68 seam copy caveat. No numbered step needs repair. The two gap comparison is sound for either sign of $r$ and uses no matching of eigenvectors between the rings. Supplement S1 writes out the seam identity behind §2 ⟨2⟩2.

## Findings by step

- **§1 ⟨1⟩1.** With $T=ny$ and $l_n=\lfloor x_nn\rfloor$ for $x_n=l_n/n\to1$, the bulk-normalised trace of A61.1 (1) is $e^{-ny(\Lambda_j-fj)}\operatorname{Tr}(e^{-(ny/j)D_{1,j}}A_n)$. Local uniform convergence near $x=1$ and continuity of the limit give agreement at the moving ratio $x_n$. The conversion factors converge to $e^{-ya(1)}$ at both lengths by the A60.2 convergence of $n(\Lambda_{\lfloor xn\rfloor}-f\lfloor xn\rfloor)$ to a continuous $a$. The A61.1 hypothesis $x>b$ holds near one because $b<1$.
- **§1 ⟨1⟩2.** The excited part is at most $\|A_n\|(Z_{1,j}(ny/j)-1)$, and A48.2 (2) at $\tau\ge y/2\ge1$ bounds it by $C\|A_n\|e^{-cy/2}$. The constant in the study absorbs the factor two.
- **§1 ⟨1⟩QED.** The order of limits, size first and then $y$, is correct. For a combination of endpoints the square on the unit input is $\pi_1(c^\sharp c^{\sharp*})$ for the combined coupon $c$ by A54.2 (3), supported on the same segment. So the extension to squared norms is an instance of (1).
- **§2 ⟨1⟩1.** A68.3 gives $B\in\mathcal F_z(I)$ with $\|B\Omega-\xi\|\le\epsilon$, and implementation on the physical input $\Omega$ gives $\|T_n\Omega_n-V_{z,n}B\Omega\|\to0$ in full output norm. The coupon bound may depend on $\epsilon$, which A74.1 allows after rescaling.
- **§2 ⟨2⟩1.** The common rotation preserves the ground norm by $U_{1,n}\Omega_n=\Omega_n$ (A64.3 ⟨1⟩3). The omitted second gap is a fixed positive fraction because the two arcs are fixed physical arcs.
- **§2 ⟨2⟩2 (seam phases).** I checked $T_n=\omega_z^{-1}B_{n,n}(t_n)$ from $U_{z,n}^n=\omega_z$ and $U_{1,n}^n=1$ (A1–2 in the [annulus study](../annulus-lattice.md)). After rotation by $-d$ the combined coupon sits on $[0,n-d+|t_n|]$ and no longer meets the cut, so its local form is fixed by A54.2 ⟨1⟩4 and is the same on the ring of length $l$. Rotating there by $d+r$ and using $U_{z,l}^l=\omega_z$ gives $T'-S''$ exactly. The coefficient $\omega_z^{-1}$ is the same twist on both rings. See S1.
- **§2 ⟨1⟩3.** $S''-S'$ is the pair of copies of $s_n$ at relative shift $r$, on a segment of length at most $|s_n|+|r|+1$. A74.1 transports its squared norm to length $n$, where it equals $\|(U_{z,n}^r-1)S_n\Omega_n\|$ after undoing the rotation by $d$, since $U_{z,n}^r$ commutes with $U_{z,n}^d$ and $U_{1,n}$ fixes $\Omega_n$.
- **§2 ⟨1⟩QED.** $4\epsilon+2\epsilon$ is correct.
- **§3 ⟨1⟩1.** $V(s)\widehat PV(s)^*$ lies in $\mathcal A(I+s)$ with unit restriction $P$ by A64.3 and A66.3. A68.1 injectivity in that arc gives $V(s)\widehat PV(s)^*=\widehat P$. Since A58.2 acts separately on each puncture, $G_z$ is invariant.
- **§3 ⟨1⟩2.** The difference from the A58.2 integers is $o(n)$, and (2) holds on every subsequence of the extraction. Adjoints use $-j_n$.
- **§3 ⟨1⟩QED.** $G_z$ reduces $D_z$ because $\widehat P$ is stationary. On each finite-dimensional energy space $V(1)=\omega_z$ forces the stated spectrum. This sharpens the A58.2 rational offsets $r_i$ to integers on $G_z$, and for $z=1$ it agrees with the circle action of A64.3.

## Scope

- **Accepted.** A74.1 for uniformly bounded coupons on at most $bn$ cells with $b<1$ and $l_n/n\to1$, uniformly on bounded sets, including squared norms of combinations of endpoints of one charge on a common proper segment. A74.2 for every simple $z$, every $r_n=o(n)$ and every $\xi\in G_z=\pi_z(P)H_z$ on the whole joint extraction. A74.3 on the chosen implementing subsequence, including $V(1)|_{G_z}=\omega_z1$ and spins in $s_z+\mathbb Z$ there.
- **Conditional.** The accepted A48, A54, A58, A60, A61, A64, A66 and A68, with A44 (R) through A48 and A53, and the A68 seam copy caveat. The ring of length $l$ in §2 is used only at finite size through A74.1 and needs no extraction of its own.
- **Not claimed and not accepted.** Absolute momenta on $H_z\ominus G_z$. Comparison of unrelated implementing subsequences. A conformal generator.

## Supplement

**S1.** *Inputs.* A simple $z$, a ring of length $m$ with shifts satisfying $U_{z,m}^m=\omega_z1$ and $U_{1,m}^m=1$, and $B_{m,j}(t)=U_{z,m}^jB_{m,0}(t)U_{1,m}^{-j}$. Coupons $t,s$ and an integer $0<e<m$ with $e+|t|<m$. *Output.* For every integer $a$, $U_{z,m}^{a}\big(\omega_z^{-1}B_{m,e}(t)-B_{m,0}(s)\big)U_{1,m}^{-a}=\omega_z^{-1}B_{m,a+e}(t)-B_{m,a}(s)$, and with $a=m-e$ this is $B_{m,0}(t)-B_{m,m-e}(s)$.

**⟨1⟩1.** $U_{z,m}^aB_{m,j}(t)U_{1,m}^{-a}=B_{m,a+j}(t)$ for all integers $a,j$.

**Proof.** The definition and the group law of powers of $U_{z,m}$ and $U_{1,m}$.

**⟨1⟩2.** $B_{m,j+m}(t)=\omega_zB_{m,j}(t)$.

**Proof.** ⟨1⟩1 with $a=m$ and the two inputs on $U^m$.

**⟨1⟩QED.** Linearity and ⟨1⟩1 give the first identity. With $a=m-e$, ⟨1⟩2 gives $\omega_z^{-1}B_{m,m}(t)=B_{m,0}(t)$. In §2 ⟨2⟩2 take $m=n$, $e=n-d$, $a=d$ on the first ring and $m=l$, $e=n-d$, $a=d+r$ on the second, so that the second ring gives $\omega_z^{-1}B_{l,l}(t_n)-B_{l,d+r}(s_n)=T'-S''$. The local coupon at $a=0$ is the same on both rings because its segment $[0,e+|t|]$ avoids the cut, by A54.2 ⟨1⟩4.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then the study at the stated SHA with A1–2, A48.2, A54.2–3, A58.2, A60.2, A61.1, A64, A66, A68 and their register rows. I recomputed the conversion factors in §1, the excited trace bound, the seam identity S1 and the error budget in §2. I ran no numerics. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
