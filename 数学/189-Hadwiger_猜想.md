# Hadwiger 猜想

Hadwiger Conjecture

《10000 个科学难题·数学卷》第 189 篇。原文不在本仓库，下面是核查记录。

> **现状**：有解决声称，待确认（核查日期 2026-12-25，把握 medium）

给图的顶点染色，相邻的点不能同色，最少要用的颜色数叫色数。Hadwiger 猜想（1943 年）说：如果一个图至少要 k 种颜色，那么删点、删边、把边收缩之后，总能得到 k 个点两两相连的完全图。它是四色定理的推广，成书时 k 不超过 6 的情形已经证明。2026 年 10 月 6 日 OpenAI 公布了一份由内部模型写成的反例稿件（署期 9 月 23 日）：存在任意大的图，其中任何三个点里都有两个相邻，而色数严格大于能收缩出的最大完全图的阶数，所以猜想对一般的 k 不成立。这个否定命题附有完整的 Lean 形式化证明，两家第三方各自重跑过机器检查，图论学者在后续预印本里已把猜想当作已被否定。稿件还没有经期刊评审，也没有查到综述或评审论文确认，所以记「有解决声称」。反例只在颜色数非常大时出现，k=7 这个最小的未知情形仍然开放。

**声称的解法**：构造独立数不超过 2 的图，使两两相接的匹配边数小于 m/100；再用计数不等式 h(G) ≤ (|V|+4cm(G)+2)/3 把 h(G) 压到 m/2 以下，而独立数不超过 2 迫使色数至少是 m/2。图由带「洞」的代数关系（张量、框架）加随机抽样与容器方法得到。主定理有 Lean 4 证明，形式化的命题是对一切有限简单图的 χ(G) ≤ h(G) 的否定。

- 结果：声称（否定解决）：Hadwiger 猜想不成立。存在顶点数 m 任意大的有限简单图 G，独立数不超过 2，能收缩出的最大完全图的阶数 h(G) < 26m/75 + 2/3 < m/2 ≤ 色数 χ(G)。连分数色数的弱形式 χ_f(G) ≤ h(G) 也不成立（这一句不在形式化范围内）。
- 作者与年份：OpenAI（机构署名，由未具名的内部模型写成，没有具名的人为全文负责），2026

**目前进展到哪一步**：（1）声称已有的确认：Lean 形式化的主定理就是原命题的否定，用的是 Mathlib 的图和色数，「团子式」按通行定义写出（互不相交的连通顶点集，两两之间有边）；MathVet 和 mathcommunity 两个第三方项目各自跑过 Lean 官方的比对工具，都通过，只用三条标准公理。图论学者 Oum、Postle、Wood 以及 Norin 等人在 2026 年 12 月的预印本里已把猜想当作已被否定；据他们转述，Ryan 改动参数后得到色数至少是 (3/2−ε)h(G) 的图。（2）还缺：期刊评审，或领域学者的综述、评审论文写明已否定；具备之后应改记「已解决」（否定）。（3）反例只对非常大的 k 有效。k=7（没有 K_7 子式的图能否 6 染色）仍然开放；2026 年 12 月 Dvořák、Norin、Turcotte 的预印本证明 7 种颜色够用，Kawarabayashi 与 Simon 的预印本证明没有「K_7 去掉一条边」子式的图可以 6 染色。（4）正面的定量结果：没有 K_t 子式的图需要多少颜色，长期的上界是 t√(log t) 量级；Norin 与 Steiner 2026 年 10 月的预印本称证明了线性上界（线性 Hadwiger 猜想），12 月 Norin 的预印本把它改进到 χ ≤ 3h−2。最佳常数介于 3/2 和 3 之间，还不知道。

**来源**

