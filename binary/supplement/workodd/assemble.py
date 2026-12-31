"""Compose the integrated AMS manuscript from the two archival editions."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
old = here.parent / 'worknine'

def read(p):
    return p.read_text(encoding='utf-8')

def replace(text, src, dst):
    if text.count(src) != 1:
        raise ValueError('Expected exactly one occurrence of ' + repr(src))
    return text.replace(src,dst)

nine, body, end, refs = (read(old / f'{name}.tex') for name in ('Nine','Proofs','Conclusion','References'))
odd = read(here / 'Odd.tex')

nine = replace(nine, r'\newtheorem{theorem}{Theorem}[section]',r'''\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\DeclareMathOperator{\Ind}{Ind}
\newcommand{\Q}{\mathbf Q}
\newcommand{\eps}{\varepsilon}
\newcommand{\one}{\mathbf 1}''')
nine = nine.replace('Four probes at Swan nine in binary rank eight','Four probes and two odd inductions at Swan nine in binary rank eight')
nine = nine[:nine.index('For the full pair comparison')] + r'''We prove the comparison with every irreducible test of rank through four. The quartic test of Swan five contributes a fourth root of unity. In equal characteristic and at absolute ramification index at least two we compare the factors directly. Over $\mathbf Q_2$ we reduce the direct calculation to signs and settle them using Henniart's global comparison of induced characters. Two odd unramified inductions recover the factors from their $25$th and $49$th powers.
''' + nine[nine.index(r'\end{abstract}'):]
nine = nine[:nine.index('We seek a proof')] + r'''We construct $\Pi_X$ locally. The proof over $\mathbf Q_2$ uses a global theorem from Henniart's proof without assuming the completed rank-eight correspondence.

\begin{theorem}\label{main}
There is a bijection $X\mapsto\Pi_X$ between the two rank-eight, Swan-nine sets. It preserves determinants as central characters, commutes with unramified twisting and satisfies the comparison at every conductor through test rank four. One standard root and four further phases of ranks $1,2,3,3$ determine a centered entry.
\end{theorem}

''' + nine[nine.index('The depth restriction'):]
nine = replace(nine, 'We call the five parts below', 'We call the next five sections')
nine = replace(nine, 'remaining high tests over this field.', r'''higher tests over this field up to sign. After assembling the direct comparison, we use the global inputs of \cite{H,Ca} in Section~\ref{sec:global}. Lemma~\ref{lem:extract} isolates a common constituent and Section~\ref{sec:identify} identifies it with the local construction.''')
nine = nine[:nine.index(r'\input{Proofs}')]
body = body.replace('Counting the unresolved twist orbits','Counting the remaining twist orbits')
body = body.replace('This bound measures the unproved arithmetic identities in this approach. It gives no evidence that any of the signs are negative.',r'This upper bound is for the direct argument alone. The global comparison below treats all these identities at once.')
end = replace(end, r'\section{Assembly and verification}',r'\section{Assembly of the direct comparison}')
end = replace(end,r'\begin{proof}[Proof of Theorem~\ref{main}]',r'\subsection{Construction and direct comparison}')
end = replace(end,'we obtain the asserted square equality.',r'we obtain equality of the squares over $\mathbf Q_2$.')
end = end[:end.index(r'\end{proof}')] + r'''
This proves Theorem~\ref{main} except for the remaining signs over $\mathbf Q_2$. From now on let $F=\mathbf Q_2$ and $t=2$. We give a second argument over this field that does not require the preliminary square identity.
''' + end[end.index(r'\begin{table}'):]
end = end[:end.index('The companion now has')] + r'''The Fourier, restriction, compact induction and integral arguments are outside the Lean verification.
'''
end = end.replace(
    'We give a second argument over this field that does not require the preliminary square identity.',
    'We first refine the direct argument in a quartic case. The subsequent global proof works independently of both that refinement and the square identity.')
end += read(here / 'Translations.tex') + '\n'
extra = odd[odd.index(r'\subsection{Scope of the input}'):odd.index(r'\begin{thebibliography}')]
extra = extra.replace(r'\cite{N}, ', '').replace(r'\cite{Hn}',r'\cite{Hen}').replace(r']{Hn}',r']{Hen}')
extra = extra.replace(r'\section{Two unramified inductions}',r'\section{Two unramified inductions}\label{sec:two}')
extra = extra.replace('Section~3,',r'Section~\ref{sec:two},')
extra = extra.replace(r'\eqref{eq:target}',r'the claimed gamma identity')
extra = extra.replace(r'\begin{proof}[Proof of Theorem~\ref{main}]',r'\begin{proof}[Completion of the proof of Theorem~\ref{main} over $\Q_2$]')
extra = r'\renewcommand{\theequation}{O\arabic{equation}}' + '\n' + extra
bib = odd[odd.index(r'\bibitem{Ca}'):odd.index(r'\bibitem{Hn}')]+odd[odd.index(r'\bibitem{H}'):odd.index(r'\bibitem{JL}')]
refs = replace(refs,r'\bibitem{CI}', bib+r'\bibitem{CI}')
paper = '\n'.join([nine,body,end,extra,refs,r'\end{document}',''])
for bad in (r'\cite{N}',r'{eq:target}',r'{Hn}',r'\input{'):
    if bad in paper:
        raise ValueError(bad)
target = here / 'Complete.tex'
if '--check' in sys.argv:
    if target.read_bytes() != paper.encode():
        raise ValueError('Integrated source changed')
    print("PASS integrated AMS source matches both manuscripts.")
else:
    target.write_bytes(paper.encode())
