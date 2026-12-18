# Independent review of R36

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [stress-rotation.md](../stress-rotation.md) at SHA-256 `ddda1a291fb1fb8dece0858603aa0befe311cf22cb858d68eb18e6464d5836d7`.*

**Verdict.** R36.1 and R36.2 are accepted, conditional on R35 §§1–2 with irrational $x$, the R33 tests on both sequences at one $\lambda$, and A70, A71, A74.3 on common further subsequences. No step fails. One convention remark is recorded for (2).

## Findings by step

- **§1 ⟨1⟩1.** The lattice shift multiplies the $m$-th mode by a phase, which passes to $V(t)E_mV(-t)=e^{-imt}E_m$ on the energy span through the R32.2 window bound. R33.1 (2) at $m=1,n=-1$ gives $[E_1,E_{-1}]=-2P_0$, which is therefore invariant. Both groups preserve the finite energy blocks, so they commute. Correct.
- **§1 ⟨1⟩2.** For $V$ this is A77.1 (1) in radians. For $R$ the local flow $e^{tY(f)}$ with $f=1$ near $\overline J$ agrees on $B(J)$ with the rotation by W36 Lemmas 3–4, and $f_x=1/x$ near $\overline J/x$ gives $R'(t/x)$ on the target. R35.2 (3) gives exact intertwining with no phase. The iteration in ⟨2⟩QED is valid because $D(t)$ preserves $B(J)$ and is a group by step 1. Correct.
- **§1 ⟨1⟩3 (irrational period).** $D(2\pi)=1$ on $G_1$ since $V(2\pi)|_{G_1}=\omega_1=1$ (A74.3) and $R(2\pi)$ acts trivially on the neutral net (R31.2) and fixes $\Omega$. By (1), $\operatorname{Ad}D(t)|_{B(J)}=\phi^{-1}\operatorname{Ad}D'(t/x)\phi$ also has period $2\pi x$. The periods $2\pi\mathbb Z+2\pi x\mathbb Z$ are dense and the action is pointwise strongly continuous, so it is trivial. Cyclicity of $\Omega$ for $B(J)$ (A66.3) gives $D(t)=1$ on $G_1$. Correct.
- **§1 ⟨1⟩QED.** Both motions carry joint time-zero algebras to the same translates, and the unit restriction is injective (R34.3 step 1), so $D(t)$ commutes with every joint time-zero algebra. Circle irreducibility in A72.2 makes it scalar on each $G_p$. Correct.
- **§2 ⟨1⟩1 (simultaneous family transport).** ⟨2⟩1 translates one common coupon by integers with no support crossing the cut and uses the A68.2 step 3 representatives to vanish off the components. In ⟨2⟩2 the quotient of the local flow by the global rotation fixes neighbourhoods of the enlarged supports. Its joint implementer lies up to scalar in the joint exterior algebra (W36 Lemma 3 with R34.1), the family intertwines that algebra, and the scalar cancels because it is one phase on the joint space. The result is again a coupon-implemented family by A70.3, so A70.2 uniqueness applies. Correct.
- **§2 ⟨1⟩2 (fusion).** The new unit-input endpoint is $e^{it\kappa_p}U_p$, so uniqueness forces the same factor on every coordinate. The coordinate $T_{q,v}$ is nonzero for present $q$ and $w$ because $T_q$ is onto $G_{pq}$ by A71.1. Comparing over an interval of $t$ gives $\kappa_w=\kappa_p+\kappa_q$. Correct.
- **§2 ⟨1⟩QED.** A chain of constituents $w_k$ of $p^k$ has $\kappa_{w_k}=k\kappa_p$, and a repeat among finitely many present labels forces $\kappa_p=0$. Then $R=V$ on each $G_p$ and A74.3 (3) gives $R(2\pi)|_{G_p}=\omega_p$. Correct. For the spectral inclusion in (2), the reading $R(t)=e^{it(L^+_0-L^-_0)}$ is assumed. With the opposite sign convention the inclusion reads $-s_p+\mathbb Z$. The full-turn identity is convention independent.

## Scope of acceptance

Accepted as stated, on vacuum components and for present labels. The pairing with $\lfloor\sqrt2n\rfloor$ in the scope requires the R33 tests on that second sequence too, which the R35 §3 hypothesis supplies. No claim is made about representations of the net outside the punctures.
