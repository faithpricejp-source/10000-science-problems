# 凸多边形与厄尔多斯 -Szekeres(Erdös-Szekeres) 问题

Convex Polygons and Erdős-Szekeres Problem

《10000 个科学难题·数学卷》第 202 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-26，把握 high）

平面上随便撒一些点（任三点不共线），撒到多少个，就一定能从中挑出 n 个点围成凸 n 边形？Erdős 和 Szekeres 猜想答案是 2^(n-2)+1。这个猜想至今没有证明，但上界在成书后大幅逼近了它。另一问要求凸多边形里面不含别的点：成书时只剩六边形的确切点数没有定，只知道在 30 到 463 之间；2024 年 Heule 和 Scheucher 用计算机证明答案正好是 30，并已通过形式化验证。所以整篇记为「部分解决」。

| 子问题 | 状态 | 进展 |
|---|---|---|
| Erdős–Szekeres 猜想 | 未解决 | 仍然开放，n≥7 的确切值一个也不知道。上界从成书时的 C(2n-5,n-2)+1（约 4^n）降到 2^(n+o(n))：Suk 2017 年得到 2^(n+O(n^(2/3) log n))，Holmsen 等改进到 2^(n+O(√(n log n)))；2026 年 11 月和 12 月 Hu、Shao、Shen 的预印本声称 2^(n+O(n^(1/3))) 和 2^(n+O(log n))，即与猜想只差一个多项式因子。 |
| f(6)=17 | 未解决 | 成书前已有答案，不算成书后的进展：Szekeres 和 Peters 2006 年 10 月在 ANZIAM Journal 发表了计算机证明，f(6)=17 成立，原文没有提到。成书后 Marić 和 Scheucher 用 SAT 求解器各自独立复核。按规程「成书前已有答案」的现行记法记 unsolved，并不是说它今天还没有证明。 |
| g(6) 的确切值（空凸六边形） | 已解决 | g(6)=30。Overmars 2003 年给出 29 个点的例子（下界）；Heule 和 Scheucher 2024 年证明任意 30 个点必含空凸六边形（TACAS 2024 会议论文）；Subercaseaux 等同年用 Lean 形式化验证。至此各个 n 的 g(n) 全部弄清：3、5、10、30，n≥7 时不存在。 |

**目前进展到哪一步**：（1）空凸多边形一问已经完全回答。（2）凸 n 边形的确切点数只知道 n≤6；猜想的渐近形式 f(n)=2^(n+o(n)) 由 Suk 2017 年证明，最新预印本（2026 年 12 月 22 日，贴出才几天，未经评审）声称误差缩到多项式因子。小情形方面，Schroeder 2026 年 9 月的稿件声称 33≤f(7)≤81、65≤f(8)≤319。Baek 和 Balko 2026 年的期刊论文证明了猜想的一个放宽版本（把「凸位置」换成较弱的「可分 k 边形」），同时写明原猜想仍然开放。

**来源**

