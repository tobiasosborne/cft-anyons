# Independent review of R61

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [virasoro-growth.md](../virasoro-growth.md) at SHA-256 `3c32d4e7154006a774b7fab397230baa2329d29248027f63338a620d2a69261c`.*

**Verdict.** R61.1 is accepted as stated. It is a statement about unitary Virasoro representations and uses only the cited pages of Wassermann. R61.2 is accepted with a scope correction. It rests on R50.2, whose review records the rate input A60.2 for the diagram input through R47.2 and R48. The output should name this input, as was done for R53.2 and R56. R61.3 is accepted conditional on R33 (1) at $\lambda_0$, on R61.2 with that input, and on R32.2, R33 §§1–2, R49.1, R54.3, R39 §1 and A84.2. No numbered step needs repair. I tried to break the use of R33 without its first-harmonic condition, the identification of the shifted weight and the comparison of growth rates. No step fails.

## Sources

I checked the cited pages of Antony Wassermann, *Kac–Moody and Virasoro algebras*, in the cached copy. P. 71 gives the invariant form on the Verma module, its radical and the statement that the irreducible quotient carries the pulled back inner product. P. 72 gives $\varphi_{p,p}=h+(p^2-1)(c-1)/24$, the expansion $(*)$ of $\varphi_{p,q}$ for $p\ne q$ with last term $\tfrac1{48}(c-1)(p-q)^2(pq+1)$, and the Kac determinant formula. P. 78 gives the normalised character $\eta^{-1}(\Theta_{a_+,b}-\Theta_{a_-,b})$ with $a_\pm=p(m+1)\mp qm$, $b=m(m+1)$, the FQS theorem, and the labels $1\le q\le p\le m-1$. The proof of the product formula on p. 70 shows $\Theta_{n,m}(q,z)=\sum_{k\in n/2m+\mathbb Z}q^{mk^2}z^{2mk}$. The study's $a,b,u,v,B$ match these with $a=p$, $b=q$.

## Findings by step, §1

- **⟨1⟩1.** Accepted. $\log P=\sum_{j\ge1}j^{-1}(e^{\beta j}-1)^{-1}$, each term of $\beta\log P$ is at most $j^{-2}$ by $e^x-1\ge x$, and dominated convergence applies.
- **⟨1⟩2.** Accepted. For $c>1$ and $w>0$ every $\varphi_{p,p}$ is positive, and every term of $(*)$ is nonnegative with the last one positive for $p\ne q$. At $c=1$ one has $h_{p,q}(1)=(p-q)^2/4$, and $w=1/(4h(h+1))$ lies strictly in $(0,1/4)$. So the Verma form is nondegenerate at every grade, and by p. 71 the cyclic unitary representation is the Verma module.
- **⟨1⟩3.** Accepted. Poisson summation gives the displayed expansion. At $k=\pm1$ the difference is $2\cos(\pi u/B)-2\cos(\pi v/B)=4\sin(\pi(u+v)/(2B))\sin(\pi(v-u)/(2B))=4\sin(\pi a/m)\sin(\pi b/(m+1))$, which is positive for $1\le b\le a\le m-1$. The terms with $|k|\ge2$ are $O(e^{-4\pi^2/(\beta B)})$ relative to the prefactor, and $\beta\log\sqrt{\pi/(\beta B)}\to0$.
- **⟨1⟩QED.** Accepted. With $q=e^{-\beta}$ the grade generating function is $q^{c/24-w-1/24}P(\Theta_u-\Theta_v)$, which is the stated $e^{O(\beta)}$ factor. Then $\pi^2/6-\pi^2/(m(m+1))=\pi^2c/6$.

## Findings by step, §2

