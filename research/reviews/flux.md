# Review of `research/flux.md`

*Referee Opus 5.5, 14 December 2026. The argument R14 and R15 is the Astra coordinator's (GPT-6.3). The referee rederived every identity from the Temperley–Lieb relations, checked the interfaces against [bridge.md](../bridge.md), [two-bounds.md](../two-bounds.md) and [balance.md](../balance.md), and wrote the note. Nothing in `archive/` was used. This is a review by a model other than the author, so R14 and R15 may be marked reviewed in the register.*

## Verdict

**R14 and R15 are correct as stated in the note.** Every index and sign in the coordinator's statement survived. One convention needed fixing and two small additions were made. The extension to unsymmetric splits is a correct identity and does not show that $p=\tfrac12$ is necessary.

## What was rederived

- **Current.** In $[h_j,h_{j+1}]$ only $U_{2j}$ with $\tfrac12U_{2j+1}$ and $\tfrac12U_{2j+1}$ with $U_{2j+2}$ are adjacent, giving $q_j=\tfrac{a^2}2(C_{2j}+C_{2j+1})$.
- **Strand flux.** $[U_i,[U_i,U_{i+1}]]+[U_{i+1},[U_i,U_{i+1}]]=2(U_{i+1}-U_i)$, with the $d$ terms cancelling. The $l=i-1$ term is $-\tau_{i-1}$ by Jacobi. So $[\sum U,[U_i,U_{i+1}]]=B_{i+1}-B_i$ with $B_i=2U_i+\tau_{i-1}$. The four generators involved must be distinct and all others at distance at least $2$, which needs $2N\ge5$. The note keeps $N\ge6$ from R8.
- **Cell flux.** The two strand gradients chain into $\tfrac{ia^3}2(B_{2j+2}-B_{2j})$, and shifting $j$ gives the factor $i\kappa(z^{-1}-1)=\bar\gamma$. So $[H_N,P_{k,N}]=\bar\gamma W_{k,N}$ and, by Lemma 0, $[H_N,[H_N,E_{k,N}]]=|\gamma|^2W_{k,N}$. At $k=0$ this is $[\sum h,\sum q]=0$.
- **Defect equivalence.** $W_k-E_k=D_k$ is exact. With $|\gamma|^2=4\kappa^2\sin^2(\pi k/N)\to k^2$, the residual is $|\gamma|^2\langle D_k\rangle+(|\gamma|^2-k^2)\langle E_k\rangle$. Only boundedness of $\langle y_N,E_{k,N}x_N\rangle$ is used, so convergence is more than enough.
- **R15.** Only $\tfrac a2U_{2j+3}$ of $h_{j+2}$ fails to commute with $[h_j,h_{j+1}]$, and only with $[U_{2j+1},U_{2j+2}]$, giving $\tfrac{a^3}4\tau_{2j+1}$. The R8 densities $h^s=\tfrac12h-\tfrac s2q$ are R5(b)'s with $\alpha=\tfrac12$, $\beta=-\tfrac12$, so the limit is $-c/(12\pi)$ and $c=-3\pi a^3\lim\frac1N\sum\omega_N(\tau_{2j+1})$. This agrees with the $\beta=-2\alpha^2$ form $-c/(96\pi\alpha^3)$ of R5(b).
- **Locality and adjoints.** $h_j$, $B_{2j}$ and $D_j$ all lie on strands $2j-1,\dots,2j+2$, that is cells $j,j+1$. $\tau_i$ and $B_i$ are self-adjoint.

## Corrections and additions

1. *Normalisation of $H_N$.* The identities hold with $H_N=E_{0,N}=\kappa\sum_jh_j$, as in R8. With $\sum_jh_j$ in place of $H_N$ every right side loses a factor $\kappa$. The note states the R8 convention. The commutation $[\sum h,\sum q]=0$ is unaffected.
2. *Bound.* $\|\tau_i\|\le d^3/2$ gives $|c|\le\tfrac{3\pi}2|a|^3d^3$ under R15. This is new and elementary.
3. *Unsymmetric splits.* The referee derived $q^{(p)}_j=a^2(pC_{2j}+(1-p)C_{2j+1})$ and $[H_N,P^{(p)}_{k,N}]=\bar\gamma W_{k,N}+i\kappa^2a^3(\tfrac12-p)S_k$ with the staggered second difference $s_j=B_{2j}-2B_{2j+1}+B_{2j+2}$. So $\sum h$ and $\sum q^{(p)}$ need not commute when $p\ne\tfrac12$. The note does not claim necessity of $p=\tfrac12$ and the referee agrees that none is proved.

## Not checked, and limits

- No state family was shown to satisfy (V), the strip estimates or (R$_k$). R14 rewrites the wave hypothesis and does not verify it.
- That the half-$E_8$ cell $Y=1+x$ supports this Temperley–Lieb chain with $d=2\cos(\pi/30)$ is motivation only. The categorical realisation is assigned to a separate study and was not reviewed here.
- No criticality, $c=8$ identification or strip or flux estimate follows.

## Diagnostics

A scratch script (not committed) on the XXZ representation of the periodic algebra, with $2N=8,10$ strands, real $d=2.069$ and complex $q=e^{i\pi/30}$, matched all identities in R14 at $k=1,2$, R15 and the $p=0.2$ formula to $10^{-14}$. It first failed because $H_N$ lacked the factor $\kappa$, which led to correction 1.

## Integration check

Astra confirmed the factors of $\kappa$, the sign in the asymmetric split and the projection commutator bound with $d>0$. H12 now supplies the required operators, and [the exact finite checks](../../tests/test_flux.py) include a sign, seam and asymmetric-split control.
