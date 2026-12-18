# Independent review of R48

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [transfer-angles.md](../transfer-angles.md) at SHA-256 `93a481e1541327ff619fe71fa0af4241c9ee19be72df99230c5a2c076282be84`.*

**Verdict.** R48.1 and R48.2 are accepted on this revision as stated. Like R47.2 (5), they are conditional on the rate input A60.2 through R47.2 (5), as recorded in [the R47 review](transfer-bulk.md). They also use R45 and R46. No numbered step needs repair. One clarification is recommended in §2 inputs.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. For the right edge, $|t(2\gamma-\bar u)|=|t(u-\gamma)|$ follows from $t(\gamma+v)=\overline{t(-\bar v)}$, and $\operatorname{Re}G$ is symmetric about the midline. So R46.2 (6) at $u-\gamma$ controls the collar there.
- **§1 ⟨1⟩2.** Accepted. $w_n(0)=0$ exactly, since $|t(0)|=\sin^n\gamma=e^{nG(0)}$. The derivative formula of the disk Poisson integral for an odd function gives $\int_{\rm right}\cos\theta\,W_n=O_K(1/n)$. The reflected boundary points are at distance $2|\cos\theta|$, which gives the kernel-difference bound on the half disk. R47.2 (5) is used uniformly on the band. This is where the rate input enters.
- **§1 ⟨1⟩3.** Accepted. Here $v_n=p_n-w_n$ is $n$ times the R47 function, and $-\Delta v_n=2\pi\mu$ with $\mu$ the zero measure. So $2\pi\mu(\chi)\le\int v_n|\Delta\chi|=O_K(1/n)$, and integrality removes every zero from each interior compact at large $n$. The chain constants are fixed before $n$ grows.
- **§1 ⟨1⟩4.** Accepted. At the halfway point the kernel difference is bounded above and below by multiples of $\cos\theta$. With the one-sided bound from step 1 this gives $\int\cos\theta\,|W_n|=O_K(1/n)$ in edge-centred disks. Then step 2's argument applies.
- **§1 ⟨1⟩5.** Accepted. The zero-free enlarged rectangle is simply connected and contains $0$. The branch is fixed by $B_n(0)=0$, and branches on nested rectangles agree. $\operatorname{Re}B_n=Nw_n$ is bounded by $C/2$. On the edges the odd part vanishes and the even part is $O(\rho_Y^n)$, so $U=0$ there. The upper bound $U\le Ce^{\kappa|y|}$ has a constant independent of $Y$, as claimed.
- **§1 ⟨1⟩6.** Accepted. Boundary terms vanish because $U=0$ and $\sin(m\kappa\gamma)=0$, so $u_m''=(m\kappa)^2u_m$. The two-sided bound on $\int|U|\sin\kappa x$ follows from the one-sided bound and the exact form of $u_1$. Then $|\sin m\kappa x|\le m\sin\kappa x$ excludes $e^{\pm m\kappa y}$ for $m\ge2$.
- **§1 ⟨1⟩QED.** Accepted. $\operatorname{Re}[a\sin\kappa u+ib(\cos\kappa u-1)]=\sin\kappa x\,(a\cosh\kappa y+b\sinh\kappa y)$ and $B(0)=0$.
- **§2 ⟨1⟩1.** Accepted. $t(\gamma)/t(0)=s^{-2}=e^{-2\pi ik/N}$ and $G(\gamma)=G(0)$. Boundedness of $B_n(\gamma)$ forces the winding integer to be zero once $N$ exceeds twice the bound, because $|k|\le N/2$.
- **§2 ⟨1⟩2.** Accepted. $b_1(y)=\tfrac12\log(\sin^2\gamma+\sinh^2y)$ gives $G''(0)=-1/\sin^2\gamma$, which cancels the scalar in R45 (2).
- **§2 ⟨1⟩QED.** Accepted. $B(\gamma)=-2ib$ gives $b=\pi k$. $B''(0)=-ib\kappa^2$ gives $j\to-\tfrac12\pi k\kappa^2\sin^2\gamma$. Then $2\pi\lambda_0^2j\to-k$ exactly with $\lambda_0=\gamma/(\pi^2\sin\gamma)$. The norm statement follows by contradiction over offending joint eigenvectors in the finite band.
- **Signs and orientation.** Accepted. R45 (1) fixes $T(0)=\sin^n\gamma\,S$ with $S|a\rangle=|Sa\rangle$, so $SX_jS^{-1}=X_{j+1}$, and the character in the scope is correct. With $\partial_tA=i[S_{\rm R32},A]$ the current $q_j$ flows from cell $j$ to $j+1$. Then $P_{0,N}=-K_N$ matches $S=e^{-iP}$ in the usual physics convention. *Clarification.* R33 §1 leaves $\lambda$ free, so $\lambda_0$ is a choice made in R48 and not a constant of R33. The inputs should say "R33 §1 with $\lambda=\lambda_0$". (3) shows that $\lambda_0$ is the only time unit for which $P_{0,N}+K_N\to0$ on a band that contains a state with $k\ne0$. R48 does not identify the spectrum of $H_N$ in that unit.

## Scope

- **Accepted, conditional on A60.2 through R47.2 (5).** R48.1 (2) on every compact rectangle, and R48.2 (3) on every fixed band.
- **Not claimed and not accepted.** An energy wave law, Virasoro relations, or that $\lambda_0D_N$ has integer-spaced limiting spectrum.

## Checks

For $h=3$ I diagonalised $L$, $S$ and $J$ jointly on all closed walks. The first states with $k=\pm1$ have $2\pi\lambda_0^2j=\mp0.827,\mp0.900,\mp0.935$ at $n=12,16,20$. The deficit decays like $1/N^2$ and the sign agrees with $P_{0,N}=-K_N$. At $h=4$, $n=14$ the same test gives $\mp0.889$. All states with $k=0$ have $j=0$. These are diagnostics only. I read R14, R32 §2 and R33 §1 for the normalisation of $J$ and $P_{0,N}$. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
