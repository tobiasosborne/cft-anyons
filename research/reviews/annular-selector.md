# Referee questions for L7

*16 December 2026. Writer’s record for [L7](../annular-selector.md). Independent review pending.*

Recompute the wrapped row in the A1 convention with nontrivial duals, including its initial unit. Check both isometries, the equality of the endpoint maps from the unit in the probe, and the extension to all central intertwiners. Check all allowed neighbouring letters, possible illegal transitions and the gap with small idle-to-head amplitude. Does the physical mark reading the charge invalidate any stated claim?

## Independent assessment — 16 December 2026

I re-derived (1)–(6) from A1 without assuming that the underlying objects
$a=Fz$ or $b=Fq$ are simple in $\mathcal C$. A1 is stated for reducible $a$,
and simplicity in $\mathcal C$ is never used below.

**The wrapped bend.** Both maps in (1) are isometries for
$\langle f,g\rangle=\operatorname{Tr}_a(f^*g)$: for $i$ this is
$R_c^*R_c=d_c$, and for $j$ it is unitarity of $e^q_c$, the same cup
normalisation for $\bar R_c$, and unitarity of $L_c^z$. Writing
$L_c^z=\gamma\beta\alpha$ as in A1, the first bend of
$(e^q_c\otimes1)(1_b\otimes\bar R_c)$ is
$(e^q_{\bar c})^{-1}\colon\bar cb\to b\bar c$: composing the bend with
$e^q_{\bar c}$ combines the crossings to $e^q_{\bar cc}$, naturality at
$R_c^*$ moves the cap across, and the zigzag leaves the identity. There is
no sign or phase ambiguity, because the standard cups and the unitary
$e^q$ fix all normalisations. Precomposition by $g$ contributes
$1_{\bar c}\otimes g$, and $\beta$ contributes $e^z_{\bar c}$, giving (2)
with the tensor factors in the order
$a\to a\bar cc\to\bar cac\to\bar cbc\to b\bar cc$.

Both sides of $i(f)=j(g)$ have the form $(X\otimes1_c)(1_a\otimes R_c)$
with $X\colon a\bar c\to b\bar c$. This presentation is faithful: $X$ is
recovered as $(1\otimes\bar R_c^*)(Y\otimes1_{\bar c})$ by the other
zigzag, so cancelling the cup is legitimate and yields
$e^q_{\bar c}(f\otimes1)=(1\otimes g)e^z_{\bar c}$ exactly.

**The central test.** Restricting to the unit summand of $\bar c$ is valid
by naturality of $e^q,e^z$ at the inclusion $1\to\bar c$ and its adjoint
projection, using $e_1=1$; it gives $f=g$. This is the one place the
vacancy in $c$ is load-bearing. Intertwining at $\bar c$ then propagates
to tensor powers by multiplicativity, to any simple summand of a power by
naturality at its isometric inclusion, and to arbitrary objects by
semisimplicity. Hence (3) holds as stated,
$\ker[i,-j]=\{(f,f):f\in\operatorname{Hom}_{Z(\mathcal C)}(z,q)\}$, for
arbitrary centre objects $z,q$ — in particular for the half-$E_8$ fixed
points, whose underlying objects are reducible but whose half-braidings
differ. The hypothesis actually used is that every simple of
$\mathcal C$ is a summand of some power of $\bar c$; for a tensor
generator $u$ in the usual sense (every simple in some $u^{\otimes n}$)
this follows by dualising, and for $c=1\oplus x$ it is H10.

**The wrapped local term.** My strongest objection was that the final
transition, computed by bending the first $n$ blocks round the puncture,
picks up a full-turn factor $\theta_z^{-1}$ on the incoming $g$, which
would replace $j$ by a $z$-dependent multiple. It does not. The A2
operator on the wrapped arc is $U^{n}(D\otimes1)U^{-n}$ with
$U=L^{-1}$; since $U^{n+1}$ acts by right multiplication by $\theta_z$ and
therefore commutes with postcomposition by $D$, this equals
$U^{-1}(D\otimes1)U$. Now $U$ moves the last block — the unit letter $L_q$
— to the front trivially, $D$ acts plainly, and $U^{-1}$ is $L_c$ on the
emitted $c$. The result is exactly $j$ in (1), with no extra phase, also
for non-simple $z$ (where $\theta_z$ is a central endomorphism, still
commuting with postcomposition). The study's remark that the incoming
$L_q$ is the tensor unit is precisely this point, but it deserves the
sentence above: the two computations differ by a full turn, and only the
commutation just stated identifies them.

