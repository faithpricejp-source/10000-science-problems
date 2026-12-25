# 薛定谔 (Schrödinger) 方程中的孤立子猜想

The Solution Resolution Conjection in Schrödinger Equations

《10000 个科学难题·数学卷》第 166 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 high）

非线性薛定谔方程描述许多相互作用的粒子或光波。有的解会越摊越薄直到消失（散射），有的解像一个稳定的波包一直走下去（孤立子）。孤立子猜想说：对大部分初值，只要解一直存在，时间足够长以后，它总会分成有限个互相远离的孤立子，再加上一个散射部分。原文说只有一维情形（方程可以用逆散射精确求解）有满意答案，高维没有办法。至今仍然如此：立方薛定谔方程在二维以上的这个猜想没有被证明，也没有被否定，2026 年的专业论文仍称它是主要的公开难题；成书后的进展在别的方程和较弱的说法上。

**目前进展到哪一步**：（1）散焦的一半：二维散焦立方方程（质量临界）的所有平方可积初值都整体存在并散射，由 Dodson 证明（2010 年 6 月贴出）；散焦方程没有孤立子，这属于原文另行说明的「整体存在性和散射」课题，不触及聚焦情形的猜想。（2）薛定谔型的别的方程：Kim、Kwon、Oh 证明等变自对偶 Chern–Simons–Schrödinger 方程的孤立子分解（2022 年贴出，2025 年发表）。（3）较弱的「速度层面」的分解：Jia 2026 年 8 月的预印本证明，五维以上某一个临界幂次的聚焦方程，在能量范数有界时，解在有限多个任意窄的时空锥之外散射；锥内是不是孤立子仍不知道。Hassell、Jia、Wu 2026 年 10 月的预印本在三维对一类混合非线性项给出锥外散射的条件判据，并把「弱孤立子分解」写成猜想。（4）2026 年 12 月 Forlano、Höfer、Tolomeo 研究的是一维环面上吉布斯测度的统计类比，作者说不直接处理这个猜想。能量临界波动方程等别的方程上已有完整的孤立子分解定理，但方法没有移到原文的立方薛定谔方程上。

**来源**

- [Hassell, Jia, Wu: Scattering in spacetime cones for the nonlinear Schrödinger equation (arXiv:2610.29265)](https://arxiv.org/pdf/2610.29265)（2026）：2026 年 10 月：除可积的一维情形外，多数非线性薛定谔方程的孤立子分解所知甚少。
  > Little is known about this question for most nonlinear
- [Forlano, Höfer, Tolomeo: Soliton condensation for focusing NLS. Part II (arXiv:2612.22922)](https://arxiv.org/pdf/2612.22922)（2026）：2026 年 12 月：仍称孤立子分解猜想是色散方程领域的主要公开问题之一。
  > One of the major open problems in the field of
- [Forlano, Höfer, Tolomeo（同上）](https://arxiv.org/pdf/2612.22922)（2026）：作者明说不直接处理猜想，只做统计类比。
  > Since the soliton resolution conjecture is an extremely difficult problem, we do not try to tackle it directly.
- [Jia: Scattering for the focusing H^{1/2}-critical nonlinear Schrödinger equation with large data (arXiv:2608.20072)](https://arxiv.org/abs/2608.20072)（2026）：五维以上某临界幂次：速度层面的弱分解。
  > scatters outside finitely many arbitrarily small spacetime cones.
- [Jia（同上，注 1.6）](https://arxiv.org/pdf/2608.20072)（2026）：锥内不散射的部分是什么仍不清楚，没有得到完整的孤立子分解。
  > characterizing all possibilities of non-scattering solitons remains a very difficult step
- [Kim, Kwon, Oh: Soliton resolution for equivariant self-dual Chern-Simons-Schrödinger equation in weighted Sobolev class (Amer. J. Math. 147 (2025))](https://arxiv.org/abs/2202.07314)（2022）：薛定谔型的另一个方程上证明了孤立子分解。
  > every maximal solution decomposes into at most one modulated soliton and a radiation.
- [Dodson: Global well-posedness and scattering for the defocusing, L²-critical, nonlinear Schrödinger equation when d = 2 (arXiv:1006.1375v1)](https://arxiv.org/abs/1006.1375v1)（2010）：二维散焦立方方程的解全部散射（成书后贴出）。
  > globally well-posed and scattering
- [Chatterjee: Invariant measures and the soliton resolution conjecture (arXiv:1203.4027v3)](https://arxiv.org/pdf/1203.4027)（2013）：成书后不久的文献对现状的说法与原文一致：只有一维立方可积情形有办法。
  > The only case where one can give a heuristic treatment is when d = 1 and p = 3, where the NLS is completely integrable

备注：判法：原文只提出一个未决命题（孤立子猜想在高维成立），「问题的提法需要更精确化」「对这个吸引子几乎没有任何的了解，接下来如何做还不是很清楚」是同一问题没有解决的表现，没有单列。原文说一维已有满意答案，不单列。
为什么不记部分解决：没有一个文献里有自己名字、又属于原方程 (4) 高维情形的弱形式被证明。「弱孤立子分解猜想」（只要求有限多个方向之外散射）是 Hassell–Jia–Wu 2026 年才写下的名字；他们自己说 Jia 对五维以上某临界幂次证了它，但那不是立方方程，又只是几个月前的预印本，所以只写进进展。另一种读法：原文方程 (4) 带 ± 号，散焦那一半在二维由 Dodson 完全解决（那里没有孤立子，解全部散射）；若把散焦二维单列，整篇会成部分解决。没有这样做，因为原文把整体存在性和散射明确列为与孤立子猜想不同的课题。
检索中另凭记忆试过 math/0402130 和 1604.07323 两个编号，打开后与引用目的不符，未用作证据。没有查到 2025–2026 年由 AI 系统声称解决此猜想的稿件。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/166.json`](../data/status/math/166.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
