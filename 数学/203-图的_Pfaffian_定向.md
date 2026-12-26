# 图的 Pfaffian 定向

The Pfaffian Orientation of Graph

《10000 个科学难题·数学卷》第 203 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-26，把握 medium）

完美匹配就是把图里的点两两配对、每个点恰好用一次。一般图里数出有多少种配法极难，但如果能给每条边定一个合适的方向（Pfaffian 定向），就能很快算出来。哪些图有这种定向？两部分之间连边的二部图，成书前已经弄清；一般的图至今没有结构上的刻画，也没有确定性的快速判别算法，2026 年 10 月才有一份预印本声称给出带随机性的快速判别法。原文末尾提到的两个统计物理计数难题（三维以上格子上的完美匹配、平面格子上允许留空点的匹配）也都没有精确解。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 一般图的 Pfaffian 定向刻画 | 未解决 | 一般图仍没有结构刻画，也没有确定性多项式时间判别算法。Norine 与 Thomas 2008 年（成书前）已构造出无穷多个极小的非 Pfaffian 图，说明二部图那种「禁用一个小图」的刻画不能直接推广。2026 年 10 月 Pant 与 Singh 的预印本声称给出随机多项式时间判别算法（coRP），并给出一个等价条件：把某个割的边反向后图成为强连通；他们自己写明确定性算法仍是公开问题。 |
| 高维格子图的完美匹配计数 | 未解决 | 没有精确解。Chandgotia、Sheffield 与 Wolfram（2023 年预印本，Astérisque 接收）建立了三维情形的大偏差理论，证明熵函数连续且严格凹，但写明这个函数没有显式公式，三维模型也不知道是否可积。 |
| 平面格子图的匹配计数（monomer-dimer 问题） | 未解决 | 没有封闭形式的精确解，只有对空点位置或个数加限制的特例可解。2026 年的论文仍称它是最著名的未解格点模型之一，进展主要是张量网络等高精度数值；Kong 2026 年给出一个含多重嵌套求和的显式式子，但计算时间仍是指数级。 |

**目前进展到哪一步**：（1）Pfaffian 图：特殊图类不断扩大（Carvalho、Lucchesi、Murty 2012 年把 Little 的刻画推广到「solid」图类）；2026 年的 coRP 预印本若成立，意味着可以用随机算法快速判别任意图，但结构刻画和确定性算法仍缺。（2）三维二聚体：有了大偏差原理，熵的显式值仍未知。（3）平面 monomer-dimer：数值精确，解析解没有。另有对相互作用模型的严格结果（He 2025、2026 年，Heilmann–Lieb 模型的向列序），那是加了吸引力的另一类模型。

**来源**

- [Pant, Singh: Pfaffian Recognition is in coRP (arXiv:2610.29817v2)](https://arxiv.org/pdf/2610.29817)（2026）：一般图的判别至今没有确定性多项式时间算法。
  > Whether a deterministic polynomial time algorithm exists for general graphs remains open.
- [Pant, Singh（同上）](https://arxiv.org/pdf/2610.29817)（2026）：声称的随机多项式时间判别算法（预印本，2026 年 10 月）。
  > placing the problem in coRP.
- [Pant, Singh（同上，综述部分）](https://arxiv.org/pdf/2610.29817)（2026）：一般图的刻画为什么更难（Norine–Thomas 2008 年的结果）。
  > showing that the forbidden obstruction characterization for bipartite graphs does not extend directly to general graphs.
- [Thomas: A survey of Pfaffian orientations of graphs（ICM 2006，即原文文献 [3]）](https://thomas.math.gatech.edu/PAP/pfafsurv.pdf)（2006）：成书时的基线：一般图未解决。
  > On the other hand, it is not known how to efficiently test if a general graph is Pfaffian,
- [Thomas（同上）](https://thomas.math.gatech.edu/PAP/pfafsurv.pdf)（2006）：成书时的基线：三维完美匹配计数未解决。
  > Let us remark that the 3-dimensional dimer problem remains open.
- [Chandgotia, Sheffield, Wolfram: Large deviations for the 3D dimer model (arXiv:2304.08468v3，Astérisque 接收)](https://arxiv.org/abs/2304.08468)（2026）：三维情形的熵函数没有显式公式；同时是成书后的主要进展。
  > is not known explicitly, but we prove that it is continuous and {\em strictly concave} on the octahedron
- [Chandgotia, Sheffield, Wolfram（同上，正文）](https://arxiv.org/pdf/2304.08468)（2026）：三维模型不知道是否精确可解。
  > The three-dimensional dimer model is not known to be integrable in this way,
- [Li, Liu, Wang: Tensor network investigation of the monomer-dimer model on the honeycomb lattice (arXiv:2609.07899)](https://arxiv.org/pdf/2609.07899)（2026）：平面格子上的匹配计数到 2026 年仍未解决。
  > The monomer-dimer model is one of the most well-known unsolved lattice models.
- [Li, Liu, Wang（同上）](https://arxiv.org/pdf/2609.07899)（2026）：只有加限制的特例可解。
  > However, the general monomer-dimer model remains unsolved, except for some special cases with certain restrictions for the positions or number of monomers
- [Kong: Intractable enumeration problems are like Russian nesting dolls (arXiv:2609.19231)](https://arxiv.org/abs/2609.19231)（2026）：平面方格上固定 dimer 个数的显式式子，计算仍是指数级。
  > This results in an exponential time complexity of $O(2^s)$.

备注：原文没有对第一条直接写「尚未解决」，只说「一个基本问题是什么样的图有 Pfaffian 定向」，又说「这一问题的二部图情形」1999 年已解决，言下之意一般情形未解决；它引用的 Thomas 综述也明说一般图未知。后两条出自原文末段「有许多未解决的匹配计数问题」，那一句点了两件具体的事，分成两条；原文以「顺便指出」引入，若不单列，整篇仍是 unsolved。
二部图情形（Robertson–Seymour–Thomas 与 McCuaig）是成书前的结果，不算进展。
Pant–Singh 的 coRP 结果只贴出两个月，未经评审，得到的是随机判别算法和一个等价条件，不是确定性算法，所以第一条仍记 unsolved。另一种读法：若把「明确地区分出可与不可」理解为有高效判别法就够，这份稿件够得上 claimed，第一条随之为 claimed，整篇仍是 unsolved。核查者只读了摘要、引言和公开问题一节，没有逐步核对证明。
Chandgotia 等人的论文由 Astérisque 接收，依据是 arXiv 页面的说明。Kong 与 He 的论文只读了摘要或片段。Carvalho–Lucchesi–Murty 2012 年的结果转引自 Pant–Singh 的综述部分。
没读到的页面：dl.acm.org 上 Giannopoulou–Wiederrecht 的 STOC 2024 论文（被拦），检索摘录里也把非二部图的判别称为未解决，未引为证据。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/203.json`](../data/status/math/203.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