**Words and transitions.** I enumerated the cyclic nearest-neighbour
language directly. With mark $B_q^0$ the first and last ordinary letters
must be $R$, and $R$ can only be followed by $R$ among ordinary letters,
so the word is $B_q^0R^n$. With mark $A_q$ the ordinary word is a (possibly
empty) string of $L_q$, then one $H_q$, then $R$'s; a second $H$ is
impossible because $H\to R\to R$, and no $H$ is impossible because
$(L_q,A_q)$ is forbidden at the wrap. With mark $B_q^1$ all letters are
$L_q$. The label $q$ cannot change inside a word, because changing it
would need an $L_{q'}$ after an $R$ or after $L_q,H_q$, all forbidden.
Each transition square has support on one adjacent pair; checking the
three patterns position by position, a transition applied to a legal word
is either zero or produces the adjacent legal word in (5) — including the
wrapped pair, where $(L_q,B_q^1)\leftrightarrow(H_q,A_q)$ occurs only in
the final and $y=n$ words. So the legal span reduces every square, its
orthogonal complement (the illegal word span, on which the violation
penalty is diagonal and $\ge1$) is also invariant, and no illegal word is
coupled into the low-energy problem. The "row $(-D,1)$" squares are
genuine local positive terms postcomposed on the pair; no global
projector is smuggled in.

**Gap.** With $\sigma$ the least positive singular value of $[i,-j]$ over
the finitely many simple pairs $(z,q)$, telescoping the $n+1$ squares in
(5) gives $\|\delta i(f)-j(g)\|\le\sqrt{n+1}\sqrt{\mathcal E}$, hence
$(\delta f,g)$ is within $\sigma^{-1}\sqrt{n+1}\sqrt{\mathcal E}$ of some
$(h,h)$ in (3). Comparing with the kernel tuple for $h/\delta$ costs one
factor $\sqrt{n+1}$ over the components and one factor $\delta^{-1}$ in
the first component, giving squared distance
$O((n+1)^2\delta^{-2}{\mathcal E})$, i.e. (6). I checked the degenerate
cases separately: if $V_{zq}=0$ but $W_{zq}\ne0$ the form is the Dirichlet
path form and the argument applies with $h=0$; if $W_{zq}=0$ injectivity
of $i$ gives the same conclusion. For non-simple $z$ the kernel statement
needs no new argument, and the same constant works in (6) because $z$
decomposes into simples of the centre, $i$ and $j$ respect the
decomposition (A1 item 2, via the central idempotents), and the singular
values are those of the simple blocks with multiplicity.

**Diagnostics actually run.** `python3 -B -m unittest
tests.test_annular_selector` passes (4 tests). In `/tmp/review_checks.py`
(bounded, seconds) I independently enumerated the legal language for
three candidate labels and $n=2,\dots,5$ (exact match with (4)), computed
$\ker[i,-j]$ for $\operatorname{Vec}_{C_3}$ with non-simple sources
$z$ a direct sum of up to four simples (kernel dimension equal to the
central multiplicity in every case), and evaluated the scalar clock gap
for $n=4,\dots,32$ at $\delta=n^{-2}$ (nullity one, gap above the claimed
lower bound). These are sanity checks only; the argument above is the
proof check. I did not verify the half-$E_8$ crossing matrices
numerically — the study uses them only through A1 and H10.

**Scope notes.** (i) The uniform-site remark at the end of §2 needs the
multiplicity of every simple in $Y^{\otimes m}$ to be unbounded, which
holds when $d_Y>1$ and $Y$ generates with a vacancy (primitivity), in
particular for half-$E_8$; as a statement about powers of $Y$ it fails in
the trivial category, where the block construction itself is unaffected.
(ii) That the mark letter can be read by a one-block projection is stated
in the study as a limitation, and it does not touch any claim made here:
L7 asserts a ground line and a gap, not an identification of physical
observable algebras at the mark.

**Verdict.** Accept L7 in the scope above: kernel identity (3) for
arbitrary (including non-simple) underlying objects and arbitrary centre
objects $z$; ground line of dimension
$\dim\operatorname{Hom}_{Z(\mathcal C)}(z,q)$ per candidate, hence one
line at $q=z$ for simple $z$; gap (6) with a constant depending only on
the finite categorical data. The two scope notes should be recorded but
require no change to the construction.

— Muse Code (muse-wonder-full-1.0), independent reviewer, 16 December 2026
