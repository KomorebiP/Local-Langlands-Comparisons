# Monomial quartics against the two monomial tests below pair Swan 24

30 December 2026 · Arithmetic calculation for review

I keep the conventions of [S6q-monomials §§1–3](S6q-monomials.md) with $c=1$, so $h=j$. Write
$$
 A=(\operatorname{Ind}_{K/E}\beta)\tau\nu_z,\quad z^4=\ell(j),
 \qquad X=\operatorname{Ind}_{E/F}A,\qquad W=W_F(X)=W_E(A).
$$
Here $\tau$ is the residue character of the determinant of $A$, trivial on $t$. Retain precisely the nonfixed inertia orbits under Frobenius. For $C_\pm$ start with prime value one and first-unit value $p=\pm i$ on the binary quartic, then shift on $F$ by $w=w_\pm=\exp(\mp2\pi i/16)$. In particular $w^4=p^{-1}$ and the test determinant is one. The formulas also work for any of the four choices with this fourth power. Write
$$
 g(b)=p^{\operatorname{Tr} b}(-1)^{[b\ne0]},\qquad
 P=W_F(X\otimes C_\pm)=W_E(A\otimes C_\pm|_E).
$$
This is the ordinary tensor. At $j=1$ define $s\in k=\mathbf F_4$ by $\ell(b)g(b)=\Psi(sb)$ for all $b\in k$, where $\Psi$ is the absolute trace sign. This is possible by the common polarization in S6q-monomials (5).

| Data | Pair Swan over $F$ | Normalized invariant |
|---|---:|---|
| $j\ne1,\ \ell(1)=p\ell(j)$ | 22 | $P/W=w^2\tau(j)\ell(1)$ |
| $j\ne1,\ \ell(1)=-p\ell(j)$ | 22 | $P/W=-w^2\tau(j)$ |
| $j=1,\ s\ne0$ | 20 | $P/W^2=p^{-1}\tau(s)^{-1}$ |
| $j=1,\ s=0$ | 18 | $P/W^3=pw^2$ |

The $j\ne1$ rows comprise twelve families. At $j=1$ the two binary values of $s$ each require the nontrivial residue orbit since the first-unit function is fixed. The exchanged pair of nonbinary $s$ gives three more families. Thus the table gives 34 entries on seventeen families, with the column normalization of [S6p-assembly §3](S6p-assembly.md). In particular the nonbinary $s$ and nonbinary $j$ entries read all three residue twists at a fixed representative.

## 1. Standard factors and shifts

Work first in characteristic two, using the constant-coefficient additive sign and trace pullbacks. Put
$$
 U=\frac12\sum_{b\in k}\ell(b)^{-1}\Psi(j^2b),\qquad Q=\ell(j).
$$
Then $W=z^3 U$. In fact the four-letter permutation on $E$ has determinant one as in [S6-two §7](S6-two.md), hence induction constant one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3). For the standard line the coefficient on its second digit is $u^{-3}$, with $\mathrm dt/t=j\,\mathrm du/(1+ju)$. In the normalized Tate sum the surviving units are $1+bu$ and the additive sign is $\Psi(j^3+j^2 b)=\Psi(j^2 b)$. Neither the prime nor the unit contributes a residue twist since $N_{K/E}u=t$ and the surviving unit has residue one.

