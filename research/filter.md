# What must the energy filter cancel?

*14 December 2026. Argument by the Astra coordinator, typeset and refereed by Sonnet 5.5. [Review and scope](reviews/filter.md).*

**Question.** A fine chain of self-adjoint bonds is read at half the resolution through a fixed finite filter. What must the filter do at the staggered frequency if the coarse modes are to show the first two vacuum values of a Virasoro action with $c\ne0$?

## 1. Setting

**Fine chain.** Let $N\ge3$ and $r\in\mathbb Z/2N$. The operators $U_r$ are self-adjoint with $\|U_r\|\le C$, and $[U_r,U_s]=0$ at cyclic distance at least $2$. Fix real $a\ne0$ and a real Laurent polynomial $W(t)=\sum_lw_lt^l$ with $W(1)=2$ and $W(-1)=0$. Put
$$S=a\sum_rU_r,\qquad h_j=a\sum_lw_lU_{2j+l},\qquad H=\kappa S,\qquad\kappa=\tfrac N{2\pi}.$$
The even and odd parts of $(w_l)$ each sum to $1$, so $\sum_jh_j=S$. For $p=\pi k/N$ let $z=e^{2ip}$, $t=e^{-ip}$,
$$E_k=\kappa\sum_{j\in\mathbb Z/N}z^jh_j,\qquad D(q)=\sum_re^{iqr}U_r\quad(q\in\tfrac\pi N\mathbb Z),\qquad F_k=\langle[E_{-k},[H,E_k]]\rangle .$$
Let $m=\operatorname{ord}_{-1}W\ge1$ and write $W(s)=(1+s)^mV(s)$ with $V(-1)\ne0$.

**Hypotheses.**

- **(G)** $\langle\cdot\rangle$ is the expectation in a vector $\Omega_N$ with $S\Omega_N=\lambda_{\min}(S)\Omega_N$.
- **(T)** $\langle\cdot\rangle$ is invariant on words in the $U_r$ under $U_r\mapsto U_{r+1}$.
- **(V$_c$)** $F_1\to0$ and $F_2\to2c$ with $c\ne0$.

(V$_c$) is the vacuum value of two chiral actions with equal central charge. With $E_k=L_k+\bar L_{-k}$ and $[H,L_n]=-nL_n$ one finds $F_k=\tfrac c6k^2(k^2-1)$. These are target values for the lattice limit.

## 2. Results

**R17 [reviewed].** Assume (G), (T) and (V$_c$).

1. Then $m\ge3$.
2. Conversely, if $m\ge3$, the staggered summand of $F_k$ is $O(N^{4-2m})\to0$ for each fixed $k$.
3. Among $W$ with consecutive support, the shortest with $m\ge3$ is $t^{l_0}(1+t)^3/4$, of four sites, unique up to the translation $l_0$.

**R17′ [reviewed].** No vacuum is needed. Put $C_s=i[U_s,U_{s+1}]$, $Q(t)=tW(t)/(1+t)$, a Laurent polynomial since $W(-1)=0$. Write $Q(t)=\sum_lq_lt^l$. Let $P_k=\kappa a^2\sum_jz^j\sum_lq_lC_{2j+l}$ and $\gamma=-i\kappa(z-1)$. Then exactly
$$[H,E_k]=\gamma P_k .$$
If moreover $U_s^2=dU_s$ and $U_sU_{s\pm1}U_s=U_s$, put $B_s=2U_s+[U_{s+1},[U_{s-1},U_s]]$. Then $[\sum_rU_r,C_s]=i(B_{s+1}-B_s)$. If $m\ge2$ write $R(t)=\sum_lr_lt^l$. We have
$$[H,P_k]=\bar\gamma R_k,\qquad R_k=\kappa a^3\sum_jz^j\sum_lr_lB_{2j+l},\qquad R(t)=\frac{tW(t)}{(1+t)^2}.$$
The quotient defining $R$ is a Laurent polynomial exactly when $m\ge2$. For $W=(1+t)^3/4$ one has $Q=t(1+t)^2/4$ and $R=t(1+t)/4$.

## 3. Proof

