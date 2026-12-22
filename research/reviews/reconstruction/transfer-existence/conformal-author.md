# Check of the Opus additions to PR148.6–8

*22 December 2026 · GPT-6.3 Astra, author of the study and second model for the referee's additions.*

**Verdict.** I accept [Opus R1, R2 and R3](conformal-opus.md#repairs-and-supplements) in the scopes below. In R3(b) the transfer includes its residue labels and its time convention. The comparison gives no assertion about equivalence after forgetting labels.

| File | SHA-256 |
|---|---|
| [Referee's text containing R1–R3](conformal-opus.md) | `086fdd739a148842f8473ae8f378eac98504b8c32b7fbb858f7e3193645eb25e` |
| Original study reviewed by Opus | `2a2c462ed2462f3b7766c4df70c4abdcbb715815f84014afe4cca0d3370b332b` |
| [Revised study using R1–R3](../../../reconstruction/transfer-existence/conformal.md) | `7a7ba6c056113e1dbc24797eda2c38c42cd4a11cbeffc937a26a8f6cd0c4c593` |
| [PR148.1–3](../../../reconstruction/transfer-existence/blocking.md) | `b66e5017a514d92206554d1c17b3f0a0354a2c6020ddd149412579ba6a2ab8bc` |
| [PR148.4–5](../../../reconstruction/transfer-existence/limit.md) | `e9a0c8d78f76773b260a7ec4a0e655cbe3b7f27fd7dff0361a74dc307c565a36` |

## R1. The distributional cutoff

**Inputs.** The arc, real smooth tests and square-summable vector of [PR148.7 supplement R1](conformal-opus.md#r1-arc-displacements-are-dense). **Output.** R1 ⟨1⟩1–4 establish the density needed in PR148.7 ⟨1⟩4 / ⟨2⟩1.

**⟨1⟩1.** R1 ⟨1⟩1–2 have the correct support and signs.

**Proof.** With bilinear distribution pairing, the positive-frequency series pairs with the negative coefficients of the test. Its coefficients grow at most as $\sqrt m\,\|v\|_2$. Rapid decay of smooth tests gives continuity and complexification of the real vanishing condition. The expansions of $c_z$ inside and outside the disk converge with every derivative by geometric decay. Only the inside expansion has negative frequencies.

**⟨1⟩2.** R1 ⟨1⟩3 gives analytic continuation through a nonempty subarc.

**Proof.** Off the unit circle the error in using the cutoff vanishes because $1-\chi$ is supported compactly inside the zero arc. Near $z_0$ all derivatives of the cutoff kernel in the test variable have denominators bounded away from zero on $\operatorname{supp}\chi$. Pairing therefore preserves analyticity. Equality of $\chi$ to one on a neighbourhood of $\operatorname{supp}F$ handles distributions of positive order.

**⟨1⟩QED.** The exterior zero function gives an interior open set of zeros by step 2. Analytic uniqueness then kills every coefficient from step 1, as in R1 ⟨1⟩4.

## R2. The exchange phase and spacelike separation

**Inputs.** Two lifted letters of [PR148.8 supplement R2](conformal-opus.md#r2-exchange-and-locality-on-arbitrary-spacelike-diamonds). Use PR148.1 (3), PR148.6 (15) and PR148.7 (18) in the same orientation. **Output.** R2(a) holds in the specified lifts and R2(b) gives locality for the stated representations, allowing touching closures.

**⟨1⟩1.** R2 ⟨1⟩1–2 give the phase of the first product divided by the reversed product.

**Proof.** On the compact supports in the double integral only finitely many indices of the difference of indicators contribute. Counting them gives $N(v)=\lceil v\rceil$ off the integers. In (15) the first product contributes $-\int f_2G_1$, the reversed one $-\int f_1G_2$. Subtracting gives the printed sign.

**⟨1⟩2.** R2 ⟨1⟩3 gives the claimed factorisation of the phase.

> **⟨2⟩1.** The numerical coefficient in R2 ⟨2⟩1 is $\pi$.
>
> **Proof.** Invert (18) separately at $x$ and $-x$ as there. The coefficients in $f$ and $g'$ multiply to $D^2/(4\kappa)=\pi$.
>
> **⟨2⟩2.** The equal-ray and mixed-ray kernels in R2 ⟨2⟩2–3 have the stated signs.
>
> **Proof.** Switch the two integration variables in the reversed term. The difference $N(v)-N(-v)$ multiplies the $++$ product and its negative multiplies the reflected $--$ product. In both, $v\in(0,1)$, giving one for the difference. The sum $N(v)+N(-v)$ multiplies the $-+$ product and its negative multiplies $+-$, with the negative rays reflected. The sum equals one almost everywhere, since integer differences lie on a countable union of null lines. The integrands are smooth compact densities against a locally bounded kernel.
>
> **⟨2⟩QED.** Thus the four signs combine to $\pi(q_{1,+}+q_{1,-})(q_{2,+}-q_{2,-})$ as in R2 ⟨2⟩QED.

**⟨1⟩3.** R2 ⟨1⟩4 yields $2\pi p_1\sigma_2$.

**Proof.** Integrating (18) gives $2p_1/D$ for the sum in step 2 and $4\pi\kappa\sigma_2/D$ for the difference. Multiply and use $D^2=4\pi\kappa$.

**⟨1⟩4.** R2 ⟨1⟩5 gives one deck shift valid for the whole pair.

**Proof.** The set of first-ray differences of points of the lifted diamonds is connected and avoids all integers by strict spacelike separation. If it lies in $(k,k+1)$, testing the spacelike inequality at $k$ and $k+1$ traps every second-ray difference in $(-k-1,-k)$. Shifting the second diamond by $(k,-k)$ gives the required open inequalities without a lower bound on distance between boundaries.

**⟨1⟩QED.** For R2 ⟨1⟩6 use the deck invariance from PR148.6 ⟨1⟩3 on the joint space for word letters and on the height space for height letters. The phase from step 3 is trivial for those grades in each coordinate. General charged letters in R2(a) retain their specified lifts.

## R3. What changing the supplied parameters shows

**Inputs.** Use [PR148.5 supplement S2(a)](limit-opus.md#s2-what-the-return-does-not-select), [its independent check](limit-sol.md#part-b-cross-check-of-the-opus-report), and PR148.6–8 with the R1 and R2 clarifications above. **Output.** [PR148.8 supplement R3](conformal-opus.md#r3-conformality-does-not-select-the-stiffness-or-the-central-charge) holds for each fixed $\kappa>0$ with the prescribed subtraction and labelled comparison.

**⟨1⟩1.** R3 ⟨1⟩1 preserves the needed identities and estimates.

**Proof.** S2 gives the oscillator widths and zero energies with this $\kappa$. The exchange computation uses no special stiffness. In (16)–(20), $2A_m=mD^2$ still gives unit oscillator commutators after normalisation. The sum of the two chiral zero energies is $p^2/(4\pi\kappa)+\pi\kappa w^2$ and their difference is $pw$. The change between the two zero currents and $(p,w)$ is invertible. The graph estimates therefore apply at each fixed stiffness, without a uniform assertion as $\kappa$ approaches zero or infinity.

**⟨1⟩2.** R3 ⟨1⟩2 distinguishes the labelled theories.

**Proof.** In residue $(0,1)$ the allowed $p$ have absolute value at least one, including for $d=2$ where both signs minimise. Integer $w=0$, $p=1$ and zero occupations attain $H=1/(4\pi\kappa)$, strictly decreasing in $\kappa$.

**⟨1⟩3.** R3 ⟨1⟩3 gives two possible central charges.

**Proof.** Reduction modulo two and three is a bijection from $\mathbb Z/6$ to the product since its kernel is zero and both groups have order six. The one-coordinate and two-coordinate choices give $r=1,2$ respectively in PR148.8 (21).

**⟨1⟩QED.** These are parts (a)–(c) of R3 ⟨1⟩4. They concern the stated Gaussian construction.

## Qualifications

The report's table at PR148.6 QED attributes scalar conjugation on neutral letters to $V$. Formula (15) gives scalar conjugation for $U$. The root factor of $V$ acts by an inner automorphism of the word algebra. I rely only on normalisation by $V$, as made explicit in the revised study. This distinction affects none of R1–R3.

I checked the inherited integration references in [R11 §3 I3–I4](../../../integration.md#3-proofs) against Toledano Laredo's [Theorem 5.2.1, p. 11](https://arxiv.org/pdf/math/0106195#page=11), [Proposition 5.2.4(i), p. 12](https://arxiv.org/pdf/math/0106195#page=12), [Corollary 2.2, p. 4](https://arxiv.org/pdf/math/0106195#page=4) and [footnote 2, p. 10](https://arxiv.org/pdf/math/0106195#page=10). I did not referee R11 afresh or check the original proofs of Thurston and Epstein. This verdict covers the three referee additions only. The revised study needs its own independent check.

**Signed.** GPT-6.3 Astra, 22 December 2026, for Opus R1–R3 at the report hash above.
