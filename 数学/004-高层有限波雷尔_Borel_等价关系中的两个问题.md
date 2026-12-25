# 高层有限波雷尔 (Borel) 等价关系中的两个问题

Two Problems Related to Hyperfinite Borel Equivalence Relations

《10000 个科学难题·数学卷》第 4 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

原文的两个问题在一般情形下都还没有解决（原文的「高层有限」即 hyperfinite，「单纯」即 amenable）。第一个是并问题：一列递增的 hyperfinite Borel 等价关系，并起来是否仍 hyperfinite；它仍然开放，只在附加几何条件下有肯定结果。第二个是 amenable 是否推出 hyperfinite；它也仍然开放，但文献主要研究的群作用形式（Weiss 问题：可数 amenable 群的 Borel 作用，其轨道等价关系是否 hyperfinite）有了成书后的重要特例：已解决的群类从交换群扩大到局部幂零群、多循环群和一大类可解群的自由作用（首次包含指数增长的群），2026 年又有预印本覆盖一类增长较慢的 amenable 群。2026 年 12 月的预印本仍把这两个问题称为该领域的中心问题。成书后新增的都是「对更多的群类成立」，没有哪个陈述出来的问题闭合，整篇记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 单增极限问题（Union Problem，并问题） | 未解决 | 仍然开放。成书后的结果都带附加条件：Conley–Jackson–Marks–Seward–Tucker-Drob（2020 年预印本，2023 年发表）用 Borel 渐近维数解决了一个特例（各层有有限 Borel 渐近维数并满足一个相容条件时，并是 hyperfinite 的）；Grebík–Marks–Rozhoň–Shinko 2026 年 8 月的预印本证明，逐点体积增长不超过 exp(O(r^γ))（γ≈0.1523）的 Borel 图的递增并是 hyperfinite 的；Frisch–Shinko–Vidnyánszky（2024）证明，如果并问题的答案是否定的，那么「hyperfinite 的可数 Borel 等价关系」全体就是 Σ^1_2-完全集。Conley 等人的论文说它一般被认为比 Weiss 问题更难。 |
| 单纯（amenable）等价关系问题 | 未解决 | 一般情形仍然开放，但群作用形式下已解决的群类明显扩大。成书时只到可数交换群（Gao–Jackson）。之后：局部幂零群（Schneider–Seward，2013 年预印本，2024 年发表于 Mathematical Research Letters）；多循环群的全部 Borel 作用，以及包括 lamplighter 群和有限 Prüfer 秩的 virtually 可解群在内的一大类群的自由作用（Conley–Jackson–Marks–Seward–Tucker-Drob，Duke Math. J. 2023，首次覆盖指数增长的群）；轨道等价关系 treeable 的情形（Naryshkin–Vaccaro，Forum of Mathematics, Sigma 2026）；局部体积增长不超过 exp(O(r^γ)) 的可数 amenable 群（Grebík–Marks–Rozhoň–Shinko，2026 年 8 月预印本）。等价关系形式（Borel amenable 是否推出 hyperfinite）同样没有解决：2026 年 12 月一篇由 AI 生成、未经评审的 Hexagon 预印本声称 Borel amenable 与 measure-hyperfinite 等价，并写明它是否推出 hyperfinite 仍然开放。 |

**目前进展到哪一步**：两个问题都没有闭合。Weiss 问题上，已知成立的范围按时间是：交换群（成书时）→ 局部幂零群 → 多循环群及一大类可解群的自由作用（2020–2023，第一次包含指数增长的群）→ 局部增长不超过 exp(O(r^γ)) 的 amenable 群和 treeable 情形（2025–2026）。对一般的可数 amenable 群仍然未知，2025 年的论文称一般情形 remains beyond reach；2026 年 8 月的预印本以两个猜想收尾，说它们若成立可推出 Weiss 问题的肯定答案。并问题只有附加条件下的结果，没有对一般递增并的结论，也没有反例。

**来源**

