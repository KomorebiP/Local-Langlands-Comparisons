# Rank eight at Swan six, the unequal-level comparison

30 December 2026 · Research draft for review

[Argument and exact remaining criterion](S6p-assembly.md) · [98-family table](swan-six-unequal.csv) · [Quartic targets](swan-six-targets.csv) · [Previous stage](START-SIX.md)

I obtain a proposed simultaneous match of the standard factor, all pair conductors, and **all unequal-level pair factors** at rank eight and Swan six over local fields with exactly two residue elements, including $\mathbf Q_2$ and $\mathbf F_2((t))$. The tests are irreducibles through rank four and their Swan conductors are unrestricted. The level of an entry is its Swan conductor divided by its rank. Here it is $6/8=3/4$. Only the four quartic families of Swan three have this same level. Their pair epsilon values remain open.

This covers every test of rank one, two or three and all other rank-four tests, for 98 families up to unramified twists and 504 centered classes. I use the lower-rank correspondences and local methods listed in [Binary-five §1](Binary-five.md), including [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) at rank four and the split integral machinery of [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39). I do not use an existing rank-eight matching to choose the partners. The proof is a research draft, and the complete comparison $C_F(8,6)$ remains outstanding.

## What changed

At the [previous checkpoint](START-SIX.md), the number of unramified self-twists, four ordered pair conductors and $I=W^4$ left 32 groups. The additional comparisons refine those groups as follows.

| Data added to that starting point | Groups |
|---|---:|
| A line of break one | 60 |
| That line and the cubic of Swan two with first value $i$ | 76 |
| Those two and the quadratic of Swan one | 82 |
| All unequal-level tests through rank four | 82 |

The three tests are minimal for attaining this partition. Any two fixed individual irreducible tests of unequal level give at most 76 groups, under the same starting conditions. The calculation includes all possible binary triples for the inverse leading digits in the level-one formula, even if a triple never occurs. Thus the upper bound allows extra probes. The stated three tests actually attain the bound for the full partition.

| Number of unramified self-twists | Families | Singletons | Groups of two | Groups of three |
|---:|---:|---:|---:|---:|
| 1 | 28 | 20 | 4 | 0 |
| 2 | 70 | 52 | 0 | 6 |
| Total | 98 | 72 | 4 | 6 |

One example is the sixteen families with pair Swan 23 against each quartic. Previously these came in eight pairs with the same $I$. The upper line separates the two choices for odd first exponent, and the lower cubic does so for even first exponent. Together they distinguish all sixteen. The 48 families with all four pair Swans equal to 24 are also individually distinguished.

The partition counts families. At fixed actual standard value the two centered lifts of a torsion-one family are still indistinguishable by unequal-level tests. Including all standard values there are 328 groups of centered entries, with 208 singletons, 80 pairs, 24 triples and 16 groups of four.

## Proof map

* [The assembly argument](S6p-assembly.md) specifies the common assignment, code for reading the table, mixed-characteristic choices and remaining criterion.
* [Upper split values](S6p-upper-matrix.md) and [lower split values](S6p-lower-matrix.md) compute the matrix translations, including the changes when passing to a convenient representative.
* [Upper torsion one](S6p-upper-one.md) includes the general upper endpoints for both torsions. [Lower torsion one](S6p-lower-one.md) evaluates the induction and tensor rows. [The auxiliary twist](S6p-residual.md) detects a potentially nontrivial coefficient at degree $-9$ using a line of break nine, allowing the lower part of a level-one test to be removed.
* [Upper torsion two](S6p-upper-two.md) fixes the interior character and calculates the monomial digits. [Lower torsion two](S6p-lower-two.md) determines the simple character after tame cubic restriction by line and quadratic probes. [The tower calculation](S6p-tower.md) supplies explicit digits for the twelve wild towers and transfers the quartic labels using only tests below level one.

## The next calculation

In each group the required comparison is equality of a multiset of **four values taken together**. At torsion one the first odd pair exponent fixes the remaining sign after comparing its square. The other three expressions then have no sign ambiguity. At torsion two the standard value already selects a unique centered lift. See [§3 of the argument](S6p-assembly.md) for the necessity and sufficiency proof. The [392-row file](swan-six-targets.csv) gives one formula per family and test. Raise the indicated quartic root to the stated power, divide by the named quartic root if present, then divide by the standard root to the stated power. These are targets for evaluation on both sides.

A first target is the group of 48 all-24 families. The leading digits differ from those of the four test families. There is no fall in conductor and all four roots are independent of the choice of centered large lift. This simplifies the comparison. Even the singleton groups still require checking the values. A complete result here would extend the [proposed comparison through Swan five](START-FIVE.md) by one layer. Unrestricted ranks, conductors and extension fields in [Ueda R, Theorem B](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=7) require further arguments.

## Reproduction and limits

From the extracted directory use Python 3.12 and its standard library.

~~~text
python -B s6p_checks.py
python -B s6p_checks.py --csv
python -B s6_checks.py
~~~

The first verifies both new tables, the second writes them, and the third checks the previous stage. The [driver](s6p_checks.py), contract (earlier working file), manifest (earlier working file) and [output](s6p-audit/stdout.txt) record the finite work. It includes 264 upper cubic cases, 40 lower octic cubic values, 32 lower octic quadratic calculations and [36 tower and line combinations](S6p_towers.py). It also checks the ten binary models, the four-element character orbits, their standard values and the exponents of the remaining targets.

I used separate AI derivations and review passes. I corrected the distinction between the square of the unit value at $c$ and the displacement sign in [the lower matrix calculation §5](S6p-lower-matrix.md). This affects an intermediate formula at nonbinary $c$. The final partition was checked using the corrected values. The finite scripts test algebra under the formulas in the notes. They do not establish the representation theory or replace outside review. The principal review points are the two split integral comparisons, the residual twist calculation, the passage of quartic characters through a tame cubic, and the treatment of the mixed-characteristic labels.

The prior archive Local-Langlands-Swan-Six-Standard.zip has SHA-256 digest 00e09bd4122593a24235cd97602a5d3d76f3d9b730c1a6b4a2cc98d9d07ccb27. The new archive retains its 143 members byte for byte. SWAN6P-SHA256SUMS.txt records the digest of every other member of the new archive.
