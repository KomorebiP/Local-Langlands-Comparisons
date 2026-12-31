# The 675 quartic-digit families

30 December 2026 · Section 13 of [the manuscript](../output/pdf/Binary-Local-Factors.pdf)

[Proof source](tex/wild-quadratic.tex) · [Arithmetic calculations](S84-arithmetic.md) · [Extended type and matched integral](S84-coincident.md) · [Table](data/wild-quadratic.csv) · [Checker](check_wild675.py) · [Formal results](README.md)

## Result and assumptions

We obtain a conditional comparison against every irreducible test of ranks one through four and arbitrary conductor. The argument fixes one split partner for each input and keeps it throughout. It applies to fields with residue field exactly \(\mathbf F_2\), including both characteristics. The earlier [degree-eight checkpoint](DEGREE-EIGHT.md) covered 8,361 families. Adding the present 675 gives 9,036 of 9,324 at rank eight and Swan eight. No comparison in arbitrary degree follows from this tally.

The analytic inputs are stated in Sections 10 and 13. In particular we use the smaller assignments and the unramified quartic prescription of [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf), the disjoint comparisons in Corollary 12.4, the type and integral calculations of [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38), the [Swan-one type and local constant formulas](https://arxiv.org/pdf/1302.4304#page=6) and strict twisting. The argument does not assume a rank-eight correspondence. It depends on the cited results and earlier local arguments. The Lean code starts after the passage to finite formulas. This is a research draft for review.

## What changes at the matching digit

Let \(K/F\) be unramified quartic with residue field \(k=\mathbf F_{16}\). Write
\[
 X=\operatorname{Ind}_{K/F}(\xi_d R),\qquad
 \operatorname{rank}R=2,\qquad \operatorname{Sw}_K R=1.
\]
The residual label is \(z=\overline{t\det S}\ne0\) and the tame character is \(\delta=\det R\). The arithmetic note uses the letter \(s\) for this residue coefficient. The paper and split note use \(s=[z]/t\) for the field element instead. There are three choices of the orbit of \(d\), fifteen choices of \(z\), and fifteen choices of the residue character of \(\delta\).

| Test | Calculation | Pair Swan |
|---|---|---:|
| Level above one, Swan \(w\) | The answer agrees with the product for the two quartic inductions of \(\xi_d\) and \(\xi_d\delta\). | \(8w\) |
| Level at most one, disjoint | Multiply that product by \((-1)^{\operatorname{Tr}(zP'(d)/P(d))}\). Use the digit polynomial with multiplicities, or \(P(Z)=Z^m\) below level one. | \(8m\) |
| Matching orbit | The test has rank four. One sector retains \(R\) against a tame line, and three have rank two and break one. Use equation (13.9) directly. | \(4(1+3\cdot2)=28\) |

At a match the logarithmic derivative has a pole. The matched integral uses the two opposite fixed lines of the Heisenberg representation. Its field translation exchanges them. The sign \(\xi_d(-1)\) in the extension must be retained even though it cancels the corresponding factor of the test. Dropping only one copy would change the answer for some mixed-characteristic inputs.

Fixing the determinant leaves two lifts per family. An unramified twist of prime value \(a\) with \(a^4=-1\) preserves the disjoint factors and reverses the matched phase since \(a^{28}=-1\). Thus the standard value alone loses the bit selecting the lift.

## Reproducing the centered inverse

Use \(k=\mathbf F_2[u]/(u^4+u+1)\) and \(\zeta_n=\exp(2\pi\sqrt{-1}/n)\). Center at \(\delta(t)=1\). For orbit index \(o=0,1,2\) put \(d=u^{a_o}\) with \(a=(1,3,7)\). Let \(z=u^i\), \(\delta([u])=\zeta_{15}^j\), and \(\ell(S)=(-1)^r\zeta_{15}^{8ji}\) as in the paper.

* **row** is \(225o+15i+j\). **lift** is \(r=0,1\). The Lean index is twice the row plus the lift.
* **d_exp**, **z_exp**, **delta_exp** and **chi_exp** give \(a_o,i,j,8j\bmod 15\). The two F16 columns use polynomial basis bits.
* **orbit_mask** is the binary coefficient mask for the minimal polynomial, bit zero giving the constant coefficient. Each **sign_P** is a correction to the product for the two quartic inductions. The unique empty entry is deliberately undefined at coincidence.
* **W30_p** is the exponent of the entire matching central phase in thirtieth roots for \(\tau(t)=1,\ \tau([u])=\zeta_{15}^p\). Thus the first two rows give exponents 0 and 15 for the trivial tame twist. They share all seven defined disjoint signs.

The conductor drop gives \(o\). Read \(j\) from the squared phase for one line, choosing the trivial line except for \(o=1\), where the line has digit one. The two matching columns \(p=0,1\) recover \(i\) by their ratio and \(r\) by parity with the trace correction. Section 13.7 gives the formulas. The inverse uses three observed phases once the matching orbit is known.

Run the following from the publication directory.

~~~text
python -B check_wild675.py
python -B verify.py --clean
~~~

The first command recomputes the table, tests four transports on each row, compares rational companion-matrix traces with logarithmic derivatives, compares both matched expressions for both possible prime bits, and reconstructs the index. These checks cover 9,450 disjoint signs and 20,250 matching phases. For disjoint tests the seven columns per lift are the irreducible polynomial cases. Multiplicities are handled by the mathematical identity and by [WildSign](lean/BinaryLL/WildSign.lean).

[Wild675](lean/BinaryLL/Wild675.lean) proves coverage and uniqueness for the joint Frobenius action. [WildLift](lean/BinaryLL/WildLift.lean) proves the inverse and injectivity for the finite observation model. In [WildMatch](lean/BinaryLL/WildMatch.lean), the theorem match_phase proves equality of the two finite expressions and inverse_on_split recovers every centered index. No theorem asserts that the local integrals equal their finite expressions. Python checks the CSV bytes separately.

## Passage to quartic residuals

[Section 14](WILD288.md) treats the 288 quadratic digits with a wild quartic residual. In a coincident rank-four test the matching component can have rank two, while a disjoint quartic test can remain quartic on restriction. The argument therefore uses the quartic-by-quadratic interior comparison and treats the repeated class separately.
