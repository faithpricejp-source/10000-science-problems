# 凯莱 (Cayley) 图和相关的问题

Cayley Graphs and Related Problems

《10000 个科学难题·数学卷》第 21 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

原文提了三个问题。问题 1（研究两个因子都无核、或一个因子属于特殊群类的群因子分解 G=XY）和问题 2（刻画 s-弧传递 Cayley 图）是研究方向，没有可判定的终点，成书以来各有成批的分类结果。问题 3 是可以判真假的命题：对所有使 p=n²+n+1 为素数的 n>8，二面体群上的图 Cay(p) 直径等于 2；按原文和李才恒 2005 年的论文，它等价于不存在非 Desargues 的旗传递有限射影平面。这个猜想至今没有解决：2023 年发表的论文称它长期「完全开放」，只是又加了必要条件（n≡8 mod 24），2026 年 11 月的手稿仍把它当作猜想。所以整篇记未解决。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：可因子分解的有限群 | 开放方向（无明确判据） | 没有完成判据，记进展。几乎单群这一核心情形推进很大：Li–Xia（Mem. AMS 2022）分类了至少一个因子可解的因子分解；Burness–Li（Adv. Math. 2021）定出带可解因子的恰当因子分解；Li–Wang–Xia（J. London Math. Soc. 2023）分类了几乎单群的恰当因子分解，称之为 1980 年前后提出的长期开放问题；Feng–Li–Li–Wang–Xia 2024 年的预印本自述完成了可解因子的分类，并补上恰当因子分解的最后一种情形。一般有限群的因子分解仍是开放的方向。 |
| 问题 2：s-弧传递 Cayley 图 | 开放方向（无明确判据） | 没有完成判据，记进展。Li–Xia 刻画了可解群上的 s-弧传递 Cayley 图，推论是：除圈以外，可解群上非二部连通的 3-弧传递 Cayley 图都是 Petersen 图或 Hoffman–Singleton 图的覆盖。2026 年 10 月的预印本概括现状：循环群、二面体群、有限交换群上已有分类，Li–Wang–Xia 刻画了非交换单群上的 s-弧传递 Cayley 图，非交换特征单群上 2-弧传递 Cayley 图的一般结构还没有定出。 |
| 问题 3：Cay(p) 的直径等于 2 | 未解决 | 等价的几何猜想（有限旗传递射影平面都是 Desargues 的）仍未证明。已知：Feit 验证到阶 14400008；Xia（2023 年发表）证明反例的阶必须满足 n≡8 (mod 24)，并把存在性化为特征 3 有限域上的多项式方程组有解，他猜想方程组无解；2026 年 11 月 Hexagon 上的手稿研究这组方程的解数并对 n=32、56、80、128 的若干情形做了计算验证，没有声称证明猜想。没有查到直接用图的直径来做问题 3 的论文。 |

**目前进展到哪一步**：问题 3 没有闭合：它等价的猜想「有限旗传递射影平面都是 Desargues 平面」仍然开放，进展是必要条件越来越强（反例的阶 n 须使 n²+n+1 为素数、n>8、n≡8 mod 24，且对应的 n 次幂剩余构成差集），以及数值验证的范围。问题 1、2 是方向：几乎单群的因子分解已分类到带可解因子的全部情形和恰当因子分解（2021–2024）；s-弧传递 Cayley 图在循环群、二面体群、交换群、可解群、非交换单群上有了分类或刻画，特征单群等群类还在做。

**来源**