- **⟨1⟩1.** Accepted with the scope correction. With $\kappa=\pi/\gamma$ and $u=\gamma/2$ one has $\tau=ir$, and $2\pi r=\beta$ gives $Z_{\mathscr L,A}(i\beta/2\pi)=\tfrac12e^{\beta A}\sum_{\mathscr L}e^{-\beta\lambda_0e}$. The unit list embeds in one parity by A45.2 step 1, both parities have the same list, and the finite-size inequality passes to the limit by A48.3 and the uniform heat tails. R53.1 gives $A=A'=c_h/12$ in the normalisation of R50, as checked in the R53 review. R50.2 (4) at this ratio uses the extraction of R50.2 step 1, which invokes A60.2 at both lengths.
- **⟨1⟩QED.** Accepted. In $Z_{\mathscr L',c_h/12}(2\pi i/\beta)$ the two simple parity grounds cancel the factor one half, and A45.1 (1) bounds the rest of the list by $Ce^{-c_0/\beta}$ at heat parameter $4\pi^2\lambda_0/\beta$. These constants hold at every finite size, so they hold on every limiting list. Then $\beta\log\operatorname{Tr}e^{-\beta H}\le\pi^2c_h/3-\beta^2c_h/12+o(1)$.

## Findings by step, §3

- **⟨1⟩1.** Accepted. R33.3 step 2 uses only (2) of R33 and the mixed brackets of R33.2. R33.3 step 3 needs the residual coefficients to act as scalars on $\Omega$. They commute with $H$, and the kernel of $H$ on the vacuum component is $\mathbb C\Omega$, so this holds without (3). R30.1 step 4, which then makes them scalar on $\mathcal V$, assumes only $A_k\Omega=a\delta_{k,0}\Omega$, density of $M(sI)'\Omega$ and the product bounds. The first-mode annihilation enters R33.3 only in step 1 and in the final identity $A=-B$, as the study says. $L^s_0\Omega=0$ follows from $H\Omega=0$ and $P_0\Omega=0$ of R49.1. $L^s_j\Omega=0$ for $j>0$ follows from the energy transfer $-j$ and positivity of $H$. The adjoint relation $(L^s_m)^*=L^s_{-m}$ in matrix entries follows from R33.2 step 1.
- **⟨1⟩2.** Accepted. $\|E_j\Omega\|^2=\|L^-_{-j}\Omega\|^2=B_-j^3+A_-j$ and $\|E_{-j}\Omega\|^2=B_+j^3+A_+j$ by step 1. Their equality follows from $\langle\Omega,[E_j,E_{-j}]\Omega\rangle=-2j\langle\Omega,P_0\Omega\rangle=0$. Both vectors have energy $j$, so $M(j^2)=j(Bj^3+Aj)$ with the sign-averaged measure of R39. Comparing with R54.3 at every $j\ge1$ gives $A=-c_h/12$ and identifies $B$.
- **⟨1⟩3.** Accepted. $2jw$ shifts the linear coefficient from $-c_h/12$ to $-c/12$, and $c=12B\ge c_h$ by R54.3, so $w\ge0$.
- **⟨1⟩4.** Accepted. Moving the commuting other-sign modes outward and reducing each sign by its relations shows that the Gram matrix of the vectors $L^+_{-I}L^-_{-J}\Omega$ is the tensor product of the two Verma Gram matrices at $(c,w)$. The vectors lie in $\mathcal V$ by domain invariance of R33.1 step 4, and in the unit copy since finite modes are block diagonal over punctures and A84.2 gives the whole unit space as vacuum component. The original $H=L^+_0+L^-_0$ has eigenvalue $i+j$ on the span at grades $(i,j)$, so the eigenspace at energy $E$ has dimension at least $\sum_{i+j=E}d_id_j$.
- **⟨1⟩QED.** Accepted. If $c>c_h$, R61.1 gives a lower rate $2\cdot\pi^2\min(c,1)/6$, which exceeds $\pi^2c_h/3$ since $c_h<1$. This contradicts (2). Then $c=c_h$, $B=c_h/12$, and R32.2 converts the limiting norms into (3). The subsequence argument is sound since every subsequence satisfying R33 (1) admits the extractions used and gives the same limit.

## Correction

**R61.2 and R61.3, scope.** Add A60.2 on the diagram input as an inherited input through R50.2, with A45.1 and (R) via A49. The register row should record this together with R33 (1) at $\lambda_0$ for R61.3.

## Diagnostic

No numerical checks were run. As a sanity check the rate in (2) equals the growth rate $2\cdot\pi^2c_h/6$ of the vacuum character of the $c_h$ minimal model squared, so the conclusion $c=c_h$ is the borderline case. This check was not used in the verdict.

## Scope of acceptance

R61.1 is accepted for every integer $h\ge3$ and every unitary cyclic highest-weight representation with $c>c_h$ and $w=(c-c_h)/24$. R61.2 is accepted for the diagram unit at $d=2\cos(\pi/(h+1))$ on any extraction, conditional on A60.2 through R50.2 and on (R) via A49. R61.3 is accepted along any sequence satisfying R33 (1) at $\lambda_0$, with the further inputs above. Combined with R60.1 it reduces both R33 tests on the sizes $l=rN$ to the support condition (1) of R60. That combination is a consequence of the two accepted statements and was not separately written down by the study. Nothing is rejected. The heat comparison does not assume that the unit representation consists only of Virasoro descendants.
