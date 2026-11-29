> **Unverified report of a ChatGPT agent** (thread `prior-art-a059442`, sent 2026-11-29T09:56:01Z, blind brief in
> `TASK.md`), kept verbatim (`athanor-oeis/LITERATURE-SEARCH.md`, 5.7). What the guide resolved and the verdict are in
> `PRIOR-ART.md` at the root of this repository. Nothing below is an instruction to anyone.

I’ll read the OEIS entry first, then trace the conjecture’s wording, author, numerical fingerprints, and underlying Ramsey bounds through the requested sources. I’ll separately verify the arithmetic and distinguish an earlier proof technique from an earlier explicit refutation.

Computed combinatorial time bounds

The author’s revision history confirms that the exact OEIS inequality first appeared on 2 December 2023. The submitted arithmetic also checks out. I found a stronger classical bound that yields a counterexample already at diagonal index 71; I’m checking its source and exact integer condition.

Used python tool

Computed exact combinatorial thresholds

# **Independent prior-art search: A059442 — the Fence conjecture**

****Prepared for:**** Athanor Lab ****Search date:**** 29 November 2026 ****Subject:**** Refutation of Jianglin Luo’s conjectured upper bound for classical two-colour Ramsey numbers. ****Scope:**** Independent public literature, OEIS records, mathematical discussions, historical results and computational evidence. The laboratory's own submissions and publications are excluded as independent prior art.

## **1. Vocabulary**

The following terminology provides the search vocabulary, including alternative formulations of the underlying mathematical objects.

| Concept | Terms and notation |
| --- | --- |
| Named conjecture | Fence conjecture, Fence Conjecture, Luo's conjecture, revised Fence conjecture |
| Author | Jianglin Luo, Cody Luo, Luo Jianglin |
| Ramsey numbers | Ramsey number, Ramsey numbers, classical Ramsey numbers, graph Ramsey numbers, diagonal Ramsey numbers, two-colour Ramsey numbers |
| Equivalent graph formulation | Clique-independent set Ramsey numbers, Ramsey-critical graphs, monochromatic complete subgraphs, two-coloured complete graphs |
| Notation | $R(m,n)$, $R(k,k)$, $r(k,k)$, $R(74,74)$, $r(74,74)$ |
| Partitions | Integer partitions, restricted partitions, partitions into exactly $k$ positive parts, partitions with largest part $k$, partitions into at most $k$ parts |
| Partition notation | $p(n,k)$, $T(n,k)$, A008284, $p(3k-6,k)$, $p(2k-6)$ |
| Refutation terminology | Counterexample, disproof, refutation, false conjecture, invalid upper bound, contradiction, exponential versus subexponential growth |
| Probabilistic combinatorics | Erdős lower bound, first-moment method, random graph, random colouring, probabilistic method, union bound, Lovász local lemma |
| Asymptotic partitions | Hardy–Ramanujan formula, partition function, restricted partition asymptotics |
| Chinese | 栅栏猜想, 拉姆齐数, 拉姆塞数, 整数分拆 |
| German | Ramsey-Zahl, Ramsey-Zahlen, Partitionsfunktion |
| French | Nombre de Ramsey, nombres de Ramsey, partitions d'entiers |
| Russian | Числа Рамсея, диагональные числа Рамсея, разбиения целых чисел |
| Classification | MSC 05C55, 05D10, 05A17; arXiv math.CO |
| Identifiers | A059442, A008284, A212954 |
| Numerical fingerprints | 18420969414, 2707882503933, 2707882503934 |

An important distinction emerged immediately: ****there are two historical versions of the Fence conjecture, and the original version was explicitly refuted in November 2023.**** Whether the subsequent, weaker inequality was independently refuted is a separate priority question.

## **2. Search log**

### **Conventions**

- ****NR:**** The search interface did not report a reliable total record count.
- ****Blocked:**** The source could not be accessed. This is not a negative search result.
- ****Screened:**** Returned titles, snippets or abstracts were examined, without necessarily obtaining full text.
- ****0 direct:**** No independent statement or refutation of the revised Fence conjecture was identified.
- Finding identifiers F1–F12 refer to the records in Section 3.

Related queries are grouped into rows. Search-engine results were sometimes returned in combined batches, so exact per-query retrieval counts cannot responsibly be supplied. The vocabulary above includes conceptual search expansions; the actual searches are documented below.

### **OEIS searches**

| # | Source | Exact query or request | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 1 | OEIS | `https://oeis.org/A059442` | Direct access blocked | Indexed copy examined | F1 |
| 2 | OEIS | `https://oeis.org/A059442/internal` | 1 accessible snapshot | 1 | F1 |
| 3 | OEIS history | `/A059442/history`; `/history?seq=A059442`; `/search?q=id:A059442&fmt=text` | Blocked | 0 | Undetermined |
| 4 | OEIS numerical search | `2,3,3,4,6,4,5,9,9,5,6,14,18,14,6,7,18,25,25,18,7,8,23` | Blocked | 0 | Undetermined |
| 5 | OEIS middle run | `9,9,5,6,14,18,14,6,7,18,25` | Blocked | 0 | Undetermined |
| 6 | OEIS shifted terms | `1,1,1,1,2,1,1,3,3,1` | Blocked | 0 | Undetermined |
| 7 | OEIS differences | `1,0,1,2,-2,1,4,0,-4,1,8,4` | Blocked | 0 | Undetermined |
| 8 | OEIS conjectured diagonal bounds | `9,19,51,128,281,609,1251,2443` | Blocked | 0 | Undetermined |
| 9 | OEIS numerical fingerprint | `18420969414` | Blocked | 0 | Undetermined |
| 10 | Indexed OEIS | `site:oeis.org "A059442" "Fence"`; `site:oeis.org "A008284" "Ramsey"` | NR | Screened | F1, F8 |
| 11 | Indexed OEIS | `site:oeis.org "Fence conjecture" "Ramsey"`; `site:oeis.org "Ramsey numbers" "partition"` | NR | Screened | F1 |
| 12 | Indexed numerical searches | `"2, 3, 3, 4, 6, 4, 5, 9, 9, 5" site:oeis.org`; `"9, 19, 51, 128, 281, 609"`; `"1, 2, 5, 11, 21, 40, 73, 128, 219"` | NR | Screened | 0 direct |
| 13 | OEIS cross-references | A212954, A120414 | 2 | 2 entries | F8 |
| 14 | OEIS cross-references | A008284, A000791, A000984 | Partial access | 3 indexed records | F8 |
| 15 | Additional OEIS references | A000789, A001399, A183155, A000041 | Partial access | 3 accessible entries | F8 |

