# Expanded edition · v1.1.0

[Reading copy](LocalLanglands-Complete.pdf) · [Citation records](References.bib) · [Current results](../binary/README.md) · [Full index](../README.md)

The reading copy contains a new linked guide, the 193-page volume with its original contents and figure atlas, and the three papers on short tests, restriction and Swan nine. PDF pages 195, 207 and 221 start the added works. For the Swan-nine argument turn to PDF pages 280, 282 and 289. The label numbers in the tables refer to the individual papers.

## Which files to use

* The [original collection](../publication) and [its research files](../research/00-Collection.md) preserve v1.0.0. That edition's scope statements and its ZIP files describe those four papers only.
* [Part V](../binary/DIRECT.md) and [Part VI](../binary/EXTENSION.md) explain the transition from selected tests to arbitrary conductor in the specified rank-eight domain. [Part VII](../binary/README.md) is the current account at Swan nine. In particular §15.4 supersedes the six-label obstruction in the earlier [local draft](../binary/LOCAL.md). Sections 16–17 replace its outstanding comparisons by two written product arguments.
* The [binary supplement](../binary/supplement) includes the arithmetic scripts, earlier notes, data and source files. The [original research question](../binary/supplement/README.md) links Paper XI and the external inputs. Treat research notes and interim counts as historical where they differ from the current papers.
* [Earlier normalized-twist versions](../binary/history) preserve the degree-eight, wild-quadratic, Swan-eight, first complete and identification drafts with their TeX sources. The [illustrated edition](../binary/output/pdf/Binary-Local-Factors.pdf) has its own [source](../binary/publication/tex).
* The earlier Swan-nine series includes the [probe draft](../binary/output/pdf/Binary-Local-Factors-Swan-Nine.pdf), [two odd inductions](../binary/output/pdf/Binary-Local-Factors-Two-Odd-Inductions.pdf), [combined global proof](../binary/output/pdf/Binary-Local-Factors-Swan-Nine-Closure.pdf) and [local reduction](../binary/output/pdf/Binary-Local-Factors-Swan-Nine-Local.pdf). Their sources are in [worknine](../binary/supplement/worknine), [workodd](../binary/supplement/workodd) and [worklocal](../binary/supplement/worklocal). These versions overlap and do not supply additional family counts.

## Reproduce the edition

Extract the entire ZIP into a short path. With Python 3.12 run these commands from the repository root. The finite checks use the standard library.

~~~sh
python -B edition/verify.py
python -B binary/publication/verify.py --clean
~~~

The second command requires Lean and Lake 4.34.1. Full builds of the [original projects](../research/00-Collection.md) also use 4.24.0. The [audit](../binary/publication/evidence/axioms.txt) lists dependencies by theorem. Read the mathematical hypotheses in the papers alongside those reports. Independent human peer review remains outstanding.

To compile Part VII, run Tectonic on Towers.tex in [worktower](../binary/supplement/worktower). Its assembly script takes the previous Local.tex as input and incorporates Structure.tex and Products.tex. For a fresh reading copy install PyMuPDF and use a new output path.

~~~sh
python -B edition/assemble.py Reading-copy.pdf
~~~

This checks the text and rendering of every incorporated page, the bookmarks and link destinations. The digest list [SHA256SUMS.txt](SHA256SUMS.txt) uses paths relative to the repository root. Nested inventories cover the original publication, research and binary files.
