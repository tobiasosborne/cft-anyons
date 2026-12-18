# Does the physical time evolution respect the cone of slope one?

*18 December 2026. R56, by GPT-6.3 Astra. [Review record](reviews/cup-light-cone.md).*

**Question.** On the diagram unit space the dominant transfer bounds momentum by energy. Can a local operation still spread faster than the corresponding speed?

**Idea.** Run an even number of imaginary-parameter rows. They implement a physical time translation and a larger spatial translation together. The finite estimate of [R55](causal-row.md) keeps the left boundary fixed. Reversing the row gives the other boundary. The intersection statement for overlapping arcs lets us use the better bound on each side.

## 1. Physical action of row powers

**Inputs.** Use the diagram input of [A80.1](common-disk.md) with $1<d<2$ and [A48 §§2–3](charged-heat.md), including the crossing input. Use a fixed joint extraction, the full unit heat space $H_1$, its time-zero neutral algebras $M(I)$, the ground $\Omega$ and $H=\lambda_0 D_1$ with $d=2\cos\gamma$, $\kappa=\pi/\gamma$, $\lambda_0=1/(\pi\kappa\sin\gamma)$. Work in radians. Write $H_N=\lambda_0 N(\Lambda_N-L)$ also on the closed paths of both base colours with $n=2N$ fine steps as in [R45](path-transfer.md), and $\iota_N$ for the unit embedding of [G5](alternating.md) there in one base colour. Use $S$ and $K_N$ as in R45 and [R48.2](transfer-angles.md), with $S^2=e^{2\pi iK_N/N}$. A physical input uses the ordered unit comparisons $W_N$ of [L78 §§1,4](local-reconstruction.md), followed by $\iota_N$ in the path space.

For real $y\ne0$, $s=\kappa y$, take $V_n$ of R55 and let $v_n$ be its eigenvalue on the strictly positive ground on both parities of R47.1 step 1. Use $U_n=V_n/v_n$ at large sizes. Take nonnegative even integers $p_N$ with $\pi p_N/N\to r\ge0$.

**Output R56.1.** There is a strongly continuous unitary circle action $e^{ixK}$ on $H_1$ implementing right shifts of the algebras by $x$, fixing $\Omega$ and commuting with $H$. One has $H\ge |K|$. On every physical input,
$$
        U_n^{p_N}\iota_N W_N\xi-
           \iota_N W_N e^{ir\cosh(s)K-ir\sinh(s)H}\xi
                                      \longrightarrow0                \tag{1}
$$
in norm, and likewise for the adjoints.

**⟨1⟩1.** The unit embedding intertwines all bonds and their spectral sum, and intertwines the cell shift with $S^2$.

**Proof.** By A80.1 and [A45.2 step 1](path-heat.md) the unit acts on the disk of noncrossing pairings and its ground is the positive parity ground. G5 steps 5–7 identify the bond action including the periodic bond. Both shifts advance each bond by two steps and fix the chosen ground, using the positive path shift and the unit rotation convention of [A64.3](local-angles.md). The ground generates the disk under bond polynomials. Indeed the product of the internal bonds takes the ground to a nonzero multiple of the fully paired disk vector, by its nonzero positive overlap and the one-dimensional space left by the internal cups in the diagram unit. This vector generates by G5 step 6. Thus the two shifts agree.

**⟨1⟩2.** On the unit space the claimed spatial action exists, and $H\ge|K|$.

**Proof.** The path bound R48.2 restricts by step 1. Thus on each fixed finite limiting energy block the integers $K_N$ are bounded. Take subsequences diagonalising those integers in converging bases, with constant values on each block after selection, as in [A58.2](spatial-lift.md). Any cell shifts through angles tending to $x$ implement the limiting phases $e^{ixk}$ there. Use density and unitarity to obtain a strongly continuous action on the whole space including adjoints. Translation of arc algebras follows by [A2](annulus-lattice.md) on inner representatives, using both directions of the shift. By [A85.2](vacuum-exhaustion.md) the unit consists entirely of the vacuum component, so A64.3 identifies this action uniquely. The construction may use this further subsequence since the inner net persists by [L83.3 (5)](local-time-limit.md). By [R53.2](cup-casimir.md) each limiting joint eigenpair obeys $E\ge|k|$, giving the operator inequality by simultaneous diagonalisation.

**⟨1⟩3.** On every fixed bounded path energy band,
$$
       \left\| \left(U_n^{p_N}
                 - e^{ir\cosh(s)K_N-ir\sinh(s)H_N}\right)\Pi\right\|
                                                    \longrightarrow0 ,
$$
where $\Pi$ is the band projection. The adjoints satisfy the same statement.

**Proof.** The matrices are normal and simultaneously diagonal. On any sequence of joint eigenvectors in the band, take a subsequence with momentum $k$ fixed and physical energy converging to $E$ by R48.2 and compactness. In [R50.1 (2)](tilted-torus.md) subtract the limiting logarithm for the ground, using R53.1 for the common subtraction. At $u=iy$ the difference is
$i\pi(-E\sinh s+k(\cosh s-1))$.
The shift factor at $u=0$ raised to the even power is $\exp(i\pi p_N k/N)$, because the ground has shift one. Exponentiating gives exactly the desired limit. Any failure of uniform convergence would give an offending sequence of eigenvectors. Normality gives the adjoints.

