# Independent review of R64

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [virasoro-content.md](../virasoro-content.md) at SHA-256 `e0cdcdac29ac978cf7b957c5eba2ead9f28bf816a42906999c4a4e21ee9208e9`.*

**Verdict.** R64.1 and R64.2 are accepted on this revision with the conditional scope below. No numbered step needs repair. I tried to break the heat normalisation in (1), the exact cancellation of the bulk and Casimir exponentials in the double ring, the identification of the two extractions and the finiteness of the decomposition. Each survives. Lemma V1 below writes out the exponent bookkeeping of §2 ⟨1⟩QED, since the absolute coefficient depends on it.

## Findings by step

- **Inputs §1.** Accepted. In the Tokyo version of Kawahigashi and Longo, *Noncommutative Spectral Invariants*, the definition of a modular net and the statement that $\operatorname{Vir}_c$ with $c<1$ is modular are on p. 11, Proposition 3 is on p. 11 and Corollary 5 on p. 12. I could not check the arXiv pagination cited as p. 10. The proof of Proposition 3 gives $\operatorname{Tr}e^{-2\pi tL_0}\sim S_{00}e^{\pi c/(12t)}$ as a ratio tending to one with $S_{00}=\mu^{-1/2}$, and Corollary 5 multiplies by $d(\rho)$. With $\beta=2\pi t$ one has $\pi c/(12t)=\pi^2c/(6\beta)$, so the displayed chiral limit $d_i^{\rm Vir}/\sqrt\mu$ is exactly what is proved. The factor $e^{-\pi c t/12}$ tends to one. Kawahigashi and Longo, Annals, Corollary 3.4 is on p. 507 and Corollary 3.6 on p. 509. Carpi (28)–(31) are on pp. 10–11 and (31) is the defining property of the representation $\pi^c_h$. The local copy of Wassermann is an excerpt with different pagination. It contains the FQS theorem giving the finite list $h_{p,q}$ at fixed $c=1-6/(m(m+1))$, which is what ⟨1⟩2 uses.
- **§1 ⟨1⟩1 ⟨2⟩1.** Accepted. For a joint highest weight vector the Gram form on $L^+_{-I}L^-_{-J}v$ factorises because the two Virasoro actions commute and are adjoint on the span (R33.3, R34.1). The radical of a tensor product of positive semidefinite forms is the sum of the two radicals, so the cyclic module is $L(c,h)\otimes L(c,\bar h)$. Positivity then puts $h,\bar h$ in the FQS list.
- **§1 ⟨1⟩1 ⟨2⟩2.** Accepted. If $\xi$ at level $E$ is orthogonal to the earlier modules then $\langle w,L^\pm_n\xi\rangle=\langle L^\pm_{-n}w,\xi\rangle=0$ for $w$ in the earlier modules at level $E-n$, and those span that level by induction. The levels are well ordered by A48.2–3.
- **§1 ⟨1⟩1 ⟨2⟩QED.** Accepted. For orthogonal highest weight vectors of equal weights every Gram entry is a scalar times $\langle v,w\rangle=0$.
- **§1 ⟨1⟩2.** Accepted. Every starting vector has energy at most $2\max h_{p,q}$ by R34.1, so the number of summands is at most the dimension of that band. The vacuum pair is the unique pair with zero energy. In the unit puncture the ground is simple. In charged punctures A48.2 excludes zero energy.
- **§1 ⟨1⟩3.** Accepted. R34.1 ⟨1⟩3 gives essential self-adjointness on the finite energy span, so the finite direct sum of Carpi closures equals the physical closure. Carpi (31) and (28) then give a locally normal representation of each chiral factor, and the spatial tensor product of two normal representations is normal on $A(I)\bar\otimes A(-I)$. Membership of the exponentials in the physical algebra on $I$ is R34.1 with the second ray reflected.
- **§1 ⟨1⟩QED.** Accepted. The trace is $\sum b^z_{ij}\chi_i(\beta)\chi_j(\beta)$ because $H_z=L^+_0+L^-_0$ on the whole space. Each product contributes $d_id_j/\mu$ times $e^{\pi^2c/(3\beta)}$.
- **§2 ⟨1⟩1.** Accepted. A52.2 gives $g^l_w=\operatorname{Tr}R^l_w$ exactly, with $R_1$ independent of $l$ at fixed $M,h$. A60.1 gives $g_1=\mathcal D^{-1}\sum_zd_zf_z$ with no further normalisation, and A53.2 step 1 passes both readings to the mesh limit. In A56.1 the projection $P_M$ has rank one and $S_1^l-P_M\ge0$, so $\operatorname{Tr}S_1^l\in[1,1+a_M(l)]$ with $\limsup_Ma_M(l)\le Ke^{-cl/T}$. At fixed $M$ the ratio $(\operatorname{Tr}S_1^n)^2/\operatorname{Tr}S_1^{2n}$ lies in $[(1+a_M(2n))^{-1},(1+a_M(n))^2]$, and its mesh limit is $G_1(n,T)^2/G_1(2n,T)$ since both limits are positive. This gives (3).
- **§2 ⟨1⟩2.** Accepted. With $H_{z,l}=\lambda_0l(\Lambda_l-L_{z,l})$ and $T=\lambda_0\beta n$ the heat parameters are $\beta$ at $l=n$ and $\beta/2$ at $l=2n$. The residual exponents are $T(\Lambda_n-fn)\to\beta c/12$ and $T(\Lambda_{2n}-2fn)\to\beta c/24$ by R53.1 on the full sequence, and $e^{-2Tfn}$ cancels exactly between $G_1(n,T)^2$ and $G_1(2n,T)$. The thresholds of A56.1 hold once $\beta\le1/(L_0\lambda_0)$ and $n$ is large. Trace convergence is A48.3. The crux is that the limits along $n$ and along $2n$ have the same traces in **every** puncture. This is the final bullet of R63.2, whose comparison maps $F_z$ of R37.2 intertwine physical time in the same energy units on every component. Without it one would only get $K_n^2=K_{2n}$ for the two coefficients, which does not fix either. The study cites R63.2 and R37.2 for this and I accept it on that basis. A clarification naming the final bullet of R63.2 would help the reader.
- **§2 ⟨1⟩3.** Accepted. A48.2 (3) holds for fixed small $\tau=\lambda_0\beta$ with large size first, and A48.3 transfers it to the physical traces. Then $\sum_zd_z^2=\mathcal D^2$ by L3 §2, and the factor $e^{\beta c/12}$ tends to one.
- **§2 ⟨1⟩QED.** Accepted, with the bookkeeping of Lemma V1. The final line for general $z$ is $\lim e^{-\pi^2c/(3\beta)}Z_z=d_z\,d(\Pi_1)/\mu=d_z/\mathcal D$.

