# Independent review of L93

*18 December 2026. Referee claude-opus-5-5, dispatched by the coordinator. Base commit a70c9dc55e3ae831aa54bf98e5787b4c93d00c97 with the untracked study [charge-offsets.md](../charge-offsets.md) at sha256 514bbd284bdcf5b523878f942fb0fae118da47137356f2b94199d1751808c866. The writer is GPT-6.3 Astra.*

**Verdict.** L93.1 and L93.2 are accepted as stated. They depend on L91 and L92, accepted in the reviews of [L91](occupied-selector.md) and [L92](occupied-programs.md).

## L93.1

**Step ⟨1⟩1.** Transporting readings $1,\ldots,N$ to the last layout by the unitary hops turns the form into $\|\tilde u_1-\delta T_Nu_0\|^2+\sum_{t\ge2}\|\tilde u_t-\tilde u_{t-1}\|^2$. It splits orthogonally into $A\otimes1_K$ on $T_NK$ with the idle coordinate and $B\otimes1$ on $(1-P)$ of the last layout, including the mismatched labels. Then $J_q^*PJ_r=\delta_{qz}\delta_{rz}d_z^{-2}$ gives (4). The calibration uses only $r_A$, $r_B$ and $d_q$, so it is independent of $z$.

**Step ⟨1⟩1 ⟨2⟩2.** $B$ is pinned and telescopes from zero. $A$ off its kernel is the retained case of L91.2. Both are at least $(N+1)^{-2}\ge g_N$ before scaling. Illegal words have $\Delta S\ge\Delta\ge G$.

**Step ⟨1⟩2.** The ground pole of $r_A$ has residue $\delta^2/(1+N\delta^2)$ and all other poles of $r_A$ and $r_B$ lie at or above $G$. This gives $F_q\ge p_q/e-1/(G-e)$, and $G>2M+2M/p_*$ suffices for the second inequality.

**Step ⟨1⟩3.** $(e-\Delta S)RD_z=D_z$, $Q_qRD_z=D_qD_q^*RD_z=\delta_{qz}F_z(e)D_z$ and $u_z=1/F_z(e)$ give $(e-S')RD_z=0$. Labels $q\ne z$ with $u_q=\Delta$ have no effect on this vector. Positivity of the $u_qQ_q$ gives $\Delta S\le e$ on the eigenvector, so $\|(1-P_{\ker S})W'_zk\|^2\le e/G$. Since $W_z^*W'_z$ is the positive scalar $\sqrt{p_z}/(e\sqrt{-F_z'(e)})$, one gets $\|W'_z-W_z\|^2=2-2c\le2e/G$.

**⟨1⟩QED.** $S'\ge\Delta S\ge G(1-W_zW_z^*)$ bounds the count below $G$ by $\dim K$ via min-max, and step 3 attains it. For rejected $z$, $\Delta S+\Delta\Pi_{\mathcal S}\le S'$ and L91.2 give $S'\ge G$.

## L93.2

**Step ⟨1⟩1.** $\widehat b$ preserves letter configurations, so it preserves the legal span and commutes with $\Delta S$ and each $Q_q$ there by L92.1. It intertwines $D_z$ because the input of $J_z$ has unit mark and no head. Hence it commutes with $R$ on the legal span and $\widehat bW'_z=W'_zb_z$, also for $\widehat b^*$.

**Step ⟨1⟩2.** $W'_zK$ is the spectral subspace of $S'$ below $G$ and reduces every dressed term, so its complement has $\widetilde H_N\ge G-B_N>B_N+M+N^2$. The dimension bound of L92.2 step 2 then gives vanishing trace norm.

**Step ⟨1⟩3.** $M/G<p_*/2<1/(2N)$ and $N\delta^2\to0$ give $\epsilon_N\to0$.

**⟨1⟩QED.** I checked the compression. For a coupon $c$ on the enlarged interval, $E_z^*cE_z$ is the action of the idle-letter block of $c$, a morphism on $Y_B$ with the unit mark and norm at most one, the same for every $z$. Replacing $E_z$ by $W'_z$ costs at most $2\epsilon_N$ uniformly in $z$ and the interval. The converse uses the exact lift $\widehat b$ of norm at most $\|b\|$. The Hausdorff distance is at most $2\epsilon_N$.

**Diagnostics.** The third test of `tests/test_occupied_selector.py` passes on scalar paths. Independently I built the full path with $\dim K=2,3$, random unitary hops, the terminal test $Q_z$ weighted by $1/F_z(e)$ and a second orthogonal label with arbitrary positive weight. The bottom $\dim K$ levels equal $e$ to ten digits, the next level is at least $G$, and the overlap with $W_zK$ exceeds $\sqrt{1-e/G}$. These are checks and not part of the review argument.

**Accepted scope.** As stated, with scalar offsets on the full original spaces, neutral coupons in the ball statement, $N\delta^2\to0$, unbounded microscopic couplings $u_q$ and $\Delta$, and no claim of translation invariance at the mark.
