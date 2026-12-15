# Can the Fibonacci interaction use only three adjacent slots?

*15 December 2026. T4′. Proof by GPT-6.3 Astra, checked independently by GPT-6.2 Sol. See the [review](reviews/tricritical-short.md).*

**Question.** Does [T4](tricritical-fib.md) still hold if the fusion part of the Hamiltonian has fixed strength and tests only the three adjacent slots on which it acts?

**Answer in brief.** Yes. Only the orbital current filter still needs growing support. In the flattened slot order hopping has step six. A single open momentum arc on which the sea is deeply filled is enough for the transfer argument of [W30](hopping-gap.md).

## 1. Replacement

Keep the full T4 neutral spaces, ordered slots, current penalty $Q_n$, hopping $H_n$, subtraction $E_n$ and scaling $D_n=n(H_n-E_n)/(4\pi)$. Let $p_i$ now be the unit-channel projection of occupied letters $i,i+1$ on a three-letter word. Write $d=\varphi$. As in [W28′](dimer-range.md), project off the span of the two ways to put a cup in the triple,
$$q_3=1-\frac{p_1+p_2-p_1p_2-p_2p_1}{1-d^{-2}}.$$
The numerator acts by $1-d^{-2}$ on both ranges by $p_ip_jp_i=d^{-2}p_i$ for $i\ne j$, and kills their common orthogonal complement. Put $B_n$ equal to the sum of all $6n$ slot translates of this projection, extended by zero unless all three consecutive slots are occupied. For any fixed $\mu>0$ take
$$K'_n=D_n+nQ_n+\frac{\mu n}{4\pi}B_n.$$
Thus in unscaled hopping units the interaction is $\mu B_n$. The word part contains no extra sparse-window penalty.

**T4′.** All spectral, ground-vector, heat and stress conclusions of T4 hold for $K'_n$ on the same sequences and with the same label maps. Consequently any OAR construction using those inputs applies without change. The statement concerns the fusion part alone. The total Hamiltonian still includes the scale-dependent local currents of T2.

## 2. Transfer with a longer hop

Let $N=6n$ count the individual slots. Leave the letter space $M_p$ and the W11 shift $s_{N,\gamma}$ unchanged. On the count and bend block $(p,\lambda)$ the one-particle matrix is
$$-(s_{N,\gamma}^{6}+s_{N,\gamma}^{-6}),\qquad \gamma=(-1)^{p-1}\lambda.$$
In particular $H_n$ commutes with the **one-slot** rotation, even though we shall only require cell translations of the full Hamiltonian. For $p=0$ take the trivial action. In the negative-exponent wave convention of W30 the energies are $-2\cos(6k)$, $e^{ikN}=\gamma$. The multiset is six copies of the twist grid at size $n$ by the substitution $k\mapsto 6k$. Its negative sum is at least $E_n=-12\csc(\pi/n)$ at every twist. Furthermore
$$H_n-E_n\ge\sum_{|k|<\pi/24}(1-n_k)$$
in each block, since a hole there costs at least $\sqrt2$. Here $n_k$ is the mode occupancy on the flattened grid.

Take $p_0$ sufficiently large and let $P$ be zero for $p<p_0$, the projection onto the dimer words on each even $p\ge p_0$ and zero otherwise. Let $T_p$ be the sum of the $p$ cyclic rank translates of $q_3$ on $M_p$ and $A_1=\bigoplus_{p\ge p_0}1\otimes T_p$, extended by zero below threshold. By [W28](dimer-gap.md) and W28′ item 7 the rank gap (G) of W30 holds.

For clarity, the proof of W30 items 3 and 4 uses the dispersion exactly in the free lower bound, the bounded counts and Step 5. On bounded counts use $H_n-E_n\ge-2p_0-E_n\to\infty$. In W30 Lemma 3 choose test functions with support in $(-\pi/24,\pi/24)$. The one-sided density proof needs only an open arc and the finite interpolation uses the linear independence of exponentials there. Lemmas 2 and 4 still hold on the $N$-slot grid. The two cuts use rotation by $N/2$ slots and leave both $H_n$ and $B_n$ invariant. The rank shifts and the anticommutation estimates of Steps 2–4 concern only the slot basis and the word projections. In Step 5 use the displayed hole estimate on the smaller arc. The direct sum over bend eigenvalues is still orthogonal in the auxiliary CAR space. Thus the same absorption in Step 6 gives, with fixed positive constants $c,c'$,
$$H_n+B_n-E_n\ge c(1-P),\qquad H_n+B_n-E_n\ge c'A_1.$$
All constants are independent of $n$. As in W30, $P$ reduces both sides and $B_nP=0$. Since $Q_n$ is orbital at fixed count and bend, it reduces $P$ as well.

## 3. Heat and the current constraints

Use $\min(1,\mu)$ times the two bounds and average with the free bound. Dropping $nQ_n\ge0$ gives
$$K'_n\ge n\big(c_1A_1+c_2(1-P)+c_3(H_n-E_n)\big)$$
with $c_i>0$ independent of $n$. The right-side terms commute because $T_p$ commutes with the cyclic bend. On $1-P$ use eigenvalue order, then split the right side by count and twist. For any $s>0$ the orbital heat trace at $sn(H_n-E_n)$ in each such block is bounded by the sixth power of the one-flavour bound in [W37](dimer-character.md) Lemma A, by dropping the count restriction and using the sixfold grid. Write $C_s$ for this bound. For fixed $t>0$ choose $l\ge p_0$ with $6\log(2+d^2)/l<c_2t/2$. W37 Lemma B gives
$$\operatorname{Tr}_{M_p}e^{-tc_1 n T_p}\le d^l(2+d^2)^{6n/l}$$
for all $p\ge l$ and sufficiently large $n$. For smaller $p$ use the dimension bound $d^l$. After summing the word traces over all bend projections and then the $6n+1$ count values, the complementary heat trace is at most
$$(6n+1)C_{tc_3}d^l e^{-tc_2n/2}.$$

On $P$ the physical fusion term vanishes identically. The labelled NS and R actions are therefore precisely the orbital ones of T4, without even the sparse error in its quasimode estimate. All stable labels have count at least $6n/9$ for large $n$, by the same deep-band argument. Raising the fixed threshold from four to $p_0$ has no effect on their transcription. The even periodic exclusion, NS compactness and trace-norm argument of T4 §§5–6 apply. The local stress representatives there are built from orbital operators, so are unchanged. This proves T4′. $\square$

## Checks and scope

The proof needs no numerical gap estimate. The sign of the hopping across intermediate occupied slots is the exterior sign. A rule that forbids such hops would have a different dispersion and is not covered.
