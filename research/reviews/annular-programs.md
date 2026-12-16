# Referee questions for L8

*16 December 2026. Writer’s record for [L8](../annular-programs.md). Independent review pending.*

Check the location of the program label, conditional terms including scalars, the action across the mark, code defects and the exact compression in (2). Check the gap exponent, polar identification and Duhamel estimates for an exponentially growing number of levels and signed summands. Try to break the uniform observable comparison on arcs away from the mark. Distinguish that assertion from a circle quotient.

## Independent assessment — 16 December 2026

This review is conditional on L7, which I accept in the scope recorded in
[its review](annular-selector.md). I checked L8 as an abstract spectral
lemma about $A+B$ with $A=n^{2p+20}H^{\rm sel}_n\otimes1$ on
clock$\,\otimes\,$spin, plus the categorical statements that the terms of
$B_n$ are local morphisms and that (2) is exact.

**Exact program hypotheses.** These must be read whole, because the heat
claim (4) fails without them: each $K_{q,n}=\sum_y k_{q,y,n}$ acts on
$S^{\otimes n}$ for one spin space $S$ per ordinary block — of dimension
fixed independently of $n$, which is what makes the block size fixed and
the full dimension $O(C_1^n)$; each $k_{q,y,n}$ is self-adjoint, supported
within $r_n=o(n)$ of $y$ in the cyclic spin order, and
$\sum_y\|k_{q,y,n}\|\le Cn^p$; the $K_{q,n}$ have a common lower bound
independent of $n$; and $\operatorname{Tr}e^{-tK_{q,n}}$ is bounded
uniformly in $n$ at every fixed $t>0$. No positivity, commutativity,
translation invariance or spectral gap is assumed for the programs
themselves. These are inputs supplied from outside; nothing here derives
them from $\mathcal C$.

**Where the label lives, scalars, seam, defects.** Tensoring every clock
letter with $S$ is tensoring with a multiplicity space; the code Hilbert
space is canonically clock$\,\otimes\,S^{\otimes n}$, and the A1 bend is
block-diagonal in the multiplicity indices (the dual functor is additive),
so it permutes spin factors without mixing them. The lift $\hat k$ is the
endomorphism that is the identity on each letter object and the given
matrix on the multiplicity indices. For support wrapping past the mark,
the arc includes the mark block with the identity morphism; by the same
full-turn commutation as in L7 (and naturality, A1 item 2) its action in
the cut is still $1_{\rm clock}\otimes k$. The product
$E_{q,y}\hat k_{q,y,n}$ is then a self-adjoint endomorphism of the blocks
in its support — $E_{q,y}$ is a letter projection and commutes with $\hat
k$ — of range $O(1+r_n)$ blocks. Identity parts of $k_{q,y,n}$ are handled
correctly *only because they are part of the term*:
$E_{q,y}(c\,1)$ contributes $c$ times the head probability, rescaled to
$c$; a scalar shift of $K_{q,n}$ not distributed into the $k$'s would not
be reproduced, and the study does not claim otherwise. On unused
embedding summands the terms are zero on the defect components and
preserve letters, so the code and its complement are invariant under
$B_n$; on the complement $A\ge n^{2p+20}$ from the defect penalties, far
above the $\Gamma_n$ used below.

**Compression.** For simple $z$, $\eta_{z,n}$ has a head $H_q$ at $y$
only for $q=z$, with probability $\delta^2/Z_n$ in each of its $n$ head
components and none in the idle or final components. Since $\hat k$ acts
as identity on the clock, $U_n^*E_{q,y}\hat k_{q,y,n}U_n$ equals
$\delta_{qz}(\delta^2/Z_n)k_{z,y,n}$ with no cross terms between clock
components, and the prefactor $Z_n/\delta^2$ makes
$U_n^*B_nU_n=K_{z,n}$ exact, for signed and noncommuting terms alike.
Also $\|B_n\|\le(Z_n/\delta^2)\sum_{q,y}\|k_{q,y,n}\|=O(n^{p+4})=:\beta_n$
by the triangle inequality alone, the finite candidate list absorbed in
the constant, and L7 (6) at $\delta=n^{-2}$ gives
$A\ge c'n^{2p+20}n^{-6}(1-P)=c'n^{2p+14}(1-P)=:\Gamma_n(1-P)$.

