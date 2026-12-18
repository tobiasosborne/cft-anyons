# Can the two cylinder tests and the entire vacuum response miss a physical state?

*18 December 2026. PR15 (X1), by GPT-6.3 Astra. [Review](../reviews/reconstruction/coexistence-review.md) · [Proof guide](README.md).*

Even the microscopic vacuum energy response at every harmonic can miss a family of bounded-energy states. The following example is deliberately constructed to test necessity. It shows what would go wrong with using only partition functions and vacuum stress. The construction is not a prescription for generating a field theory.

## 1. Coexistence with one critical component

**Inputs.** Use the single Fibonacci layer in [F-A](families.md), its positive self-dual cup and its analytic inputs, including [R53.1](../cup-casimir.md) and [R63.1](../uniform-conformal.md). Denote its unshifted maximum for $n$ cells by $\Lambda_n^\tau$, so
$$
          n(\Lambda_n^\tau-fn)\longrightarrow
               \kappa=\frac{7/10}{12\lambda_0}>0.
$$
Write $d=\varphi$. In the very same category set $u=1\oplus\tau$, with direct sum cup, and use $Y=u u$. For $a=1,\tau$ let $P_{aa}$ be the projection to the two indicated summands. Let $U_\tau$ be the original cup times its adjoint on $\tau\tau$, extended by zero. For a constant $J>0$ put
$$
 \begin{split}
 A'&=U_\tau+J P_{\tau\tau}+(1+dJ)P_{11},\\
 B&=U_\tau+J P_{\tau\tau}+\big((2-d)J+f-1\big)P_{11},\\
 A&=A'-\frac{1+dJ}{1+d}\,1 .
 \end{split}                                                       \tag{1}
$$
Use the alternating heat generators $A,B$ of [T-A](pressure.md) in the sense of the sign in the exponent, with density $-B_j-(A_j+A_{j+1})/2$. In particular no positivity of $A$ itself is required. Lengths are all sufficiently large even numbers of whole cells.

**Output X1.** For all sufficiently large fixed $J$, the finite reflection hypothesis (R), **both** ratios in T-C (4), the compressed energy bound and the vacuum response (P) in §3 of the [main result](principle.md) hold. Yet [W3 (S)](windows.md) fails on one cell, (I) fails on every proper arc, and there is a normalised bounded-energy eigenstate orthogonal to every local preparation from the vacuum on any fixed proper arc, even with no norm bound on the preparing operator.

**⟨1⟩1.** Condition (R) holds.

