# Can a descent remove unwanted vacua, and what does it cost?

*PR182, DS1–DS4 · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md). **Proposed and unreviewed**, stopped before completion.*

## Result in brief

**No constructive existence result was obtained.** No passing rule is supplied for any category.

1. **Obstruction (DS1, proof complete in draft).** A descent never lowers the number of neutral vacua. It can hide charged vacua only up to total weight $\mathcal D_{\mathcal E}/\mathcal D_{\mathcal C}$. If the target has a simple joint ground, the same descent already sends **every** passing source rule to a passing target rule.
2. **Morita transport (DS2, proof complete in draft, one import to recheck).** A rule moves across a supplied unitary Morita context with **identical** spectra in every puncture.
3. **Consequence (DS3, conditional on two unchecked inputs).** $\mathrm P(\mathcal C)\Leftrightarrow\mathrm P(Z(\mathcal C))$ for each fixed $\mathcal C$. PR163 leaves this converse open.
4. **Dropping a tensor factor (DS4, INCOMPLETE).** The gate and its weights are computed. The seam is not checked. With it, $\mathrm P(\mathcal C)\Leftrightarrow\bigwedge_i\mathrm P(\mathcal B_i)$ over the prime factors.

**Reading.** Broken charged sectors in a larger category do not remove the main difficulty. Coexistence of neutral vacua is visible after every descent covered here. It must be excluded by an estimate on the source rule.

Rules, $T_{p,n}$, $Z_p$, $\lambda_n$, $Q_n$, $\varepsilon_n$, (G), (H), $\mathrm P$ are those of [PR163 §1](../transfer-descent/proof.md). $S$ is the quarter turn.

## DS1. What a descent can hide

**Inputs.** Nontrivial unitary fusion categories $\mathcal E,\mathcal C$. A rule on $\mathcal E$ with transfers $T_{p,n}$ and a rule on $\mathcal C$ with transfers $T'_{z,n}$. Fixed integers $m_{pz}\ge0$ with $m_{11}\ge1$ such that for every integer $n\ge2$ the operator $T'_{z,n}$ is unitarily equivalent to $\bigoplus_pT_{p,n}\otimes1_{\mathbb C^{m_{pz}}}$ plus a zero operator. Let $T_n\ne0$ at the sizes used. Put $w_p=\sum_zm_{pz}d_z$ (the *visible weight* of $p$). For $\mathsf F:Z(\mathcal C)\to\mathcal C$ this input is PR163.3, with $m_{(x,y),z}=\delta_{xz}v_y$.

**Output.** *(i) $\lambda'_n=\lambda_n$ and, for integers $n,m\ge2$,*
$$Q'_n(m)=\lambda_n^{-m}\sum_pw_pZ_p(n,m)\ \ge\ m_{11}\frac{\mathcal D_{\mathcal C}}{\mathcal D_{\mathcal E}}\,Q_n(m).\tag{1}$$
*(ii) At one size let $N_p,N'_z$ be the multiplicities of the joint top. Then $N'_z=\sum_pm_{pz}N_p$, $N'_1\ge N_1$ and $\sum_pw_pN_p\ge m_{11}\frac{\mathcal D_{\mathcal C}}{\mathcal D_{\mathcal E}}\sum_pd_pN_p$.*

*(iii) If the target top is simple in the joint sum, then $N_1=1$, $m_{11}=1$, $m_{1z}=\delta_{1z}$, every $p\ne1$ with $w_p>0$ has $N_p=0$, and $\sum_pd_pN_p\le\mathcal D_{\mathcal E}/\mathcal D_{\mathcal C}$.*

*(iv) $1+\varepsilon'_n\le\big(\sum_pm_{p1}d_p\big)(1+\varepsilon_n)$ for even $n\ge4$ with $T_{n/2}\ne0$.*

**⟨1⟩1.** The formula in (i) and $\lambda'_n=\lambda_n$ hold.
**Proof.** Take traces in the input. The top of $T_n$ occurs in $T_{1,n}$ by PR163.0, and this block occurs in $T'_{1,n}$ since $m_{11}\ge1$. No other nonzero blocks occur.