The multiplication law $\ell(b+b')=\ell(b)\ell(b')\Psi(jbb')$ implies $Q^2=1$. For $j\ne1$ set $D_0=\ell(1)$, with $D_0^2=-1$. Then $\ell(j^2)=-D_0Q$ and the four terms give
$$
 U=\tfrac12(1+Q+(1-Q)D_0).
$$
For $j=1$, take a primitive cube root $\omega\in k$. Then $\ell(\omega)^2=-1$ and $\ell(\omega^2)=-Q\ell(\omega)$. Thus $U=1$ for $Q=1$ and $U=\ell(\omega)$ for $Q=-1$. In particular $U^2=Q$ in both cases.

For the test over the binary field the unshifted line root is $(p^{-1}-1)/\sqrt2$ by the same sum, with the binary additive sign. Its square is $p$, and the permutation root has square one by duality in characteristic two. Therefore $W_F(C_\pm)^2=pw^6=w^2$ and $W_F(C_\pm)^4=-p$. This recovers $w^2$ and the unit label $p$ intrinsically from the centered test.

Before either unramified shift let $P_0$ be the pair root with the twist $\tau$ retained. When the pair Swan over $F$ is $2m$ the root is
$$
 P=z^m w^{2m}P_0.                                                 \tag{1}
$$
The induction constants, trace conventions, prime norms and Tate sums on the factors of $K\otimes_E L$ are those of [S6q-monomials (3)–(4)](S6q-monomials.md). In particular after the averaging there one uses **the actual unit conductor of each line**.

## 2. Different fields

Set $d=1+j$, $x=v/u+1$ and $H=E(u,v)$. The coefficient $u^{-3}+v^{-3}$ of (4) there now has valuation $-11$. The fourth unit digit and above are still in its range of validity. Since $\mathrm dt/t=x^4f(x)\,\mathrm dx$, this gives conductor seven. The surviving units are
$$
 P_b=(d+x)^3(1+bx^3),\qquad b\in k.
$$
Indeed $x^{11}(u^{-3}+v^{-3})\equiv(d+x)^3\bmod x^3$ from $(1+x)^{-3}\equiv1+x\bmod x^4$. The sixth coefficient of $fP_b$ vanishes, by
$$
 f(x)(d+x)^3\equiv j(d+x)+j^2x^4\bmod x^7 .
$$
For the prime contribution the two norms of $x$ are $du/(1+ju)$ and $dv$, giving $\lambda(x)^{11}=Q$. The leading unit of $N_{H/E}x$ is $d^4=d$, so $\tau$ contributes $\tau(d^{11})=\tau(j)$, since $P_b$ has residue $d^3=1$. In the inverse action on $P_b$, the factor $(d+x)^3$ contributes $-1$ by the norms of $d+x$, namely $d$ and $d(1+v)$, since $g(1)=-1$.


The other two unit norms, through the second digit, are
$$
 \begin{aligned}
 N_{H/K}(1+bx^3)&\equiv 1+b u+(jb+b^2)u^2,\\
 N_{H/L}(1+bx^3)&\equiv 1+jb v+\big(j^2 b+(j^2+1)b^2\big)v^2 .
 \end{aligned}                                                     \tag{2}
$$
For $b\ne0$ multiply the norms of $1+\rho x$ for $\rho^3=b$ over enlarged constants. For the first these are $1+u(b+db\rho)/(1+ju)$. For the second they are $1+v(jb+(j+db)\rho+j\rho^2)$. The quadratic coefficient in their product is $j^2b^2+(j+db)jb$, giving the extra $b^2$ since $dj=1$. At $b=0$ both formulas are immediate. In particular the two second-digit signs cancel as
$$
 j(jb+b^2)+j^2 b+(j^2+1)b^2=0.
$$
Thus
$$
 P_0=-\tau(j)QG,\qquad
 G=\frac12\sum_{b\in k}(\ell(b)g(jb))^{-1}.
$$
The function inside the inverse has polarization $\Psi((j+j^2)bb')=\Psi(bb')$ and values $-pD_0,-pQ$ at $1,j$. Its four terms therefore give $G=1$ if $D_0=p$ and $G=pQ$ if $D_0=-p$. By (1) with $m=11$, using $z^8=1$ and $w^{22}=w^2/p$, this yields
$$
 P/W=-w^2\tau(j)QG/(pU).
$$
Substitution of the two possible values of $U$ gives the first two rows of the table.

## 3. One quartic field

There is a diagonal factor over $K=L$ and an off-diagonal cubic extension $M/K$ as in S6q-monomials §3. First suppose $s\ne0$. On the diagonal the line has conductor two. Its sole surviving unit is $s$, giving $\Psi(s)\tau(s)^{-1}$ by the coefficient of $u$ in $s/(1+u)$. If $s=0$ the residue twist is nontrivial, giving conductor one and root
$$
 \tfrac12\sum_{a\in k^\times}\Psi(a)\tau(a)^{-1}=1.
$$

On $M$ use $x^3=u/(1+u)=v(1+x+x^2)$, with $\mathrm dt/t=x^2\,\mathrm dx/(1+x^3)$. On depth four the coefficient $u^{-3}+v^{-3}$ has valuation $-8$, so the conductor is six. The surviving unit modulo $x^3$ is
$$
 P_s=1+sx^2 .
$$
To see this, on depth four equation (4) of S6q-monomials determines the unit modulo $x^2$ as one. On $1+bx^3$, both norms have first two digits $b,b+b^2$ as in that calculation. The second-digit trace vanishes. Thus the line gives $\Psi(sb)$, which is exactly the additive sign at $x^{-8}P_s b x^3$. This verifies the character on the whole third unit group.

The prime exponent eight gives no contribution, since the prime norms are $u/(1+u)$ and $v$ and $Q^2=1$. Both norm units of $P_s$ have trivial character. They are
$$
 1+s^3u^2,\qquad 1+(s+s^2+s^3)v^2
$$
through the second digit, by squaring the elementary coefficients of the two cubics. The two displayed second digits are binary. The residue action is trivial as well. The fifth coefficient of $P_s/(1+x^3)$ is $s$, so the off-diagonal value is $\Psi(s)$.

Combining factors gives $P_0=\tau(s)^{-1}$ when $s\ne0$ and $P_0=1$ when $s=0$. The line exponents give $m=10,9$ respectively. For the first case $z^{10-6}=Q=U^2$, and $w^{20}=p^{-1}$. For the second $s=0$ forces $\ell=g^{-1}$ and $U=\ell(\omega)=p$, so $w^{18}/U^3=pw^2$. These give the last two rows.

## 4. Transfer and check

The length-one argument of [Dyadic §4](Dyadic.md) transfers the final root identities in mixed characteristic. The labels are transported by [S6p-tower §3](S6p-tower.md) and the standard-factor identities of §1. [S6q_monodrop.py](S6q_monodrop.py) checks all 34 entries and their Frobenius mates, for all centered shifts. It sums over full unit classes, computes the two norm actions by multiplication determinants, and reduces the residue twists with the cube-root relation. The standard factor is evaluated from its own unit sum. In particular this check retains the second-order term in (2) and the factor $g(1)^3$ separately from the calculation by surviving units.
