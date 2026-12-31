# Swan eight, replacement of repeated unramified lines

30 December 2026 · Argument for review

Use the conventions and pairings of [S8-outer](S8-outer.md), over any local field of binary residue. We use R and Q for Ueda's [reduction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) and [quartic construction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf), with the same PDF pagination as [Through-seven](../supplement/Through-seven.md). Write $P_F$ for wild inertia. A full parameter has multiplicity one on each irreducible wild constituent. Its one-copy rank is the product of the dimension of such a constituent and the size of its orbit.

For the 60 inertial rows with digit degree $f=2$, we obtain **all** pairs with test ranks through four, including the previously missing interval $1<y\le2$ and level one with nonbinary digits. For the 360 rows with $f=4$ we obtain all tests through rank three, together with the repeated-wild and common-orbit tests of rank four. Keep also the ranges of S8-outer. We use the proofs of the replacement and common-class identities in R, checking the lower-degree comparisons they require. We do not invoke its rank-bounded Theorems 18.1 or 21.2 as theorems in rank eight.

## 1. The determinant correction

Put $K=F_f$, $E=F_8$, $h=8/f$. For $f=2,4$ write
$$
 \rho=\xi_d,\quad \tau_K=\operatorname{Ind}_{E/K}\tau,
 \quad \delta=\det\tau_K,\quad
 U=\operatorname{Ind}_{K/F}\rho,\quad
 U'=\operatorname{Ind}_{K/F}(\rho\delta).
$$
Here $\tau$ is the tame **line** of S8-outer, including its prime value. The large row is $X=\operatorname{Ind}_{K/F}(\rho\otimes\tau_K)$. The line $\rho$ has wild orbit of degree $f$ since its last digit does. The tame induction $\tau_K$ is irreducible by the stated regularity over $k_f$. Under reciprocity
$$
 \delta|_{O_K^\times}=\tau|_{O_K^\times},\qquad
 \delta(t)=(-1)^{h-1}\tau(t).