**Polar estimate.** This is the step most likely to hide a dimension
factor; there is none. By min–max applied with the subspace $P$ and with
$P^\perp$, the lowest $\operatorname{rank}P$ eigenvalues of
$\mathsf K_n=A+B_n$ lie in $[-\beta_n,\beta_n]$ and the rest are
$\ge\Gamma_n-\beta_n$. Let $Q$ be their spectral projection. Since $P$ is
the kernel projection of the self-adjoint $A$, $A$ preserves $P^\perp$
with spectrum $\ge\Gamma_n$ there, so
$\|(1-P)Q\|\le\Gamma_n^{-1}\|AQ\|\le\Gamma_n^{-1}(\|\mathsf K_nQ\|+\|B_n\|)
\le2\beta_n/\Gamma_n$, using $\|\mathsf K_nQ\|\le\beta_n$. Equal finite rank
gives the same bound for $\|(1-Q)P\|$, whence $U_n^*QU_n\ge1-O(\beta_n^2/
\Gamma_n^2)$ is invertible and the polar isometry
$V=QU_n(U_n^*QU_n)^{-1/2}$ satisfies $\|V-U_n\|=O(\beta_n/\Gamma_n)$ in
operator norm, dimension-free. Finally $U_n^*\mathsf K_n=U_n^*B_n$ gives
$\|V^*\mathsf K_nV-K_{z,n}\|\le\|V-U_n\|\,\|\mathsf K_nV\|+\|B_n\|\,\|V-U_n\|
=O(\beta_n^2/\Gamma_n)=O(n^{2p+8}/n^{2p+14})=O(n^{-6})$, as claimed in (3).
Leakage out of $P$ is real — the test below exhibits it — but it is
exactly what the gap controls; invariance of $P$ is never assumed.

**Heat.** On $Q^\perp$ the trace norm of the heat is at most
$C_1^ne^{-t(\Gamma_n-\beta_n)}$: the dimension bound is legitimate
because $\operatorname{Hom}(a,W^{\otimes n})$ for a fixed block object
$W$ grows at most exponentially (total simple multiplicity multiplies by
a fixed finite factor per tensorand). On $Q$, the effective operator is
within $\varepsilon_n=O(n^{-6})$ in operator norm of $K_{z,n}$; by Weyl
interlacing every ordered eigenvalue moves by $\le\varepsilon_n$, so the
effective heat traces inherit the assumed uniform bounds (for times in
$[t/2,t]$ use the common lower bound to compare with $t/2$). Duhamel with
the integral split at $t/2$ then bounds the trace-norm difference of the
two heats by $O_t(\varepsilon_n)$: in the integrand one heat factor
always has time $\ge t/2$ and carries the trace norm, the other carries
only an operator norm via the lower bound, and
$\|XYZ\|_1\le\|X\|_1\|Y\|\|Z\|$ lets the trace sit on either factor.
Replacing $V$ by $U_n$ and by the idle isometry $D_{z,n}$ on each side
costs $O(\|V-D_{z,n}\|)$ times the uniform trace, and
$\|U_n-D_{z,n}\|=\|\eta_{z,n}-e_{\rm idle}\|=O(\sqrt n\delta)=O(n^{-3/2})$.
This proves (4). The exponentially many levels enter only through the
assumed heat-trace bound; without that hypothesis the conclusion is
false in general (operator-norm closeness times exponentially many
states), which is why the hypothesis list above is part of the claim.

**The operator test in §3.** This is a separate, weaker statement with
its own hypotheses: $X$ is one fixed local morphism on an arc of ordinary
blocks not containing the mark. There the A1 action is plain
postcomposition independent of $z$, the mark factor of $D_{z,n}$
contributes only its unit norm, and $D_{z,n}^*X_zD_{z,n}$ is the
$R\!\to\!R$ diagonal block of $X$ — a spin matrix built from the ordinary
blocks alone, hence the same for every $z$. Two warnings, both consistent
with the text. First, for a product $XY$ the statement is about the
$R\!\to\!R$ block of the *composite morphism*, which sums over
intermediate letters $L_q,H_q$ inside the arc; it is not multiplicativity
$D^*XYD=(D^*XD)(D^*YD)$, and no circle quotient is proved here. Second,
the statement is false through the mark: the one-block projection onto
$B_q^0$ at the mark compresses to $\delta_{qz}$ on the idle image, an
explicit counterexample to any extension across the mark. The $o(1)$
version on the true low band needs $\sup_n\|X_n\|<\infty$ (norm as an
operator on $K_z$, bounded by the $C^*$-norm in
$\operatorname{End}$ of the arc), and then follows from
$\|V-D_{z,n}\|=o(1)$.

**Diagnostics actually run.** `python3 -B -m unittest
tests.test_annular_selector` passes; its signed noncommuting program test
verifies exact compression, nonzero leakage at finite coupling, and
eigenvalue convergence improving by the expected factor between two
coupling scales. I ran no full suite (coordinator's instruction) and no
new large computation: the estimates above are operator-norm arguments
whose exponents I recomputed by hand.

**Verdict.** Accept L8 conditional on L7 and on the program hypotheses
listed above, with the spin space read as fixed independently of $n$:
one common local Hamiltonian (1), exact compression (2), effective
operator error $O(n^{-6})$ with no dimension factor, and trace-norm heat
convergence (4). Accept §3 only in the scoped form stated: equality of
idle compressions on arcs away from the mark, for uniformly bounded
morphisms, with no multiplicativity and no statement through the mark.
The marked block, ancillary copies and growing couplings are part of the
construction, as the study itself records.

— Muse Code (muse-wonder-full-1.0), independent reviewer, 16 December 2026
