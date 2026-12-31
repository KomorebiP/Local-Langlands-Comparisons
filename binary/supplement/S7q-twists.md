# Comparing normalized twists past the truncation bound

Research argument for review · 30 December 2026

The level-one obstruction over $\mathbf Q_2$ concerns a **ratio** of local constants. The individual characters in the twist can lie outside the quotient on which the two Weil groups are identified. I compare the ratio by local induction and a shorter Tate sum. The crucial point is that the depth needed to compare the inducing character and the depth needed to compare the twist add up to the conductor.

## 1. Statement

Let $K_0=k((t_0))$, where $k$ is finite of characteristic two. Let $K$ be of characteristic zero with the same residue field and prime $t$. Fix $1\le a\le v_K(2)$. Identify the length-$a$ triples by sending $t_0$ to $t$ on the module of primes and using the residue identification. Use corresponding additive characters of conductor ideal the maximal ideal. They agree on the identified additive quotients $\mathfrak p^{1-a}/\mathfrak p$. I use geometric reciprocity, and $W$ denotes the phase at the central point, multiplicatively on virtual representations.

Let $V_0,V$ be corresponding finite-image virtual representations of dimension zero of the Weil groups modulo the upper group at $a$. Let $\xi$ be a line of break $m\ge a$ on $K$, $m$ integral. Choose $\xi_0$ of break $m$ on $K_0$ agreeing on
$$
              U_K^{m-a+1}/U_K^{m+1},\qquad U^i=1+\mathfrak p^i.       \tag{1}
$$
The identification sends $1+t^{m-a}z$ to its partner for $z\in\mathfrak p/\mathfrak p^{a+1}$, using the chosen primes. This is a group isomorphism, since the law on $z$ is $z+z'+t^{m-a}zz'$, and the module of primes has length $a$. A character of this subgroup extends to the finite unit quotient and then across the prime. I obtain
$$
                    W_K(V\otimes\xi)=W_{K_0}(V_0\otimes\xi_0).        \tag{2}
$$
There is no bound on $m$ above $a$. The two twists in (2) need not be representations of the matched Weil quotient. In particular (2) asserts nothing about equality of the two individual line roots.

## 2. A compatibility for towers of truncated fields

