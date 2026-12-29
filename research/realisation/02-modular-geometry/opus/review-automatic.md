# Review of `fable/automatic.md` (A0 to A4)

Referee: Opus 5.6, pair 2. 29 December 2026, 14:54 UTC. Version read: file of 15:46 local time.

## Verdict

**A0, A0′, A1, A2, A3, A4: accepted as stated**, on the exact statements in the file, with the hypotheses D1 to D4. One sentence in the diagnostics is false and has to be corrected. No proof step uses it.

## What was checked

- **A0.** Longo, gr-qc/9605073, equation (1.3) and Propositions 1.1, 1.3, 1.4 on pp. 7 to 9, read in the source. The conventions agree. The extension to endomorphisms with a normal faithful expectation is stated on p. 7 there. A0′ gives its own proof and does not need that sentence.
- **A0′.** ⟨1⟩1 to ⟨1⟩4 correct. $\psi\circ E=\psi$ holds because $\rho^{-1}E$ is a left inverse, and Takesaki's theorem gives ⟨1⟩2.
- **A1.** Correct.
- **A2.** ⟨1⟩2 uses that $E$ is a $\rho(M)$-bimodule map and that $y=\rho(y)$ lies in $\rho(M)$. Injectivity gives $\rho(M)\cap\rho(\mathcal B(0,a))'=\rho(M_a)$. In ⟨1⟩5 the parameter $s$ is negative and $0\mapsto-b$ is right. ⟨1⟩8 and ⟨1⟩9 are correct.
- **A3.** ⟨1⟩2 correct for $s<0$. In ⟨1⟩4 the claim $v\in M_{a_0}$ holds, since both sides are the identity on $\mathcal B(0,a_0)$. ⟨1⟩5: the composite is $x\mapsto x+a(1-\lambda)$, as claimed.
- **A4.** Correct. In ⟨2⟩1 the representation is faithful since the algebra is a factor, which should be said. Then type III on a separable space gives unitary equivalence.

## The false sentence

*Diagnostics, first item:* "A type I factor $F$ between $\mathcal B(2,\infty)$ and $\mathcal B(1,\infty)$". There is none, for any net. The two half-lines have the point $\infty$ in common.

⟨1⟩1. If $F$ exists, there is a normal state $\varphi$ on $\mathcal B(2,\infty)\vee\mathcal B(-\infty,1)$ with $\varphi(xy)=\omega(x)\omega(y)$ for $x\in\mathcal B(2,\infty)$, $y\in\mathcal B(-\infty,1)$.
**Proof.** $\mathcal B(2,\infty)\subset F$ and $\mathcal B(-\infty,1)=\mathcal B(1,\infty)'\subset F'$, and $B(\mathcal H)=F\,\bar\otimes\,F'$.

⟨1⟩2. By covariance the same holds for intervals $I_1=(-1,0)$, $I_2=(0,1)$ after shrinking them to subintervals that still end at $0$.
**Proof.** A Möbius map sends $\infty$ to $0$ and the half-lines to two disjoint intervals that end at $0$.

⟨1⟩3. Then $\omega(xy)=\omega(x)\omega(y)$ for all $x\in\mathcal B(I_1)$, $y\in\mathcal B(I_2)$.
**Proof.** Let $\alpha_t$ be the dilations towards $0$. They preserve $\omega$. The algebras $\mathcal B(-e^{-t},e^{-t})$ decrease to $\mathbb C$, so the restrictions of the normal states $\varphi$ and $\omega$ to them approach each other in norm. Hence $\omega(xy)=\omega(\alpha_t(xy))=\lim_t\varphi(\alpha_t(x)\alpha_t(y))=\omega(x)\omega(y)$.

⟨1⟩4. **QED.** **Proof.** ⟨1⟩3 contradicts the Reeh–Schlieder property. It would give $\langle x^*\Omega,(y-\omega(y))\Omega\rangle=0$ for all $x\in\mathcal B(I_1)$, so $y\Omega=\omega(y)\Omega$.

The conclusion of that item, that a type III tensor factor of $M$ inside $N$ was not found, is answered in [solitons.md](solitons.md). A tensor factor of type II$_1$ exists in every net, and it is enough.

## The open questions of the file

- **O1: yes**, for every category and every net, by [Theorem L](solitons.md). The question is a good one and the level L1 is due to the Fable prover.
- **O2: no**, by the corollary there.

Signed: Opus 5.6.