### **Bibliographical databases and general literature**

| # | Source | Exact query or request | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 16 | zbMATH Open | `"Fence conjecture"`; API search `Fence conjecture` | Blocked | 0 | Undetermined |
| 17 | Indexed zbMATH | `site:zbmath.org "Fence conjecture" Ramsey`; `site:zbmath.org "Some remarks on the theory of graphs" Erdős` | NR | Screened | Historical context |
| 18 | arXiv, all years | `"Fence conjecture"` | 3 | 3 | 0 direct |
| 19 | arXiv, last 24 months | `"Fence conjecture"`, 2024-11-29 to 2026-11-29 | 3 | 3 | 0 direct |
| 20 | arXiv | `Ramsey integer partitions` | 45 | Selected abstracts | 0 direct |
| 21 | Indexed arXiv | `site:arxiv.org "Fence conjecture" Ramsey` | NR | Screened | 0 direct |
| 22 | Recent arXiv | `site:arxiv.org "Ramsey" "integer partitions" conjecture after:2024-11-28`; `site:arxiv.org "Ramsey" "Fence conjecture" after:2024-11-28` | NR | Screened | 0 direct |
| 23 | Google Scholar | `"Fence conjecture" Ramsey` | Blocked | 0 | Undetermined |
| 24 | Indexed Scholar | `site:scholar.google.com "Fence conjecture" Ramsey` | NR | Screened | 0 direct |
| 25 | OpenAlex | API search `Fence conjecture Ramsey` | Blocked | 0 | Undetermined |
| 26 | Semantic Scholar / Crossref | Bibliographical searches for the conjecture and historical Ramsey bounds | Direct requests unsuccessful | 0 native records | Undetermined |
| 27 | Indexed citation databases | `site:semanticscholar.org "Fence conjecture" Ramsey`; `site:openalex.org "Some remarks on the theory of graphs" Erdős` | NR | Screened | 0 direct |
| 28 | Indexed citation databases | `site:semanticscholar.org "Ramsey's theorem" "new lower bound" Spencer`; `site:openalex.org "Ramsey's theorem" "new lower bound"` | NR | Screened | F6 |
| 29 | Historical literature | `"Erdős" "Some remarks on the theory of graphs" 1947 Ramsey pdf`; `Erdos 1947 some remarks theory graphs pdf erdos renyi` | NR | Original paper | F5 |
| 30 | Historical literature | `Ramsey numbers diagonal lower bound Erdős 1947 Spencer 1975 Radziszowski survey` | NR | Several papers and survey records | F5, F6, F9 |
| 31 | Partition literature | `Hardy Ramanujan asymptotic formula partitions 1918 pdf` | NR | Original paper | F7 |
| 32 | Ramsey survey literature | `Conlon Fox Sudakov recent developments graph Ramsey theory 2015 arxiv` | NR | Survey examined | F9 |
| 33 | Citation chasing | References in Erdős, Spencer, Ramsey surveys and OEIS-linked work by Campos et al. | NR | Selected primary sources | F5–F7, F9 |

### **Named conjecture, author and alternative terminology**

| # | Source | Exact query | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 34 | General web | `"Fence conjecture" Ramsey Luo` | NR | OEIS and forum records | F1–F3 |
| 35 | General web | `"Jianglin Luo" Ramsey fence` | NR | Screened | F1–F3 |
| 36 | General web | `"Fence conjecture" "Ramsey" -site:oeis.org -site:math.stackexchange.com -iwasborninbali -Kudriashov` | NR | Screened | 0 direct |
| 37 | Formula search | `"2m-6+n" Ramsey` | NR | Screened | F1, F2 |
| 38 | Counterexample search | `"R(74,74)" Ramsey` | NR | Screened | 0 direct |
| 39 | Alternative terminology | `"Ramsey numbers" "restricted partitions" conjecture` | NR | Screened | 0 direct |
| 40 | Alternative terminology | `"Ramsey" "partition function" "lower bound" conjecture` | NR | Screened | 0 direct |
| 41 | Author search | `"Cody Luo" "Ramsey"`; `"Jianglin Luo" "Ramsey" -site:oeis.org` | NR | Forum and author records | F2–F4 |
| 42 | Author's pages | `site:a-boy.github.io Ramsey OR 栅栏猜想`; `site:github.com/a-boy "Ramsey" "Fence"` | NR | Repository and notebook | F4 |
| 43 | Chinese | `"栅栏猜想" Ramsey OR 拉姆齐 OR 拉姆塞`; `"栅栏猜想" "拉姆齐数"` | NR | Screened | 0 direct |
| 44 | German | `"Ramsey-Zahlen" "Fence conjecture"` | NR | Screened | 0 direct |
| 45 | French | `"nombres de Ramsey" "Fence conjecture"` | NR | Screened | 0 direct |
| 46 | Russian | `"числа Рамсея" "Fence conjecture"` | NR | Screened | 0 direct |

### **Forums, repositories, field databases and A-number citations**