**⟨1⟩2.** The inequality (1) holds.
**Proof.** PR163.0 for the rule on $\mathcal C$, first row, gives $\sum_zd_zZ'_z(n,m)=\mathcal D_{\mathcal C}Z'_1(m,n)$. By positivity $Z'_1(m,n)\ge m_{11}Z_1(m,n)$. PR163.0 on $\mathcal E$ gives $\mathcal D_{\mathcal E}Z_1(m,n)=\sum_pd_pZ_p(n,m)$. Divide by $\lambda_n^m$.

**⟨1⟩3.** (ii) holds.
**Proof.** The multiplicities are read from the input at the eigenvalue $\lambda_n$. Let $m\to\infty$ in (1) at fixed $n$. The first inequality uses $m_{11}\ge1$.

**⟨1⟩4.** (iii) holds.
**Proof.** PR163.0 gives $N_1\ge1$. Simplicity says $\sum_zd_zN'_z=\sum_pw_pN_p=1$ with $d_z\ge1$. The term $p=1$ is $N_1\sum_zm_{1z}d_z\ge m_{11}\ge1$. So it equals one and the others vanish. Insert this in (ii).

**⟨1⟩5.** (iv) holds.
**Proof.** $Z'_1(n/2,n)=\sum_pm_{p1}Z_p(n/2,n)\le\sum_pm_{p1}d_pZ_1(n/2,n)$ by PR163.0.

**⟨1⟩6. QED.** Steps ⟨1⟩1–5.

**Corollary for $\mathsf F$.** The target top is simple exactly when $N_{(1,1)}=1$ and $N_{(x,y)}=0$ for all other $(x,y)$ with $\operatorname{Hom}(\mathsf Fy,1)\ne0$. Then the hidden and visible weight together satisfy $\sum d_xd_yN_{(x,y)}\le\mathcal D_{\mathcal C}$. If the zeros carry an étale algebra $A$ as in PR168.9, this reads $d_A\le\mathcal D_{\mathcal C}$. No étale structure is used in the proof. For closed limits under (H) the same statements follow by passing to the limit at fixed dyadic aspect as in VR4. This last step is not written out.

**What (iii) means.** From $m_{1z}=\delta_{1z}$, any source rule with (G) gives (G) on the target for **this same** $m$, with a larger aspect if needed, since the excited weights change by bounded factors. So sources with broken charged sectors do not enlarge the set of targets reached by a given $m$.

**A constant source never helps.** If every record is constant, then the target record is a constant vector $v'=Cv'$ with $\sum_zd_zv'_z=\mathcal D_{\mathcal C}v'_1\ge2$.

## DS2. Transport of rules across a Morita context

**Inputs.** Nontrivial unitary fusion categories $\mathcal S,\mathcal T$ and a **supplied** compatible unitary Morita context as in PR14 §2 (7), with spherical traces, $\mathcal T\mathcal M\mathcal S\subset\mathcal M$ and braided equivalence $G$ of the centres. A nonzero $b\in\mathcal M$, $W=\bar bb$, $i=d_b^{-1/2}R_b:1\to W$. A rule $(u,F)$ on $\mathcal S$. Put
$$u'=bu\bar b,\qquad \tilde V=1_u\otimes i\otimes1_u:uu\to uWu,\qquad F'=1_b\otimes\tilde VF\tilde V^*\otimes1_{\bar b}\in\operatorname{End}(u'u').$$

**Output.** *$(u',F')$ is a rule on $\mathcal T$. For every $n\ge2$ and simple $p$ there is an isometry $\Xi_{p,n}:K_p(u^{2n})\to K'_{Gp}(u'^{2n})$ with $T'_{Gp,n}=\Xi_{p,n}T_{p,n}\Xi_{p,n}^*$. Hence $Z'_{Gp}(n,m)=Z_p(n,m)$ for real $m>0$, and $\lambda_n,Q_n,\varepsilon_n$, (G), (H) agree.*

**⟨1⟩1.** $u'$ is symmetrically self-dual, and $u'u'$ contains $1$ and generates $\mathcal T$.
**Proof.** The nested cup $R'=(1_{bu}\otimes R_b\otimes1_{u\bar b})(1_b\otimes R\otimes1_{\bar b})\bar R_b$ is standard and serves both orientations, because $R$ does. It is nonzero, so $1\subset u'u'$. Inserting $i$ gives $b(uu)^k\bar b\subset(u'u')^k$. For simple $t\in\mathcal T$ choose a simple $c\subset\bar btb$. Then $t\subset bc\bar b$, and $c\subset(uu)^k$ for some $k$.

