# The energy flux of a Temperley–Lieb cell chain

*14 December 2026. Argument by the Astra coordinator, rederived and typeset by Opus 5.5. [Independent review and scope](reviews/flux.md).*

**Question.** For a chain of Temperley–Lieb generators grouped into two-strand cells, what is the time derivative of the energy current, and what does the wave equation of [R8](bridge.md) and [R9](two-bounds.md) then ask of the density?

## 1. Setting

Fix $N\ge6$ and a real $d$. On a ring of $2N$ strands let $U_i=U_i^*$, $i\in\mathbb Z/2N$, satisfy
$$U_i^2=dU_i,\qquad U_iU_{i\pm1}U_i=U_i,\qquad U_iU_l=U_lU_i\ \text{ at cyclic distance}\ \ge2 .$$
Cell $j\in\mathbb Z/N$ holds strands $2j-1,2j$. So $U_{2j-1}$ is internal to cell $j$ and $U_{2j}$ joins cells $j,j+1$. For real $a\ne0$ put
$$h_j=a\Big(U_{2j}+\tfrac12\big(U_{2j-1}+U_{2j+1}\big)\Big),$$
a self-adjoint operator on cells $j,j+1$ with $[h_j,h_l]=0$ at cyclic cell distance at least $2$. Write
$$C_i=i[U_i,U_{i+1}],\qquad\tau_i=[U_{i+2},[U_i,U_{i+1}]],\qquad B_i=2U_i+\tau_{i-1}.$$
Each is self-adjoint, since the commutator of a self-adjoint with an anti-self-adjoint operator is self-adjoint.

Keep the conventions of [R8](bridge.md) and [R9](two-bounds.md). With $\kappa=N/(2\pi)$, $z=e^{2\pi ik/N}$ and $q_j=i[h_j,h_{j+1}]$,
$$E_{k,N}=\kappa\sum_jz^jh_j,\qquad P_{k,N}=\kappa\sum_jz^jq_j,\qquad H_N=E_{0,N}=a\kappa\sum_iU_i,$$
up to real scalars at $k=0$, which drop out of every commutator below. Lemma 0 of [R8](bridge.md) gives $[H_N,E_{k,N}]=\gamma P_{k,N}$ with $\gamma=-i\kappa(z-1)$.

## 2. Results

**R14 (proposed, independently reviewed).**

1. $q_j=\tfrac{a^2}2\big(C_{2j}+C_{2j+1}\big)$.
2. $[\sum_lU_l,[U_i,U_{i+1}]]=2(U_{i+1}-U_i)+\tau_i-\tau_{i-1}=B_{i+1}-B_i$ exactly. Hence $[\sum_jh_j,\sum_jq_j]=0$.
3. With $W_{k,N}=\kappa\sum_jz^j\,\tfrac{a^3}2B_{2j}$,
$$[H_N,P_{k,N}]=\bar\gamma\,W_{k,N},\qquad[H_N,[H_N,E_{k,N}]]=|\gamma|^2\,W_{k,N}.$$
4. Put $D_j=\tfrac{a^3}2B_{2j}-h_j$, a self-adjoint operator on cells $j,j+1$, and $D_{k,N}=\kappa\sum_jz^jD_j$. Let $y_N,x_N$ be lifts on which $\langle y_N,E_{k,N}x_N\rangle$ converges for a fixed $k\ne0$. Then the wave residual (R$_k$) of [R9](two-bounds.md),
$$\langle y_N,([H_N,[H_N,E_{k,N}]]-k^2E_{k,N})x_N\rangle\to0,$$
holds if and only if $\langle y_N,D_{k,N}x_N\rangle\to0$.

**R15 (proposed, independently reviewed).** For this $h$ the four-site quantity of [R5(b)](balance.md) is
$$[h_{j+2},[h_j,h_{j+1}]]=\tfrac{a^3}4\,\tau_{2j+1}.$$
So if the chiral densities $h^s_j=\tfrac12h_j-\tfrac s2q_j$ of [R8](bridge.md) meet hypothesis (V) of [R5](balance.md), with a state family $\omega_N$,
$$c=-3\pi a^3\lim_{N\to\infty}\frac1N\sum_j\omega_N(\tau_{2j+1}).$$

