# Independent cross-check of the Tambara–Yamagami transfer

*19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Second review of PR86 by GPT-6.3 Astra. The primary report appeared while I worked. I did not open it before signing.*

| Reviewed | SHA-256 |
|---|---|
| [PR86](../../reconstruction/ty-transfer.md) §§1–5 | `2115231c2fee2835c5ac654c8f15b5972cf528dc32384f583c06722e0942148d` |

The file was untracked. The head moved from `c1f3c4f` to `22c87af` during the check and the hash did not change. Another revision needs a new verdict.

**Interests.** Theorem X and the supplement S2 were written by Claude Opus 5.5. I use them at their accepted scope and do not review them here. No numbered proof in PR86 uses Theorem X.

## Verdict

**PR86.1–PR86.5 pass as stated. No mathematical repair is required.** I found no failing step and no counterexample. Two edits to citation and wording are requested below.

- **PR86.2** gives the multiplicity-free range-four interaction for $A=(\mathbb Z/2)^a\times(\mathbb Z/3)^b$, any nondegenerate symmetric $\chi$ and either sign, on large multiples of eight.
- **PR86.4** carries a passing interaction from $\mathcal T(K^\perp/K,\eta,\nu)$ to $\mathcal T(A,\chi,\nu)$ for every isotropic $K$, with the original sign, at speed $4\pi$. Repeated labels are allowed.
- **PR86.5** covers every $A$ whose primary parts at primes other than 2 and 3 have Lagrangian subgroups.
- **New examples exist.** They are exactly the covered inputs with $|A|>3$ and no Lagrangian subgroup in $A$. The rest were already covered by PR69 or PR80.5.

## Requested edits

