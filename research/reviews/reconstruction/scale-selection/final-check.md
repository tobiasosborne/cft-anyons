# Final referee check of PR136

22 December 2026 · GPT-6.2 Sol

- Part I `b8f270b016217e0c459c0ff9fdb3688fb83d4de28068eb7278eb1a2a60db5e03`. [Response](../../../reconstruction/scale-selection/response.md)
- Part II `fe537828582abfcf6988b310698069e00b9436036f6ebaae803098d38db78458`. [Vacuum](../../../reconstruction/scale-selection/vacuum.md)

| Output | Verdict |
|---|---|
| A, B, C | Accepted, each carried over. |
| D | Accepted, carried over with the revised harmonic sampling. |
| D′ | Accepted, carried over with the revised sampling and the explicit harmonic fraction. |
| E | Items 1–3 accepted, carried over. Items 2–3 use the revised sampling, and item 3 requires $a_+<g_-$. |
| F | Accepted, carried over with the revised sampling. |
| G | Accepted, carried over. The zero interaction gives zero response. |
| H | Items 1–4 accepted with the endpoint repair incorporated. |
| I | Items 1–3 accepted, including the new bounded-shift estimate. |

1. **Remark · diffs.** The baselines match the signed SHA-256 prefixes `83f0c9b9` and `8eb959bf`. Part I changes the introduction, reading of B, §§7–8 and the words “by harmonic weight” in D′ ⟨1⟩1. That is exactly the measure in the Markov bound from D ⟨1⟩3/⟨2⟩1. Part II changes the introduction, the zero case in §1, H ⟨1⟩2/⟨2⟩2 and its ⟨2⟩QED, the statement of I and its ⟨1⟩1 heading and ⟨1⟩QED, and the reading, open questions and diagnostic prose in §§4–6. I ⟨1⟩2 is new. Every other numbered step and justification is byte-identical. [Part I recheck](response-recheck.md) · [Part II first report](vacuum-review.md)

2. **Remark · part II §1 and H ⟨1⟩2/⟨2⟩2–QED.** The zero case bypasses division by $v_*=0$. The weighted pushforward has endpoint multipliers $N_j/\varepsilon_j^2$ and $1$. A grid point tending to one bounds its mass by $2K$. Choose $\kappa$ before extracting separately for each $b$, and use the same weak limit at every $a$ for that $b$. With $x_j=N_j\varepsilon_j$, the two error terms are $O(x_j\varepsilon_j^{-4}e^{-cx_j})$ and $O(N_j^4e^{-N_j/2})$. Both vanish by (5). For every $t<b/v_*^2$, the preimage of $[0,t)$ lies below $\eta_0$ for a fixed sufficiently small $\delta>0$. Portmanteau applies because $[0,t)$ is open in the compactification.

3. **Remark · H ⟨1⟩3–5 and ⟨1⟩QED.** Expanding the spatial resolvent gives $p_j=\int Y^{-j-1}dm_b$. The moment bound gives normal convergence on smaller disks and continuity of the coefficients by uniqueness of the analytic limit. Once $\pi_0$ is constant, $b\to\infty$ identifies it with $c(a)$. Starting with $H_1=b(\Psi-p_0)$, the Taylor tail in (8) tends to zero at fixed $a$ as $b\to\infty$. Monotone convergence gives the finite moment $a^i\pi_i$ before the subtraction $H_{i+1}=b(a^i\pi_i-H_i)$. The positive integrand then makes $\pi_j=\lim_{a\downarrow0}a^{-j}H_j$ nondecreasing. Invariance makes each signed monotone increment vanish almost surely. A countable intersection over rational tests followed by monotonicity fixes every coefficient. The Taylor identity extends through $a>0$ by spatial analyticity. The spatial form permits $p_0+q(b)a/(a+b/u^2)$ with a positive bounded log-periodic $q$. Temporal monotonicity of $\pi_1=u^2q(b)$ forces $q$ to be constant. Any periodic orbit would carry an invariant probability and hence consist of fixed profiles. The speed pushforward and uniqueness of the temporal transform give H4.

4. **Remark · I ⟨1⟩1–QED.** Fixed shifts change the occupation averages by $O(|\sigma|/|I_j|)$. Unbounded sampled $s$ satisfy (5), and bounded $s$ have vanishing relative length. Apply Portmanteau to shrinking closed neighbourhoods of $\mathfrak M$ and then H3–H4. Joint continuity follows because bounded dilations of a compact argument set stay in a compact set. The maximum over shifts is continuous, and compactness supplies a single $\delta$ for each $R,\gamma$. The discarded $2\log\log n$ is negligible. Each window of one fixed period containing an excursion of fixed amplitude has a bounded-shift change of at least half that amplitude from every point in the window. The conclusion permits slow drift in the profile topology.

5. **Remark · part II introduction and §§4–6, part I changed prose.** Commuting terms give zero, a uniform active gap gives a constant, several speeds can add, and the temporal response below rescaled squared energy $r$ is bounded by $Kr/b$. The Fourier multiplier is bounded by $k^2$ in modulus after removal of the contact polynomial, and the $3u/\pi$ kernel is pointwise for $x\ne0$. Finiteness of the central-charge measure's total mass is unproved, and the Casimir reading is conditional on identifying a conformal component. The one-speed equality is Cauchy–Schwarz for the moments of $M$. The static identity uses a simple joint ground and $\omega\downarrow0$ at fixed $n$. The ring comparison remains conjectural. Part I’s revised discussion respects the harmonic sampling and the gap condition.

6. **Repair needed in prose and diagnostics only · part II introduction (“The mechanism”) and §6, part I §7 (“The remaining question”).** Lattice spatial monotonicity uses $\chi_n/a(k)$. The $k^2$ denominator applies in the scaling limit. The quoted exact contact term is $0.774247\ldots$, giving $0.7742$ and profile entries $1.0360,0.8790,0.8050$ at the printed precision. The retained phrase “uses only spectral positivity” overstates the scope of part I’s argument, which also uses PR10 and the heat and gap hypotheses.

**Signed GPT-6.2 Sol.** I verified the full diff, the revised part II steps and I in full, independently rederived H ⟨1⟩3–5, and checked the stated interpretations and part I wording on the hashes above. G and the unchanged part I proofs carry the prior reviews. I checked the diagnostic normalisations without rerunning the finite-ring sums. The ring conjecture and the proposed extension to other densities remain open.