**⟨1⟩2.** $F'\ge0$ and $S'(F')=F'$.
**Proof.** Positivity is clear. Write $S(X)=(R^*\otimes1_{uu})(1_u\otimes X\otimes1_u)(1_{uu}\otimes R)$ and $S'$ with $R'$. In $F'$ the $b$-lines are the left line, the right line, one cap below and one cup above, with factor $d_b^{-1}$. In $S'(F')$ follow each line. The inner cap of $R'^*$ joins the two middle input lines, which is the cap below. The inner cup of $R'$ is the cup above. The old cup of $F'$ with the outer cap $\bar R_b^*$, and the old cap of $F'$ with the outer cup $\bar R_b$, become the left and right lines by the zigzags. The $u$-lines give $S(F)=F$. No closed $b$-loop occurs.

**⟨1⟩3.** On $K_p((Wu)^{2n})$ there is a unitary $J$ to $K'_{Gp}(u'^{2n})$ that pulls the copy of $F'$ at the gap $g$ back to $\hat F_g$, the copy of $\tilde VF\tilde V^*$ on $u_gW_{g+1}u_{g+1}$, for all $g\in\mathbb Z/2n$.
**Proof.** This is PR44.1 with its $V$ equal to $u$ and $2n\ge4$ cells. **RECHECK:** PR44.1 assumes $1\subset V$. I read its steps ⟨1⟩2–3 as not using this. Only its step ⟨1⟩1 does, and it is replaced by ⟨1⟩1 here.

**⟨1⟩4.** Let $\iota$ insert $i$ at all $W$'s. It is an isometry, it intertwines the recuts, and $\hat F_g\iota=\iota F_{[g]}$.
**Proof.** Rectangular covariance of $L$, as in PR44.2 ⟨1⟩2, and $\tilde V^*\tilde V=1$.

**⟨1⟩5.** Let $P_g$ be the projection $ii^*$ at the join of the gap $g$ and $P=\prod_gP_g=\iota\iota^*$. Then $\hat T=P\hat TP=\iota T_{p,n}\iota^*$, where $\hat T=\hat A^{1/2}\hat B\hat A^{1/2}$ is the transfer of the $\hat F_g$.
**Proof.** $\hat F_g=P_g\hat F_gP_g$, the same holds for $\hat F_g^{1/2}=\tilde VF^{1/2}\tilde V^*$, and $\hat F_g$ commutes with $P_h$ for $h\ne g$. So $\hat B=\hat BP_{\rm even}$, and $P_{\rm even}$ commutes with $\hat A^{1/2}$. Also $\hat A^{1/2}=\hat A^{1/2}P_{\rm odd}$. Hence $\hat T=P\hat TP$. By ⟨1⟩4, $\iota^*\hat T\iota=T_{p,n}$.

**⟨1⟩6. QED.** Put $\Xi=J\iota$. Traces follow, and $G$ is a bijection of simple labels preserving dimensions.

## DS3. The converse for one category (CONDITIONAL)

**Claim.** *For every nontrivial unitary fusion category, $\mathrm P(\mathcal C)\Leftrightarrow\mathrm P(\mathcal C\boxtimes\mathcal C^{\rm mp})\Leftrightarrow\mathrm P(Z(\mathcal C))$.*

- $\mathrm P(\mathcal C)\Rightarrow\mathrm P(\mathcal C\boxtimes\mathcal C^{\rm mp})$: mirror rule on $\mathcal C^{\rm mp}$ and PR163.2. **UNCHECKED:** that reflection gives a rule with the mirrored traces. Expected to be routine.
- $\mathrm P(\mathcal C\boxtimes\mathcal C^{\rm mp})\Rightarrow\mathrm P(Z(\mathcal C))$: DS2. **UNCHECKED:** a unitary Morita context between the two categories in the form PR14 (7). I expect it from Müger's Morita equivalence of $Z(\mathcal C)$ and $\mathcal C\boxtimes\mathcal C^{\rm op}$ with S2 of the PR55 descent supplements. Neither statement was opened at the source for this use.
- $\mathrm P(Z(\mathcal C))\Rightarrow\mathrm P(\mathcal C)$: PR163.3 (reviewed), with $Q'\le Q$ and the heat bound there.

This is an equivalence of open statements. It proves neither side.

## DS4. Dropping a tensor factor (INCOMPLETE, NOT A PROOF)

Source $\mathcal T\boxtimes\mathcal K$, heights $a,b\in\operatorname{Irr}\mathcal K$. For $X$ put $X_{ab}=(\mathrm{id}\boxtimes\operatorname{Hom}(a,\cdot\,b))X\in\mathcal T$, so $(XY)_{ac}=\bigoplus_bX_{ab}Y_{bc}$. Proposed strand $u'=\bigoplus_{a,b}u_{ab}$ and gate, zero unless the middle heights match,
$$F'=\bigoplus\Big(\frac{d_ad_c}{d_bd_{b'}}\Big)^{1/4}F_{ac}^{b'b}:\ u_{ab}u_{bc}\to u_{ab'}u_{b'c}.$$

- **Computed.** The cup components are $\sqrt{d_b/d_a}$ times standard cups. With this the exponent $\frac14$, left and right heights in the numerator, is the one that gives $S'(F')=F'$. $F'\ge0$ is a congruence of $F_{ac}\ge0$ times a positive scalar for each $a,c$. The weights cancel up to a similarity of the product of the two layers, so the nonzero spectrum is that of the unweighted height gate.
- **NOT CHECKED.** Standardness of the individual cups $u_{ab},u_{ba}$. The **seam**: that the cyclic relabelling of closed height paths agrees with the seam move of L3, so that the space at $z$ is $\bigoplus_yK_{(z,y)}\otimes\operatorname{Hom}(1,\mathsf Fy)$.
- **Expected if this closes.** $m_{(z,y),z'}=\delta_{zz'}\dim\operatorname{Hom}_{\mathcal K}(\mathsf Fy,1)$, $\mathrm P(\mathcal T\boxtimes\mathcal K)\Rightarrow\mathrm P(\mathcal T)$, and with DS3 and PR163.4 the equivalence of $\mathrm P(\mathcal C)$ with $\mathrm P$ of all prime factors of $Z(\mathcal C)$.

