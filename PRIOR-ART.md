

## Search of 15 November 2026 (independent agent, `verification/agent-2026-11-15/REPORT.md`)

Luo's revised fence bound is in A059442 (comment of 8 Jan 2024) and was posted on Mathematics Stack Exchange
(question 4812195, 22 Nov 2023, revised 2 Dec 2023). Misha Lavrov's answer there (27 Nov 2023) refutes the original
equality through R(3,n) = O(n^2/log n), not the revised upper bound. Erdos (Bull. AMS 53, 1947) gives the classical
lower bound used here. No earlier refutation of the revised bound was found (OEIS, MSE, MathOverflow, arXiv,
web-indexed zbMATH); the OEIS history page returned HTTP 403, so the search is not exhaustive.

## Search of 29 November 2026 (the guide, just before submission)

The live entry (`https://oeis.org/search?q=id:A059442&fmt=text`, revision #89 of 28 Jun 2026) still carries Luo's
"Fence conjecture" of 8 Jan 2024 with no remark on it. Two web searches ("fence conjecture" Ramsey numbers R(m,n) upper
bound partitions A008284 Luo counterexample; and Ramsey number upper bound conjecture "R(m,n)" partitions into m parts
"(2m-1)" Luo math stackexchange 4812195 counterexample diagonal) returned general papers on Ramsey bounds only
(arXiv:1804.00322, arXiv:1603.05243, arXiv:math/0607788, arXiv:2411.09321, arXiv:1810.11386); none mentions this
conjecture or a counterexample to it. Not searched: MathSciNet, zbMATH; the Stack Exchange thread named in the earlier
search was not opened again.

## Literature search of 29 November 2026 (`athanor-oeis/LITERATURE-SEARCH.md`)

Made while our edit is a proposed draft of the entry (edit #90, 29 Nov 2026).

**Claim sheet.** The Fence conjecture (comment of Jan 08 2024) fails at m = n = 74 by Erdős's bound of 1947, and for
all large m = n. Fingerprints: 18420969414, 2707882503933.

**Passes.** (1) A ChatGPT agent, blind brief: `prior-art/2026-11-29-chatgpt/` (`REPORT.md` verbatim;
`IDENTIFIERS.md`: 22 identifiers, 20 resolve). (2) The guide: 12 queries, `prior-art/2026-11-29-guide/`.

**Findings resolved by the guide** (29 Nov 2026):

| Work | Place | What it says | First public |
|---|---|---|---|
| Cody Luo, Mathematics Stack Exchange question 4812195 (read through the API) | question and its edit date | the conjecture first as an equality R(m,n) = (2m-1) p(2m-6+n, m) + {1, m, m+1}; last edited 2 Dec 2023 11:55 UTC | 22 Nov 2023 |
| Misha Lavrov, answer 4815446 (accepted) | the answer | the equality version contradicts R(3,n) = O(n^2/log n) (Ajtai, Komlós and Szemerédi). This does not touch the later upper-bound version | 27 Nov 2023 |
| J. Spencer, Ramsey's theorem: a new lower bound, J. Combin. Theory Ser. A 18 (1975), 108-115 (scan read) | Theorem 2 | if 4 C(k,2) C(n,k-2) 2^(1-C(k,2)) < 1 then R(k) >= n | 1975 |
| Left to Solve, problem `oeis-a059442` (pull request 14956 of `lefttosolve2/open-math-agents`) | the page; dates from the GitHub API | the conjecture refuted in Lean by an AI agent at m = n = 65536, "refuted for the first time", "I found no prior refutation" | created 27 Nov 2026 23:59 UTC, merged 28 Nov 13:35 UTC |
| This repository (`proof.md`) | first commit | the refutation at m = n = 74 and for all large m = n | public since 12 Nov 2026 21:44 UTC |

**A smaller counterexample, from the search.** The agent applied Spencer's Theorem 2 and reported that the
conjecture already fails at m = n = 71. The guide recomputed it in exact arithmetic
(`verification/spencer_check.py`, log in `verification/logs/`): T(207, 71) = 10003273541, the conjectured bound is
1410461569353, and Spencer's criterion holds at one more than that; it does not hold at 70. With Erdős's bound alone
the first failure is at 74, as our proof says. The observation about 71 is the agent's.

**Verdict: `follows`** from classical bounds (Erdős 1947; Spencer 1975; Hardy and Ramanujan for the growth of
partitions). An explicit refutation of the upper-bound version: ours (public 12 Nov 2026) and, independently, the
Lean refutation of 27-28 Nov 2026. Our link title ("The fence conjecture fails at m = n = 74") stays true; the draft
is left as it is.

**Limits.** Google Scholar, Semantic Scholar and MathSciNet not reached; the Lean proof was not compiled by us;
that Cody Luo and the entry's contributor Jianglin Luo are one person is the agent's inference from the same formula
and name, not checked.