- [C. H. Li: Finite s-arc transitive Cayley graphs and flag-transitive projective planes (Proc. Amer. Math. Soc. 133, 2005；原文文献 [4])](https://doi.org/10.1090/s0002-9939-04-07549-5)（2005）：问题 3 与射影平面猜想之间的桥：非 Desargues 旗传递射影平面存在，等价于二面体群上一种很特殊的弧传递正规 Cayley 图存在。
  > It is then shown that the existence of a flag-transitive non-Desarguesian projective plane is equivalent to the existence of a very special arc transitive normal Cayley graph of a dihedral group.
- [Xia: New necessary conditions for the existence of finite non-Desarguesian flag-transitive projective planes (arXiv:1707.05486；European J. Combin. 2023, doi:10.1016/j.ejc.2023.103687)](https://arxiv.org/pdf/1707.05486)（2023）：猜想的陈述，以及 Feit 已验证到阶 14400008。
  > Conjecture 1.1. Every finite flag-transitive projective plane is Desarguesian. Conjecture 1.1 has been verified by Feit [4] for finite flag-transitive projective planes of order up to 14400008.
- [Xia: New necessary conditions for the existence of finite non-Desarguesian flag-transitive projective planes (arXiv:1707.05486；European J. Combin. 2023, doi:10.1016/j.ejc.2023.103687)](https://arxiv.org/pdf/1707.05486)（2023）：Xia 的原话是该猜想「直到最近」一直完全开放；这里的「最近」指的是把它化为差集不存在性问题之后的进展（包括该文自己的必要条件），不是说猜想已被解决，见下一条。
  > However, the conjecture has been “wide open” [5] up until recently.
- [Xia: New necessary conditions for the existence of finite non-Desarguesian flag-transitive projective planes (arXiv:1707.05486；European J. Combin. 2023, doi:10.1016/j.ejc.2023.103687)](https://arxiv.org/pdf/1707.05486)（2023）：同一篇论文第 5 节：要证实猜想还需先证明作者新提的两个猜想（方程组无解）之一，即猜想在该文之后仍未证明。
  > By Theorem 1.3, an affirmative answer to either of the above two conjectures will imply the nonexistence of finite non-Desarguesian flag-transitive projective plane and hence confirm Conjecture 1.1.
- [Xia: New necessary conditions for the existence of finite non-Desarguesian flag-transitive projective planes (arXiv:1707.05486；European J. Combin. 2023, doi:10.1016/j.ejc.2023.103687)](https://arxiv.org/pdf/1707.05486)（2023）：成书后的进展：反例的阶必须满足 n≡8 (mod 24) 且 n>8，v=n²+n+1 为素数。
  > Theorem 1.3. If there exists a finite non-Desarguesian flag-transitive projective plane of order n with v points, then v = n2 + n + 1 is prime with n ≡ 8 (mod 24) and n > 8
- [Dave Goel: Xia's equations for the Higman–McLaughlin (1961) conjecture: exact solution counts when the norm equation is replaced by its sum, and other miscellanea (Hexagon 预印本 hexagon:2611.00916v1，2026-11-29)](https://hexagonmath.org/2611.00916v1)（2026）：2026 年 11 月的手稿仍把它表述为未证明的猜想（手稿标注为人写与 AI 生成混合，只用来说明现状）。
  > Every known finite flag-transitive projective plane is Desarguesian, and it is an old conjecture, first mentioned by Higman and McLaughlin in 1961, that there are no others.
- [Li, Wang, Xia: The Exact Factorizations of Almost Simple Groups (arXiv:2012.09551；J. London Math. Soc. 108, 2023)](https://arxiv.org/abs/2012.09551)（2023）：问题 1 的里程碑：几乎单群恰当因子分解的分类。
  > This paper presents a classification of exact factorizations of almost simple groups, which has been a long-standing open problem initiated around 1980 by the work of Wiegold-Williamson, and significantly progressed by Liebeck, Praeger and Saxl in 2010.
- [Feng, Li, Li, Wang, Xia: A complete classification of solvable factors of almost simple groups (arXiv:2407.12416，预印本)](https://arxiv.org/abs/2407.12416)（2024）：问题 1 的里程碑：可解因子的分类完成，并补上恰当因子分解的最后一种情形（预印本自述）。
  > This completes the classification of solvable factors in factorizations of almost simple groups, finishing the program initiated in [Memoirs of the AMS, 279 (2022), no.~1375] and [Advances in Mathematics, 377 (2021), 107499]. In particular, it resolves the final remaining case in the long-standing problem of determining exact factorizations of almost simple groups.
- [Burness, Li: On solvable factors of almost simple groups (arXiv:1910.00644；Advances in Mathematics 377, 2021)](https://arxiv.org/abs/1910.00644)（2021）：这批工作研究的正是原文问题 1 第 ① 种情形：两个因子都无核的因子分解。
  > A (nontrivial) factorization of $G$ is an expression of the form $G=HK$, where the factors $H$ and $K$ are core-free subgroups.
- [Burness, Li: On solvable factors of almost simple groups (arXiv:1910.00644；Advances in Mathematics 377, 2021)](https://arxiv.org/abs/1910.00644)（2021）：问题 1 的里程碑：带可解因子的恰当因子分解已定出。
  > in this paper we compute a sharp lower bound on the order of a solvable factor of every almost simple group and we determine the exact factorizations with a solvable factor.
- [Li, Xia: Factorizations of almost simple groups with a solvable factor, and Cayley graphs of solvable groups (arXiv:1408.0350；Mem. Amer. Math. Soc. 279, no. 1375, 2022)](https://arxiv.org/abs/1408.0350)（2022）：问题 1、2 共同的里程碑：带可解因子的因子分解分类，以及可解群上 s-弧传递 Cayley 图的刻画。
  > A classification is given for factorizations of almost simple groups with at least one factor solvable, and it is then applied to characterize $s$-arc-transitive Cayley graphs of solvable groups, leading to a striking corollary: Except the cycles, every non-bipartite connected 3-arc-transitive Cayley graph of a solvable group is a cover of the Petersen graph or the Hoffman-Singleton graph.
- [Deng, Li, Yu: On 2-Arc-Transitive Cayley Graphs of Nonabelian Characteristically Simple Groups (arXiv:2610.33978，预印本)](https://arxiv.org/pdf/2610.33978)（2026）：问题 2 的现状（2026 年 10 月）：循环群、二面体群、交换群已有分类，非交换单群已有刻画。
  > classification results have been obtained for cyclic, dihedral and finite abelian groups [1, 10, 21, 29]. Li, Wang and Xia characterized s-arc-transitive Cayley graphs of finite nonabelian simple groups [23].
- [Deng, Li, Yu: On 2-Arc-Transitive Cayley Graphs of Nonabelian Characteristically Simple Groups (arXiv:2610.33978，预印本)](https://arxiv.org/pdf/2610.33978)（2026）：问题 2 仍在进行：非交换特征单群上 2-弧传递 Cayley 图的一般结构还没有定出。
  > However, these results mainly concern simple groups or graphs of small valencies, and the general structure of 2- arc-transitive Cayley graphs of finite nonabelian characteristically simple groups remains to be determined.

备注：1) 整篇的 kind 按 008 的先例记 question：三个问题里两个是方向（子问题记 open_direction），一个可判真假（记 unsolved），整篇按规程取 unsolved。2) 推断（非来源原话）：问题 3 仍开放这一结论，是由「旗传递射影平面猜想仍开放」加上原文自己给出的等价关系推出的；Li 2005 的摘要只说等价于二面体群上一种特殊的弧传递正规 Cayley 图存在，没有出现「直径」二字，用直径表述的等价关系以原文为准，论文正文没有读到（AMS 页面被拦）。还用到一个来自 Xia 论文命题 1.2 的事实：非 Desargues 旗传递平面的点数 n²+n+1 必为素数且 n>8，所以问题 3 的范围正好覆盖全部可能的反例。3) 没有查到 2024–2026 年声称证明或否证该猜想的论文或预印本；Hexagon 上 2026-11 的两份同题手稿（2611.00915、2611.00916）只读了后一份的摘要页，它讨论 Xia 方程组的解数和小 n 的计算验证。4) Li–Wang–Xia 关于非交换单群上 s-弧传递 Cayley 图的论文、Liebeck–Praeger–Saxl 2010 年的专著（原文文献 [7]）没有单独抓取，分别只见于 Deng–Li–Yu 的引言和 Li–Wang–Xia 的摘要。5) Li 2005 一条引的是 Crossref 收录的摘要（Crossref 记的年份是 2004，在线发表；卷期是 2005 年 133 卷，按原文文献表写 2005）。Xia 一条的年份按期刊发表年写 2023，引文取自 arXiv 上的最新版 PDF。7) 把握记 medium：猜想开放这一点证据充分；问题 1、2 的进展只取了我能抓到摘要的几篇，不是这两个方向的完整综述。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/021.json`](../data/status/math/021.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
