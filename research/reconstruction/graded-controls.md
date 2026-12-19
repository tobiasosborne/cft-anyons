# What controls a ring with an odd number of strands?

*19 December 2026. PR81, by GPT-6.3 Astra. [Review](../reviews/reconstruction/graded-controls.md).*

The even part of a graded category can carry a critical paired chain. Running the same bond on a circle with an odd number of strands changes the allowed total charges. Even on the paired lengths two distinct punctures can carry the paired vacuum. Here we derive the heat and local bounds at the missing lengths and distinguish those two vacua by one strand of rotation. The application is [PR80](graded-transfer.md).

## 1. Paired input and two vacuum lines

**Inputs.** Let $\mathcal C=\mathcal D\oplus\mathcal C_1$ be a faithfully $\mathbb Z_2$-graded unitary fusion category in [A1–A2](../annulus-lattice.md) conventions. Assume $\mathcal D$ nontrivial. Let $x\in\mathcal C_1$ generate $\mathcal C$, with standard symmetric self-duality $R:1\to xx$, $R^*R=d$. Section 6 allows the other sign. Thus $X=x^2$ generates $\mathcal D$ and contains $1$. Take the rightward turn $S$ of [A24 §1](../turned-strip.md#1-the-cut), with $S(1)=RR^*$. Use a single Hermitian $T\in\operatorname{End}(xx)$ such that
$$
          S(T)\ge0,\qquad S(T)R=0,\qquad T^\vee=T.                 \tag{1}
$$
This is a homogeneous version of [PR10 (R)](pressure.md#1-bonds-measurements-and-the-spatial-transfer). At **all large even numbers** $N$ of paired cells assume the symmetric density in $\mathcal D$
$$
           h_j^0=-T_{2j+1}-\tfrac12(T_{2j}+T_{2j+2})               \tag{2}
$$
passes [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input). Here $T_i$ acts on strands $i,i+1$ numbered from zero. The odd-index bonds in (2) are words on two cells by padding on both sides, with the paired seam. The hypothesis on $\mathcal D$ does not require $x\in\mathcal D$.

For $z$ simple in $Z(\mathcal C)$ put $a_z=Fz$, $d_z=d_{a_z}$. On
$$
        K_z(L)=\operatorname{Hom}_{\mathcal C}(a_z,x^L)
$$
use the A1 positive shift $U$ by one strand and its translates of the same $T$, including at the seam. Put $B_L=\sum_{i\bmod L}T_i$. Empty spaces are allowed. For $L\in4\mathbb N$ let $\Lambda_L$ be the top of $B_L$ on the unit.

**Output PR81.1.** At all sufficiently large $L\in4\mathbb N$, the joint space has exactly two top lines at $\Lambda_L$, one each in $1$ and the parity lift $\chi$ of the unit. This lift crosses degree $a$ by $(-1)^a$. The two shifts differ by a minus sign. The gap below these lines in units $L/2$ and the heat bound of PR1 in those units hold uniformly.

**⟨1⟩1.** At $L=2N$ the space in $z$ is the sum of the $\mathcal D$ rings on $X^N$ with multiplicities
$$
              m_{p z}=\dim\operatorname{Hom}_{Z(\mathcal D)}(p,[a_z]),
$$
where brackets restrict to the even summand with the even crossings. This identification preserves paired words and shifts by two strands.

**Proof.** The even crossings preserve both summands since the grading is abelian. Decompose $[a_z]$ by central isometries, then restrict each vector to those summands. This is isometric for the trace metric by cyclicity. For the shift use naturality in the central label and composition of the bends in A1. In particular $-B_L$ is exactly the sum of (2) on every copy.

**⟨1⟩2.** Only $m_{1,1}=m_{1,\chi}=1$ contribute to the unit row.

**Proof.** Use [PR60.2 (3)](subcategory-transfer.md#2-the-states-after-joining) for $\mathcal D\subset\mathcal C$, with module label and left multiplication word both $1$. It gives
$$
      \sum_z \dim\operatorname{Hom}(a_z,1)\, m_{1z}
        =\dim\operatorname{Nat}_{\mathcal D}
                  (\mathrm{Id}_{\mathcal C},\mathrm{Id}_{\mathcal C})=2 .
$$
Indeed the natural transformation is scalar on each simple and the scalar is constant on each grading component. For simples $i,j$ of equal degree use $j\subset i(\bar i j)$, and even right multiplication cannot change degree. A positive $m_{1z}$ requires $1\subset a_z$. The two displayed central structures on the unit already use the whole sum.

**⟨1⟩QED.** The underlying words for those two labels are identical, and a single bend uses one crossing with $x$, of opposite signs. Apply PR1 test 1 on $\mathcal D$ in step 1 with $N=L/2$. All multiplicities are fixed finite numbers.

## 2. Fixing the one-strand phase

**Inputs.** Use §1 at a fixed $L=2N$, $N$ even, with simple top on the unit. The following finite argument uses only (1) and this simplicity. Write $X_N=x^N$.

**Output PR81.2.** The unit top line has $U=1$.

**⟨1⟩1.** Perturb every bond to $W=T+\delta RR^*$ with $\delta>0$. On vectorising
$$
     A\in\operatorname{End}(X_N)\longmapsto
                       (1_{\bar X_N}\otimes A)R_{X_N},
$$
the perturbed unit sum acts as
$$
                    A\longmapsto H A+A H+K_1(A)+K_2(A).             \tag{3}
$$
Here $H$ is the sum of $W$ inside the open right half. The two $K_i$ preserve the positive cone. $K_1$ at the central bond satisfies
$$
          K_1(A)\ge\delta\,1_x\otimes\operatorname{ptr}^{L}_x A
                            \qquad(A\ge0),
$$
with unnormalised partial trace.

> **⟨2⟩1.** Vectorisation is unitary from the categorical trace metric. The internal bonds give $HA+AH$.
>
> **Proof.** Apply (P) and (T) of A1 with the nested cups. $W^\vee=W$ by (1) and the symmetric zigzags, so the open sum on the reversed left half transposes to the same $H$.
>
> **⟨2⟩2.** With $Y=x^{N-1}$, $J=1_x\otimes R\otimes1_Y$, the central contribution is
> $$
>                   K_1(A)=J^*(S(W)\otimes A)J .
> $$
>
> **Proof.** In the vectorisation expand $R_{X_N}=(1_{\bar Y}\otimes R\otimes1_Y)R_Y$. The unbent central action on $x x Y$ is $(W\otimes1_Y)(1_x\otimes A)(R\otimes1_Y)$. To put the first leg back on the input apply $R^*\otimes1_{xY}$ after prefixing $1_x$. The resulting first contraction $(R^*\otimes1_{xx})(1_x\otimes W\otimes1_x)(1_{xx}\otimes R)$ is the inverse turn of $W$ by A24.1 step 1. It equals $S(W)$ since two turns give $W^\vee=W$ by the nested transposition in A1. Equivalently, insert that inverse turn into $J^*(S(W)\otimes A)J$ and cancel the inner zigzag.
>
> **⟨2⟩QED.** By A24.1, $S(W)=S(T)+\delta1\ge\delta1$, giving the stated positivity and lower bound in ⟨2⟩2. Moving one half around the unit puncture takes $A$ to $A^\vee$ by (T) and nesting, exchanges the two cuts and preserves positivity. This gives the other cut term.

**⟨1⟩2.** There is a nonzero positive eigenmatrix $A$ at the top of (3). Its support $P$ commutes with $H$ and has the form $1_x\otimes P_1$.

> **⟨2⟩1.** The exponential of (3) at positive time preserves the cone.
>
> **Proof.** Exponentiate the internal terms by congruence with $e^{tH}$ and the two positive maps by their series. Use the finite-dimensional Lie product limit. After removing the top exponential and sending time to infinity one obtains the top spectral projection, since (3) is self-adjoint in step 1's metric. This projection cannot kill the spanning cone, proving existence.
>
> **⟨2⟩2.** Each $K_i(A)$ is supported on $P$.
>
> **Proof.** Compress the eigenvalue equation by $1-P$. The sum of the two positive compressions vanishes. Positivity kills their off-diagonal blocks too. Compressing the same equation from $P$ to $1-P$ now gives $(1-P)HA=0$, so $[P,H]=0$.
>
> **⟨2⟩QED.** Take $P_1$ the support of $\operatorname{ptr}^{L}_x A$. Step 1 and ⟨2⟩2 imply $1_x\otimes P_1\le P$. Conversely the trace against $1_x\otimes(1-P_1)$ vanishes by (P) of A1, giving equality by faithfulness.

**⟨1⟩3.** In fact $P=1$.

> **⟨2⟩1.** If $P=1_{x^j}\otimes Q$ with $1\le j<N$, then
> $$
>                   [W\otimes1_Z,1_x\otimes Q]=0,
>                   \qquad Z=x^{N-j-1}.
> $$
>
> **Proof.** In $[H,P]=0$ drop the first $j-1$ strands by normalised partial trace. The terms left are the displayed commutator and the commutator of the remaining internal sum with $Q$, padded by $1_x$. The left partial trace of $W$ is scalar. Indeed $R^*S(T)=0$ says the bend of $\operatorname{ptr}^{L}_x T$ is zero by the formula for $S$ in A24.1, and $\operatorname{ptr}^{L}_x(RR^*)=1_x$. Thus tracing the next strand kills the displayed commutator, so the other one vanishes separately.
>
> **⟨2⟩2.** $Q=1_x\otimes Q'$ for a projection $Q'$.
>
> **Proof.** Bend the first input in ⟨2⟩1. The map
> $$
>    (1_x\otimes W\otimes1_Z)(R\otimes1_{xZ})
>          =(S(W)\otimes1_{xZ})(1_x\otimes R\otimes1_Z)
> $$
> intertwines $Q$ with $1_{xx}\otimes Q$. The equality follows from the turn formula by a zigzag. Cancel the invertible $S(W)$, acting outside $Q$. Multiply on the left by $1_x\otimes R^*\otimes1_Z$ and divide by $d$ to obtain $Q=1_x\otimes(d^{-1}\operatorname{ptr}^{L}_x Q)$. Padding is faithful, so the last factor is a projection.
>
> **⟨2⟩QED.** Iterate from step 2. The nonzero final projection belongs to $\operatorname{End}(1)$.

**⟨1⟩4.** For all sufficiently small $\delta>0$ the perturbed top line has $U=1$.

**Proof.** At this fixed length simplicity persists by continuity. The two adjacent cup tilings are vectorisations of nonzero positive matrices. For the tiling with no cup crossing either cut it is $vv^*$ with $v=R^{\otimes N/2}$, by (T). Its one-strand translate has the two outside pairs crossing the cuts and vectorises $1_x\otimes ww^*\otimes1_x$ with $w=R^{\otimes(N/2-1)}$. This follows by removing the two boundary bends by the symmetric zigzags. Both overlaps with $A$ are strictly positive by step 3. Since $U$ preserves the top line, their quotient forces its phase to be one.

**⟨1⟩QED.** Let $\delta\downarrow0$ at the fixed length. The simple spectral projection converges and $U$ is independent of $\delta$.

## 3. Two cuts at any circumference

**Inputs.** Use §1 and arbitrary nonnegative real weights $c_i$ on the bonds. Let $F^L_z(c;A)$ be $\operatorname{Tr}_{K_z(L)}(e^{\tau\sum_i c_i T_i}A)$ for $\tau>0$. Cut the circle between strands at two bonds, leaving $k,L-k$ strands, each at least three. In the first strip put an effect $0\le A\le1$ supported away from both boundary strands. Form the weights $c',c''$ on lengths $2k,2(L-k)$ by reflecting the respective strips. Each keeps both cut weights once and duplicates its internal weights in mirror order. Use the original placement of $A$ in the first copy.

**Output PR81.3.** For every simple $z$,
$$
       F_z^L(c;A)^2\le d_z^2\,
                F^{2k}_1(c';A)\,F^{2(L-k)}_1(c'';1).                \tag{4}
$$
The estimate also holds for empty insertions. It requires no checkerboard on the original ring.

**⟨1⟩1.** There is a common finite time mesh on which the spatially read trace in each turned puncture $w$ is $\operatorname{Tr}(V_w W_w)$ for two strip operators. The traces $\operatorname{Tr}V_w^*V_w$ and $\operatorname{Tr}W_w^*W_w$ read the two reflected diagrams.

> **⟨2⟩1.** Use $M$ periods of gates $1+(\tau/M)c_i T_i$, once per bond per period. Put the **two cut gates together** in the first layer and all other gates in separate successive layers. Put $A$ between periods just before the first layer, once. Split each cut gate in the turned reading into two equal positive square roots.
>
> **Proof.** The cut bonds are disjoint. The turned matrix is $RR^*+(\tau/M)c_i S(T)\ge0$. Use [A52.1 steps 1–2](../turned-ring.md#1-changing-the-direction-of-the-trace) with symmetric duals for $x$. After splitting, each cut meets two legs per period at the same times, so the intermediate turned word is $x^{2M}$ on both cuts. All remaining gates lie on one side or the other. The turned puncture operators on these strips compose by A52.1, with transverse seam away from the single insertion.
>
> **⟨2⟩2.** The reflected diagrams read in the original direction have the indicated weights and insertions $A\otimes A^{\rm r}$ and $1$, where $A^{\rm r}=(A^*)^\vee$.
>
> **Proof.** Use the adjoint rule of A52.1 step 1 as in [PR11 W1 step 2](windows.md#1-a-quantitative-change-of-circumference). Reflection reverses space and preserves the original time. Each half gate at the cuts is self-adjoint and recombines with its copy. Other gates reflect to the same gate by $T^\vee=T=T^*$. Within each period the internal gates now occur in mirrored disjoint pairs, with one full gate at each cut. The two copies of the mark are disjoint at the same time. The reflected order of the legs gives the stated transpose.
>
> **⟨2⟩QED.** The original-direction period on each of the three diagrams is $1+(\tau/M)\sum c_i T_i+O(M^{-2})$ with its own weights at fixed sizes. Powers thus converge to the corresponding exponentials, also in traces with the stated insertions.

**⟨1⟩2.** In the inverse turn to $z$ the absolute value of each trace coefficient is at most $d_z$ times the positive coefficient of that trace in the inverse turn to $1$.

**Proof.** Use [PR10 §1](pressure.md#1-bonds-measurements-and-the-spatial-transfer), from A52.1, A78.1 and L90.1. The unit coefficient is $d_w/\dim\mathcal C$ and the absolute bound is $d_z d_w/\dim\mathcal C$.

**⟨1⟩QED.** Use Hilbert–Schmidt Cauchy–Schwarz on the strip operators and scalar Cauchy–Schwarz with step 2's unit weights. Invert the turns on both sums of squares and take the mesh limit by step 1. Since $0\le A^{\rm r}\le1$, the marked double insertion costs at most $A$ alone against the positive heat. This proves (4).

## 4. Heat and modulated energy between scheduled lengths

**Inputs.** Interpolate $\Lambda_L$ on $4\mathbb N$ linearly to a number $\ell_L$ at every large integer length. Define
$$
     D_L^x=\tfrac L2(\ell_L-B_L),\qquad
     f=\lim_{L\in4\mathbb N}\Lambda_L/L,\qquad
     \kappa_L=\ell_L-fL,
$$
where existence of the limit is part of the output. Use the filtered density
$$
          t_i=f1-\tfrac14(T_i+2T_{i+1}+T_{i+2}) .                   \tag{5}
$$
This has range four strands.

**Output PR81.4.** Uniformly for large $L$, at every parity, $D_L^x\ge0$ and $\log\sum_z\operatorname{Tr}_{K_z(L)}e^{-sD_L^x}\le C s^{-p}$ for $0<s\le1$, with the heat exponent $p>0$ of §1. Also
$$
        |\kappa_L|\le C/L,\qquad
        |\kappa_{L+1}-\kappa_L|\le C/L^2.                           \tag{6}
$$
For $|w_i|\le1$, $|w_{i+1}-w_i|\le b/L$ cyclically, and $P=1_{[0,K]}(D_L^x)$, $K\ge1$,
$$
       \left\|P\tfrac L2\sum_i w_i t_i P\right\|
                        \le C(1+K)(1+b) .                            \tag{7}
$$

**⟨1⟩1.** On scheduled lengths the limit exists with $|\Lambda_L-fL|\le C/L$.

**Proof.** Apply [PR10 T-B](pressure.md#2-a-local-lower-bound-and-a-bulk-estimate) at $N=L/2$ cells with $A=B=T$ in $\mathcal C$. We specify the change in its generation hypothesis. T-A steps 1–3 and T-B steps 1–3 need only the finite turn, the layers and even $N$, allowing empty labels. The unit maximum is $\Lambda_L$. In T-B step 4, every tested word of paired cells belongs to $\mathcal D$. The complementary paired word contains every simple of $\mathcal D$ for all large sizes, so the unit action is faithful by the same bending argument. This is the only generation needed there. The estimate (3) of T-B gives the assertion after converting the bulk per cell to the bulk per strand.

**⟨1⟩2.** Both estimates (6) hold.

**Proof.** In (4) take all weights one, $A=1$, $z=1$ and $2k=L-4$ at scheduled $L$. Take $\tau^{-1}$ times logs and send $\tau\to\infty$. This gives $2\Lambda_L\le\Lambda_{L-4}+\Lambda_{L+4}$. The interpolated correction is convex and $O(1/L)$ by step 1. Its slope on $[L,L+1]$ lies between the secant slopes from $\lfloor L/2\rfloor$ to $L$ and from $L+1$ to $2L$, both $O(1/L^2)$.

**⟨1⟩3.** For $L\notin4\mathbb N$, the nonnegativity and heat conclusions follow from the scheduled ones.

**Proof.** At $L=4m+2$ choose $2k=L-2$, $2(L-k)=L+2$. At odd $L$ use $L-1,L+1$ instead. In each case $\ell_L$ is the mean of the two reflected reference values by linearity in the same interval. Apply (4) without insertion, with unit weights, multiplying by $e^{-2\tau\ell_L}$. First take $\tau\to\infty$ at fixed sizes to exclude a negative scaled energy, then use $\tau=sL/2$ for the heat bound. The two reflected times in scaled units are $sL/(2k)$ and $sL/(2(L-k))$, comparable to $s$. Use monotonicity above time one and sum over the finite puncture list. Apply first to lengths $4m+2$, then to odd lengths. The scheduled input is §1.

**⟨1⟩4.** For real $v_i\in[1/2,3/2]$ with cyclic increments at most $1/L$ one has on all labels
$$
                       \sum_i v_i t_i\ge-C/L .                       \tag{8}
$$

> **⟨2⟩1.** At a scheduled $L$ split the indices $i$ into the two parities. Each sum uses one half of (2) plus $f$ for each selected index.
>
> **Proof.** This is (5). For one parity apply PR10 T-B (2) as in step 1, for the other conjugate by $U$. In each list the sum of squared square-root differences is $O(1/L)$, since the increments between consecutive selected indices are at most $2/L$. Replacing $\Lambda_L/L$ by $f$ in the constant term costs $O(1/L)$ by step 1. The proof works also with increment bound $b_0/L$ for any fixed $b_0$, allowing dependence on $b_0$.
>
> **⟨2⟩2.** The same estimate passes to each midpoint in step 3.
>
> **Proof.** Put $a_i=v_{i-1}$, so the coefficient of $-T_i$ is $c_i=(a_{i-1}+2a_i+a_{i+1})/4$. Mirror both lists of bond weights $a,c$ as in §3. Apply (4) with weights $c$ and no mark, taking logarithms divided by $\tau$ as $\tau\to\infty$ at fixed lengths. The top on each nonempty original block is bounded by the mean of the two reflected unit tops. On either reflected circle the reflected $c$ agrees with the same averaging of the reflected $a$ except at the two cut bonds. At each cut the discrepancy is at most $b_0/(2L)$ since a neighbouring value is replaced by the one on the other side. The two exceptions cost $O(1/L)$ in operator norm. The reflected $a$ have the same maximum increment, hence the required fixed-constant bound at comparable sizes. Their two sums add to $2\sum_i a_i$, counting each cut once per ring. Apply the estimate on the two reflected lengths to bound the original top by $f\sum_i v_i+O(1/L)$.
>
> **⟨2⟩QED.** Use ⟨2⟩1–2 and the order in step 3. There are at most two successive reflections, so a fixed enlarged increment constant suffices.

**⟨1⟩QED.** Take $v_i=1\pm\operatorname{Re}w_i/(2+2b)$ and repeat with the imaginary parts. The constant profile gives $(L/2)\sum_i t_i=D_L^x-(L/2)\kappa_L$, of norm at most $K+C$ in the compression by steps 2–3. Subtract it in (8) after scaling by $L/2$. This gives (7).

## 5. Fixed fractions at nearby lengths

**Inputs.** Take any $M\to\infty$ in $4\mathbb N$ and any $L=M+O(1)$, including odd $L$. Let $A$ be a sequence of effects in $\operatorname{End}(x^r)$ with $r\le\alpha M$, $\alpha<1$ fixed. Use the common initial segment convention. Let $\Psi_M$ be a unit top vector on the unit ring at $M$.

**Output PR81.5.** If $\langle\Psi_M,A\Psi_M\rangle\to0$, then
$$
        \left\|1_{[0,K]}(D_L^x) A 1_{[0,K]}(D_L^x)\right\|\to0
$$
on the joint space at every fixed $K$.

**⟨1⟩1.** Fix $\max(\alpha,1/2)<\beta<1$. Choose even $k$ with $k/M\to\beta$ and use a centred chart of length $\alpha' M$ strands with $\alpha<\alpha'<\beta$, rounding by pairs. At microscopic time $\tau=yM$, $y>0$ fixed, set
$$
             F_z^q(A)=e^{-\tau f q}F_z^q(\mathbf 1;A),
$$
where the notation with two arguments on the right is §3, with constant weights. For effects in the chart there is $C_y<\infty$ independent of size and effect with
$$
             F_1^M(A)^2\le C_y F_1^{2k}(A),\qquad
             F_z^L(A)^2\le C_y F_1^{2k}(A).                         \tag{9}
$$

**Proof.** Recut by shifts to align the tested word, padding an odd number of strands by one identity if necessary. On $M,2k$ use whole paired words with the same alignment. Such shifts preserve all full heat traces and the ground line. Apply (4) with first strip of $k$ strands. All sizes including $2(M-k),2(L-k)$ are comparable to $M$. By §4 the empty bulk-normalised traces stay bounded, since $e^{\tau\kappa_q}$ stays between positive constants and the scaled times $2\tau/q$ stay in a compact subinterval of $(0,\infty)$. The bulk factors multiply exactly in (4).

**⟨1⟩2.** On a further common extraction the same paired words give a normal unital homomorphism of unit arc algebras from the $2k$ chart to the $M$ chart. It identifies simultaneous weak limits on interior subarcs.

> **⟨2⟩1.** The comparison of full outputs used in [PR11 W2 steps 1–3](windows.md#2-passing-operations-from-a-shorter-angular-arc) holds here.
>
> **Proof.** Both rings are scheduled paired unit rings of $\mathcal D$, by §1. Use [L83 §§2–3](../local-time-limit.md) and PR1 for the common heat and inner algebra selections. The first inequality of (9) on both squares of differences gives W2 step 1 on bounded sets, replacing W1. Bulk versus ground scalar factors are bounded in both directions by step 1. Thus smallness in the two-sided thermal norm transfers from $2k$ to $M$, uniformly for bounded words. Use the same restricted real-time averages on the two rings as in W2 step 2. Source times $t$ in paired units correspond to target times $(2k/M)t$. The rescaled averaging kernels converge in $L^1$ to those with factor $2\beta$, as in [PR67.2 step 3, substep 2](thermal-preparation.md#2-shortening-a-ring-with-a-missing-component). The identity of restricted words uses the fixed interaction (2), and positive clearance gives the same short-time localisation. Sending the averaging width to zero after the size limit gives full output and adjoint convergence on the target whenever they hold on the source and a weak target limit is taken.
>
> **⟨2⟩QED.** Apply W2 step 3 on interior segments with that comparison. On bounded balls the thermal norm controls strong-star on the ordered spaces. The countable dense lists of implemented source operations therefore extend by strong-star continuity to normal unital homomorphisms. Both unit actions are faithful on the finite words for large complementary lengths as in §4 step 1. The last part of W2 step 3 applies also to simultaneous weak limits by first averaging at fixed width and then shrinking the width. This uses only (9), the common paired dynamics, heat bounds and the inner description of L83.3, without cylinder ratio assumptions.

**⟨1⟩3.** $F_1^{2k}(A)\to0$.

**Proof.** Pass from any subsequence to one as in step 2, taking simultaneous weak limits of the bounded positive words. The limit at $M$ has zero ground probability. It vanishes by separation from [PR2 V4](vacuum.md#4-the-intrinsic-local-net) and PR1. Use an interior arc slightly larger than the support. Its source algebra is a factor by [PR8 D1 step 4](inclusion.md) under the paired PR1 assumptions. Thus the normal unital map there is injective, so the weak limit on $2k$ also vanishes. Use the uniform heat tail at half the least positive time in step 1 to conclude convergence of the trace to zero on this subsequence. The argument works on every subsequence.

**⟨1⟩QED.** The second inequality of (9) gives vanishing of every marked heat at $L$. On the band the positive heat has a fixed positive lower bound including its bulk factor. Positivity of $A$ bounds the compressed norm by its trace there. Sum over the fixed puncture list.

## 6. The negative duality sign

**Inputs.** Allow instead a standard self-dual $x$ with opposite cups $R,\bar R=-R$ in $\mathcal C$. Test (1) **after** multiplying the associator on homogeneous triples of degrees $a,b,c$ by $(-1)^{abc}$, using the symmetric cup $R$ there. Keep (2) on $\mathcal D$ as in §1.

**Output PR81.6.** The conclusions of §§1–5 apply to the original category and its own punctures and shifts.

**⟨1⟩1.** The sign change gives a unitary fusion category $\widehat{\mathcal C}$ with symmetric $x$ and unchanged $\mathcal D$.

**Proof.** The sign is normalised and satisfies the pentagon by expansion in $\mathbb Z_2$. Keep $R$ on homogeneous objects and multiply the opposite solution by $(-1)^a$ at degree $a$. Both conjugate equations have exactly one extra associator sign $(-1)^a$, and the unchanged squared norms and partial trace on endomorphisms of a single homogeneous object give standard solutions. Extend by direct sums. In particular the cups now agree on $x$. Even tensor data are unchanged.

**⟨1⟩2.** Simple central labels correspond, preserving the underlying object and all even crossings.

**Proof.** Each underlying object of a central simple is homogeneous since its grading projections commute with the crossing on every homogeneous test object. On degree $a$ of the underlying object multiply the crossing with degree $b$ by $i^{ab}$. The three associators in the crossing equation at $b,c$ contribute $(-1)^{abc}$ in total, exactly the quotient $i^{a(b+c\bmod 2)}/(i^{ab}i^{ac})$. Naturality, unitarity and central arrow spaces are preserved, and inverse phases reverse the construction.

**⟨1⟩3.** All postcompositions on a fixed strand interval, the translated $T_i$ and the heat operators agree under this correspondence. On the unit at $L=2N$ the two shifts differ by $(-1)^N$.

**Proof.** Use the same right-associated coordinates on the underlying Hom spaces, with identical trace metrics. Reassociations of homogeneous words change only by scalar signs. In a postcomposition the two changes cancel. In the single bend of A1 the crossing and all reassociations change by scalars, so conjugation by the shift is unchanged. For the unit, in moving the first $x$ to the end of $xV$, $V=x^{L-1}$, the evaluation of $1_x\otimes k$ for $k:1\to xV$ uses the reassociation $x(xV)\to(xx)V$ with sign $-1$. The last bend uses the same $R$, with no further sign until $Vx$ is right-associated. Moving this last $x$ down the parentheses of $V$ costs the product of $(-1)^j$ for $1\le j\le L-2$. The total sign is $(-1)^{1+(L-2)(L-1)/2}=(-1)^N$, the same in the inverse move.

**⟨1⟩QED.** Apply §§1–5 to $\widehat{\mathcal C}$. Both distinguished labels have degree zero and $N$ is even on the scheduled lengths. Thus both phase conclusions return unchanged there. Elsewhere only translated operators, spectra and local effects are used. No change of associator is made on the final physical cells of PR80.
