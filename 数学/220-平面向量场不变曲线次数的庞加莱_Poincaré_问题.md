# 平面向量场不变曲线次数的庞加莱 (Poincaré) 问题

The Poincaré Problem on The Degree Bound of Invariant Algebraic Curves of Plane Vector Field

《10000 个科学难题·数学卷》第 220 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-26，把握 medium）

给定一个平面上的多项式微分方程（向量场），它的有些解曲线恰好是代数曲线，叫不变代数曲线。原文问：能不能写出一个算法，对每个给定的向量场算出这些曲线次数的上界？知道了上界，就能用机械计算判断方程有没有「好写」的解。只凭向量场的次数给不出上界，这在成书前就清楚；「算法版」成书后仍没有完成。2025 年的期刊论文仍说代数可积性的判定问题没有解决。2026 年 12 月 19 日有一份预印本声称能判定有理首次积分是否存在，但只贴出一周、没有评审；它自己也写明，没有有理首次积分时，它不给出剩下那有限条不变曲线的次数上界，所以即使它正确，原文的问题也没有答完。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 求所有不变代数曲线次数上界的算法 | 未解决 | 没有查到对一切平面向量场都适用的算法。已有的结果都带限制：约化奇点时只出现一个 dicritical 例外除子的情形（Galindo–Monserrat，2011 年预印本）；一般型、且由非等平凡纤维化给出的叶状结构，次数由叶状结构次数和曲线亏格控制（Pereira–Svaldi 2019，Vassiliadis 2025）；有 Liouvillian 首次积分而没有有理首次积分的叶状结构，一定有次数受控的不变代数曲线（摘要只保证有这样的曲线，没有说所有不变曲线都受控；Cousin–Lins Neto–Pereira 2016）。2026 年 12 月的预印本若成立，只覆盖有有理首次积分的一半：它写明没有曲线束时不给孤立不变曲线的界。 |
| 判定给定的平面向量场有没有有理首次积分 | 未解决 | 没有经过确认的判定算法。预先给定次数上界时有高效算法（Chèze 2011；Bostan 等 2013 年预印本）；预先给定曲线亏格时，Galindo 等 2025 年的期刊论文能判定多项式首次积分，有理首次积分除一种情形外也能判定，同一篇文章仍说一般问题没有解决。2026 年 12 月 19 日Bo Huang、Kefeng Liu、Liangdi Zhang 的预印本声称对系数为代数数的向量场给出完整的判定算法，只贴出 7 天，未经评审，按规程写进进展，不改档。 |

**目前进展到哪一步**：（1）给定次数上界 N 时，有理首次积分和 Darboux 多项式（即不变曲线的方程）可以用线性代数高效算出，并有 Maple 实现；2017 年推广到 Darboux 型、Liouvillian 和 Riccati 型首次积分。困难仍是上界从哪里来。（2）给定亏格：Pereira 与 Svaldi 描述了 d 次叶状结构中，有纤维亏格不超过 g 的有理首次积分的那些；Vassiliadis 2025 年预印本给出对 g 线性的界；Galindo 等 2025 年给出给定亏格时的判定算法。（3）只有一个 dicritical 除子的叶状结构，次数上界和判定都已做成。（4）2026 年 12 月 19 日的预印本 arXiv:2612.32200 声称：对系数为代数数的平面叶状结构，可以判定有没有有理首次积分，有就算出来。它若得到评审和独立确认，第二条子问题应改成「已解决」；第一条仍缺「没有有理首次积分时，那有限条不变曲线的次数上界」。

**来源**