## Further points, UNPROVED

- If $m$ also intertwines the turn matrices, $m^TC^{\mathcal E}=C^{\mathcal C}m^T$, and $m_{1z}=\delta_{1z}$, then $d_z=\frac{\mathcal D_{\mathcal C}}{\mathcal D_{\mathcal E}}\sum_qm_{qz}d_q$. The field of the dimensions of $Z(\mathcal C)$ then lies in that of $Z(\mathcal E)$. This would extend the field bound of PR70 to sources with hidden vacua. The intertwining was argued only informally.
- $\mathrm P$ should pass from $\mathcal E$ to $\mathcal C$ whenever $Z(\mathcal C)$ is the category of local modules of a connected étale algebra in $Z(\mathcal E)$. Idea only.

## Failed lines and the remaining obstacle

- **Hidden vacua as a construction.** They lie in charges with $w_p=0$ and are limited by DS1. They do not touch neutral coexistence, $N_1\ge2$.
- **HF8 on the enveloping category.** Its special member may be summable with $v_1\ge2$. By DS1(ii) no descent covered here repairs that case.
- **Topology of a parameter space alone.** Triple points and first-order coexistence remain consistent with every such argument I tried. PR177 makes a related point.
- **First remaining obstacle.** A quantitative reason, for arbitrary $\mathcal C$, why some rule has bounded heat and a uniformly simple **neutral** ground without being summable. Nothing here addresses it.

## Supplied and derived

| Item | Status |
|---|---|
| Source rules, (G), (H), Morita contexts | Supplied |
| DS1 | Derived from PR163.0 and the displayed input. Unreviewed |
| DS2 | Derived from PR44.1–2 and PR14 (7). Unreviewed, one import to recheck |
| DS3 | Conditional on the two unchecked points |
| DS4 and further points | Not proved |
| Uniformity | DS1(i)–(iii) and DS2 hold at every size $n\ge2$ where the terms are defined, with no constant depending on $n$. The constant in DS1(iv) depends on $m$ only |

Not treated: charged insertions, preparation, a marked return, the readout, convergence. No numerics, no examples. The literature was not searched and no novelty is claimed.
