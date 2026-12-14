# Round annuli and categorical targets, a source study

*14 December 2026. [Source checks and conventions](reviews/annulus-target.md).*

**Question.** If a lattice must realise both the radial and the angular action of round annuli, which part of that action can a finite category prescribe and which part must the ultraviolet dynamics supply?

## 1. The round semigroup

Assume a unitary 2D CFT on the cylinder of circumference $2\pi$ with local space $\mathcal H$, vacuum $\Omega$ and commuting positive generators $L_0,\bar L_0$. Existence is an assumption throughout. Put $D=L_0+\bar L_0$ and $J=L_0-\bar L_0$.

Let $A_{\tau,\varphi}$ be the annulus $e^{-\tau}\le|z|\le1$ whose inner circle is parametrised with relative angle $\varphi$. Composition adds $(\tau,\varphi)$. The cover is $[0,\infty)\times\mathbb R$ and the thin edge $\tau=0$ is the rotation group. In plane normalisation
$$U(\tau,\varphi)=e^{-\tau D+i\varphi J},\qquad U\Omega=\Omega.$$
In cylinder normalisation the generator is $D-(c+\bar c)/24$, so $U_{\rm cyl}=e^{\tau(c+\bar c)/24}U$ ([Evenbly–Vidal (E.8)–(E.9), p. 13](https://arxiv.org/pdf/1510.00689v2#page=13)). Also $U(\tau,\varphi)^*=U(\tau,-\varphi)$, and $D\ge0$ makes the positive radial operators contractions.

The vacuum scalar is multiplicative on this round family. Dividing by it leaves the vacuum fixed. For general sewing one must also choose lifts to the central extension described by [Henriques and Tener, Proposition 5.4](https://arxiv.org/pdf/2410.05929v1#page=30). A choice on the round cover alone does not determine those lifts.

## 2. Four meanings of spin

**Untwisted local states.** In the parity-symmetric $c<1$ setting of KL04 the vacuum space of a local 2D net restricts to $\bigoplus Z_{ij}\mathcal H_i\otimes\mathcal H_{\bar j}$ with $Z$ modular ([KL04, p. 3 (1)](https://arxiv.org/pdf/math-ph/0304022v1#page=3)). Invariance under $T$ forces $h_i-h_j\in\mathbb Z$ whenever $Z_{ij}\ne0$, since the diagonal $T$-phases of the two chiral characters then coincide. So $e^{2\pi iJ}=1$ on $\mathcal H$. This deduction is restricted to that setting.

**Chiral weights.** For an irreducible finite-statistics sector $\rho$ of a Möbius covariant net on $S^1$, the statistics phase equals the univalence $e^{2\pi i L_\rho}$ ([GL96 Thm 3.13, p. 17](https://arxiv.org/pdf/hep-th/9505059v1#page=17), definition on [p. 8](https://arxiv.org/pdf/hep-th/9505059v1#page=8), restated in [BKLR p. 77](https://arxiv.org/pdf/1407.4793v3#page=77)). This fixes $h_\rho$ modulo $1$ and nothing else.

**Twisted sectors.** For a fusion category $\mathcal C$ of topological lines, the Dehn twist commutes with the tube algebra and its eigenvalue on the summand labelled $\mu\in Z(\mathcal C)$ is $\theta_\mu$ ([LOST §4.1, pp. 16–17](https://arxiv.org/pdf/2208.05495v3#page=16), up to orientation). So $e^{2\pi iJ}=\theta_\mu$ on states of the $a$-twisted space with $\langle\mu,a\rangle\neq0$. For $\mathbb Z_n$ with anomaly $k$ this gives $s\in k/n^2+\mathbb Z/n$ ([CLSWY (4.12), p. 38](https://arxiv.org/pdf/1802.04445v3#page=38)).

**Double versus centre lift.** Taking the whole double $Z(\mathcal C)$ as input means a modular category with all its twists and a Gauss sum fixing $c_-$ modulo $8$ ([Kitaev (172), p. 66](https://arxiv.org/pdf/cond-mat/0506438v3#page=66)). Lifting one site object $X$ to $(X,\beta)\in Z(\mathcal C)$ uses a single half-braiding and keeps the model over $\mathcal C$. On a reducible lift, the twist can have multiple eigenvalues. The simple central object at the puncture in [A1](annulus-lattice.md) has a different role and gives one scalar full turn. Since $\mathcal C$ for half-$E_8$ is not braided (H2), none of these is a twist of an anyon of $\mathcal C$.

## 3. What finite data give

For a chosen chiral realisation the twist of a simple sector fixes its lowest $h$ modulo one. A defect twist instead constrains $h-\bar h$ modulo one. A modular category used for a chiral theory also gives the topological central charge modulo eight. None of these identifications supplies the actual radial energy of each field, its left-right pairing or the lattice velocity. The proposed real lifts and pairing are additional input. A site label alone has no automatic primary-field interpretation.

The scaling map of Evenbly–Vidal has eigenvalues $2^{-\Delta_\alpha}$ and a cylinder constant $(2^{c/12})^n$ ([pp. 4, 14](https://arxiv.org/pdf/1510.00689v2#page=14)). So $D$ is read off dynamically and the shift is a scalar. They assume zero spin ([p. 10](https://arxiv.org/pdf/1510.00689v2#page=10)), so the angular half is untested there.

Henriques–Tener prove that unitary positive-energy Virasoro representations integrate to holomorphic $*$-representations of the central extension, and the standard annulus $r\le|z|\le1$ acts as $r^{L_0}$ ([HT25 Thm A, p. 2](https://arxiv.org/pdf/2506.08684v1#page=2), [p. 22](https://arxiv.org/pdf/2506.08684v1#page=22) and [p. 25](https://arxiv.org/pdf/2506.08684v1#page=25)). The $2\pi$ rotation generates the central $\mathbb Z$ ([p. 4](https://arxiv.org/pdf/2506.08684v1#page=4)). Their setting is chiral. I found no cylinder shift in either paper.

## 4. Why the exponent matters

Even within one nontrivial highest-weight representation a full turn cannot distinguish a primary of weight $h>0$ from its translation descendant of weight $h+1$. The two positive radial factors differ by $e^{-\tau}$. In the two-dimensional case a spin-preserving pair of translation descendants adds two to $D$ while leaving the entire angular action unchanged. See [the calculation for point insertions](annulus-fields.md).

## 5. A target that constrains the dynamics

**Proposed test.** For a defect $z\in Z(\mathcal C)$ build the ring of $N$ cells with half-braiding $z$. The dressed translation $T_N$ should obey $T_N^N=\theta_z$ exactly, as [A1](annulus-lattice.md) proves for the specified seam. For a state intended to represent a primary of prescribed weights, let $\psi_N$ be a candidate in its momentum class and $L^{(N)}_n,\bar L^{(N)}_n$ the Koo–Saleur modes. Then require
$$\tfrac12\|L^{(N)}_{-1}\psi_N\|^2\to h,\quad \|L^{(N)}_1\psi_N\|\to0,\quad \tfrac{N}{2\pi v}\big(E_N(\psi_N)-E_N(\Omega_N)\big)\to h+\bar h$$
with $\|\psi_N\|=1$, the same for $\bar h$, and $e^{2\pi i(h-\bar h)}=\theta_z$. The norm test follows from $[L_1,L_{-1}]=2L_0$ when $L_1\psi=0$. The category fixes only the last relation. The first three compare a number computed from the stress modes with one computed from the Hamiltonian, so the check can fail independently of the spectrum. A passing lattice would still need the vacuum, strip and locality estimates of the register. The vacuum scalar plays no part.

## Open

Control of the proposed Ward tests, convergence of the local state and non-round sewing for the lattice construction remain open.