- [Galindo 等: Algebraic integrability with bounded genus (J. Differential Equations 440, 113466)](https://sciencedirect.com/science/article/pii/S0022039625004930)（2025）：2025 年期刊论文：判定平面多项式向量场代数可积性（有没有有理首次积分）的问题仍未解决。
  > Nowadays the algebraic integrability problem for complex planar polynomial vector fields remains unsolved.
- [Galindo 等: Algebraic integrability with bounded genus (J. Differential Equations 440, 113466)](https://sciencedirect.com/science/article/pii/S0022039625004930)（2025）：已知上界的一类：只有一个 dicritical 例外除子。
  > However, an upper bound is known when the reduction of the singularities of the foliation on the complex projective plane has only one dicritical exceptional divisor
- [Huang, Liu, Zhang: The Poincaré problem for rational first integrals (arXiv:2612.32200v1, 2026-12-19)](https://arxiv.org/html/2612.32200v1)（2026）：最新预印本自述的范围：没有有理首次积分（没有曲线束）时，不给出不变曲线的次数上界。
  > gives no bound for isolated invariant curves in the absence of a pencil.
- [Huang, Liu, Zhang: The Poincaré problem for rational first integrals (arXiv:2612.32200v1, 2026-12-19)](https://arxiv.org/abs/2612.32200)（2026）：该预印本的声称：判定有理首次积分是否存在，限代数数系数。
  > We give an algorithm to decide whether a plane foliation defined over the algebraic numbers admits a rational first integral.
- [Huang, Liu, Zhang: The Poincaré problem for rational first integrals (arXiv:2612.32200v1, 2026-12-19)](https://arxiv.org/html/2612.32200v1)（2026）：AI 参与的程度与作者负责的声明。
  > The authors used ChatGPT for preliminary proof development, numerical experiments, and proofreading, and OpenAI Codex to revise the exposition, cross-references, and typesetting. The authors take full responsibility for the content of this article.
- [Vassiliadis: Explicit bounds on foliated surfaces and the Poincaré problem (arXiv:2511.08388)](https://arxiv.org/abs/2511.08388)（2025）：带亏格、限一般型的界，不是原文的算法问题。
  > We obtain a bound on the degree of general leaves of foliations of general type, which is linear in $g$.
- [Pereira, Svaldi: Effective algebraic integration in bounded genus (Algebraic Geometry 6, 2019)](https://arxiv.org/abs/1612.06932)（2016）：亏格有界时的有效积分。
  > we describe the Zariski closure of the set of foliations on the projective plane of degree d admitting rational first integrals with fibers having geometric genus bounded by g.
- [Cousin, Lins Neto, Pereira: Toward Effective Liouvillian Integration (arXiv:1604.05276)](https://arxiv.org/abs/1604.05276)（2016）：Liouvillian 可积情形：存在次数受控的不变曲线。
  > foliations on the projective plane admitting a Liouvillian first integral but not admitting a rational first integral always have invariant algebraic curves of degree bounded by a function of the degree of the foliation
- [Galindo, Monserrat: The Poincaré Problem, algebraic integrability and dicritical divisors (arXiv:1110.2973)](https://arxiv.org/abs/1110.2973)（2011）：特殊一类叶状结构的解决。
  > We solve the Poincaré problem for plane foliations with only one dicritical divisor.
- [Bostan, Chèze, Cluzeau, Weil: Efficient Algorithms for Computing Rational First Integrals and Darboux Polynomials of Planar Polynomial Vector Fields (arXiv:1310.2778)](https://arxiv.org/abs/1310.2778)（2013）：给定次数上界时的算法。
  > We present fast algorithms for computing rational first integrals with bounded degree of a planar polynomial vector field.
- [Chèze, Combot: Symbolic Computations of First Integrals for Polynomial Vector Fields (arXiv:1710.08225)](https://arxiv.org/abs/1710.08225)（2017）：推广到其他类型的首次积分，仍以给定次数为前提。
  > we get new algorithms for computing, if it exists, a rational, Darbouxian, Liouvillian or Riccati first integral with bounded degree of a polynomial planar vector field

备注：拆法：第一条是原文修正后的问题「能否给出一个算法求出给定平面向量场的所有不变曲线的次数的一个上界」，posed 抄的是原文说「无法知道上界」的那句。第二条是原文点名的同名问题，posed 那句只说有人把它叫 Poincaré 问题，没有直说未解决；单列是因为它有自己的完成判据，近年文献也以它为 Poincaré 问题，而且两条的进度可能分开。不单列的话整篇仍是 unsolved。
为什么 arXiv:2612.32200 不记 claimed：只贴出 7 天、只有文字稿、没有形式化、没有查到别人确认，按「最近几周的预印本」一条处理。若改记 claimed，因第一条仍开放，整篇还是 unsolved。它只讨论代数数系数，原文写的是复系数，但算法必须能表示输入，这个限制不大（核查者自己的推断，未经人核对）。证明没有逐步核对，只读了引言、定理陈述、推论 1.2 的说明和结论。AI 参与情况来自论文自述，用的是 OpenAI 的产品。
容易混的：有论文说 Poincaré 问题「没有解」，指的是只凭叶状结构次数和奇点类型给界的强形式，由 Lins Neto 的例子否定，原文文献 [6] 已写明，属成书前基线。Vassiliadis 摘要说「给出 Poincaré 问题的一个解」，指带亏格的 Cerveau–Lins Neto 表述，不是原文的问题。
原文第一段举出的 y=xⁿ 是 x∂/∂x+ny∂/∂y 的不变曲线，说明界不能只依赖次数，与现行文献一致。基线：没有查到 2009 年 5 月以前给出原文所问算法的工作，只见给定次数时的算法。原文列举的四项应用（中心条件、宇宙动力系统、无穷小对称、代数函数解）是动机，没有单列。
没读到的：Proximity Analysis on Holomorphic Foliations（https://link.springer.com/article/10.1007/s12346-026-01648-0，2026-12-10），Springer 返回 503，没有当证据。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/220.json`](../data/status/math/220.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