## 3. Proofs

**(1)** Of the nine commutators in $[h_j,h_{j+1}]$ only two pairs are adjacent, $U_{2j}$ with $\tfrac12U_{2j+1}$ and $\tfrac12U_{2j+1}$ with $U_{2j+2}$. The pair $\tfrac12U_{2j+1},\tfrac12U_{2j+1}$ commutes. Every other pair is at distance at least $2$. Multiply by $ia^2$. $\square$

**(2)** Only $l\in\{i-1,i,i+1,i+2\}$ contribute, as $N\ge6$. Expanding with $U^2=dU$ and $UU'U=U$,
$$[U_i,[U_i,U_{i+1}]]=d\{U_i,U_{i+1}\}-2U_i,\qquad[U_{i+1},[U_i,U_{i+1}]]=2U_{i+1}-d\{U_i,U_{i+1}\}.$$
The loop value $d$ cancels in the sum. The term $l=i+2$ is $\tau_i$ by definition. For $l=i-1$, Jacobi and $[U_{i+1},U_{i-1}]=0$ give
$$[U_{i-1},[U_i,U_{i+1}]]=-[U_{i+1},[U_{i-1},U_i]]=-\tau_{i-1}.$$
The sum telescopes on the ring, and by (1) $\sum_jq_j=\tfrac{a^2}2\sum_iC_i$. So $[\sum_jh_j,\sum_jq_j]=\tfrac{ia^3}2\sum_i(B_{i+1}-B_i)=0$. $\square$

**(3)** By (1) and (2) the two strand steps chain into one cell step,
$$[a\textstyle\sum_lU_l,\,q_j]=\tfrac{ia^3}2\big(B_{2j+1}-B_{2j}+B_{2j+2}-B_{2j+1}\big)=\tfrac{ia^3}2\big(B_{2j+2}-B_{2j}\big).$$
Multiply by $\kappa^2z^j$, sum, and shift $j\to j-1$ in the first term,
$$[H_N,P_{k,N}]=i\kappa(z^{-1}-1)\,\kappa\sum_jz^j\tfrac{a^3}2B_{2j}.$$
Since $|z|=1$, $i\kappa(z^{-1}-1)=\overline{-i\kappa(z-1)}=\bar\gamma$. Then $[H_N,[H_N,E_{k,N}]]=\gamma[H_N,P_{k,N}]=|\gamma|^2W_{k,N}$. $\square$

**(4)** For $k\ne0$, $W_{k,N}=E_{k,N}+D_{k,N}$ exactly, so
$$[H_N,[H_N,E_{k,N}]]-k^2E_{k,N}=|\gamma|^2D_{k,N}+(|\gamma|^2-k^2)E_{k,N}.$$
Here $|\gamma|^2=4\kappa^2\sin^2(\pi k/N)=k^2+O(k^4/N^2)$. The last term tends to zero against the convergent form, and $|\gamma|^2\to k^2\ne0$. $\square$

**R15.** $h_{j+2}$ holds $U_{2j+3},U_{2j+4},U_{2j+5}$, and by (1) $[h_j,h_{j+1}]=\tfrac{a^2}2([U_{2j},U_{2j+1}]+[U_{2j+1},U_{2j+2}])$. For $N\ge6$ only $\tfrac a2U_{2j+3}$ fails to commute, and only with the second bracket. This gives $\tfrac{a^3}4\tau_{2j+1}$. The densities $h^s$ are R5(b)'s with $e=h$, $\alpha=\tfrac12$, $\beta=-\tfrac12$. So $\alpha\beta=-\tfrac14$ and R5(b) gives $\frac1N\sum_j\omega_N([h_{j+2},[h_j,h_{j+1}]])\to c/(48\pi\alpha\beta)=-c/(12\pi)$. $\square$

## 4. Remarks