Here are the details of the Deligne input in the form needed for induction. Use [Česnavičius–Imai §§2.1–2.11](https://arxiv.org/pdf/1504.02546#page=3) for the equivalence, preservation of the filtrations and roots. For the inducing fields I use Deligne, *Les corps locaux de caractéristique p, limites de corps locaux de caractéristique zéro*, Théorème 2.8 and Construction 3.4, in the explicit form in [Aubert–Varma, §§2.2.5–2.2.6 and Remark 2.2.1](https://mathweb.tifr.res.in/~sandeepv/tori_compatibility.pdf#page=8). They give the subgroup identification at the transformed length, its agreement through towers and the compatible multiplicative quotients. I use upper numbering with the tame break at zero. An extension allowed at length $a$ has Galois closure trivial on the upper group at $a$.

Let $M_0/K_0$ be a finite Galois extension allowed at $a$, and $E_0$ an intermediate field. Put $e=e(E_0/K_0)$, $d$ its different exponent in $E_0$ and
$$
     b=\Psi_{E_0/K_0}(a)=e(a+1)-d-1,\qquad 1\le b\le ea.           \tag{3}
$$
Here $\Psi$ is the upper index change to the subgroup. The formula is the last affine segment since all permutation breaks precede $a$. For example it follows by computing the conductor of the induction of a line of sufficiently large break and using the slope $e$ past the last break. At $a$ the upper group lies in the subgroup, and its intersection is the upper group at $b$ there. The extension $M_0/E_0$ is allowed at $b$.

The extension of triples attached to $E_0/K_0$ has lengths $ea,a$. A realization over $K$ gives a field $E$ and identifies the two length-$ea$ top triples, carrying a chosen prime $u_0$ to a prime $u$ modulo $\mathfrak p_E^{ea+1}$. Make this choice with matching Eisenstein coefficients before truncating the identification to length $b$. Then the restriction of the ground correspondence on the common finite quotient to $\operatorname{Gal}(M_0/E_0)$ is the correspondence over $E_0,E$ at length $b$, up to simultaneous conjugation.

For clarity, the last assertion uses more than the equality of the abstract Galois groups. Write $D=e(M_0/K_0)$ and $h=D/e$. Represent the tower by triples of lengths $a,ea,Da$. Realize the intermediate extension first and lift the top extension over it using its unramified part and an Eisenstein polynomial with the same positive-valuation coefficients in the prime module of length $ea$. This realizes the diagram of triples before taking morphism classes. Indeed on a totally ramified step of degree $h$ the matched coefficients have errors of valuation at least $h(ea+1)$ upstairs. This suffices for the base prime in the $h$th tensor power of the prime module of length $Da$, identified with $\mathfrak p^h/\mathfrak p^{Da+h}$. Equivalently one can use the series for the intermediate prime in a top prime, keeping terms of orders $h$ through $Da+h-1$. Composition gives the specified extension of the ground triple. Thus the realized top field is the corresponding ground field $M$, with the given embedding of $E$. Reducing the last two triples to lengths $b,hb$ realizes the correspondence over $E$.

For the action on the common Galois group, the image of a ground automorphism is fixed by its residue action and its prime-module map modulo $R(\Psi_{M_0/K_0}(a))$ in Deligne's full faithfulness theorem. In the automorphism case this records the image of a prime through that many digits, i.e. modulo the ideal of exponent one higher. For an automorphism fixing $E_0$ the reduced diagram gives exactly the same precision because
$$
                \Psi_{M_0/K_0}(a)=\Psi_{M_0/E_0}(b)\le hb .
$$
Thus the two identifications agree on the subgroup. This use of the smaller length $b$ avoids any assertion that the entire action on a top triple is canonical at length $Da$.

In particular corresponding inducing lines $\lambda,\lambda_0$ on this subgroup have break strictly below $b$ and take the same values on matched units modulo $U^b$ and on the matched primes. For a direct verification, choose corresponding additive characters on the inducing fields at length $b$ and compare the root before and after scaling by matched units or by the matched primes. Both scaled additive characters still correspond by the tensor-power definition of the quotient in [Česnavičius–Imai, Definition 2.9](https://arxiv.org/pdf/1504.02546#page=5). The additive change law gives the desired equality. This also gives $\lambda(t)=\lambda_0(t_0)$, since the length-$ea$ extension of triples identifies the ground prime divided by $u^e$ to at least $b$ digits.

## 3. Reduction to a ratio on one field

Use one finite Galois quotient as in §2 containing all constituents of $V_0$. We can express $V_0$ as an integral combination of
$$
                  \operatorname{Ind}_{E_0/K_0}(\lambda_0-1).        \tag{4}
$$
Here the inducing characters and fields come from that very quotient. For completeness, ordinary Brauer induction reduces this to the analogous assertion for permutation characters of degree zero after subtracting their dimensions. The finite local Galois group is solvable by its wild, tame and residue filtration. For a transitive permutation character, proceed by induction on its degree, for all solvable groups. For an imprimitive action subtract the block degree times the permutation on blocks, inducing the augmentation character inside one block. Both degrees used in the induction are smaller. In the primitive case, a minimal nontrivial normal subgroup of the faithful quotient is elementary abelian and regular, since its orbits form a block system and an abelian transitive faithful group is regular. The augmentation module splits into the nontrivial character spaces of this subgroup. Each orbit gives induction of a line of its stabilizer. Subtracting induction of the trivial line there leaves a permutation character of degree at most the original degree minus one, to which the induction applies. This proves (4).

For one summand of (4), set $\gamma=\xi\circ N_{E/K}$ and use subscript zero on its partner. Induction in dimension zero reduces (2) to the ratio
$$
                    W_E(\lambda\gamma)/W_E(\gamma)                \tag{5}
$$
with trace additive character, compared to the analogous ratio over $E_0$. There is no permutation constant left. By the index change, $\gamma$ has break
$$
       c=\Psi_{E/K}(m)=b+e(m-a),\qquad j=c+1-b=e(m-a)+1.
$$
The last group of the ground line survives on restriction since the permutation breaks are strictly below $a$. Also $\lambda\gamma$ has break $c$. The trace additive conductor ideal exponent is $e-d$. Thus we may use Tate argument $t^{-m}$, since $e-d-(c+1)=-em$.

## 4. What the two sums have in common

Multiplication by $t^{m-a}$ identifies the prime module of length $b$ in $E$ with $\mathfrak p_E^j/\mathfrak p_E^{c+1}$. Its version on principal units identifies $U_E^j/U_E^{c+1}$ in the two fields. I claim the following functions agree for matched $z\in\mathfrak p_E/\mathfrak p_E^{b+1}$ and units $V$ known modulo $U^b$:
$$
 \gamma(1+t^{m-a} z),\qquad
          \psi_K\left(t^{-a}\operatorname{Tr}_{E/K}(V z)\right).    \tag{6}
$$
In fact the trace of the $(b+1)$st ideal lies in $\mathfrak p_K^{a+1}$ by (3). For the norm the choice of lift beyond the specified quotient is immaterial by the conductor of $\gamma$. For $j<b$ the values of $\lambda$ on the comparison group are also matched by §2.

Here is an integral calculation justifying the **extra** digit of trace and norm in (6). Factor through the maximal unramified subextension. In the totally ramified step choose a polynomial $u^e+\sum_{i<e}c_i u^i$ with matching $c_i$ in the ground prime module modulo $\mathfrak p^{a+1}$, possible by the realization in §2. Write $z$ in the powers basis with constant coefficient in the maximal ideal, choosing matching lifts from the longer module of length $ea$. Use the same powers basis for $V$ with integral coefficients. In the universal multiplication matrix every positive elementary sum for $z$, and the trace for $Vz$, is an integral polynomial in these coefficients. Setting all $c_i$ and the constant coefficient of $z$ to zero makes the element nilpotent and kills each of these polynomials identically over the integers. Hence every monomial has a factor from the maximal ideal. It follows that the values match in $\mathfrak p/\mathfrak p^{a+1}$, since all other coefficients need only be known modulo $\mathfrak p^a$. This reasoning also applies to the unramified norm and trace by multiplying and summing residue conjugates. In the norm of $1+t^{m-a}z$ the elementary sum of order $i$ has the additional multiplier $t^{i(m-a)}$. Its comparison is therefore valid modulo $\mathfrak p_K^{m+1}$, inside (1). This proves (6). In particular no equality of the full unit rings modulo $\mathfrak p^{a+1}$ was assumed.

## 5. Cancellation of the unmatched additive phase

Use normalized Tate sums over units modulo $U^{c+1}$, with integrand $\rho(V)^{-1}\psi_E(t^{-m}V)$ for $\rho=\gamma$ or $\lambda\gamma$. The exterior ratio is $\lambda(t^m)$, already matched. Put
$$
                  l=\max(j,b),\qquad r=\min(j,b),
                     \qquad l+r=c+1 .
$$
On $U^l$ both multiplicative characters agree, and their common action on the increments is additive since $2l\ge c+1$. Averaging on $U^l$ selects the same single unit class modulo $U^r$ in numerator and denominator. Indeed the equation on increments $s\in\mathfrak p^l$ is
$$
                    \gamma(1+s)=\psi_E(t^{-m}Vs).
$$
The pairing between $O_E/\mathfrak p^r$ and $\mathfrak p^l/\mathfrak p^{c+1}$ is perfect by the additive conductor. Primitivity gives a unit. Both sides of the equation match by (6), since $l\ge j$ and $r\le b$.

If $r=b$, the factor $\lambda(V)^{-1}$ is constant on the surviving class. This proves equality of the ratios. If $r=j<b$, take one lift $V_*$ of the selected unit, matched through depth $b-1$. Write every survivor as $V_*(1+s)$ with $s\in\mathfrak p^j/\mathfrak p^{c+1}$. Cancel the common factors $\gamma(V_*)^{-1}\psi_E(t^{-m}V_*)$ **inside each field**. The factors still to compare are $\lambda(V_*)^{-1}$, the two multiplicative values on $1+s$, and the additive character at $t^{-m}V_*s$. All match by §2 and (6). The two original Tate sums are nonzero, so this division is legitimate. This proves (5) and (2).

The proof includes $a=m=1$. Then $j=1$ and even the constant residue lift can have different additive phase over the two fields. Its disappearance in the ratio is indispensable.