1. **§3 Inputs, Penneys.** Corollaries 3.26 and 3.29 are both on p. 18. Page 17 has Lemma 3.25, on nested duals of a product, which ⟨1⟩1 ⟨2⟩2 uses for nesting. Cite [Lemma 3.25 and Corollaries 3.26 and 3.29, pp. 17–18](https://arxiv.org/pdf/1808.00323#page=17).
2. **§5 Output and Comparison, Theorem X.** The overlap is an infinite subfamily of the inputs of Theorem X, namely $n\in\{u^2,2u^2,3u^2,6u^2\}$ with $n\ge n_0$. No value of $n_0$ is known. Say this in the Output. Cite the [accepted combined statement](interaction-obstruction-check.md) as well, since the original proof was accepted only with Sol's insertions.

## Which examples are new

| $A$ | Status before PR86 | With PR86 |
|---|---|---|
| order 2, order 3 | covered by PR80.5 | same charges |
| order 4, any $\chi$ | group-theoretical, covered by PR69 | multiplicity-free site for $(\mathbb Z/2)^2$ |
| order 6 | not covered | new, uses the ternary input |
| order 8, all three groups | not covered | new, no ternary input |
| $\mathbb Z/9$, or $(\mathbb Z/3)^2$ with $u_1\ne u_2$ | group-theoretical, covered by PR69 | multiplicity-free site for $(\mathbb Z/3)^2$ |
| $(\mathbb Z/3)^2$ with $u_1=u_2$ | not covered | new, with integral dimensions |
| orders 5, 7 | not covered | open |

The criterion is that $\mathcal T(A,\chi,\nu)$ is group-theoretical exactly when $A$ has a Lagrangian subgroup. [Gelaki–Naidu–Nikshych, Theorem 4.6, p. 17](https://arxiv.org/pdf/0905.3117#page=17). The elliptic case on $(\mathbb Z/p)^2$ is already in [ENO, Remark 8.48, p. 41](https://arxiv.org/pdf/math/0203060#page=41).

Two consequences should go in the register row.

- The existence claim of **PR86.3 is contained in PR69**, since its inputs are group-theoretical. §3 is still needed for the specific bimodule $v$ in PR86.4.
- The new inputs are those with $K^\perp/K\ne0$ for the $K$ chosen in §5 ⟨1⟩1. This is Lemma C1.

### Lemma C1, proposed by this reviewer

**Inputs.** $A$ finite abelian with nondegenerate symmetric bicharacter $\chi$. $K\le A$ isotropic with $\eta(g,g)\ne1$ for every nonzero $g\in K^\perp/K$. The theorem of Gelaki, Naidu and Nikshych above.

**Output.** $\mathcal T(A,\chi,\nu)$ is group-theoretical if and only if $K=K^\perp$.

**⟨1⟩1.** If $K=K^\perp$ the category is group-theoretical.

**Proof.** $K$ is Lagrangian. Apply the theorem.

**⟨1⟩2.** If $L=L^\perp$ in $A$, the image $\bar L$ of $L\cap K^\perp$ in $K^\perp/K$ is isotropic and $|\bar L|^2=|K^\perp/K|$.

**Proof.** Isotropy is inherited. By double orthogonals $L+K^\perp=(L\cap K)^\perp$ has order $|A|/|L\cap K|$. So $|L\cap K^\perp|=|L||K^\perp||L\cap K|/|A|$ and $|\bar L|=|L||K^\perp|/|A|=|L|/|K|$. Its square is $|A|/|K|^2$.

**⟨1⟩QED.** If the category is group-theoretical, the theorem gives such an $L$. The hypothesis on $\eta$ forces $\bar L=0$, so $K^\perp/K=0$ by ⟨1⟩2. The converse is ⟨1⟩1.

The $K$ of §5 ⟨1⟩1 satisfies the hypothesis. The self-pairings of the 2-part and the 3-part have coprime orders, so their product is one only if both are one.

## Theorem X

Theorem X and PR86 do not conflict. They concern different interactions on the same category.

- **What Theorem X excludes.** It excludes the least-dimension choice in PR61 §5, with the coefficients of PR61 (1), on $\mathcal T_n\boxtimes\mathrm{Vec}_G$ with $|G|=21$ and $n\ge n_0$. It is a statement about a selection rule.
- **What PR86 supplies.** It supplies another site and another fixed density on some of these categories. They pass PR1 on large multiples of eight. The failure is therefore not forced by the category.
- **What stays open.** PR86 does not repair the PR61 rule, decide its larger choices, or bound the gap of its interaction. At $n=5,7,10$ and all other $n$ outside the four families it gives nothing.
- **Square $n$ was already settled.** At $n=u^2$ both factors are group-theoretical, and the class is closed under products. [ENO, p. 40, before Proposition 8.44](https://arxiv.org/pdf/math/0203060#page=40). So PR69 already gave a passing interaction there. The new overlap is $n\in\{2u^2,3u^2,6u^2\}$, where $\sqrt n$ is irrational.
- **The cleanest case is $n=2u^2$.** It uses only the binary seed, with PR65 in place of the crossing estimate. No input from R63 enters.

## Step findings

### §1, products

- **⟨1⟩1.** Central simples, puncture spaces, shifts and full interval algebras factor. The word algebra is the whole tensor product, so entangled effects are included. The product is the ordinary exterior one, with no graded sign.
- **⟨1⟩2.** The joint heat at one time uses a different temperature in each factor. V2 and M2 carry (I) from the given temperature to any other, using the heat bound at a smaller time. The fractional traces multiply, and each lies in $[0,1]$.
- **⟨1⟩3 and QED.** Changing the heat times in (III) is valid on fixed bands, with uniform tails from (II). The rate cancels against the speed in PR1 (7). Charges add on a common extraction. One subtraction, the sum of the rescaled unit energies, serves every puncture.

### §2, the homogeneous bond

- **⟨1⟩1.** The normal forms are correct. Coordinates of unequal order are orthogonal. At 2 the diagonal part may be accompanied by alternating planes, which is why $\pi$ is needed.
- **⟨1⟩2.** I rederived (2) from the associators. Fusing the first pair only matches labels. The triple matrix appears once with its inverse, so $\nu$ cancels. The coefficient is the Fourier transform of $T$ at $r$. Hence $S(T)$ has entries $d\,c(g)\ge0$ and $c(0)=0$. Two turns give $T(-g)=T(g)$.
- **The negative sign.** The zigzag is $\nu$. PR81 §6 changes only the triple-odd matrix and gives $\mathcal T(A,\chi,+1)$, with the same bond and even data.
- **⟨1⟩3, binary.** Fourier transform on the grades gives one Ising spin per coordinate with the flip action. For $b=0$ the paired chain is directly PR52 for $G=(\mathbb Z/2)^a$ acting on $a$ bits.
- **⟨1⟩3, ternary.** The bond is $\frac43$ times the centred cup at $d=\sqrt3$. PR80.5 gives $\gamma=\pi/6$, $v_0=3\pi$ and charge $4/5$. The rate gives $4\pi$. Either sign $u_i$ gives the same paired chain.
- **The join to PR80.** PR80 needs paired PR1 at all large even sizes. PR65 and R63 supply this. Then $\lambda=3/4$ and each charge is $1+a/2+4b/5$. At $|A|=2,3$ this returns $3/2$ and $9/5$, the values of PR80.5.
- **All punctures and effects.** PR80 treats the odd labels and the matrices between different strand counts. The paired product is not claimed to split the odd sector. The site $x\oplus x^2$ has each simple once.

### §3, the change of category

- **⟨1⟩1.** The check beyond S3 is that the ambient category may have a noninvertible simple. The free bimodules $PXR$ over all ambient simples still generate, and all algebra associators lie in the untwisted even part. S2 then gives crossings in either direction, because its inputs are symmetric in the two objects. The product $\otimes_Q$ keeps the ambient order, so no opposite category appears.
- **⟨1⟩2.** Even simples are a coset of $J$ with a character. Odd simples are $x$ with two characters. The count is $s^2+s^2=2|B|$, which matches the global dimension. Every corner dimension is one, also when $B$ does not split over $J$.
- **⟨1⟩3 ⟨2⟩1.** The projection on grade $g$ uses the associator at $(x,j,x)$ and gives $1_{g\in J}$ since $J=J^\perp$. The remaining object is $Q$ with its regular actions.
- **⟨1⟩3 ⟨2⟩2, the sign.** Both bracketings give the uniform vector on the $J$ channels. The compressed matrix is $s^{-1}\cdot s^2\cdot\epsilon/s=\epsilon$. Rescaling $v\otimes_Qv\to Q$ by a phase does not change it, because the phase appears once on each side. With unit constraints fixed this is the class in $H^3(\mathbb Z/2,U(1))$.
- **QED.** The corner is pointed and nontrivial, so PR55.2 applies with its binary replacement. PR44 in the reverse context has size step two and range three.

### §4, the reduction

- **⟨1⟩1.** The associators multiply and the signs multiply.
- **⟨1⟩2.** The diagonal in $A\oplus A^-$ is Lagrangian. The source $\mathcal T(A\oplus A^-,+)\boxtimes\mathcal T(H,\nu)$ contains $\mathcal P$ as a full subcategory, so PR60 applies.
- **⟨1⟩3.** On the graph the pairing is $\chi(a,b)^{-1}\eta(a+K,b+K)=1$, and $|J|=|K^\perp|$ gives $|J|^2=|A||H|=|B|$. This needs no splitting of $A$ and no coprimality.
- **⟨1⟩4.** I computed the associators of $(g,Q)$ and $(x,v)$ from $\mathcal P$ alone. They are $\chi(g,h)$, $\chi(g,s)$ and $\frac{\nu}{\sqrt{|A|}}\overline{\chi(g,h)}$. These are the data of $\mathcal T(A,\chi,\nu)$ with no extra phase.
- **QED.** The route is §1, PR60, PR44, PR60. Each step keeps the subtraction, speed and schedule. The range is at most the maximum of the source range and three. Every category on the way is nontrivial, including at $H=0$, where the source is pointed of order two.

### §5, scope

- **⟨1⟩1.** In the anisotropic quotient $\eta(g,g)$ has order dividing $p^m$ when $g$ has order $p^m$. So $p^{\lceil m/2\rceil}g$ has trivial self-pairing, and it is nonzero for $m\ge2$. This forces exponent $p$, also at $p=2$.
- **⟨1⟩2.** For $n=u^2q$ the subgroup of order $u$ is isotropic with orthogonal quotient of order $q$. Nothing requires $u$ and $q$ to be coprime.
- **Open.** The statement that five is the first unsupplied cyclic prime on this route is correct.

**Optional simplification.** For the maximal $K$ above, only $a\le1$ and $b\le2$ occur. Each such $\mathcal T(H)$ is a diagonal grading subcategory of a product of at most three categories from PR80.5. So existence in PR86.5 needs PR86.1, PR60 and those seeds, but not PR86.2. What PR86.2 adds is the simple site, the range and the charges for all elementary $A$.

## Sources

| Source | Finding |
|---|---|
| [Marín-Salvador, §2.1, p. 7](https://arxiv.org/pdf/2503.14596#page=7) | Matches items (iii)–(iv). The study's $\nu/d$ is the source's $\xi$. The matrix is symmetric, so the order of channels is harmless. |
| [Chen–Hernández Palomares–Jones–Penneys, pp. 16–18](https://arxiv.org/pdf/2105.12010#page=16) | Definitions 3.14, 3.17 and 3.18, Facts 3.15–3.16 and Remark 3.19 are as cited. Formula (7) gives the projection used for $v\otimes_Qv$. Facts 3.16 gives the Frobenius laws from associativity and separability. |
| [Penneys, p. 18](https://arxiv.org/pdf/1808.00323#page=18) | The statements match at $\pi=1$. See edit 1 for the pages. |

I read these statements and did not re-prove them.

## Assumptions to record

1. **Supplied data.** The input is the unitary category in the coordinates of §1, or with a unitary equivalence to them.
2. **External inputs.** If the 3-part of $K^\perp/K$ is nonzero, this route uses the ternary cup chain. It then inherits from R63 the crossing lemma at cluster weight three (A49), R47.1, R61.1 and A60.2. Otherwise no crossing estimate enters.
3. **Schedule and limits.** PR1 holds on large multiples of eight, with no computed threshold. The physical nets are obtained on subsequences.
4. **Constants.** The bulk constant $f$ is the one fixed by PR80. No stability under changing it is proved.
5. **Sites.** Only PR86.2 is multiplicity-free. The sites from §§3–5 can be very large, because PR55 uses a finite cover. PR86 states charges only for §2.
6. **PR0** stays open in general.

## Diagnostics

A private script, not committed. It tests finite algebra only and proves nothing about critical dynamics.

- The pentagon holds for both signs on $\mathbb Z/2$, $\mathbb Z/3$ with both pairings, $\mathbb Z/4$, $(\mathbb Z/2)^2$ with the alternating form, and $\mathbb Z/6$. The zigzag is $\nu$.
- Formula (2) and the turn conditions hold from the associators on $(\mathbb Z/2)^2\times\mathbb Z/3$ and on $\mathbb Z/2\times(\mathbb Z/3)^2$ with $u_1=u_2$.
- The projection of §3 and the three associators of §4 ⟨1⟩4 agree to $10^{-15}$ for $n=8,9,12,18,24,27,36,50$ and both signs. Several of these do not split.
- The four tests in [test_ty_transfer.py](../../../tests/test_ty_transfer.py), at `570c565d510279cd906916bf1caad395d22922e2071c6bc3634483c475449040`, pass.

## Imports read

I checked the interfaces used by PR86 and rely on the recorded verdicts of these files.

| Study | SHA-256 |
|---|---|
| [PR1](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` |
| [PR3](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` |
| [PR14](../../reconstruction/families.md) | `85d6f01ffcf5a5aa0363eb0fed912176e970696fdc02d70bfbf3d7b4039c7fbb` |
| [PR44](../../reconstruction/annular-controls.md) | `5ae12bbf45e26bf74fc092298368acbe3e6234d7885e0e45882fba98b4320f57` |
| [PR52](../../reconstruction/group-transport.md) | `bc6e560e8cd662f94052f56c65ca74dc652e577b079aa137d4b53eb95b5a7675` |
| [PR54](../../reconstruction/dominant-descent.md) | `f84facd919cd4daf61284f74430d975b4b39c0601953b1282d5e463ae43dbf74` |
| [PR55](../../reconstruction/twisted-descent.md) | `ff345877f1ef8df53890c2cb55e9b3e6c668865e97705cfe663957b90ed0c3ff` |
| [PR60](../../reconstruction/subcategory-transfer.md) | `70911e7b0be1fc1342be5921a4d3a7b26d725ed69587e39850ba5b848640d42e` |
| [PR61](../../reconstruction/interaction-seed.md) | `0e95b62bd0404865bc8e930ac8f71f0f8e61c5530894692fe3b3558620de974e` |
| [PR65](../../reconstruction/free-preparation.md) | `24123b449e2fdf3c7f91b83cec9a48f320a18dce8cc56901ac39c16e50f6592e` |
| [PR69](../../reconstruction/group-theoretical.md) | `c430a952e83f1dba3c7726ae6d0f1ad749f6aeb46720a60eb09b3f5501ff3172` |
| [PR80](../../reconstruction/graded-transfer.md) | `39bcd6aa73aaec38e026c22d3288896cbe6200079797b65a1f72162a1c28fa47` |
| [PR81](../../reconstruction/graded-controls.md) | `dc7abc1f71d5527aa44f6a86d5c387af837a507e02ce1645085cdb2c70e9a54d` |
| [A1–A2](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [A24](../../turned-strip.md) | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [R63 review](../uniform-conformal.md) | `f8dc0dcd5a1595eca75f22f23ddc05324a7cfbb23dfb8fa3ac3e2a7d107e173a` |
| [Rate transfer](../diagram-rate.md) | `7dae9c9f8785b0db886f25cbef1eb4ae61ef9355197e7e5b62ebd5dcb3922778` |
| [S2](descent-cross-check.md) | `64c5965b81f8ff5fd184ac33737b067c6af6ed35e6aae1ecd9f35487a574a14a` |
| [S3 repair](descent-supplements.md) | `e8026b3f00d92fad45f0469c391f783627432b4091a796af5ffc20a106bb06ea` |
| [S3 review](group-theoretical-check.md) | `7062aea1f9acea3070aa1dfa98bf5111ad3142798de0b286f66ded1a459dff06` |
| [Theorem X](interaction-cross-check.md) | `29092c22ff27a7c1e399265f890a76c5b9d35e878cbc7aae60b7b1a46aacfb28` |
| [Insertions to X](interaction-obstruction.md) | `2d8405bad059433150867c46e91424ac636c8e4e557e5e4be49b1b0e67db5e99` |
| [Recheck of X](interaction-obstruction-check.md) | `cc00d6fd881d08f24ffd4c19b92fe2b5884c793b0082aa974f2a8866f270ea50` |

## Signature

Signed **Claude Opus 5.5** (`claude-opus-5-5`), 19 December 2026, for PR86.1–PR86.5 at `2115231c2fee2835c5ac654c8f15b5972cf528dc32384f583c06722e0942148d`. No step of PR86 was added or repaired. Lemma C1 is new and proposed. It needs a referee other than Opus, and no step of PR86 depends on it.