## Lemma V1, written by the reviewer

**Inputs.** A function $Y:(0,\beta_0]\to(0,\infty)$ with $K(\beta)=e^{-\pi^2c/(3\beta)}Y(\beta)\to K_*\in(0,\infty)$ and $Y(\beta)^2/Y(\beta/2)\to1$ as $\beta\downarrow0$, for a fixed real $c$.

**Output.** $K_*=1$.

⟨1⟩1. For every $\beta$, $Y(\beta)^2/Y(\beta/2)=K(\beta)^2/K(\beta/2)$.
**Proof.** $Y(\beta)^2=K(\beta)^2e^{2\pi^2c/(3\beta)}$ and $Y(\beta/2)=K(\beta/2)e^{\pi^2c/(3\cdot\beta/2)}=K(\beta/2)e^{2\pi^2c/(3\beta)}$.

⟨1⟩2. $K(\beta)^2/K(\beta/2)\to K_*$.
**Proof.** Both $K(\beta)$ and $K(\beta/2)$ tend to $K_*>0$.

⟨1⟩3. QED.
**Proof.** By ⟨1⟩1 the two limits in ⟨1⟩2 and in the hypothesis are of the same function, so $K_*=1$.

In R64 the hypotheses are supplied by §2 ⟨1⟩2 and ⟨1⟩3, with $K_*=\mathcal D\,d(\Pi_1)/\mu>0$ by the vacuum pair. Step ⟨1⟩1 holds for any exponent of the form $a/\beta$. The double ring therefore fixes the prefactor alone, and the exponent rests entirely on (1) and its chiral source.

## Diagnostic

No numerical run of the chain. As an arithmetic sanity check of (2), take a Temperley–Lieb input whose category $\mathcal C$ is the even part of $SU(2)_{h-1}$. Then $\mu/\mathcal D$ equals the global dimension $h/(2\sin^2(\pi/h))$ of $SU(2)_{h-2}$, which I evaluated as $2,4,7.236$ at $h=3,4,5$. For $h=4$ and the Fibonacci resolution this is $d(\Pi_1)=4$, matched for instance by the pairs $(0,0),(3/2,3/2),(7/16,7/16)$ of dimensions $1,1,2$. For $h=3$ it is $2$, matched by $(0,0),(1/2,1/2)$. These are consistency checks only and do not identify the multiplicities.

## Scope of acceptance

R64.1 is accepted on every joint extraction of R63.2 and in every puncture, conditional on R63.2 and through it on A60.2, the six-vertex theorem of R47.1, Evans via A49.1 and Wassermann via R61.1, and additionally on R33.3, R34.1, A48.2–3, R61.3 step 4 and the cited theorems of Kawahigashi and Longo and of Carpi. R64.2 is accepted under the same conditions together with A52.2, A53.2, A56.1, A60.1, R53.1, L3 §2 and the final bullet of R63.2 with R37.2. Nothing is rejected. The study's own scope stands. The result fixes $d(\Pi_z)$ and not the individual multiplicities $b^z_{ij}$.
