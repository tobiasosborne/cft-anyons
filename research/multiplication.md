# The multiplication on a vacancy site

*14 December 2026. [Independent review and scope](reviews/multiplication.md).*

**Question.** [two-edges.md](two-edges.md) H13 leaves open whether $1\oplus x$ carries more than one multiplication. Is the boundary projection fixed by the object, up to site gauge, whatever extension supplies it?

**Answer in brief.** Yes, whenever one multiplication exists. Associativity, the unit law and $mm^*=d\,1_Y$ leave at most one solution up to a diagonal phase gauge. No uniqueness of the extension is needed.

## Result

**H15.** Let $\mathcal C$ be a unitary fusion category and $x$ a self-dual simple object, not the unit, with $d_x>1$ and $N_{xx}^x=1$. Put $Y=1\oplus x$ and $d=\sqrt{1+d_x}$. Fix $\eta\colon1\to Y$ with $\eta^*\eta=d$. Among associative multiplications $m\colon Y\otimes Y\to Y$ with $m(\eta\otimes1)=1_Y=m(1\otimes\eta)$ and $mm^*=d\,1_Y$ there is at most one up to a unitary $\phi\in\mathrm{End}(Y)$, acting as $m\mapsto\phi m(\phi^*\otimes\phi^*)$ and $\eta\mapsto\phi\eta$.

*Proof.* Work in a strictification, so associators are absorbed. Write $i_0,i_x$ for the inclusions and $m^c_{ab}=i_c^*m(i_a\otimes i_b)$. Since $\mathrm{Hom}(1,Y)=\mathbb Ci_0$, a phase gauge gives $\eta=\sqrt d\,i_0$. The unit law then gives $m^0_{00}=m^x_{0x}=m^x_{x0}=d^{-1/2}$, and the other mixed components vanish by Schur.

Choose isometries $u\colon1\to x\otimes x$ and $v\colon x\to x\otimes x$. As $x$ is self-dual and $N_{xx}^x=1$, both Hom spaces are one-dimensional, so $m^0_{xx}=\alpha u^*$ and $m^x_{xx}=\beta v^*$. The diagonal blocks of $mm^*=d$ read
$$\tfrac1d+|\alpha|^2=d,\qquad \tfrac2d+|\beta|^2=d,$$
so $|\alpha|^2=d-1/d$ and $|\beta|^2=d-2/d$. The second is positive because $d^2=1+d_x>2$. The remaining gauge is $\phi=1\oplus e^{i\theta}$, under which $\alpha\mapsto e^{-2i\theta}\alpha$ and $\beta\mapsto e^{-i\theta}\beta$. Use it to match $\beta$ in two solutions.

Restrict associativity to $x^{\otimes3}\to x$. With $a$ the associator,
$$\tfrac{\alpha}{\sqrt d}\big(u^*\otimes1-(1\otimes u^*)a\big)+\beta^2\,v^*\big(v^*\otimes1-(1\otimes v^*)a\big)=0 .$$
Subtract the equations of two solutions with equal $\beta$. The second term cancels, leaving $\tfrac{\alpha-\alpha'}{\sqrt d}\,(A-B)=0$ with $A=u^*\otimes1$ and $B=(1\otimes u^*)a$. Now $AA^*=BB^*=1_x$ and $AB^*=\lambda1_x$, where $\lambda$ is $1/d_x$ times a zigzag scalar of modulus one, by rigidity. So $(A-B)(A-B)^*=(2-2\,\mathrm{Re}\,\lambda)1_x\ge(2-2/d_x)1_x>0$. Hence $\alpha=\alpha'$. $\square$

## Consequences

For half-$E_8$ take $x$ of dimension $[3]$, with $x^2=1+x+y$. Existence is H13, from $u\otimes\bar u$. So every admissible multiplication on $1\oplus x$ is gauge equivalent to $m=1\otimes\eta^*\otimes1$, whichever extension is used. Then:

- the projection $P=m^*m/d$ is fixed up to conjugation by $\phi\otimes\phi$. Its entries have squared moduli $|m^c_{ab}|^2/d$, as in H13.2. H13.2 left a diagonal unitary free in each block, and the proof above ties the phase of $\alpha$ to that of $\beta^2$, so only the gauge $\theta$ remains
- the internal vacancy $v=i_0i_0^*$ needs only $\mathrm{Hom}(1,Y)$ and no multiplication
- the density $h=g\big(d\,P+\tfrac d2(v\otimes1+1\otimes v)\big)$ of H12.4 is therefore fixed up to the real scale $g$ and the site gauge.

## Scope

- *Existence is not claimed.* H15 gives at most one. For half-$E_8$ existence rests on H13 and the extension.
- *A ray, not a theory.* It does not show this ray is the only admissible density among the 12 parameters of H11. It does not address a gap, criticality, a continuum limit or the central charge. The symmetric split of the internal terms remains a choice.
- *Other sites.* It treats $Y=1\oplus x$ only. Whether a uniform rule exists for general sites is open.

## Diagnostics

- *Fibonacci.* Take $x=\tau$, so $d=\varphi$. The $F$-matrix $\begin{pmatrix}\varphi^{-1}&\varphi^{-1/2}\\\varphi^{-1/2}&-\varphi^{-1}\end{pmatrix}$ turns the associativity equation into two scalar equations on the trees $e_1,e_\tau$. Both give $\beta^2=\alpha\varphi^{-2}$, consistently, and $|\alpha|=1$, $|\beta|^2=\varphi^{-2}$ agree with the formulae above. A scratch script, not committed, reproduced the rank one and the overlap $AB^*=1/\varphi$.
- *Subfactor reading.* A multiplication of this kind is a Q-system, so it corresponds to an irreducible subfactor with $\theta=1\oplus x$, that is with principal graph starting $1-\rho-x$. Half-$E_8$ is the case with $x$ at depth two of the $E_8$ graph. The proof uses nothing about the graph beyond $\theta=1\oplus x$ and $N_{xx}^x=1$, so it does not need $3$-supertransitivity. Uniqueness theorems for Q-systems of $2$-supertransitive subfactors may overlap with this and were not consulted. No novelty is claimed.