**Step 1. Splitting.** Substitute $2j=r-l$. The indicator of $r-l$ even is $\tfrac12(1+(-1)^{r-l})$, $z^j=e^{ip(r-l)}$ and $(-1)^lt^l=(-t)^l$. Hence
$$E_k=\tfrac{\kappa a}2\big(W(t)D(p)+W(-t)D(p+\pi)\big).$$

**Step 2. Cross terms.** Put $M(q)=\langle[D(-q),[S,D(q)]]\rangle$. Take $\langle[D(-p),[S,D(p+\pi)]]\rangle$ and shift all summation indices by one. The sum is unchanged, (T) leaves each word unchanged, and the weights gain $e^{-ip+i(p+\pi)}=-1$. So the term is its own negative. The same holds for $\langle[D(-p-\pi),[S,D(p)]]\rangle$. Since the coefficients of $W$ are real,
$$F_k=\frac{\kappa^3a^2}4\Big(|W(t)|^2M(p)+|W(-t)|^2M(p+\pi)\Big).$$

**Step 3. Positivity and shape.** Let $\lambda=\lambda_{\min}(S)$. By (G),
$$M(q)=\langle D^*(S-\lambda)D\rangle+\langle D(S-\lambda)D^*\rangle\ge0,\qquad D=D(q).$$
This is real and symmetric under $D\leftrightarrow D^*$, so $M(-q)=M(q)$. Next, $M(q)=a\sum e^{iq(s-r)}\langle[U_r,[U_u,U_s]]\rangle$. A term survives only if $|s-u|=1$ and $r$ lies within $1$ of $\{u,s\}$, so $s-r\in\{-2,\dots,2\}$. By (T) the coefficients depend on $(s-u,r-u)$ alone, so
$$M(q)=2N\sum_{n=-2}^2c_ne^{inq},$$
with $c_n$ independent of $q$ and $|c_n|\le32|a|C^3$. Reality and evenness hold at $2N\ge6$ points, which exceeds the four zeros a degree-two trigonometric polynomial can have, so $c_n$ is real and $c_n=c_{-n}$. Thus $M/2N$ is a quadratic in $\cos q=1-2v$, $v=\sin^2(q/2)$. Since $D(0)$ commutes with $S$, $M(0)=0$ and
$$\frac{M(q)}{2N}=v\,g(v),\qquad g(v)=A_N+B_Nv,$$
with $|A_N|,|B_N|$ bounded uniformly in $N$. At $q=p+\pi$ the variable is $1-v$.

