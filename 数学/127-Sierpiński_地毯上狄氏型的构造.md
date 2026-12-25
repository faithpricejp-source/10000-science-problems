# Sierpiński 地毯上狄氏型的构造

Construction of The Dirichlet Form on Sierpiński Carpet

《10000 个科学难题·数学卷》第 127 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

Sierpiński 地毯是把正方形九等分、挖掉中间一块、再对剩下的八块无限重复得到的图形。要在这种没有光滑结构的图形上谈“热怎样扩散”，需要一个叫狄氏型的能量。1989 年起 Barlow 与 Bass 用随机过程的办法造出来了；原文问的是能不能只用分析方法做到，并提了三个问题。第一问（纯分析地构造能量）和第三问（用分析方法得到热扩散的上下界估计）已经做到：Grigor'yan 与 Yang 的论文 2019 年发表，后来别的小组又给出更一般的分析构造。第二问里最具体的一项，即求出表示扩散快慢的游动维数，仍没有解决：它的精确值至今不知道，只有上下界和数值。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 纯分析地构造局部狄氏型 | 已解决 | Grigor'yan 与 Yang（Trans. Amer. Math. Soc. 372 (2019) 3985–4030，预印本 2017 年）对标准平面地毯做到，论文写明这是 J. Hu 明确提出过的公开问题。Cao–Qiu（2024 年发表）、Kigami（2023 年专著）等另给分析构造，覆盖更多分形。高维的一般广义地毯有 Murugan 2026 年 12 月的预印本，尚未评审。 |
| 定义域的刻画与游动维数 | 未解决 | 定义域一半：等于临界指数处的 Besov 型空间；有热核估计时成书前已知，2019 年发表的论文给出不用热核的直接证明。游动维数一半：可写成 log(8ρ)/log 3，但 ρ 的精确值仍不知道，只有 7/6 到 3/2 的严格界和约 1.2515 的数值。 |
| 用分析方法得到热核的（次）Gauss 估计 | 已解决 | 估计本身由 Barlow 与 Bass 在成书前用概率方法得到。Grigor'yan 与 Yang 从自己构造的狄氏型出发，用电阻估计和格林函数给出另一个证明（定理 2.8）；Kigami 2023 年的专著在更一般的框架里也得到次 Gauss 型估计。 |

**目前进展到哪一步**：（1）构造：Grigor'yan 与 Yang 用非局部的能量逼近，给出标准地毯上自相似局部狄氏型的纯分析构造；Cao 与 Qiu用另一条分析路线处理小方块可以不对齐网格的平面地毯，论文 2024 年发表；Kigami 2023 年的专著用“传导齐性”框架统一处理一大类自相似集。Murugan 2026 年 12 月的预印本称对所有广义 Sierpiński 地毯（包括高维的）都给出了分析证明，其中热核一步依赖 Eriksson-Bique 2026 年关于电阻猜想的预印本，都还没有经过同行评审。（2）定义域：Grigor'yan 与 Yang 不用热核估计，直接证明定义域就是临界指数处的一个 Besov 型函数空间；这个刻画本身在有热核估计的前提下成书前就知道。（3）游动维数：等于 log(8ρ)/log 3，ρ 是电阻的放大倍数，严格的界是 7/6 ≤ ρ ≤ 3/2，数值在 1.25147 与 1.25149 之间，精确值未知；Kajino 2020 年给出它大于 2 的初等证明，适用于所有广义地毯。（4）相关进展：对称的狄氏型在相差常数倍的意义下唯一（Barlow、Bass、Kumagai、Teplyaev，预印本 2008 年 12 月）；近年推广到 p 次能量，Yang 2026 年 10 月的预印本称标准地毯上的自相似 p 能量唯一。

**来源**