**Proof.** The quarter turn takes $P_{aa}$ to $R_a R_a^*$ for the individual cup $R_a$, and $U_\tau$ to $P_{\tau\tau}$, by inserting the summand inclusions on all four legs. Thus $S(B)$ is Hermitian and $S(A')$ is positive with eigenvalue $1+dJ$ on both $R_\tau,R_1$. The last subtraction in (1) removes that eigenvalue just on the total cup line. Apply T-B for the compression.

**⟨1⟩2.** With $A'$ in place of $A$, put $L$ equal to the sum of heat bonds and $f_J=2J+f$. The all-$\tau$ block has $L=2Jn+L^\tau_n$, and the all-unit block has $L=f_J n$. On every mixed block,
$$
                     L\le f_J n-((2-d)J-C)                          \tag{2}
$$
for a constant $C$ independent of $J,n$ when $(2-d)J>C$.

> **⟨2⟩1.** The $2n$ choices of strand summands specify reducing blocks, with zero heat bond across unequal summands.
>
> **Proof.** Use (1) before scalar subtraction. Naturality of the seam crossing preserves the summand indices, including for the last bond. The two constant strings give the two displayed values directly.
>
> **⟨2⟩2.** On an open run of $l$ consecutive $\tau$ strands, the sum of its internal cup terms has top at most $fl/2+C_0$ with one absolute $C_0$.
>
> **Proof.** Decompose $\tau^l$ into simple output blocks. Each block on the multiplicity leg embeds isometrically in the unit puncture of a closed ring on $l+q$ strands by pairing its output with its dual in $\tau^q$, where $q=2$ or $3$ gives even $l+q$. Both powers contain both simples. This intertwines all internal terms. The added cups are positive, so use $\Lambda^\tau_{(l+q)/2}$ and R53.1. Enlarge $C_0$ for bounded $l$. A run in a punctured ring has these same word bounds by recutting at a break.
>
> **⟨2⟩3.** Every run of either kind has internal heat sum bounded above by $J l+fl/2-(2-d)J+C$.
>
> **Proof.** A $\tau$ run adds $J(l-1)$ to the preceding estimate. In a unit run, write $a,b$ for the numbers of internal $A',B$ bonds. Then $a+b=l-1$ and $|a-b|\le1$. The coefficient of $J$ is $l-1+(d-1)(a-b)\le l-(2-d)$. The rest is $a-b+fb\le fl/2+1+|f|$ since $|b-l/2|\le1$.
>
> **⟨2⟩QED.** Sum over all the runs. In a mixed block there is at least one such deficit. The common scalar in passing back to $A$ changes neither ratio nor any centred energy.

**⟨1⟩3.** The values of $b_\pm$ in T-C can be fixed independently of sufficiently large $J$.

> **⟨2⟩1.** For each prescribed finite list of positive aspect ratios $s=T/n$, the mixed contribution to any trace after division by $e^{T f_J n}$ tends to zero if $J$ is sufficiently large.
>
> **Proof.** The dimension of the entire space, even with the fixed weights, is at most $C_1 e^{C_2 n}$ by the fusion matrix of $Y$. Apply (2) with $s((2-d)J-C)>C_2$ for the least of the prescribed ratios.
>
> **⟨2⟩2.** The first purity ratio passes for a fixed sufficiently large $b_+$.
>
> **Proof.** Normalise each trace by its all-$\tau$ top exponential. The weighted all-$\tau$ trace has upper limit tending to one as $b_+\to\infty$ by [A48.2 (2)](../charged-heat.md). The all-unit contribution at $b_+$ tends to $e^{-b_+\kappa}\sum_z d_z\dim\operatorname{Hom}(Fz,1)$. Choose $b_+$ so that their combined upper limit is strictly below $\sqrt2$. The numerator contains the unit ground term one. Apply ⟨2⟩1.
>
> **⟨2⟩3.** The second ratio passes for a fixed sufficiently small $b_->0$.
>
> **Proof.** Write $P(n,T)=e^{-fTn} F_1^\tau(n,T)$ for the original unshifted layer. By F-A step 2 the ratio $P(2n,bn)/(\mathcal D P(n,bn)^2)$ tends to one in the order of large lengths and then small positive $b$, using lower limits. Also $\lim_{b\downarrow0}\liminf_n P(n,bn)=\infty$. Indeed for every fixed rank the normalised unit energies are bounded eventually, since otherwise a subsequence would have a joint R63 limit with finite-dimensional unit space, contrary to its positive central charge. The factor returning from ground to bulk is $e^{bn(\Lambda_n^\tau-fn)}\to e^{b\kappa}$. Retain any fixed number of terms and send $b$ down to zero. In the new unit trace divided by the bulk exponential the extra constant-string contribution is exactly one. Dropping it from the numerator, the old ratio is reduced in the lower bound only by the factor $(1+1/P(n,bn))^{-2}$ in the limit, by ⟨2⟩1. Thus choose $b_-$ with strict slack.
>
> **⟨2⟩QED.** Take $J$ large enough in ⟨2⟩1 for $b_+,2b_+,b_-,b_-/2$. Both strict comparisons hold. T-C now supplies uniform heat bounds at **every** fixed positive time.

**⟨1⟩4.** Test (P) holds at $v=1/\lambda_0$.

**Proof.** By (2) and $\kappa>0$ the joint ground is eventually the original pure $\tau$ ground, unique by A48.2. Every energy mode preserves this string. The density there differs from the original one by a constant per cell, which vanishes for each fixed nonzero harmonic eventually. With the common subtraction the energy agrees exactly. Use R63.1, then the compressed bound and §3 of the main result.

**⟨1⟩QED.** In the unit puncture the all-unit string gives one unit vector at scaled energy $n(\Lambda_n^\tau-fn)\to\kappa$. Its projection onto the unit choice at a single cell is itself, while the vacuum probability of that measurement is zero. Its heat probability has positive lower limit by step 3 at any fixed $b>0$. This violates (S) and the event criterion [M2](overlap.md) on any arc containing that cell. For preparation on a fixed proper arc choose the test cell in its complement. Any local action on the vacuum still has zero component there in that summand, by exterior commutation, proving orthogonality. Steps 1–4 give the other claims.

**Consequence.** Together with the two-speed example F-A, this separates the two questions experimentally. A vacuum can have exactly the desired critical response while missing physical sectors locally. Conversely every required sector can be locally accessible while energy travels at different speeds.
