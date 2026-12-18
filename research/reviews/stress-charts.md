# Independent review of R35

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [stress-charts.md](../stress-charts.md) at SHA-256 `39c860d0f599bad3489a1d14bb63815d619abcbcebb54dd3151a63592a68cc04`.*

**Verdict.** R35.1, R35.2 and R35.3 are accepted, conditional on the R33 tests (1) and (3) at the same $\lambda$ on both sequences (for R35.3 along all sizes), R34 §§1–3 and the A77 comparison extraction. One clarification is needed in the inputs of §1, recorded below. It does not change any statement.

## Findings by step

- **§1 inputs (clarification).** $\delta$ uses $a(1)$ and $a(x)$, so the comparison extraction must also be one on which the A60.2 limit exists. A60.2 provides such a subsequence with locally uniform convergence, so $l_n/n\to x$ gives $n(\Lambda_{l_n}-f_{\rm bulk}l_n)\to a(x)$ by continuity. §3 states this explicitly. §1 should as well.
- **§1 ⟨1⟩1 (unbounded generator comparison).** With $E_m=L^+_m+L^-_{-m}$ from R33.3 step 2, $-iX(f)=\sum_m\widehat f_mE_m$ with the scalar only in $E_0=H$, so the word in (2) is the finite smearing with subtraction $\lambda n\Lambda_n\langle f\rangle$. Aliased indices $m\in n\mathbb Z\setminus\{0\}$ carry an unsubtracted scalar of order $n^2$, killed by rapid decay of $\widehat f_m$ inside the R32.2 tail bound. In ⟨2⟩2 the identity $(A_n\pm i)^{-1}V_n(-iX\pm i)\xi-V_n\xi=(A_n\pm i)^{-1}[V_n(-iX\pm i)\xi-(A_n\pm i)V_n\xi]$ with the core property of the finite energy span (R34.1 step 3) gives strong resolvent convergence on $G$. The cutoff estimate in ⟨2⟩QED is correct, since $\|A_nV_n\xi\|$ is bounded along the sequence. Correct.
- **§1 ⟨1⟩2 (scaling factors).** I checked $\lambda l f_{x_n}(2\pi j/l)=\lambda nf(2\pi j/n)$ and $\langle f_{x_n}\rangle=\langle f\rangle/x_n^2$. The difference of subtractions is $\lambda n(\Lambda_n-\Lambda_l/x_n)\langle f\rangle=\lambda(a(1)-a(x)/x_n)\langle f\rangle+o(1)$ because $f_{\rm bulk}n-f_{\rm bulk}l/x_n=0$ exactly. Correct.
- **§1 ⟨1⟩QED.** The sandwich by representatives $Q_n$ of $P$ kills the complement on both rings, since $\Phi(P)=P'$ by A77.1, and unitarity of $e^{isA_n}$ carries approximate inputs. A62.1 applied to the one common word identifies $\phi(e^{sX(f)})$. Correct.
- **§2 ⟨1⟩1 (commutator cocycles).** I recomputed from R11 I1 with $X(f)=\pi(f,\check f)$ and $Y(f)=\pi(f,-\check f)$. The reflected brackets are $[\check f,\check g]=-\check b$ and $[-\check f,\check g]=\check b$, and $\omega(\check f,\check g)=-\omega(f,g)$. With $c^+=c^-$ this gives (4) exactly. Correct.
- **§2 ⟨1⟩2 (product formulas).** The second-order expansion with unexpanded unitary left factors gives one-step error $O(r^3)$, with constants from R11 I2 applied to $A^iB^j\xi$. Telescoping against $e^{r^2C}$ needs the orbit $e^{\tau C}\xi$, $0\le\tau\le s$, bounded in each seminorm, which R11 I3 supplies. Then $k\cdot O((s/k)^{3/2})\to0$. Correct. The same argument covers finite sums, as used later in R37.
- **§2 ⟨1⟩3.** Phases cancel in the group commutator and normality passes bounded strong limits. The chain rule gives $b_x$. The construction $f=g\int_{-\infty}^tb$ gives $f'g-fg'=g^2b=b$ with $f$ compactly supported in $I$. Correct.
- **§2 ⟨1⟩QED.** I verified $\langle(f_x''+f_x)g_x'\rangle=\langle(f''+x^{-2}f)g'\rangle$ and $\langle b\rangle=-2\langle fg'\rangle$. With $g=f'$ the two forms are $\int(f'')^2$ and $-\int(f')^2$, whose ratio scales as the inverse square width, so they are independent. This forces $c=c'$ and $\delta=\frac c{12}(1-x^{-2})$. Correct.
- **§3 ⟨1⟩1 and QED.** A60.2 gives $c_0/x\le a(x)\le C_*/x$, so $a(x)/x\to0$, and the source $a(1),c$ do not depend on the auxiliary extraction. The subsequence criterion for (5) is valid because A60.2 bounds $n(\Lambda_n-f_{\rm bulk}n)$ and R33.3 identifies $c$ along each R33 extraction. Correct. As a consistency check, $\lambda a(1)=c/12$ matches the standard Casimir correction with $\lambda=1/(2\pi v)$.

## Scope of acceptance

Accepted as stated. R35.1–2 hold for each fixed $x>0$ on the comparison extraction. R35.3 requires the two R33 tests along all sizes at one $\lambda$. No step proves either test.
