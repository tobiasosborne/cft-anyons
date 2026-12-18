# Independent review of R46

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [transfer-strip.md](../transfer-strip.md) at SHA-256 `30a38388686ba149834a7f0ee971a3314f32cc1a0e7aa900dcf22a92475bb066`.*

**Verdict.** R46.1 and R46.2 are accepted on this revision as stated. The only input is R45 as reviewed in [its record](path-transfer.md). No numbered step needs repair. The bounds hold for every row eigenvalue. As the scope says, no zero of any eigenvalue is postulated.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. With $w=e^{i\kappa(x+iy)}$ the edges go to the two half-lines, and the kernels (3) follow. At the centre each is $1/(2\gamma\cosh\kappa t)$, so their sum is $K$ with mass one. The barrier $\epsilon\cos(\kappa\operatorname{Re}z/2)\cosh(\kappa y/2)$ is harmonic and positive, since $|\kappa\operatorname{Re}z/2|\le\pi/4$. It dominates linear growth.
- **§1 ⟨1⟩2.** Accepted. The boundary values of $\log|\phi_q|$ at $\pm\gamma/2+iy$ are $b_{q-1}+b_{q+1}$ because $a_q\mp\gamma/2=a_{q\mp1}$. Its zeros $\pm a_q+k\pi$ lie outside the closed strip when $1\le q<2h$. For the second formula, $\tan(\kappa z/2)$ has modulus one on both edges, a single zero at the origin and a pole only at $|\operatorname{Re}z|=\gamma$. On the centre line $\tan(i\kappa y/2)=i\tanh(\kappa y/2)$.
- **§1 ⟨1⟩3.** Accepted. In ⟨2⟩1 the right-edge product in R45 (5) is $A^*A$ with $A=F_q(\gamma/2+iy)$, by the adjoint formula. The left edge has the same norm. Finiteness at fixed $n$ uses the degree bound. In ⟨2⟩2 the step from $2c_q\le\log(1+e^{c_{q-1}+c_{q+1}})$ to the stated inequality uses $c\ge0$. In ⟨2⟩QED, $f(q)=(\log2)q(h-1-q)/2$ has second difference $-\log2$. So $c_q-f(q)$ is discretely convex and vanishes at $q=0$ and $q=h-1$. The constant depends only on $h$.
- **§1 ⟨1⟩QED.** Accepted. At $q=1$ the zeroth neighbour carries the extra factor $r(y)^n$ by (4). Since $F_1(z)=T(z+\gamma/2)$, R45 (5) at $z=iy$ reads $T(iy)T(iy)^*=\phi_1(iy)^n+F_0F_2$. This is the vanishing of the first-level error at $y=0$.
- **§2 ⟨1⟩1.** Accepted. The bound $1-\tanh(w/2)\ge e^{-w}$ holds for $w\ge0$. The substitution $s=e^{-\kappa|v|}$ gives $\int e^{-\kappa|v|}e^{-ne^{-\kappa|v|}}dv=2(1-e^{-n})/(\kappa n)$. Away from the edge the kernels are at most $Ce^{-\kappa|t|}$ uniformly in $x$. The bound $Ce^{\kappa|y|}/n$ is not small once $|y|\gtrsim\kappa^{-1}\log n$. That is the correct behaviour and it is stated.
- **§2 ⟨1⟩2.** Accepted. At $u=iy$ the ratio is $|\sinh y|e^{K*b_2-2b_1}=|\sinh y|e^{-K*b_0}=r(y)$ by both parts of (4). Continuity of $\mathcal Pb_2$ and $\phi_1(iy)\ne0$ give a margin on a neighbourhood.
- **§2 ⟨1⟩QED.** Accepted. $T(u)T(u+\gamma)-\phi_1(u)^n=\sin^nu\,F_2(u)$, and (1) at level two together with step 2 gives (6). For the right edge, apply (6) at $u-\gamma$.

## Checks

For $h=4$, $n=8,12$ and $y=0.1,0.4,1$ I computed $\|T(iy)T(iy)^*/\phi_1(iy)^n-1\|$ and divided by $r(y)^n$. The ratio stays between $1.44$ and $1.57$, consistent with (2) and a bounded $C$. This is a diagnostic only. I read the inputs listed in the R45 review. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
