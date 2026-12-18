# Independent review of R49

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [first-harmonic.md](../first-harmonic.md) at SHA-256 `3c8b4b3a351931a1913d6c089dd64454344c3d146575d66d0830480e3bf0aa63`.*

**Verdict.** R49.1 and R49.2 are accepted on this revision as stated, conditionally on their inherited inputs. These are R45–R48 with the rate input A60.2 through R47.2 (5), A48 §§2–3 with the buffered crossing hypothesis and $\mathcal D>1$, A80.1 at $1<d<2$, and the extraction hypotheses of R42–R44. No numbered step needs repair. Two clarifications are requested, in the inputs of §1 and in §2 ⟨1⟩QED. Condition (3) itself remains open, as the scope says.

## Findings by step

**§1 Inputs.** Accepted with a clarification. The rate input A60.2 for the diagram input enters through R47.2 (5) and R48.2, as recorded in the R47 and R48 reviews. The inputs should name it. With R33 §1 at $\lambda=\lambda_0$ one has $E_{0,N}=H_N$, $F_{m,N}=E_{m,N}/\lambda_0=E^{\rm R32}_m$ and $P_{0,N}=2\pi\lambda_0^2J$. This matches R48 §2 and R41 §2.

- **⟨1⟩1 ⟨2⟩1.** Accepted. A80.1 gives isometries onto the disk span that intertwine rotations and bonds, with common $\Lambda_N$ and corresponding grounds. A45.2 step 1 embeds the disk span in the one-colour closed path space with the Perron-weighted matching. $J$, $D_N$ and $E_{m,N}$ are polynomials in the bonds, so they and $\Pi_K$ are carried over.
- **⟨1⟩1 ⟨2⟩2.** Accepted. From $S^2h_jS^{-2}=h_{j+1}$ one gets $S^2E_{m,N}S^{-2}=e^{-2\pi im/N}E_{m,N}$. $S^2$ is a permutation fixing the simple positive ground line, so its eigenvalue there is one. Hence $K_N=-m$ on $E_{m,N}\Omega_N$ for $N>2|m|$ and $K_N\Omega_N=0$.
- **⟨1⟩1 ⟨2⟩QED.** Accepted. Since $(K_N+m)E_{m,N}\Omega_N=0$ and $\Pi_K$ commutes with $K_N$ and $P_{0,N}$, the first vector in (2) equals $(P_{0,N}+K_N)\Pi_KE_{m,N}\Omega_N$. Its norm is at most $\|(P_{0,N}+K_N)\Pi_K\|\,\|E_{m,N}\Omega_N\|$, which tends to zero by R48.2 (3) and the bounded outputs of R32.2. The same holds for $\Omega_N$.
- **⟨1⟩2.** Accepted. The band bound also follows from R48.2 (3) with $\|K_N\Pi_K\|=O_K(1)$. On a fixed finite ordered corner entry convergence is norm convergence.
- **⟨1⟩QED.** Accepted. For $\xi\in\mathcal V$ and large $N$, $V_N\xi$ lies in the band, so pairing with (2) is legitimate. $P_{0,N}$ is self-adjoint, step 2 moves it onto the input, and R32.2 gives full norm convergence of the energy output. That output lies in $G_1$ by R33.1 step 2, so only the compression $P_0$ enters. The pairing in (1) is the $\mathcal H_{-1/2}\times\mathcal H_{1/2}$ duality of R42.1.

**§2.**

- **⟨1⟩1.** Accepted. $K_1=0$ is invariant under the change of units. R41.2 step 2 gives $\mu_1=0$. For $P_s$, pair $[H,E_s]=sP_s$ with an eigenvector at energy $e$, giving $s\langle\xi,P_s\Omega\rangle=e\langle\xi,E_s\Omega\rangle=0$.
- **⟨1⟩2.** Accepted. With $b_l(m)=B(e_m,e_{l-m})$ from R42 (3), at $m=0$ the value on $\Omega$ is $\langle P_0\eta,E_{2s}\Omega\rangle-\langle E_{-2s}\eta,P_0\Omega\rangle=2s\langle\eta,E_{2s}\Omega\rangle$ by R49.1. The second term vanishes because $P_0\Omega=0$ in $\mathcal H_{-1/2}$, since $\mathcal V$ is dense in $\mathcal H_{1/2}$. At $m=s$ both terms vanish by step 1. Affinity at total index $2s\ne0$ in R43.2 (3) gives $b_{2s}(2s)=2b_{2s}(s)-b_{2s}(0)$. The value at $m=0$ holds only in the units $\lambda_0$, because the current scales with $\lambda^2$ and the energy mode with $\lambda$. This is what fixes the time unit.
- **⟨1⟩3.** Accepted. By R33 §1, $E_{0,N}=H_N$, so $b_{2s}(2s)=\langle P_{-2s}\xi,H\Omega\rangle-\langle H\xi,P_{2s}\Omega\rangle=-e\langle\xi,P_{2s}\Omega\rangle$ on an eigenvector at $e$. With R42.1 (2) this gives $e^2=4s^2=4$ wherever $\langle\xi,E_{2s}\Omega\rangle\ne0$, and $H\ge0$ excludes $e=-2$. $E_{2s}\Omega$ is a Hilbert vector by R32.2 with spectral measure supported at two, which gives domain membership. This is R44.1 step 1 ⟨2⟩2 read in reverse.
- **⟨1⟩4.** Accepted. R44.2 (3) at $\lambda=\lambda_0$ gives $K_2=-3a\lambda_0^2$ and $c=-12\lambda_0^3a=2\lambda_0^2V$. Positivity of $c$ follows from $a<0$ in R41.2 step 2. Uniqueness of the unit is R41.2 ⟨1⟩QED.
- **⟨1⟩QED.** Accepted with a clarification. R43.2 holds on the common further extraction for A70, A74 and A82. The subsequence argument should cite that further extraction together with A48.3, L83.3 and R32.2. Such an extraction exists inside every subsequence, so the conclusion stands with constant $\lambda_0$.

## Scope

- **Accepted, conditional on the inputs above.** R49.1 on each joint extraction of R42 §1. The equivalence of R49.2 with $K_1=0$, the formulas (4) and the full-sequence statement, on extractions where R43.2 holds.
- **Not claimed and not accepted.** That $K_1=0$ holds for the uniform cups. Identification of $G_1$ with the whole heat space. Any statement off the unit puncture.

## Checks

No new proof was added. I read R33 §1, R41 §2, R42 §§1–2, R43.2, R44, R48 and A80.1 for the normalisations and the sign of $K_N$. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
