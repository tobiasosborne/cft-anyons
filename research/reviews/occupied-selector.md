# Independent review of L91

*18 December 2026. Referee claude-opus-5-5, dispatched by the coordinator. Base commit a70c9dc55e3ae831aa54bf98e5787b4c93d00c97 with the untracked study [occupied-selector.md](../occupied-selector.md) at sha256 44915587bc6a1e75141fc1e00dd3ecc908476ba0c1424a5efe9a077f2aa25e4d. The writer is GPT-6.3 Astra.*

**Verdict.** L91.1 and L91.2 are accepted as stated. It depends on L90.1 and L90.2 step 1, which I accept in the [review of L90](coherent-loops.md).

## L91.1

**Step ⟨1⟩1.** With body pairs $DD,EE,EH,HD$ the body is $E^aH^bD^c$ with $b\le1$, and $E^aD^c$ with $a,c>0$ is excluded. The mark rules leave $D^N$ for $M_0$ and $E^{t-1}HD^{N-t}$ for $M$. This is exactly (3). The second test of `tests/test_occupied_selector.py` enumerates this for $N=3,\ldots,6$ and also confirms that each move reaches exactly the adjacent clock words. The penalties are diagonal in the letter decomposition, so they commute and give at least one on every other word.

**Step ⟨1⟩2.** Each legal occurrence of $M_0D$, $MH$, $HD$ at a given bond or $EH$ at a given bond fixes the clock position, so every term $R^*R$ with $R=(-D',1)$ preserves the legal span and hence its complement. Its norm is $1+\|D'\|^2\le2$. The terminal pair $H$ at site $N$ with $M$ occurs only at $t=N$. The identity $J_q^*T_N=\delta_{qz}/d_z$ is the flag-zero case of L90.2 step 1, and $J_q^*J_r=\delta_{qr}$ by row orthogonality. The range projections are local by L90.2 step 3 ⟨2⟩1, which I rechecked.

## L91.2

**Step ⟨1⟩1.** Telescoping uses unitarity of $W_t$ for $t\ge2$ only, as required. The squared distance to the kernel is at most $\sum_t tE\le(N+1)^2E$, so the retained path has gap at least $(N+1)^{-2}\ge g_N$.

**Step ⟨1⟩2.** On a rejected path $\Pi_{\mathcal S}T_N=J_z/d_z$, so $\delta\|u_0\|/d_z\le\sqrt{(N+1)E}$. Then $\|u_t\|\le d_z\sqrt{(N+1)E}+\sqrt{NE}$ and the stated bound with $(1+d_{\max})/\delta$ follows for $\delta\le1$. Summing $N+1$ squares gives (5).

**Step ⟨1⟩3.** On $u_t=a_tT_tk$ the form is the free Neumann Laplacian on $N+1$ vertices. The trial vector $\cos(\pi(t+1/2)/(N+1))$ has zero sum and so is orthogonal to the whole kernel. Its quotient is $2-2\cos(\pi/(N+1))$.

**Diagnostics.** The third test confirms $g_N$ and the upper bound on scalar paths for several $d$ and $\delta$. Independently I built the full path with $\dim K=2,3$, random unitary hops and an extra orthogonal terminal label and found the kernel of dimension $\dim K$ and the first positive level above $g_N$. These are checks and not part of the review argument.

**Accepted scope.** As stated, with a marked block and finite auxiliary letters, gap bound $g_N\sim\delta^2N^{-2}$, illegal bound one, and the embedding into a generating site deferred to L7 §2.