*Mechanism.* $\sum U$ is the one Hamiltonian of every grouping, and its strand flux $B_{i+1}-B_i$ is a lattice gradient. The symmetric split of the odd generators makes the cell current the average of two consecutive strand currents, so the cell flux is again a gradient, now of $B_{2j}$ alone. Thus the second time derivative of every energy mode is a mode of the single local operator $\tfrac{a^3}2B_{2j}$, and the wave equation becomes a statement about one fixed defect $D_j$. The zero mode of $D$ is not constrained by (R$_k$).

*A bound.* $U_i=dP_i$ with $P_i$ a projection. $\|[P,Q]\|\le\frac12$ and $\|[P,X]\|\le\|X\|$ give $\|\tau_i\|\le d^3/2$, so R15 forces $|c|\le\tfrac{3\pi}2|a|^3d^3$. If $c=8$ were the target, $|a|d\ge(16/3\pi)^{1/3}\approx1.19$.

*Orientation.* By [R10](chiral-energy.md) $c\ge0$ under its hypotheses, so a passing family has $a^3\lim\frac1N\sum\omega_N(\tau_{2j+1})\le0$. The sign is relative to $q_j=i[h_j,h_{j+1}]$ and the phase $z^j$.

## 5. Unsymmetric splits

For real $p$ let $h^{(p)}_j=a(U_{2j}+pU_{2j-1}+(1-p)U_{2j+1})$. Each odd generator is still counted once, so $H_N$ is unchanged, and $h^{(p)}_j-h_j=a(p-\tfrac12)(U_{2j-1}-U_{2j+1})$ is a cell gradient. The same steps give $q^{(p)}_j=a^2(pC_{2j}+(1-p)C_{2j+1})$ and, with $s_j=B_{2j}-2B_{2j+1}+B_{2j+2}$ and $S_k=\sum_jz^js_j$,
$$[H_N,P^{(p)}_{k,N}]=\bar\gamma\,W_{k,N}+i\kappa^2a^3\big(\tfrac12-p\big)S_k .$$
The extra term is a staggered second difference, not a cell gradient. At $k=0$ it gives $[H_N,P^{(p)}_{0,N}]=2i\kappa^2a^3(\tfrac12-p)\sum_j(B_{2j}-B_{2j+1})$, which is nonzero in the diagnostic below. In (R$_k$) it enters as $\gamma$ times this term, that is a staggered mode with one more factor of $\kappa$ than $D_{k,N}$. Equivalence with one $k$-independent local defect is therefore proved only at $p=\tfrac12$. Nothing here shows that $p\ne\tfrac12$ must fail, since the staggered term could vanish on the relevant lifts.

## 6. Diagnostics

A scratch script (not committed) built the XXZ representation of the periodic algebra on $2N=8,10$ qubits, with $d=2.069$ and with complex $q=e^{i\pi/30}$, $d=2\cos(\pi/30)$, and $a\in\{0.7,-1.1,0.9\}$. It matched (1), (2), (3) at $k=1,2$, R15, and the $p=0.2$ formula to $10^{-14}$, and found $[H_N,P^{(0.2)}_{0,N}]\ne0$. This tests algebra only, not any state.

## Open, and what does not follow

- *Motivation.* For half-$E_8$ the cell object $Y=1+x$ is two fundamental $E_8$ edges, since $F_A(V_1)^{\otimes2}=1\oplus x$ ([H1](half-e8.md)), with $d=2\cos(\pi/30)$. That this cell chain realises the categorical input is left to a separate study. Here $h$ is only a natural candidate.
- No criticality, no $c=8$ identification and no strip, wave or flux estimate follows. R14 reduces (R$_k$) to $D_{k,N}\to0$ in forms but does not prove it.
- Whether some $a$ and vacuum family make $D_{k,N}$ vanish, and whether any $p\ne\tfrac12$ works.

## References

- [bridge.md](bridge.md) §1 and Lemma 0 for $\kappa$, $\gamma$ and $h^s$.
- [two-bounds.md](two-bounds.md) (H3) for (R$_k$).
- [balance.md](balance.md) R5(b) for the four-site limit.
- [half-e8.md](half-e8.md) H1 for $F_A(V_1)^{\otimes2}=1\oplus x$.
- [chiral-energy.md](chiral-energy.md) R10 for $c\ge0$.