**Step 4. Part 1.** Write $v_k=\sin^2(\pi k/2N)\asymp N^{-2}$ and $X_k=v_kg(v_k)$, $X_k'=(1-v_k)g(1-v_k)$. Since $\kappa^3\cdot2N=N^4/(4\pi^3)$,
$$F_k=\frac{a^2N^4}{16\pi^3}\Big(|W(t_k)|^2X_k+|W(-t_k)|^2X_k'\Big).$$
Now $|W(t_k)|^2\to4$, and $|W(-t_k)|^2=(4v_k)^m|V(-t_k)|^2\asymp N^{-2m}$ because $|1-e^{-ip}|^2=4v$.

Suppose $m\le2$. Both summands are non-negative and $F_1\to0$, so
$$N^4X_1\to0,\qquad N^{4-2m}X_1'\to0 .$$
With $u=v_1$ this says $g(u)=o(N^{-2})$ and $g(1-u)=o(N^{2m-4})$. Because $g$ is affine,
$$g(v)=\frac{1-u-v}{1-2u}\,g(u)+\frac{v-u}{1-2u}\,g(1-u).$$
Here $v_2=4u(1-u)$. At $v=v_2$ the coefficients are $O(1)$ and $O(N^{-2})$, so $g(v_2)=o(N^{-2})+o(N^{2m-6})$ and
$$N^4X_2\asymp N^2g(v_2)=o(1)+o(N^{2m-4})\to0,$$
which uses $m\le2$. At $v=1-v_2$ the coefficients are $O(N^{-2})$ and $O(1)$, so $g(1-v_2)=o(N^{-4})+o(N^{2m-4})$ and
$$N^{4-2m}X_2'=o(N^{-2m})+o(1)\to0 .$$
Hence $F_2\to0$, against $F_2\to2c\ne0$. So $m\ge3$.

**Step 5. Parts 2 and 3.** Step 3 bounds $X_k'$ uniformly. So $|W(-t_k)|^2X_k'=O(N^{-2m})$ and the staggered summand is $O(N^{4-2m})$. For part 3 write $W=(1+t)^3V$. If $t^{-l_0}W$ is a polynomial of degree $\delta$ divisible by $(1+t)^3$, then $\delta\ge3$. At $\delta=3$, $W=ct^{l_0}(1+t)^3$ and $W(1)=2$ gives $c=\tfrac14$.

**Step 6. R17′.** Only $r=s\pm1$ contribute to $[S,D(q)]$, and $[U_{s-1},U_s]=-iC_{s-1}$, $[U_{s+1},U_s]=iC_s$. Hence $[S,D(q)]=ia(1-e^{iq})G(q)$ with $G(q)=\sum_se^{iqs}C_s$. Step 1 applied to $Q$ gives $P_k=\tfrac{\kappa a^2}2(Q(t)G(p)+Q(-t)G(p+\pi))$, and
$$[H,E_k]=\tfrac{i\kappa^2a^2}2\Big((1-t^{-1})W(t)G(p)+(1+t^{-1})W(-t)G(p+\pi)\Big).$$
Since $\gamma=i\kappa(1-t^{-1})(1+t^{-1})$, the claim is $W(t)=(1+t^{-1})Q(t)$ and $W(-t)=(1-t^{-1})Q(-t)$. Both are $Q(s)=sW(s)/(1+s)$ at $s=\pm t$.

For the bracket, $[U_j,C_s]\ne0$ only for $j=s-1,\dots,s+2$. The terms $j=s,s+1$ give $d\{U_s,U_{s+1}\}-2U_s+2U_{s+1}-d\{U_s,U_{s+1}\}$ by the two relations. The terms $j=s-1,s+2$ become $-[U_{s+1},[U_{s-1},U_s]]$ and $[U_{s+2},[U_s,U_{s+1}]]$ by Jacobi, since $[U_{s-1},U_{s+1}]=0=[U_{s+2},U_s]$. This is $i(B_{s+1}-B_s)$ after the factor $i$ in $C_s$. Then $[S,G(q)]=ia(e^{-iq}-1)F_B(q)$ with $F_B(q)=\sum_se^{iqs}B_s$, and
$$[H,P_k]=\tfrac{i\kappa^2a^3}2\Big((t-1)Q(t)F_B(p)-(1+t)Q(-t)F_B(p+\pi)\Big).$$
With $\bar\gamma=i\kappa(t-1)(t+1)$ this is $\bar\gamma R_k$ for $R(s)=Q(s)/(1+s)$. $\square$

## 4. Half-$E_8$ and scope

[H12](two-edges.md) implements these relations on the half-$E_8$ site $Y=1\oplus x$ with $d=2\cos(\pi/30)$. For the negative uniform chain, [H14](parity.md) establishes (G) and (T) on the even-based walks. No spectral target is proved for this model.

The result controls only the staggered summand of $F_k$ at fixed $k$. A root of order three suffices to suppress that term. The [spectral moment argument](moments.md) gives a stronger necessary order when uniform commutator bounds are required. The energy filter acts on fine bond terms. Its role is separate from the [four-tap wavelet](four-tap.md) on particle positions.

For longer filters one must keep track of the support of both the energy and its current. The nearest-neighbour formula $q_j=i[h_j,h_{j+1}]$ is replaced by the polynomial $Q$ above. The wave equation would need the modes $R_k$ to approximate $E_k$ on lifts. The [five-tap criterion](five-tap.md) relates this estimate to the fine chain. Its verification is open.

## Checks and references

[The reading note](../notes/folding.html) presents the argument. [Exact tests](../tests/test_filter.py) check finite Fourier identities, alternating moments and the affine inequality on rational inputs.


- [bridge.md](bridge.md) R8 for the modes, $[H,E_k]=\gamma P_k$ and the target values. [transport.md](transport.md) R2 for finite range.
- [balance.md](balance.md) R5 for vacuum commutator targets.
