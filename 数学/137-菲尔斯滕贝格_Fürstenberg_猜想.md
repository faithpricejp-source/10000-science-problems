# 菲尔斯滕贝格 (Fürstenberg) 猜想

Fürstenberg's Conjecture

《10000 个科学难题·数学卷》第 137 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

把圆周想成一圈刻度，「乘 2」和「乘 3」两种操作各自都保留许多奇形怪状的概率分布。菲尔斯滕贝格 1967 年猜想：同时被两种操作保留、又不能再拆开的分布只有两类，要么在整圈上均匀，要么平均地落在有限个点上（2 和 3 可以换成任何两个乘积独立的整数）。原文写作时，只证明了「正熵」（分布足够混乱）的情形，零熵的情形毫无进展。到 2026 年仍是这样：2026 年 9 月 Hochman 的论文写明问题未解决，零熵情形一无所知。

**目前进展到哪一步**：猜想本身没有证明，也没有反例，缺口仍是零熵的非原子测度。成书后的进展都在外围：（1）等价改写：Burton 与 Panangaden 2024 年把猜想改写成复分析和算子代数里的命题；Bruce 与 Scarparo 2024 年发表的论文证明它等价于某个群 C*-代数上只有一个忠实的极端迹态。（2）对假想反例的限制：Burton 与 Juschenko 2026 年 10 月的预印本给出有限精度下的定量版本，说明反例的熵必须按某种速度衰减；Chen 2026 年 12 月的预印本称，凡有连续部分的共同不变测度，某些 Rényi 维数必为正，不需要熵的假设。（3）零熵情形的相邻结果：Hochman 2026 年 9 月的预印本证明，零熵、非原子的 ×a 不变测度的几乎每一点在 ×b 下轨道稠密；他自己说明这不足以推出猜想。（4）菲尔斯滕贝格的另一个猜想（×p 不变集与 ×q 不变集的交集维数）由 Shmerkin 和 Wu 在 2019 年证明，那是另一个问题。

**来源**

- [Hochman: Dense ×b-orbits from ×a-invariant sets and measures, in zero entropy (arXiv:2609.21481v1)](https://arxiv.org/pdf/2609.21481)（2026）：2026 年 9 月的现状：同一段先写明「The problem remains open」，正熵情形由 Rudolph 和 Johnson 解决，零熵情形一无所知。
  > nothing is known in entropy zero
- [Hochman（同上）](https://arxiv.org/pdf/2609.21481)（2026）：猜想仍然开放。
  > The problem remains open; although an affirmative answer was given by Rudolph and Johnson
- [Hochman（同上，摘要）](https://arxiv.org/pdf/2609.21481)（2026）：零熵非原子测度的几乎每点轨道稠密。
  > then µ-a.e. x has dense ×b-orbit
- [Hochman（同上，定理 1.2 之后）](https://arxiv.org/pdf/2609.21481)（2026）：作者说明：把稠密加强为正规才能解决 ×2, ×3 问题，现有方法做不到。
  > but our methods are far too crude to address this
- [Burton, Juschenko: Entropic rates from eigenfunction structure for ×2×3 (arXiv:2610.04745v1)](https://arxiv.org/pdf/2610.04745)（2026）：2026 年 10 月仍把反例当作可能存在的对象来限制。
  > our theorems should be interpreted as constraints on the class of potential counterexamples to Furstenberg’s conjecture
- [Burton, Panangaden: Formulations of Furstenberg's ×2×3 conjecture in complex analysis and operator algebras (arXiv:2410.22701)](https://arxiv.org/abs/2410.22701)（2024）：2024 年仍称核心公开问题；同一摘要给出等价改写。
  > conjecture has remained a central open problem in ergodic theory for over $50$ years
- [Bruce, Scarparo: A tracial characterization of Furstenberg's ×p,×q conjecture (Canad. Math. Bull. 67 (2024) 244–256; arXiv:2304.04456)](https://arxiv.org/abs/2304.04456)（2023）：等价改写，不是证明。
  > conjecture holds if and only if the canonical trace is the only faithful extreme tracial state
- [Chen: Positive upper Rényi dimension and dyadic energy bounds for multiplicatively invariant circle measures (hexagon:2612.03872v1)](https://hexagonmath.org/pdf/2612.03872v1)（2026）：最新的外围结果（预印本，刚贴出）。
  > without any entropy or ergodicity assumption
- [Shmerkin: On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions (Ann. of Math. 189 (2019) 319–391)](https://arxiv.org/abs/1609.07802)（2016）：已解决的是交集维数猜想，不是本篇的测度猜想。
  > we settle Furstenberg's long-standing conjecture on the dimension of the intersections of

备注：没有拆子问题：原文把正熵情形写成成书前已完全解决（Rudolph 1990、Johnson 1992），未解决的只有零熵情形，它与猜想本身等价。Rudolph–Johnson 定理是基线，不能据它记部分解决。
基线：没有查到 2009 年 5 月以前零熵情形的证明或反例；依据是 Hochman 2026 年仍写零熵情形「nothing is known」。
没有查到声称完整证明或反例的稿件。hexagon:2612.06595v1（Hao Yu，2026-12-23）摘要里有「refuting Furstenberg's conjecture」字样，读上文是条件句：若某类乘性函数的部分和达到极大阶，则会推出猜想不成立；它没有给出反例，未作证据引用。
第三方追踪站 largemath.org 2026 年 8 月的条目也记为开放，只当线索。
Chen 的稿件贴在预印本平台 hexagonmath.org，只贴出几天，未经评审，只作进展转述。Burton–Juschenko 的论文写明大量使用了 Anthropic 的 Claude 模型；核查者也是 Claude，此文只作外围进展引用，不影响判定。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/137.json`](../data/status/math/137.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