- [Kang, Jackson: Continuous Hyperfiniteness（arXiv:2612.23502，2026-12-15，预印本）](https://arxiv.org/pdf/2612.23502)（2026）：两个问题（并问题；群作用形式的 amenable 问题）在 2026 年 12 月仍被表述为该领域的中心问题；同文摘要称后者是 Weiss 1984 年提出的 long-standing problem。
  > Two of the central problems in the theory of countable equivalence relations are the Union Problem, whether the increasing union of hyperfinite equivalence relations are always hyperfinite, and the question of whether every orbit equivalence relation of a Borel action of a countable amenable group is hyperfinite.
- [Frisch, Shinko, Vidnyánszky: Hyper-hyperfiniteness and complexity（arXiv:2409.16445，2024 年；缓存的是 2026 年 9 月的 v2）](https://arxiv.org/pdf/2409.16445)（2024）：并问题（hyper-hyperfinite 是否推出 hyperfinite）仍是 major open problem。引文里 hyper- 后面的空格来自 PDF 断行。
  > A seemingly unrelated major open problem in the theory of CBERs is whether hyper- hyperfinite equivalence relations are hyperfinite
- [Conley, Jackson, Marks, Seward, Tucker-Drob: Borel asymptotic dimension and hyperfinite equivalence relations（Duke Mathematical Journal，2023）](https://doi.org/10.1215/00127094-2022-0100)（2023）：群作用形式的 amenable 问题：多循环群和一大类可解群自由作用的特例已解决（正式发表）。
  > In this paper, we prove that this question always has a positive answer when the acting group is polycyclic, and we obtain a positive answer for all free actions of a large class of groups including the lamplighter group Z2≀Z and all virtually solvable groups having finite Prüfer rank. This marks the first time that a group of exponential volume-growth has been verified to have this property.
- [Conley, Jackson, Marks, Seward, Tucker-Drob（同一论文的 arXiv 全文，arXiv:2009.06721）](https://arxiv.org/pdf/2009.06721)（2020）：并问题：只解决了一个特例；同一段说并问题一般被认为比 Weiss 问题更难。
  > Using the notion of Borel asymptotic dimension, we solve a special case of the Union Problem.
- [Schneider, Seward: Locally nilpotent groups and hyperfinite equivalence relations（Mathematical Research Letters，2024）](https://doi.org/10.4310/mrl.241024235042)（2024）：群作用形式的 amenable 问题：局部幂零群的特例已解决（正式发表），是对原文所引 Gao–Jackson 交换群结果的推广。
  > In this paper we show that this question has a positive answer when the acting group is locally nilpotent. This extends previous results obtained by Gao-Jackson for abelian groups and by Jackson-Kechris-Louveau for finitely generated nilpotent-by-finite groups.
- [Naryshkin, Vaccaro: Hyper-u-amenability and Hyperfiniteness of Treeable Equivalence Relations（arXiv:2507.07891；2026 年发表于 Forum of Mathematics, Sigma）](https://arxiv.org/pdf/2507.07891)（2025）：「amenable 是否推出 hyperfinite」与 Weiss 问题的关系，以及一般情形仍未解决；该文解决了 treeable 的情形。
  > Our second application relates to a special case of the problem whether amenability implies hyperfiniteness, formulated in a famous question by Weiss in [Wei84], asking if all actions of countable amenable groups induce hyperfinite orbit equivalence relations. Although the general case remains beyond reach, this question has been
- [Grebík, Marks, Rozhoň, Shinko: Borel dimension growth and hyperfiniteness（arXiv:2608.22565，2026-08-23，预印本）](https://arxiv.org/abs/2608.22565)（2026）：群作用形式的 amenable 问题在 2026 年 8 月仍未解决；同一摘要给出增长不超过 exp(O(r^γ)) 的群这一新特例，以及相应的递增并结果。
  > We end with a pair of conjectures relating Borel amenability, Borel subexponential dimension growth, and hyperfiniteness, which would imply a positive answer to Weiss's question.
- [Measure-hyperfiniteness and Borel amenability of countable Borel equivalence relations（Hexagon 2612.00062v1，2026 年 12 月；文中声明结果与行文由 AI 生成，Konstantin Slutsky 组织，未经评审）](https://hexagonmath.org/pdf/2612.00062v1)（2026）：等价关系形式的 amenable 问题（Fréchet/Borel amenable 是否推出 hyperfinite）仍然开放。这是 AI 生成的未评审预印本，这里只用它对「什么仍开放」的陈述。
  > The stronger question in Problem 9.12, whether Fréchet amenability implies hyperfiniteness, remains open.

备注：2026-12-25 改记：原记 partially_solved（第二个问题在群作用形式下有成类的特例落定）。跨家族盲审（Gemini，2026-12-25）判 unsolved，理由是成书前就已有若干群类（交换群、有限生成虚幂零群），2020–2024 年的结果是把已知群类的边界继续外推。采纳：规程的检验是：要指得出一个原文点名或文献里有自己名字的命题成了定理；「又对几类对象成立」是进展，不算部分解决。以下是原来的说明。判定口径：以原文写到的结果（交换群）为基线，只看成书之后的进展。第二个问题在群作用形式下有成类的特例落定并已正式发表，记 partially_solved；第一个问题只有附加条件下的结果，记 unsolved；整篇按规程取 partially_solved。把握记 high 指的是「两者一般情形仍开放、且有上述特例」这些事实；partially_solved 与 unsolved 之间的分界本身有弹性。原文把「amenable 等价关系」和「amenable 群作用诱导的等价关系」放在一起说；检索到的文献把前者（Kechris 书中的问题，据 Hexagon 预印本转述）和后者（Weiss 问题）作为相关但不同的表述，上面每条来源都标了它说的是哪一个。以下是我的推断，来源没有逐字这样说：群作用形式是等价关系形式的特例，所以后者解决会带出前者。想引 Kechris 的专著原文核对问题编号，但两个 pma.caltech.edu 地址都已失效（返回 Page Not Found），没有读到。Jackson–Kang 文中把 Schneider–Seward 写作「Schneider and Steward」，是该文笔误。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/004.json`](../data/status/math/004.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