$$
This is the determinant of unramified induction, including the permutation sign. In our two cases the sign is minus. Set
$$
 X^\circ=(h-1)U\oplus U',\qquad
 \Pi^\circ=\pi(U)^{\times(h-1)}\times\pi(U').
$$
The product is normalized parabolic induction, first for unitary representatives. No root extraction or division of a character by $h$ is involved.

Here are the coordinates verifying that this is the replacement of the actual split row. In [R (17.12)–(17.14), p. 101](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=101), the tame stabilizer and parameter field are both $K$, the wild degree and ramification index are both one, and the Heisenberg quotient is zero. The field operator can be normalized to one at $t$ and on residue roots. The one-copy residue character is trivial and the central value at $t$ is $(-1)^{f-1}=-1$. These specify the one-copy type uniquely. For $U'$ the residue character and scalar are multiplied by $\delta$ on the respective elements. This is also immediate from (17.12) because the field prime belongs to $F$. For $X$ formula (17.13) gives the Green label $\bar\tau$ and (17.14) gives the simultaneous prime value
$$
             (-1)^{h(f-1)}(-1)^{h-1}\tau(t)=-\tau(t).
$$
On principal units the extension is the character specified by $[d]/t$. Indeed the one-copy simple character is the trace character, and the repeated one restricts to $\xi_d\circ\det_K$ on the principal congruence group in the centralizer by the first-order determinant identity. Thus the coordinates are precisely those of S8-outer, including the center.

For $f=2$ the one-copy assignment agrees with the supplied rank-two map by R in its original range, including R Theorem 22.1. For $f=4$ the one-copy rank-four assignment is Q. Indeed [Q (1.1.3), pp. 36–37](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36) uses unramified algebraic induction of the corrected line with $\nu_4$ unramified quadratic. This gives the same principal and residue characters in multiplicity one. Its center fixes the remaining prime value, also for the altered line. Equivalently the correction in R (17.15)–(17.18) for multiplicity one, wild degree one and unramified degree four is the unramified permutation sign.

## 2. Distinct wild orbits

Use the second variable dualized as in R, replacing the intended ordinary test by its dual throughout. Suppose the orbit on that variable is disjoint from the orbit of $X$. This is automatic at unequal levels, in particular at **every** $y>1$. The split class disjointness is automatic there as well by the matching levels. At level one the only way the orbits can meet is that each test wild constituent is one of the conjugates of the line $\rho|_{P_K}$ itself. The required identification with the split class at level one is justified in §3 below.

On the arithmetic side [R Lemma 18.17, p. 125](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) applies directly. The difference of the two tensors over $K$ uses the virtual tame factor $\tau_K-(h-1)1-\delta$ of dimension zero and trivial determinant, and the other factor has no wild invariants. R (18.20) and induction in dimension zero give equality, including shifts.

On the split side apply the calculation of [R Proposition 18.19, p. 130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=130). The test is a single supercuspidal, so the common-class condition on its blocks is satisfied. The same applies if a later replacement uses $\Pi^\circ$ as the test, as all of its blocks have the same class. Under the identification in Proposition 18.18(i)–(ii) the diagonal field action on the generic product is the product of the $h-1$ ordinary actions and the one altered action. This equals the repeated action by (17.14) on every field element, so the quotient character of 18.18(iii) is trivial. The proof uses the one-copy twist relation only for the displayed alteration, already checked in §1. Its other inputs are the local integral and the initial modules, with the small cut chosen for this finite list, independent of the rank bound in Theorem 18.1. The Euler factors are one and the comparison holds for the full epsilon functions by the disjoint-class conductors, or by the same calculation after unitary shifts. By multiplicativity the problem reduces exactly to $U$ and $U'$ against the test.

For $f=2$ all these reduced comparisons are supplied. Test ranks one and three use R in ranks below four, rank two uses the two-by-two result [Q Theorem 25.2.21](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1415), and rank four uses Q Theorem I.1. The orientation follows by duality and symmetry of ordinary pair factors. This argument settles $1<y\le2$ without any equal-level input. For $f=4$ Q Theorem I.1 immediately gives ranks one and two.

## 3. Common orbit and the lower repeated types

The following use of the **proof** of [R Theorem 21.2, pp. 153–162](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=153) is useful. Fix a full one-copy orbit of wild dimension $d_0$ with the prescribed one-copy map. Use (21.1)–(21.2) at the actual multiplicities. The split identity uses Theorem 16.2 in those multiplicities, and Proposition 21.5 compares the finite factors for exactly those two sizes. The two supplied pair comparisons in Proposition 21.8 are the adjoint and the distinct interior pair, both in degrees $(d_0,d_0)$ over tame fields, as explicitly noted at the end of p. 162. The common twists cancel in the dualized pair. The remaining Mackey calculation and scalar correction in Proposition 21.9 and the proof on pp. 161–162 use the actual labels and prime values. Thus with the one-copy inputs fixed the proof works here with $d_0=1$ or $2$ using only the character and two-by-two inputs. It compares both Euler and epsilon factors, including common-wild pairs. No disjoint replacement is being applied to such pairs.

For clarity, the smaller maps on **repeated** wild orbits of rank at most four use exactly these coordinates. For ranks through three this follows in R's original range. For a repeated orbit of rank four the one-copy rank is at most two. Construct the candidate by (21.1)–(21.2) with that supplied one-copy choice. Against every test of rank one or two a common orbit is covered by the previous paragraph. A disjoint orbit is covered by the same replacement as in §2 using R Corollary 18.16 in the supplied range, reducing to pairs of ranks at most two. The candidate has the prescribed center by Lemma 21.1. Thus it agrees with Q by the rank-four local converse theorem used in Q. This also handles the scalar class, where the common scalar twist is removed as in R. In particular every repeated test just described has the indicated split class.

If the test is full and its split class equals that of $X$, its rank must be a multiple of $f$ by simple-type classification. In rank four with this class the parameter field is the unramified $K$, and the self-twist count is four. Q's unramified description (1.1.3) then shows its arithmetic partner is induced from an unramified degree-four line with precisely the corresponding wild class, repeated when $f=2$. The converse follows by the same construction. In ranks through three use the class assignment in R. This proves both directions of the common-orbit check used in §2 without assuming that matching the last digit alone matches the whole wild representation.

For a common orbit with the large row we have $d_0=1$. The above common-class calculation applies with one-copy rank $f$ and multiplicities $h$ and $m/f$ for test rank $m$. This finishes $f=2$. For $f=4$, a disjoint rank-four test with repeated wild orbit can itself be replaced by the determinant-adjusted product just proved compatible with Q. This reduces the original pair to rank four against ranks at most two and hence also finishes that case.

## 4. The disjoint rank-four versus rank-three step

For $f=4$ and test rank three, a repeated test reduces to lines by the same argument. A full cubic has wild dimension one. After replacing the large entry we need a full unramified degree-four line induction against a disjoint full cubic. Here is the needed specialization of the argument in [Through-seven §§2–3](../supplement/Through-seven.md), since its displayed degree set alone does not contain this pair.

Both ground wild dimensions are one. The characters in R (18.3) are fixed by the centers and residue prescriptions, with no remaining two-power scalar choice. R Proposition 18.4 needs only character pairs on the interior fields. Form the odd common extension of R p. 108. The unramified degree-four stabilizer remains unramified of degree four there, and its restricted parameter still has a regular wild line. For the cubic every upper summand has degree a power of two at most three, hence one or two. The upper quartic is therefore exactly the unramified case of Q (1.1.3), with the correct interior simple character since its correction is unramified. Lemma 18.5 uses these classes. The upper pair comparison on p. 110 is Q Theorem I.1 against ranks one or two, including the supplied centers. R §§18.3–18.5 compare the phases by the local rectangles on those classes. In Proposition 18.15 both first-presentation characters are already trivial by Proposition 18.12 at wild dimension one, so there are no detector descendants. The ground discrepancy of two-power order has trivial odd power, proving equality. This uses no quartic-by-quartic theorem.

## 5. Remaining cases of this argument

The determinant-adjusted product does not lower a **full** orbit. For $f=4$ the argument leaves disjoint full quartic tests at nonbinary level one and at $1<y\le2$ beyond the other cases of S8-outer. In particular the upper pair on R p. 110 can then itself have ranks four and four. Q Theorem I.1 does not supply that comparison. For $f=8$ there is no reduction in the large rank, and this argument makes no further claim. These are limits of this particular use of R and Q.
