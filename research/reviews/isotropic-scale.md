# Independent review of A98

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [isotropic-scale.md](../isotropic-scale.md) at SHA-256 `0a45db092e7506a591235726e2e9e5e4e15820515e0f2966cd201ea9d79f4027`.*

**Verdict.** A98.1, A98.2 and A98.3 are accepted as stated, conditional on A97 as accepted in the [review of A97](square-detector.md). No numbered step fails. One citation is missing in A98.2 step 3 and the last sentence of A98.2 should be read as conditional. The spectral hypotheses are faithful to a conformal limit and do not presuppose the conclusion. None of them is established for the trivalent model, as the study says.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. Equation (1) gives $d_zF_z(n,m)\le\mathcal DF_1(m,n)$ and, exchanged and keeping the unit term, $F_1(m,n)\le\mathcal DF_1(n,m)$. Positive semidefiniteness and finite dimension give $\operatorname{Tr}^{1/m}\to\|\cdot\|$.
- **§1 ⟨1⟩2.** Accepted. With all eigenvalues nonnegative, $F_1(p,m)F_1(q,m)\ge\mathcal D^{-2}\sum_zd_z^2\sum_\mu\mu^{p+q}\ge\mathcal D^{-1}F_1(p+q,m)$. The off-diagonal terms are nonnegative by positivity of $T_{z,m}$.
- **§1 ⟨1⟩3.** Accepted. Fekete with remainders in $[3,p+2]$ needs $p\ge3$ only. $w_n\ge0$ because $f$ is the infimum.
- **§1 ⟨1⟩QED.** Accepted. For A97.2, $\lambda_n\ge\alpha\langle v,Bv\rangle\ge\alpha\beta|\langle v,w\rangle|^2$ with $\alpha=\beta=(1+d-\lambda)^n$ and $|\langle v,w\rangle|=d^{1-n}$. The cup eigenvalue is justified in the A97 review, §2 ⟨1⟩1. The symbols $\lambda$ for the face parameter and $\lambda_n$ for the norm collide, and $z$ is used for charges, for $z_*$ and for the exponent. This is a notational nit.
- **§2 ⟨1⟩1.** Accepted. On the square $F_z(n,n)=\lambda_n^nZ_{z,n}(n/t_n)$ and $Z_{1,n}\ge1$ from the top eigenvalue. For $\beta\ge1$, $e^{-\beta E}\le e^{-E}e^{-(\beta-1)g}$ on charged energies. This bounds $n/t_n$ by $1+g^{-1}\log(C_1/(\mathcal D-1))$.
- **§2 ⟨1⟩2.** Accepted. $n/t_m\le n/(cm)\le n/(ct_n)\to0$, and each of the first $k$ terms tends to one by the third input at size $m$.
- **§2 ⟨1⟩3.** Accepted with an added citation. The exponent $m a_n-na_m=mw_n-nw_m$ is correct. The bound $Z_{z,n}(m/t_n)\le Z_{z,n}(1)$ needs $E\ge0$ in every sector, which is the eigenvalue bound of A98.1. The step should cite it.
- **§2 ⟨1⟩QED.** Accepted. Any unbounded subsequence of $t_n/n$ has a further subsequence tending to infinity, contradicting $t_nw_n=O(1)$. The sentence on $t_n=n^z$ holds under $w_n=O(1/t_n)$. Unconditionally §2 step 1 gives only $z\ge1$.
- **§3.** Accepted. Writing $(j,-i)=(\lfloor mx'\rfloor,\lfloor m^zt'\rfloor)$ with $x'=j/m$ and $t'=-i/m^z$ is exact, so local uniform convergence applies at the rotated points. These tend to $(t,0)$ or $(0,-x)$, both off the origin since $xt\ne0$. With $m/n\to\infty$ and $\alpha>0$ the factor $(n/m)^\alpha$ forces $F(x,t)=0$.

## Faithfulness of the time scale hypothesis

For a conformal limit with time unit $t_n\propto n$ the Casimir term gives $a_n=nf+\kappa/n+o(1/n)$ with $\kappa>0$, so $w_n=O(1/t_n)$ holds with the expected sign. For a scale-invariant limit with exponent $z\ne1$ the Casimir term also sits at the gap scale $1/t_n$. The hypothesis therefore encodes scale invariance of the ground correction, not isotropy. The square identity supplies the isotropy. The three heat inputs are the standard bounded-character, charged-gap and dense-unit-spectrum properties. A gapped phase violates the third. A98.2 is a genuine test.

## Scope of acceptance

Accepted for positive transfers with the §1 inputs, including the A97.2 face, and under the stated §2 and §3 hypotheses. Not shown here are the heat bound, charged gap, unit levels or $w_n=O(1/t_n)$ for the trivalent model, nor exact lattice rotation invariance of a correlation with locally uniform scaling across both axes. Nothing is rejected.