- [OpenAI: A counterexample to Hadwiger's conjecture（稿件，署期 2026 年 9 月 23 日）](https://raw.githubusercontent.com/openai/math/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf)（2026）：一手来源：否定解决的声称。
  > We disprove Hadwiger’s conjecture by constructing arbitrarily large graphs whose chromatic number exceeds their Hadwiger number.
- [openai/math 仓库：family 157 的形式化范围说明](https://raw.githubusercontent.com/openai/math/main/lean/docs/157.md)（2026）：形式化覆盖原命题（普通色数），不覆盖分数色数的推论。
  > This disproves the ordinary chromatic form. The paper's fractional-chromatic strengthening and the Colin de Verdière consequence are outside this selected statement.
- [openai/math 仓库：HadwigerCounterexample.lean（供比对的命题文件）](https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/lean/ComparatorChallenges/HadwigerCounterexample.lean)（2026）：核查者读过的主定理陈述：并非对一切 m 和一切 Fin m 上的简单图都有 χ(G) ≤ h(G)。命题文件的证明处按设计留空，证明在 Main.lean 里。
  > theorem not_hadwiger_conjecture :
- [openai/math 仓库：HadwigerCounterexample/Main.lean（证明文件）](https://raw.githubusercontent.com/openai/math/main/lean/OAI/Combinatorics/HadwigerCounterexample/Main.lean)（2026）：主定理的证明所在；这个文件里没有 sorry 或自定义公理（它引入的模块没有逐个读）。
  > Arbitrarily large counterexamples to Hadwiger's conjecture, with the full
rational bounds and finiteness of the ordinary chromatic number.
- [mathcommunity/oai-math-revised：2026 年 10 月 25–26 日比对结果表](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/checks/comparator-2026-10-26/results.tsv)（2026）：第三方重跑机器检查，通过。
  > HadwigerCounterexample	accepted
- [mathcommunity/oai-math-revised：LEAN_CHECKS.md（2026 年 10 月）](https://raw.githubusercontent.com/mathcommunity/oai-math-revised/main/docs/LEAN_CHECKS.md)（2026）：「通过」的含义；同页写明不保证命题与论文一致，那要由懂行的人核对。
  > An accepted run means: the proof module proves the statement written in the challenge file, using only the standard axioms, and the Lean kernel accepts it
- [MathVet：openai/math 逐项复核表（2026 年 10 月）](https://raw.githubusercontent.com/mathvet/mathvet/main/reviews/openai-math/challenge-status.csv)（2026）：另一家第三方，同一行的比对结果为 pass；partial 是对整个 family 157 的评语。
  > HadwigerCounterexample,157,partial,Arbitrarily large counterexamples to Hadwiger's conjecture
- [Wood: Hadwiger's Conjecture and Chordal Partitions (arXiv:2612.31855)](https://arxiv.org/pdf/2612.31855)（2026）：图论学者已把猜想当作已被否定（预印本）；定量问题仍开放。
  > Despite the disproof of Hadwiger’s Conjecture, the following natural question remains unsolved: how large can
- [Oum, Postle, Wood: Every K_{t+1}-minor-free graph is 30t-colourable (arXiv:2612.07294)](https://arxiv.org/pdf/2612.07294)（2026）：同上，三位图论学者的预印本。
  > A construction by OpenAI [65] disproved Hadwiger’s Conjecture by constructing graphs with arbitrarily large Hadwiger number
- [Dvořák, Norin, Turcotte: Every graph with no K_7 minor is 7-colorable (arXiv:2612.22338)](https://arxiv.org/pdf/2612.22338)（2026）：反例的适用范围；同段接着说 K_7 的情形完全开放。
  > Their construction, however, yields counterexamples only for very large values of t.
- [Dvořák, Norin, Turcotte: Every graph with no K_7 minor is 7-colorable (arXiv:2612.22338)](https://arxiv.org/abs/2612.22338)（2026）：k=7 情形的最新进展。
  > Motivated by the first open case of Hadwiger's conjecture, we prove that every $K_7$-minor-free graph is $7$-colorable.
- [Kawarabayashi, Simon: Every graph with no K_7^- minor is 6-colorable (arXiv:2612.03262)](https://arxiv.org/abs/2612.03262)（2026）：k=7 情形的减弱形式。
  > We prove that every graph with no $K_7^-$ minor is $6$-colorable, confirming a conjecture of Norin and Totschnig.
- [Norin, Steiner: A Proof of the Linear Hadwiger Conjecture (arXiv:2610.05291)](https://arxiv.org/abs/2610.05291)（2026）：线性上界的声称。
  > We show that there exists $C\in\mathbb{N}$ such that $K_t$-minor free graphs are $Ct$-colorable.
- [Norin: 3t-2 colours suffice (arXiv:2612.26943)](https://arxiv.org/abs/2612.26943)（2026）：目前最好的线性上界。
  > We prove that if a graph $G$ has no $K_{t+1}$ minor for an integer $t \geq 1$, then $χ(G)\le 3t-2$.

备注：判档：反例稿件只署机构名、没有具名的人负责，门槛 (a) 不够；记 claimed 靠门槛 (b)，即完整形式化并通过机器检查。核查者打开了命题文件和 Main.lean：主定理 not_hadwiger_conjecture 否定的是「对一切 m 和 Fin m 上的一切 SimpleGraph，色数不超过 Hadwiger 数」，团子式的定义（Fin t 到顶点集，各集诱导连通子图、互不相交、两两有边）是 Mathlib 之外由仓库写出的，但只用标准对象，与通行定义相同；没有前提假设。被引入的下层模块没有逐个读，没有 sorry 和多余公理这一点靠两家第三方的比对记录。核查者没有自己运行 Lean。门槛 (c) 大致也满足（Oum–Postle–Wood 等把否定当既成事实引用，但只是叙述背景，没有拿它当定理推别的结论）。没有记 solved：没有评审期刊论文，引用它的都是预印本，也没有查到综述或问题列表确认；维基条目仍写未解决。最容易被反对的一点：原文的未决句是「k≥7 时依然在困扰世人」。这里按通行的读法把猜想看成对一切 k 的一个命题，反例一出命题即为假；若逐个 k 来读，k=7 等小的情形仍开放，单列出来整篇会变成 unsolved。原文没有单独点名 k=7，所以没有单列，只写进 frontier。线性 Hadwiger 猜想原文未点名，也没有单列。基线：没有查到 2009 年 5 月之前对 k≥7 的证明或反例。利益关系：结果来自 OpenAI，来源是公司仓库的稿件，不是期刊论文；mathcommunity 的比对由 Claude Code 代跑，Oum–Postle–Wood 的预印本声明用了 Claude、Gemini、GPT，核查者自己也是 Claude。Ryan 的预印本只见到别人转述，没有读到原文。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/189.json`](../data/status/math/189.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