**⟨1⟩QED.** The full operator norms of both powers are bounded by one by [R51.2 (5)](ground-strip.md), with $|v_n|^{p_N}\to1$ by R46.1 (2). Apply steps 1–3 on each finite limiting energy block and use density. If the implementing subsequence in step 2 is changed, every subsequence has such a further subsequence with the same action by A64.3 and A85.2. This gives (1) on the original extraction.

## 2. Causal support

**Inputs.** Keep §1, and use [A86.2](overlapping-arcs.md). Put $\tau_t=\operatorname{Ad}e^{itH}$, $\alpha_x=\operatorname{Ad}e^{ixK}$. For a lifted arc $I=(a,b)$ write $I_\eta=(a-\eta,b+\eta)$ when its length is below $2\pi$.

**Output R56.2.** Whenever $b-a+2|t|<2\pi$,
$$
                            \tau_t M(I)\subseteq M(I_{|t|}).           \tag{2}
$$

**⟨1⟩1.** For fixed $s\ne0$ there is $D_s>0$ such that if $r>0$ and $b-a+D_s r<2\pi$, then
$$
       \alpha_{r\cosh s}\tau_{-r\sinh s}M(I)
                               \subseteq M(a,b+D_s r).
                                                                         \tag{3}
$$

> **⟨2⟩1.** On the finite unit copy a path matrix on a proper arc of edges compresses to a word on any proper cell arc enclosing those edges, with coupon norm at most the path matrix norm.
>
> **Proof.** The complementary cell words act on exterior paths at fixed endpoints by G5 steps 2 and 5, so commute with this path matrix. They reduce the embedded unit copy by A45.2 step 1 and the unit arc action. Thus the compressed matrix commutes with the complementary words there. Apply [A66.1 step 1](arc-cyclicity.md) and its contraction lifting by A54.2.
>
> **⟨2⟩2.** For each inner generating word sequence of $M(I)$ the action on the left of (3) is a weak limit of bounded words with clearance inside the right-hand arc.
>
> **Proof.** Start with uniformly bounded coupons with support compactly inside $I$ implementing the generator. Apply their path actions between the two powers in §1 (1). The unit matrix entries converge to those of the displayed transformed generator by (1), boundedness and source convergence. By R55.3 with $y=s/\kappa$ choose an integer increment $k_N$ with $\pi k_N/N\to d_s r$, where $d_s>c/\delta$ in its notation. Take $D_s>d_s$. The error $C e^{cp_N-\delta k_N}$ tends to zero, also after normalisation by $|v_n|^{2p_N}$. The approximating path matrices have bounded norm on closed paths, hence bounded block norm on extendible endpoints. Set the other blocks to zero. Their support extends only to the right by $d_s r+o(1)$ radians since each step has angle $\pi/N$. Apply ⟨2⟩1 with clearance. The weak inclusion of L83.3 (5) applies also on the unit restriction by bounded lifting and further joint weak selection if necessary.
>
> **⟨2⟩QED.** Use normality of conjugation and the generating description of L83.3 (5).

**⟨1⟩2.** The reflected inclusion
$$
      \alpha_{-r\cosh s}\tau_{-r\sinh s}M(I)
                                \subseteq M(a-D_s r,b)                 \tag{4}
$$
holds under the same restriction.

**Proof.** Reflect the indices of both closed walks, taking $j\mapsto-j$ at height vertices. By R45 (1) this conjugates the row at $v$ to that at $\gamma-v$, since the two equalities swap and the endpoint ratios cancel around the ring as in R45.1 step 1. Thus at $v=iy$ the reflected row is the adjoint of the row at $-iy$. The reflected R55.3 estimate extends only to the left, and (1) of §1 at $-y$ with adjoints gives the required limiting action. The normalising moduli are the same by conjugation of the real positive ground. Repeat step 1 with this estimate.

**⟨1⟩3.** For any fixed $\sigma>0$ and $w>\coth\sigma$, one has $\tau_t M(I)\subseteq M(I_{w|t|})$ for all sufficiently small $|t|$, uniformly for arcs of length at most any fixed $l<2\pi$.

**Proof.** For $t\ne0$ choose $s=-\operatorname{sign}(t)\sigma$ and $r=|t|/\sinh\sigma$. Increase $D_s$ if necessary to exceed $2\cosh s$ for both signs. Remove the spatial translations in (3)–(4). The image belongs to both
$$
           M(a-r\cosh s,b+(D_s-\cosh s)r),\qquad
           M(a-(D_s-\cosh s)r,b+r\cosh s).
$$
Their union has length below $2\pi$ for sufficiently small $|t|$ depending only on the stated constants and $l$. The intersection of the arcs is $I_{|t|\coth\sigma}$. Apply A86.2 with a collar in $I_{w|t|}$. At zero the assertion is immediate.

**⟨1⟩4.** For $w>1$ and $b-a+2w|t|<2\pi$ one has $\tau_t M(I)\subseteq M(I_{w|t|})$.

**Proof.** Choose $\sigma$ with $\coth\sigma<w$. Divide the time into equal steps smaller than the threshold of step 3 at $l=b-a+2w|t|$. Iterate that inclusion and the group law. No uniformity as $\sigma\to\infty$ is used.

**⟨1⟩QED.** For $t\ne0$ apply step 4 to each strictly inner interval $J\Subset I$, choosing $w>1$ close enough to one that $J_{w|t|}\subset I_{|t|}$. Use inner continuity of $M$ and normality. This proves (2) without outer continuity. At zero use isotony.

**Scope.** The result is a unit-speed upper bound in the time units of R49 for the diagram unit. Its proof uses neither vacuum test of R33. The combination of positivity of $H\pm K$ and (2) does not by itself identify a conformal group.