- [Heule, Scheucher: Happy Ending: An Empty Hexagon in Every Set of 30 Points (TACAS 2024；arXiv:2403.00737)](https://arxiv.org/abs/2403.00737)（2024）：g(6)≤30，与已知下界合起来得 g(6)=30。
  > We establish the exact bound: Every 30-point set in the plane in general position contains an empty hexagon.
- [Subercaseaux 等: Formal Verification of the Empty Hexagon Number (arXiv:2403.17370)](https://arxiv.org/abs/2403.17370)（2024）：g(6)=30 的形式化验证。
  > In this paper, we formalize and verify this result in the Lean theorem prover.
- [Džuklevski, Pálvölgyi, Pokrovskiy, Tóth, Valla: Erdős–Szekeres Maker-Breaker Games (Theoret. Comput. Sci. 1077, 2026；引自 arXiv 版)](https://arxiv.org/pdf/2505.15366)（2026）：作者以外的评审论文把 g(6)=30 当作既成结果引用（该文的 h 即原文的 g）。
  > Heule and Scheucher [23] recently showed that h(6) = 30; completely answering a question posed by Erdős [16]
- [Koshelev, Koshka: Combinatorial Geometry of Erdős–Szekeres Type Problems (arXiv:2604.20120)](https://arxiv.org/pdf/2604.20120)（2026）：原文引用的 Koshelev 本人确认 g(6)=30，并说明他 2007 年宣布的上界证明有缺口。
  > Since the exact value h(6) = 30 has now been established by computational methods, the publication of the corrected second part was deemed unnecessary.
- [Baek, Balko: The Erdős–Szekeres conjecture revisited（J. Combin. Theory Ser. A，2026；作者单位的论文页摘要）](https://cris.bgu.ac.il/en/publications/the-erd%C5%91sszekeres-conjecture-revisited)（2026）：2026 年评审论文写明猜想仍开放。
  > The famous and still open Erdős–Szekeres Conjecture from 1935 states that every set of at least 2k−2+1 points in the plane with no three being collinear contains k points in convex position
- [Suk: On the Erdos-Szekeres convex polygon problem (arXiv:1604.08657)](https://arxiv.org/abs/1604.08657)（2016）：成书后上界的决定性进展。
  > In this paper, we nearly settle the Erdos-Szekeres conjecture by showing that $ES(n) =2^{n +o(n)}$.
- [Hu, Shao, Shen: A new upper bound for the Erdős–Szekeres conjecture (arXiv:2611.29344v4)](https://arxiv.org/abs/2611.29344)（2026）：上界的改进过程及 2026 年 11 月的新界。
  > Holmsen, Mojarrad, Pach, and Tardos subsequently improved the upper bound to
- [Hu, Shao, Shen: The Erdős–Szekeres conjecture up to a polynomial factor (arXiv:2612.37321)](https://arxiv.org/abs/2612.37321)（2026）：2026 年 12 月 22 日的预印本，声称误差只剩多项式因子。
  > thereby establishing the conjecture up to a polynomial factor.
- [Szekeres, Peters: Computer solution to the 17-point Erdős–Szekeres problem, ANZIAM J. 48 (2006) 151–164（期刊页摘要）](https://cambridge.org/core/journals/anziam-journal/article/computer-solution-to-the-17-point-erds-szekeres-problem/0EC7876789232266D60439A4C00D86D9)（2006）：f(6)=17 在成书前已有计算机证明（一手来源）。
  > We describe a computer proof of the 17-point version of a conjecture originally made by Klein-Szekeres in 1932
- [Heule, Scheucher（同上，正文）](https://arxiv.org/pdf/2403.00737)（2024）：f(6)=17 在成书前（2006 年）已证（该文的 g 即原文的 f）。
  > It took until 2006 to determine that g(6) = 17 via an exhaustive computer search by Szekeres and Peters [32] using 1500 CPU hours.
- [Heule, Scheucher（同上，正文）](https://arxiv.org/pdf/2403.00737)（2024）：成书后的独立复核。
  > independently verified g(6) = 17 using satisfiability (SAT) solving in a few CPU hours.
- [Schroeder: Erdős–Szekeres: Upper Bounds for Convex Heptagons and Octagons（作者主页稿，2026 年 9 月）](https://michaelschroeder.ai/research/ErdosSzekeres/erdos_szekeres_upper_bounds_v1.pdf)（2026）：最小的未定情形目前声称的界（未经评审）。
  > We prove ES(7) ≤ 81 and ES(8) ≤ 319.
- [Baek, Balko（同上）](https://cris.bgu.ac.il/en/publications/the-erd%C5%91sszekeres-conjecture-revisited)（2026）：猜想的放宽版本已证（里程碑，原文未点名）。
  > First, we prove a relaxed version of the Erdős–Szekeres Conjecture by showing that every set of at least 2k−2+1 points in the plane with no three being collinear contains a split k-gon

备注：原文说「还没做到」的有三处，各立一条：证明猜想或改进估界；f(6)=17 还没有给出证明；确定 g(6) 或改进估界。
f(6)=17 是「成书前已有答案」：Szekeres 与 Peters 的论文 2006 年 10 月已发表。若按今天有没有公认答案判，这条是 solved，整篇仍是 partially_solved，不受影响。
整篇的部分解决靠 g(6) 一条撑着：原文说 g(6) 的存在性「一直是一个公开问题」，存在性 2006 年已解决，并明说剩下的问题是「确定 g(6)」，这是原文自己提出的未决问题，不是里程碑。
g(6)=30 的证明依赖计算机（约 17300 CPU 小时）；上界论文发表在有评审的会议 TACAS 2024（LNCS 14570，第 61–80 页，期刊信息来自 2505.15366 的文献表），又有 Lean 形式化，被别家评审论文当既成事实引用。2009 年 5 月以前没有查到 g(6) 的确定值，2604.20120 写明到 2024 年才定。
记号：文献里常用 g、h 或 ES、h 分别表示原文的 f、g，引文中的 g(6)=17 就是原文的 f(6)=17。
原文把 Koshelev 的界 g(6)≤463 当作已证；作者 2026 年承认当年证明有技术缺口，因确切值已知而没有补发。
Hu 等 12 月的预印本贴出仅几天，只读了摘要；即使成立也没有证明猜想，不影响判定。未读到的页面：ScienceDirect 上 Baek–Balko 正文（被拦，引作者单位论文页的摘要）、archive.austms.org.au 的 Szekeres–Peters 全文（401）。
Baek–Balko 证明的「可分 k 边形」放宽版本，原文未点名，只写进 frontier，不据此改猜想那一条的档位。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/202.json`](../data/status/math/202.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