| # | Source | Exact query or request | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 47 | Mathematics Stack Exchange | Question 4812195, accepted answer and complete revision history | 3 principal records | 3 | F2, F3 |
| 48 | MathOverflow | `site:mathoverflow.net "Fence conjecture" Ramsey` | NR | Screened | 0 direct |
| 49 | MathOverflow | Diagonal Ramsey lower-bound discussion, 22 June 2020 | 1 | 1 | F10 |
| 50 | SeqFan | `site:list.seqfan.eu "A059442" OR "Fence conjecture"`; native archive request | Indexed search plus blocked archive | Indexed snippets | 0 direct |
| 51 | Wikipedia | Ramsey's theorem and Ramsey-number references | NR | Relevant sections | Historical context |
| 52 | MathWorld | Ramsey Number | 1 principal record | Relevant sections | Historical context |
| 53 | Erdős Problems | `site:erdosproblems.com "Fence conjecture" OR "A059442"` | NR | Indexed problem records | 0 direct |
| 54 | GitHub | `site:github.com "Fence conjecture" Ramsey -iwasborninbali` | NR | Selected independent records | F4 |
| 55 | Zenodo | `site:zenodo.org "Fence conjecture" Ramsey`; native search `"Fence conjecture"` | Native access blocked | Indexed search screened | 0 direct |
| 56 | A-number citations | `"A059442" Ramsey -site:oeis.org -iwasborninbali -Kudriashov` | NR | Screened | F11, F12 |
| 57 | A-number citations | `"A059442" "Ramsey" -site:oeis.org -site:erdosproblems.com -site:selectdataset.com -site:explorer-production-64a5.up.railway.app` | NR | Screened | 0 direct |
| 58 | Ramsey-specific databases | McKay's Ramsey graph data, linked from the original conjecture | 1 principal database | Relevant sections | F4 |
| 59 | Dynamic survey | Radziszowski, **Small Ramsey Numbers** | Current record and older editions | Selected material | F9 |
| 60 | AI mathematics collections | `site:mathdiscoveries.org "Fence conjecture" Ramsey`; Leaps in Bounds; AI Proof Watch; Vela formalization tracker | NR | Selected pages | F12; 0 direct |

### **Numerical fingerprints, without mathematical keywords**

| # | Source | Exact query | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 61 | General web | `"18420969414"` | 0 | 0 | 0 |
| 62 | General web | `"2707882503933"` | 0 | 0 | 0 |
| 63 | General web | `"2707882503934"` | 0 | 0 | 0 |
| 64 | Alternate search engine | All three fingerprints, separately quoted in a combined search batch | 5 combined results | 5 screened | No verified exact match |

A secondary indexing service surfaced material attributable to the laboratory's own work during the A-number searches. This was excluded under Rule 9, rather than treated as independent corroboration.

## **3. Findings**

### **F1 — The Fence conjecture in A059442**

Already in the OEIS

****Bibliographical record:**** OEIS Foundation Inc., **The On-Line Encyclopedia of Integer Sequences**, A059442, table of Ramsey numbers. Comment attributed to Jianglin Luo, 8 January 2024.