- [Grigor'yan, Yang: Local and Non-Local Dirichlet Forms on the Sierpiński Carpet（Trans. Amer. Math. Soc. 372 (2019) 3985–4030；摘要）](https://arxiv.org/abs/1706.03318)（2018）：一手来源：第一问的解决。
  > We give a purely analytic construction of a self-similar local regular Dirichlet form on the Sierpiński carpet
- [Grigor'yan, Yang（同上，arXiv v2，引言）](https://arxiv.org/pdf/1706.03318)（2018）：这正是原文的问题；文献 [26] 是 J. Hu 2013 年由科学出版社出版的分形分析书。
  > has been open until now and was explicitly raised by Hu [26]
- [Grigor'yan, Yang（同上，第 2 节，定理 2.8 之前）](https://arxiv.org/pdf/1706.03318)（2018）：一手来源：第三问，用分析方法得到次 Gauss 热核估计。
  > we give an alternative proof of sub-Gaussian heat
- [Grigor'yan, Yang（同上，第 12 节）](https://arxiv.org/pdf/1706.03318)（2018）：热核估计的证明走的是分析路线。
  > Then, we follow a standard analytic approach as follows. First, we obtain Green function
- [Grigor'yan, Yang（同上，定理 2.7 之后）](https://arxiv.org/pdf/1706.03318)（2018）：定义域等于 Besov 型空间的直接证明；随后说明在有热核估计的前提下早有同类刻画。
  > We give a direct proof of this theorem using (7) and thus avoiding heat kernel estimates
- [Murugan: Poincaré inequalities on generalized Sierpiński carpets (arXiv:2612.16067)](https://arxiv.org/pdf/2612.16067)（2026）：作者以外的学者把 Grigor'yan–Yang 列为 Kusuoka–Zhou 之后的“分析构造”。
  > of Grigor’yan and Yang [15], Shimizu [29], and the author and Shimizu [25]
- [Murugan（同上，引言）](https://arxiv.org/pdf/2612.16067)（2026）：基线：1992 年 Kusuoka–Zhou 的构造仍用到概率论证，不算纯分析。
  > for the approximating graphs, whose verification in their work uses probabilistic arguments
- [Murugan（同上，引言）](https://arxiv.org/pdf/2612.16067)（2026）：最新进展：声称覆盖全部广义地毯（预印本，依赖另一份预印本）。
  > we obtain a construction valid for all GSCs
- [Cao, Qiu: Dirichlet forms on unconstrained Sierpinski carpets（Probab. Theory Related Fields 189 (2024) 613–657；arXiv:2104.01529）](https://arxiv.org/pdf/2104.01529)（2021）：另一个小组独立的纯分析构造，标准地毯是其特例。
  > Our approach is purely analytic.
- [Kigami: Conductive homogeneity of compact metric spaces and construction of p-energy（Mem. Eur. Math. Soc. 5, 2023；arXiv:2109.08335）](https://arxiv.org/pdf/2109.08335)（2021）：又一家在一般框架里得到狄氏型和次 Gauss 型热核估计，所处理的类包括 Sierpiński 地毯。
  > we show a sub-Gaussian type heat kernel estimate for the diffusion
- [Yang: Local and Non-Local Dirichlet Forms on the Sierpiński Gasket and the Sierpiński Carpet（比勒费尔德大学博士论文）](https://arxiv.org/pdf/1901.06897)（2019）：决定游动维数的参数 ρ 的精确值未知；随后列出 [7/6, 3/2] 的界和 [1.25147, 1.25149] 的数值。
  > whose exact value remains still unknown
- [Kajino: An elementary proof that walk dimension is greater than two for Brownian motion on Sierpiński carpets (arXiv:2005.02524)](https://arxiv.org/abs/2005.02524)（2020）：游动维数方面的进展：大于 2 的初等证明。
  > the walk dimension of the Brownian motion on an arbitrary generalized Sierpiński carpet is greater than two
- [Barlow, Bass, Kumagai, Teplyaev（J. Eur. Math. Soc. 12 (2010) 655–701）](https://arxiv.org/abs/0812.1802)（2008）：唯一性；预印本 2008 年 12 月，属成书时的基线。
  > there exists only one local regular Dirichlet form on a generalized Sierpinski carpet that is invariant with respect to the local symmetries of the carpet
- [Yang: On the uniqueness of p-energy on the Sierpiński carpet (arXiv:2610.26720)](https://arxiv.org/abs/2610.26720)（2026）：2026 年的后续进展。
  > the self-similar $p$-energy on the Sierpiński carpet is unique, up to multiplication by a positive constant

备注：原文把三个问题明确列为“公开问题”，逐条立为子问题；引言里“是否可以用简单的分析方法得到类似结果”是总问，不单列。
第一问记 solved 按标准平面地毯判。原文写“Sierpiński 地毯等分形”，没有限定范围：按最宽的读法（所有无限分枝分形，或包括高维海绵）还没有全部做到，高维的一般情形目前只有 Murugan 的预印本；若按这种读法，本条应降为 partially_solved，整篇仍是部分解决。这是最容易被反对的一点。
第三问的读法：地毯热核的次 Gauss 估计本身是 Barlow–Bass 成书前的结果，原文自己也说了，所以这一问只能读作“用分析方法怎样得到”。若读作“估计是否成立”，则成书前已有答案。
第二问记 unsolved 从严：原文“特别地”点出的游动维数没有求出来。定义域一半如果单列，在有热核估计的前提下成书前就有刻画（Grigor'yan–Yang 引了 2003 年等的三篇文献），所以不拿它来抬高这一条。2019 年之后没有再查到明说“精确值未知”的句子，也没有查到有人声称求出；这一条依据的是 2019 年公开的博士论文。
基线：Kusuoka 与 Zhou 1992 年已用逼近图构造出狄氏型，原文没有提到；后来的文献说它的关键一步仍用概率论证，所以不算纯分析的解决。没有查到 2009 年 5 月以前的纯分析构造。
Grigor'yan–Yang 引的 J. Hu 是否就是撰稿人胡家信，是核查者按姓名和研究方向的推断，未经人核对（书名为 An introduction to the fractal analysis，科学出版社）。
“高斯估计”原文用词是 Gauss 估计，文献通称次 Gauss（sub-Gaussian），因为游动维数大于 2。
Cao–Qiu 的发表信息取自 Murugan 的文献表，读的是 arXiv 稿。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/127.json`](../data/status/math/127.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