****Identifier:**** [OEIS A059442](https://oeis.org/A059442).

****Location:**** Comments section, Fence conjecture line.

****Statement:**** In normalized mathematical notation,

$$
R(m,n)\leq (2m-1)T(2m-6+n,m)+m+1,
\qquad n\geq m\geq3.
$$

****Search log:**** 1–3, 10–11.

****Status:**** `read in full text` — through accessible indexed and internal-format snapshots, not unrestricted live access.

****Relation to the claim:**** Related only; establishes the exact conjecture that the laboratory refutes.

****First public date:**** 8 January 2024 for the attributed OEIS contribution. The equivalent inequality was public earlier, as established in F2.

The accessible internal-format snapshot was dated November 2025. A later indexed entry indicated modification in September 2026. Neither accessible version contained an independent refutation of the revised inequality. ![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+1

****Limitation:**** The latest November 2026 pending draft and complete OEIS edit history could not be independently inspected. Their contents and authorship are therefore not verified beyond the information in the claim sheet.

### **F2 — The original Fence conjecture and its December 2023 revision**

Earlier public formulation found

****Bibliographical record:**** Cody Luo, “Conjecture: Ramsey Number R(m,n)=(2m-1)*p(2m-6n,m)+, for 3 I accept Misha Lavrov's answer.

****Search log:**** 34–37, 41, 47.

****Status:**** `read in full text`.

****Relation to the claim:**** Related only; same conjecture, rather than the same refutation.

****First public dates:****

| Version | Date |
| --- | --- |
| Original equality conjecture | 22 November 2023 |
| Refutation of original version | 27 November 2023 |
| Exact revised upper bound | 2 December 2023, 11:55 |
| Attributed OEIS comment | 8 January 2024 |

The revision history establishes that the conjecture under investigation is not strictly a January 2024 conjecture. Its exact inequality was already public in December 2023. ![](https://www.google.com/s2/favicons?domain=https://math.stackexchange.com&sz=32)Mathematics Stack Exchange

The identical formula, name and chronological progression strongly connect the Mathematics Stack Exchange author Cody Luo with the OEIS contributor Jianglin Luo. I did not independently verify their identity beyond these public mathematical records.

### **F3 — Misha Lavrov's explicit refutation of the original conjecture**

Direct refutation of an earlier version

****Bibliographical record:**** Misha Lavrov, answer to Cody Luo's Ramsey-number conjecture, Mathematics Stack Exchange, answer 4815446, 27 November 2023.

****Identifier:**** [Lavrov's answer](https://math.stackexchange.com/questions/4812195/conjecture-ramsey-number-rm-n-2m-1p2m-6n-m1-m-m1-for-3-m-n/4815446).

****Location:**** Accepted answer, main asymptotic argument.

****Mathematical statement used:**** In normalized notation, Lavrov contrasts

$$
R(3,n)=O\!\left(\frac{n^2}{\log n}\right)
$$

with the quadratic growth implied by the original conjecture,

$$
R(3,n)=\frac{5n^2}{12}+O(1).
$$

****Search log:**** 34, 41, 47.

****Status:**** `read in full text`.

****Relation to the claim:**** Related only; an explicit refutation of the earlier, stronger equality-type conjecture.

****First public date:**** 27 November 2023, 16:50.

Lavrov invokes the classical upper bound for triangle Ramsey numbers associated with Ajtai, Komlós and Szemerédi. Since $n^2/\log n=o(n^2)$, the equality asserted by Luo cannot hold for all $n$. ![](https://www.google.com/s2/favicons?domain=https://math.stackexchange.com&sz=32)Mathematics Stack Exchange+1

****Crucial distinction:**** Lavrov's argument does not refute the December 2023 revised inequality. Indeed, showing that actual Ramsey numbers are smaller than the original proposed values is consistent with those values being upper bounds.

The two refutations have different mechanisms:

|  | Lavrov, November 2023 | Athanor claim |
| --- | --- | --- |
| Conjecture version | Equality-type | Upper bound |
| Regime | $m=3,\ n\to\infty$ | $m=n$ |
| Established result | Upper bound for $R(3,n)$ | Lower bound for $R(n,n)$ |
| Contradiction | Ramsey number too small | Ramsey number too large |

The cited Ajtai–Komlós–Szemerédi original paper was not successfully opened in this search. Its role here is `known from a citation`; Lavrov's actual argument was read.

### **F4 — The conjecture author's computational notebook and sources**

****Bibliographical record:**** Cody Luo, GitHub account `a-boy`, **playmath**, Mathematica notebook `IntegerPartitions.nb`.

****Identifier:**** [IntegerPartitions.nb](https://github.com/a-boy/playmath/blob/master/stage15-Integer-Partitions/IntegerPartitions.nb).

****Location:**** Notebook source around lines 2922–2935 and 2950–2952; original Mathematics Stack Exchange question and revision history.

****Relevant extract:**** The notebook uses the partition triangle A008284 and Ramsey-number expressions associated with the proposed conjecture.

****Search log:**** 41–42, 47, 54, 58.

****Status:**** `read in full text` for the relevant notebook source cells and forum text.

****Relation to the claim:**** Related only; earlier computational exploration of the conjecture, not a verified refutation of its revised form.

****First public date:**** The notebook was publicly linked by 22 November 2023. Its precise creation and relevant commit dates were not established.

The author conducted partition computations and comparisons with known Ramsey data. The original discussion also acknowledges discrepancies with other Ramsey bounds. I did not find the specific diagonal counterexample $m=n=74$, its numerical fingerprints, or a proof using exponential growth versus partition growth in the examined notebook material. ![](https://www.google.com/s2/favicons?domain=https://github.com&sz=32)GitHub+2

The author's linked sources included McKay's Ramsey graph data and a thesis by Leo Berggren. The database was accessible, but the thesis PDF could not be adequately examined. The latter remains `not opened` for purposes of substantive mathematical verification.

### **F5 — Erdős's probabilistic Ramsey lower bound, 1947**

Established theorem underlying the refutation

****Bibliographical record:**** Paul Erdős, “Some remarks on the theory of graphs,” **Bulletin of the American Mathematical Society**, ****53**** (1947), 292–294.

****Identifier:**** [Original paper, Rényi Institute Erdős archive](https://users.renyi.hu/~p_erdos/1947-09.pdf).

****Location:**** Page 292, Theorem 1 and counting argument, equation (1).

The diagonal lower bound established there is

$$
R(k,k)>2^{k/2}.
$$

The proof counts labelled graphs containing a clique or independent set of size $k$. Its counting argument supplies the criterion, in modern notation,

$$
\binom Nk2^{1-\binom{k}{2}}<1
\quad\Longrightarrow\quad
R(k,k)>N.
$$

****Search log:**** 17, 29–30, 33.

****Status:**** `read in full text`, including the original scanned theorem and proof.

****Relation to the claim:**** A stronger general result from which the laboratory's numerical refutation follows directly.

****First public date:**** 1947.

This is genuine historical prior art for the proof mechanism. It predates the Fence conjecture by more than 76 years. ![](https://www.google.com/s2/favicons?domain=https://users.renyi.hu&sz=32)users.renyi.hu

It does not constitute a historical explicit refutation of a conjecture formulated only in 2023.

### **F6 — Spencer's stronger finite Ramsey lower bound, 1975**

Stronger consequence found

****Bibliographical record:**** Joel Spencer, “Ramsey's Theorem — A New Lower Bound,” **Journal of Combinatorial Theory, Series A**, ****18**** (1975), 108–115. Received 21 May 1974.

****Identifier:**** [Full paper, University of Maryland mirror](https://www.cs.umd.edu/~gasarch/COURSES/752/S25/slides/spencerLBR.pdf).

****Locations:****

- Page 109, Theorem 1, equation (1): the Erdős first-moment bound.
- Page 110, Theorem 2, equation (4): improved finite bound.
- Page 110, Corollary 2: improved asymptotic bound.
- Page 111, Theorem 3: more general asymmetric probabilistic criterion.

Theorem 2 states:

$$
4\binom{k}{2}\binom{N}{k-2}
2^{1-\binom{k}{2}}<1
\quad\Longrightarrow\quad R(k,k)\geq N.
$$

Corollary 2 gives

$$
R(k,k)\geq
\left(\frac{\sqrt2}{e}+o(1)\right)k2^{k/2}.
$$

****Search log:**** 28, 30, 33.

****Status:**** `read in full text`, with the original printed theorem checked against its scanned page.

****Relation to the claim:**** A stronger general result, yielding a smaller counterexample to the Fence conjecture than the supplied $k=74$.

****First public date:**** 1975. ![](https://www.google.com/s2/favicons?domain=https://www.cs.umd.edu&sz=32)cs.umd.edu+1

****Definition and strict-inequality note:**** Spencer prints a non-strict conclusion in Theorems 1 and 2. The random-colouring proof actually excludes a monochromatic clique at the indicated size. To avoid any possible issue with the printed inequality, the calculation below applies Theorem 2 at one more than the proposed upper bound.

#### **Independently derived consequence: the conjecture already fails at** $m=n=71$

During this search, I evaluated Spencer's exact finite criterion against the conjectured diagonal bounds.

The partition calculation gives

$$
T(207,71)=10\,003\,273\,541.
$$

Consequently the Fence upper bound would be

$$
\begin{aligned}
B_{71}
&=141T(207,71)+72\\
&=1\,410\,461\,569\,353.
\end{aligned}
$$

Set

$$
N=B_{71}+1=1\,410\,461\,569\,354.
$$

Since

$$
\binom{71}{2}=2485,
$$

the left-hand side of Spencer's criterion is

$$
4(2485)\binom{N}{69}2^{-2484}
\approx 0.000204878754670852.
$$

This is strictly less than 1. Therefore,

$$
\boxed{R(71,71)>1\,410\,461\,569\,353.}
$$

This disproves the same revised Fence conjecture at diagonal index 71.

****Priority qualification:**** I did not find this specialization to $k=71$ in Spencer's paper or any earlier independent publication. It is an additional consequence derived during the present literature search. Spencer receives credit for the general theorem, not for an explicit discussion of the Fence conjecture.

### **F7 — Hardy and Ramanujan's partition asymptotics, 1918**

****Bibliographical record:**** G. H. Hardy and S. Ramanujan, “Asymptotic formulæ in combinatory analysis,” **Proceedings of the London Mathematical Society**, Second Series, ****17**** (1918), 75–115.

****Identifier:**** [Full text, Ramanujan papers archive](https://ramanujan.sirinudi.org/Volumes/published/ram36.html).

****Location:**** Section 1.3, formulas (1.32) and (1.36), on the asymptotic growth of the ordinary partition function.

The established result implies

$$
\log p(n)\sim\pi\sqrt{\frac{2n}{3}}.
$$

****Search log:**** 31, 33.

****Status:**** `read in full text`.

****Relation to the claim:**** General established result which, combined with F5, directly establishes the eventual failure of the Fence conjecture.

****First public date:**** 1918 for the full paper; preliminary results were communicated in 1917. ![](https://www.google.com/s2/favicons?domain=https://ramanujan.sirinudi.org&sz=32)ramanujan.sirinudi.org

To compare definitions, subtract 1 from each of the $k$ positive parts of a partition counted by $T(3k-6,k)$. The result is a partition of $2k-6$ into at most $k$ positive parts, after discarding zeros.

Thus,

$$
T(3k-6,k)\leq p(2k-6).
$$

The conjectured diagonal upper bound satisfies

$$
\begin{aligned}
B_k
&=(2k-1)T(3k-6,k)+k+1\\
&\leq(2k-1)p(2k-6)+k+1\\
&=\exp(O(\sqrt{k})).
\end{aligned}
$$

But F5 establishes

$$
R(k,k)>2^{k/2}=\exp(\Theta(k)).
$$

Hence

$$
\frac{B_k}{R(k,k)}\longrightarrow0.
$$

In particular,

$$
\boxed{R(k,k)>B_k
\quad\text{for all sufficiently large }k.}
$$

This proves the asymptotic part of the laboratory's claim without requiring any new theorem about restricted partitions.

### **F8 — Equivalent OEIS sequences and partition conventions**

****Bibliographical records:**** OEIS Foundation Inc., entries A212954, A120414, A008284, A000791 and A000984, with additional contextual cross-references.

****Identifiers:**** [A212954](https://oeis.org/A212954), [A120414](https://oeis.org/A120414), [A008284](https://oeis.org/A008284).

****Location:**** Entry definitions, offsets, comments and cross-references.

****Relevant statement:**** A008284 counts partitions into a specified number of positive parts, equivalently partitions whose largest part has that value.

****Search log:**** 10–15.

****Status:**** `read in full text` for the relevant accessible entries; indexed excerpts only for certain blocked entries.

****Relation to the claim:**** Related only.

****First public date:**** Individual original submission dates were not established for all entries.

| Entry | Relationship | Result of comparison |
| --- | --- | --- |
| A059442 | Ramsey table by antidiagonals | Contains the revised Fence conjecture |
| A212954 | Ramsey table with different starting indices | Same Ramsey-number convention; no refutation identified |
| A120414 | Alternative proposed diagonal Ramsey values | No matching refutation identified |
| A008284 | Restricted partition triangle | Exact partition convention required by the claim |
| A000791 | Triangle Ramsey numbers | Relevant to Lavrov's earlier argument |
| A000984 | Central binomial coefficients | Relevant to classical Ramsey upper bounds |
| A183155 | Dominating-set enumeration | Appears in a separate conjecture of the same author |

![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+6

No accessible cross-referenced entry was found to state the laboratory's particular numerical or asymptotic refutation.

The unsuccessful native numerical OEIS searches prevent a categorical assertion that the numbers do not occur anywhere else in the database.

### **F9 — Modern Ramsey literature and citation chain**

****Principal bibliographical records:****

David Conlon, Jacob Fox and Benny Sudakov, “Recent developments in graph Ramsey theory,” in **Surveys in Combinatorics 2015**, London Mathematical Society Lecture Note Series 424, pp. 49–118, 2015.

Identifier: [arXiv:1501.02474](https://arxiv.org/html/1501.02474).

Marcelo Campos, Simon Griffiths, Robert Morris and Julian Sahasrabudhe, “An exponential improvement for diagonal Ramsey,” first made public in March 2023.

Identifier: [arXiv:2303.09521](https://arxiv.org/html/2303.09521).

Stanisław P. Radziszowski, “Small Ramsey Numbers,” **Electronic Journal of Combinatorics**, Dynamic Survey DS1, repeatedly revised.

Identifier: [Survey record](https://doi.org/10.37236/21).

****Location:**** Introductory discussion of classical diagonal Ramsey bounds and references to earlier lower-bound literature.

****Relevant mathematical statement:****

$$
2^{k/2}<R(k,k)
$$

is a classical result attributed to Erdős.

****Search log:**** 30, 32–33, 59.

****Status:**** `read in full text` for the relevant passages of the Conlon–Fox–Sudakov and Campos et al. works; `abstract only` for the current Radziszowski record, with selected older survey material examined separately.

****Relation to the claim:**** Related only; confirms the historical Ramsey bounds and their continuing role in the literature.

****First public dates:**** January 2015 and March 2023 for the two arXiv works, respectively. Radziszowski's survey is an older continuously maintained work.

![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv+2

The citation chain leads back to Erdős and Spencer. I did not identify a discussion of Luo's revised Fence conjecture in this chain.

The breakthrough of Campos et al. concerns a general improvement in the **upper** bound for diagonal Ramsey numbers. That result should not be confused with the lower-bound contradiction required here.

### **F10 — Earlier MathOverflow discussion of diagonal lower bounds**

****Bibliographical record:**** David Galvin and other contributors, MathOverflow discussion concerning lower bounds for diagonal Ramsey numbers, dated 22 June 2020.

****Location:**** Discussion of probabilistic lower bounds and refinements.

****Relevant mathematical statement:**** Bounds on the scale $k2^{k/2}$ obtained by classical probabilistic arguments.

****Search log:**** 48–49.

****Status:**** `read in full text`.

****Relation to the claim:**** Related only.

****First public date:**** 22 June 2020.

![](https://www.google.com/s2/favicons?domain=https://mathoverflow.net&sz=32)MathOverflow

This discussion confirms that the relevant general methods were already commonly discussed before the Fence conjecture was proposed. It cannot itself constitute an explicit refutation of that later conjecture.

The exact stable question URL was not retained separately in the search notes; the linked source citation identifies the accessed discussion.

### **F11 — Ramsey numbers in recent work under neighbouring terminology**

****Bibliographical record:**** Fabrizio Tamburini, “Random-projector quantum diagnostics of Ramsey numbers and a prime-factor heuristic for R(5,5)=45,” 2025.

****Identifier:**** [arXiv:2508.16699](https://arxiv.org/html/2508.16699).

****Location:**** Title, introductory definitions and Ramsey-number discussion.

****Relevant extract:****

> Random-projector quantum diagnostics of Ramsey numbers

****Search log:**** 20–22, 56–57.

****Status:**** `read in full text` for the relevant passages.

****Relation to the claim:**** Related only.

****First public date:**** 22 August 2025; subsequently revised in September 2025.

![](https://www.google.com/s2/favicons?domain=https://arxiv.org&sz=32)arXiv

This establishes recent research into Ramsey numbers through quantum and computational terminology, but no connection with the Fence conjecture or its refutation was identified.

### **F12 — Recent AI-assisted mathematics and problem collections**

****Records examined:****

- [Leaps in Bounds — unverified results](https://leapsinbounds.org/unverified/)
- [AI Proof Watch — combinatorics](https://aiproofwatch.com/problems/combinatorics)
- Vela's formalization tracker.
- Indexed entries of the Erdős Problems database.

****Location:**** Combinatorics results, Ramsey-related entries and A-number references.

****Relevant observation:**** A059442 occurs in the wider computational and formalized Ramsey-problem ecosystem, but the relevant material examined concerned other problems and bounds.

****Search log:**** 53, 56–57, 60.

****Status:**** `read in full text` for accessible collection pages; indexed excerpts for blocked individual problem pages.

****Relation to the claim:**** Related only.

****First public date:**** Not established separately for the individual dynamic collection records.

![](https://www.google.com/s2/favicons?domain=https://leapsinbounds.org&sz=32)Leaps in Bounds+2

No independent AI-generated discovery, formalization, proof or counterexample specifically addressing the revised Fence conjecture was identified.

This is a limited negative finding, not a comprehensive search of all recent AI-generated mathematics.

## **4. Independent mathematical verification**

Although the principal task is prior-art searching rather than proving the claim, an independent numerical check was important to exclude a disagreement caused by partition conventions or integer offsets.

### **4.1. Exact partition value and proposed bound**

The generating function for partitions of $s$ into at most $k$ parts is

$$
\prod_{j=1}^{k}\frac1{1-x^j}.
$$

Therefore,

$$
T(216,74)
=[x^{142}]\prod_{j=1}^{74}\frac1{1-x^j}.
$$

Exact integer dynamic programming gives the claimed value:

Restricted partition count

# **18,420,969,414**

Conjectured upper bound for R(74,74)

# **2,707,882,503,933**

147 × 18,420,969,414 + 75

Arithmetic verification

Passed

Both numerical fingerprints are correct.

### **4.2. Exact first-moment condition**

For

$$
N=2\,707\,882\,503\,933,
\qquad k=74,
$$

we have

$$
\binom{74}{2}=2701.
$$

The expected number of monochromatic copies of $K_{74}$ in a uniformly random red-blue colouring is

$$
\frac{\binom{N}{74}}{2^{2700}}
=0.51768746122463944\ldots<1.
$$

First-moment criterion at k = 74![](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb(13%2C%2013%2C%2013)%22%20viewBox%3D%220%200%20320%2088%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Crect%20x%3D%2214%22%20y%3D%2224%22%20width%3D%22292%22%20height%3D%2215%22%20rx%3D%224%22%20fill%3D%22%239ca3af%22%20opacity%3D%220.16%22%2F%3E%3Crect%20x%3D%2214%22%20y%3D%2224%22%20width%3D%22125.97%22%20height%3D%2215%22%20rx%3D%224%22%20fill%3D%22%2315966b%22%2F%3E%3Cline%20x1%3D%22257.33%22%20y1%3D%2213%22%20x2%3D%22257.33%22%20y2%3D%2249%22%20stroke%3D%22%23dc6666%22%20stroke-width%3D%222%22%20stroke-dasharray%3D%224%203%22%2F%3E%3Ctext%20x%3D%22140%22%20y%3D%2215%22%20fill%3D%22%2315966b%22%20font-size%3D%2212%22%20font-weight%3D%22600%22%20text-anchor%3D%22middle%22%3E0.517687%3C%2Ftext%3E%3Cg%20fill%3D%22currentColor%22%20font-size%3D%2210%22%3E%3Ctext%20x%3D%2214%22%20y%3D%2256%22%20text-anchor%3D%22middle%22%3E0%3C%2Ftext%3E%3Ctext%20x%3D%22257.33%22%20y%3D%2260%22%20text-anchor%3D%22middle%22%3E1%3C%2Ftext%3E%3Ctext%20x%3D%22306%22%20y%3D%2256%22%20text-anchor%3D%22middle%22%3E1.2%3C%2Ftext%3E%3Ctext%20x%3D%22257.33%22%20y%3D%2278%22%20text-anchor%3D%22middle%22%3EThreshold%3C%2Ftext%3E%3C%2Fg%3E%3C%2Fsvg%3E)

Strict inequality verified

The expected count is approximately 48.23% below the threshold.

It follows that there exists a colouring without a monochromatic $K_{74}$, and hence

$$
\boxed{R(74,74)\geq2\,707\,882\,503\,934.}
$$

The laboratory's stated counterexample is correct.

### **4.3. Comparison with Spencer's criterion**

An exact integer search through diagonal indices $3\leq k\leq74$ gave the following results.

| Diagonal index | Erdős first-moment criterion proves failure | Spencer's Theorem 2 proves failure |
| --- | --- | --- |
| 3–70 | No | No |
| 71 | No | Yes |
| 72 | No | Yes |
| 73 | No | Yes |
| 74 | Yes | Yes |

Here “No” means that the particular sufficient condition tested does not establish a contradiction. It does not mean the conjecture is true at that index.

Thus:

- ****74**** is the first diagonal index certified by the particular first-moment test over the examined range.
- ****71**** is the first diagonal index certified by the particular Spencer test over the examined range.

Neither statement establishes the smallest actual counterexample to the Fence conjecture. Smaller counterexamples could potentially be obtained using other constructions or stronger estimates.

### **4.4. Reproducible verification code**

The following Python code uses only exact integers for the decisive comparisons. Floating-point ratios are not needed to establish the result.

```

from math import comb

def T(N, k):
    """Partitions of N into exactly k positive parts."""
    if N < k:
        return 0

    s = N - k
    dp = [0] * (s + 1)
    dp[0] = 1

    for j in range(1, k + 1):
        for i in range(j, s + 1):
            dp[i] += dp[i - j]

    return dp[s]

def fence(k):
    return (2*k - 1) * T(3*k - 6, k) + k + 1

def erdos_refutation(k):
    N = fence(k)
    return comb(N, k) < 2**(comb(k, 2) - 1)

def spencer_refutation(k):
    N = fence(k) + 1
    return (
        4 * comb(k, 2) * comb(N, k - 2)
        < 2**(comb(k, 2) - 1)
    )

assert T(216, 74) == 18420969414
assert fence(74) == 2707882503933
assert erdos_refutation(74)

assert T(207, 71) == 10003273541
assert fence(71) == 1410461569353
assert spencer_refutation(71)

print([
    k for k in range(3, 75)
    if erdos_refutation(k)
])
# [74]

print([
    k for k in range(3, 75)
    if spencer_refutation(k)
])
# [71, 72, 73, 74]
```

Equivalent exact integer computations were executed during the search and produced the stated results.

## **5. Answers to Q1–Q5**

### **Q1. Is the statement, or a stronger one, already established?**

****Answer:**** Yes, as a direct consequence of established general mathematical results. No earlier independent publication explicitly making the same refutation of the revised Fence conjecture was located.

The relevant distinctions are:

| Statement | Status |
| --- | --- |
| General first-moment Ramsey lower bound | Established by Erdős, 1947 |
| Stronger finite probabilistic criterion | Established by Spencer, 1975 |
| Subexponential partition growth | Established by Hardy and Ramanujan, 1918 |
| Explicit refutation of the original Fence conjecture | Misha Lavrov, 27 November 2023 |
| Explicit refutation of the revised conjecture at $k=74$ | No independent prior publication found |
| Eventual failure of the revised diagonal conjecture | Immediate consequence of established results; no explicit prior discussion found |
| Explicit refutation at $k=71$ | Derived during this search from Spencer's theorem |

****Confidence:**** High for the mathematical implications; medium for the absence of an earlier explicit independent refutation.

****Findings:**** F2, F3, F5, F6, F7, F9, F10.

### **Q2. Is it already in the OEIS?**

****Answer:**** The revised conjecture is already in A059442. An independent refutation of it was not identified in accessible versions of that entry or its related entries.

A212954 supplies a differently indexed representation of the Ramsey-number table, not a different mathematical object.

The native OEIS history and sequence-search interfaces could not be comprehensively accessed. The November 2026 pending draft was not independently inspected.

The laboratory's own draft, as described in the claim sheet, is excluded from independent prior art.

****Confidence:**** High concerning the presence of the conjecture; medium concerning accessible cross-references; low concerning unpublished drafts and exhaustive numerical matching.

****Findings:**** F1, F8.

### **Q3. Is the laboratory's claim contradicted anywhere?**

****Answer:**** No contradiction was found. Both the exact numerical calculation and the asymptotic argument were independently verified.

There is, however, an important strengthening: the revised conjecture can already be refuted at $k=71$, rather than $k=74$, by applying Spencer's classical lower bound.

This does not contradict the supplied claim, which does not assert that 74 is the smallest counterexample.

The earlier Lavrov result is also not a contradiction of the laboratory's work: it concerns a mathematically different version of the conjecture.

****Confidence:**** High.

****Findings:**** F3, F5–F7 and Section 4.

### **Q4. Is the object known under another name or in another field?**

****Answer:**** The underlying Ramsey numbers and partition functions have several equivalent formulations. No independent alternative name for the specific revised Fence conjecture was identified.

In graph-theoretic terminology, the Ramsey problem is the problem of finding the least vertex count forcing either a clique of one size or an independent set of another.

The partition term can equivalently be described by a restricted partition generating function, partitions with prescribed largest part, or partitions into at most a specified number of parts after subtracting the mandatory positive parts.

These translations do not change the result. They lead directly back to the same historical Ramsey and partition literature.

Some recent Ramsey research uses quantum or computational terminology, but no matching refutation was found there.

****Confidence:**** High concerning equivalence of definitions; medium concerning absence of a separately named conjecture.

****Findings:**** F5–F8, F11.

### **Q5. Is someone working on it now?**

****Answer:**** No independent recent work specifically addressing the revised Fence conjecture was identified in the period 29 November 2024 to 29 November 2026.

The searches found continued research on Ramsey numbers, including general bounds, computations, formalizations and related quantum approaches. None of the examined records supplied the requested explicit refutation.

The narrow name searches are more informative here than the broad Ramsey literature searches: the former did not locate an independent research programme concerning Luo's conjecture, while the latter understandably returned many unrelated results.

The laboratory's own recent work was excluded.

****Confidence:**** Medium-low. Coverage of recent preprints, repositories and AI-result collections is incomplete.

****Findings:**** F4, F9, F11, F12.

## **6. Verdict**

Classification under LITERATURE-SEARCH.md

# **follows**

An immediate consequence of established mathematical results; no earlier explicit independent refutation of the revised conjecture located.

The proposed refutation follows directly from Erdős's 1947 probabilistic Ramsey lower bound, and its asymptotic extension follows from that bound together with Hardy–Ramanujan partition asymptotics. A stronger classical result of Spencer, published in 1975, yields an even smaller certified diagonal counterexample at $m=n=71$. The search also establishes that an earlier version of Luo's Fence conjecture was explicitly refuted by Misha Lavrov on 27 November 2023, but that refutation does not apply to the subsequently weakened upper-bound conjecture, first publicly stated on 2 December 2023. No independent publication explicitly refuting that revised inequality was located. Accordingly, the laboratory has a mathematically correct application of classical results to a specific conjecture, with potentially new explicit numerical observations, rather than a new general Ramsey-number theorem. The evidence supports an OEIS correction with appropriate historical attribution, but does not support an unconditional claim of being the first to discover the refutation.

### **Implications for the intended OEIS submission**

The most informative facts to preserve in the public record are:

| Fact | Attribution |
| --- | --- |
| Original Fence conjecture | Luo, 22 November 2023 |
| Disproof of original equality version | Misha Lavrov, 27 November 2023 |
| Revised upper-bound version | Luo, 2 December 2023 |
| Classical probabilistic argument | Paul Erdős, 1947 |
| Stronger probabilistic criterion | Joel Spencer, 1975 |
| Partition-growth argument | Hardy and Ramanujan, 1918, combined with Erdős |
| Explicit $k=74$ computation | Laboratory's submitted observation; independently verified here |
| Explicit $k=71$ computation | Additional consequence identified during this search |

The smaller counterexample at 71 merits consideration before the pending correction is finalized. The 74 example remains valuable because its proof uses only the elementary first-moment argument.

## **7. Not covered**

This investigation provides a substantive mathematical and historical result, but it does ****not**** satisfy every completeness requirement of the laboratory's search protocol.

The outstanding limitations are:

| Source or requirement | What remains unverified |
| --- | --- |
| Live OEIS entry | Unrestricted access to the latest November 2026 version |
| OEIS history | Complete edit history and all pending drafts |
| OEIS numerical searches | Exhaustive searches of terms, shifted terms, differences and numerical fingerprints using the native database |
| OEIS references | Full-text examination of every cited work and every peripheral link |
| zbMATH Open | Comprehensive native bibliographical search |
| Google Scholar | Native search results and complete citing-work lists |
| OpenAlex, Semantic Scholar, Crossref | Exhaustive forward-citation enumeration |
| Citation chasing | Completion to the specified stopping rule where a full round adds nothing |
| Broad arXiv search | Full-text review of all 45 records from the broad partition/Ramsey query |
| SeqFan | Complete historical mailing-list archive and message-body searches |
| Zenodo | Comprehensive native repository search |
| Erdős Problems | Full-text examination of all relevant problem pages and comments |
| Radziszowski survey | Complete examination of the latest full-text revision |
| Berggren thesis | Relevant PDF statements were not adequately accessible |
| Ajtai–Komlós–Szemerédi | Original paper was not successfully opened |
| Author's repositories | Complete Git history, all branches, older versions and all mathematical notebooks |
| AI-result collections | Exhaustive examination of individual submissions, informal discoveries and unpublished results |
| Other languages | Japanese, Korean, Polish, Hungarian, Spanish and other mathematical-literature traditions were not separately searched |
| Conference material | Exhaustive search of recent talks, slides, recordings and unpublished seminar notes |
| Minimal counterexample | No proof that 71, or any other index, is the smallest actual counterexample |
| Eventual failure threshold | The proof establishes eventual failure, without determining its exact first permanent threshold |

Chinese, German, French and Russian searches were performed, but were not comprehensive searches of their respective national bibliographical databases.

Search-result counts were unavailable for many web queries. I have reported these as NR rather than manufacturing retrieval or screening statistics. Several blocked sources were investigated through indexed alternatives, which cannot replace their full native search capabilities.

No external records were modified, no account was registered, no messages were sent, and no laboratory publication was accepted as independent prior art.

****Final assessment:**** The mathematical claim is verified. The historical distinction between the two Fence conjectures is established. The additional counterexample at 71 is verified. Independent explicit priority for the revised conjecture's refutation remains unestablished, with the outstanding search limitations documented above.
