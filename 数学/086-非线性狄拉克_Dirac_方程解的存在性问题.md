# 非线性狄拉克 (Dirac) 方程解的存在性问题

Existence of Solutions to Nonlinear Dirac Equations

《10000 个科学难题·数学卷》第 86 篇。原文不在本仓库，下面是核查记录。

> **现状**：开放方向（无明确判据）（核查日期 2026-12-25，把握 medium）

狄拉克方程本是描述电子的方程，几何学家把它搬到弯曲空间上。原文问的是：当方程带非线性项时，解在什么情况下一定存在？分三块：无限伸展的空间、带边界的空间、与「映射」耦合在一起的方程组（狄拉克调和映射）。三块都只说要建立「一般」的存在性结果，没有指定哪类方程、哪类空间，定不出哪一天算做完，所以按研究方向处理。成书后进展不少：带边界时的线性方程有了系统的存在唯一性估计；闭流形上的狄拉克调和映射有了指标理论造出的大批解；2026 年又有预印本造出闭环面上真正耦合的解，并对环面到曲面的情形给出完整判据。但普遍适用的存在性定理仍没有。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1：非紧流形上非线性狄拉克方程的一般解 | 开放方向（无明确判据） | 成书前，欧氏空间上已有不要求位势有周期性的变分存在性结果（Ding–Wei 2008）。成书后的工作集中在具体方程：二维临界立方方程有无穷多对称解（Borrelli，2021），三维幂次型方程有能量基态并证明了非相对论极限（Chen–Ding–Guo，2025 预印本）。没有查到覆盖一般非紧流形的统一理论。 |
| 问题 2：非线性狄拉克方程的边值问题 | 开放方向（无明确判据） | 原文作者陈群与 Jost、孙林林、朱苗苗合作，对线性狄拉克方程的一类局部边值问题（手征、MIT 袋、J 边界条件）建立了 Lᵖ 框架下的估计和存在唯一性（2017 预印本，2019 年发表于 J. Eur. Math. Soc.），并用于狄拉克调和映射热流。非线性情形有超二次增长的耦合狄拉克系统在手征边界条件下的存在性（Yang–Li，2022 预印本）等结果，各自只针对特定的非线性项。 |
| 问题 3：含狄拉克方程的耦合方程组（狄拉克调和映射） | 开放方向（无明确判据） | Ammann–Ginoux 用指标定理，从已有的调和映射出发造出大批解，但这些解「不耦合」：映射本身仍是调和映射。Ammann 2022 年指出，还没有文献证明闭流形上存在真正耦合的解，并证明一般情形下解都不耦合。2026 年 10–11 月 Jost–Zhu 的预印本造出了闭环面到非平坦曲面的耦合解，并给出环面到闭定向曲面情形下哪些同伦类有耦合解的充要条件。带边界情形，2026 年 9 月 Branding–Ginoux 用带边指标理论给出较一般的存在性结果。别的源流形、高维情形仍没有一般定理。 |

**目前进展到哪一步**：从 2009 年到 2026 年的里程碑：（1）带边流形上线性狄拉克方程的 Lᵖ 估计与存在唯一性系统建立，狄拉克调和映射热流在有边界的曲面上得到存在性结果，而闭流形上至今只有短时间存在性。（2）狄拉克调和映射：闭流形上从只有少数显式例子，到指标理论的成批构造（不耦合），再到 2026 年环面到曲面的耦合解完整判据（预印本，未评审）。（3）非紧情形：对平面、三维空间上的具体幂次型方程有了基态、无穷多解和非相对论极限等结果。普遍的困难没有变：能量泛函上下都无界，证明调和映射存在的多数办法用不上。

**来源**

- [Branding, Ginoux: Dirac-harmonic maps from manifolds with boundary via index theory (arXiv:2609.24551)](https://arxiv.org/abs/2609.24551)（2026）：2026 年 9 月专家仍称一般存在性是难题；同文给出带边情形的较一般结果。
  > Since they arise as critical points of an unbounded energy functional, it is a challenging task to establish general existence results.
- [Branding, Ginoux（同上，正文）](https://arxiv.org/pdf/2609.24551)（2026）：热流方法在闭流形上的现状。
  > In the closed case only short-time existence could be achieved up to now
- [Branding, Ginoux（同上，正文）](https://arxiv.org/pdf/2609.24551)（2026）：Ammann–Ginoux 的指标理论构造及其局限。
  > The Dirac-harmonic maps obtained via this approach are uncoupled in the sense that all terms in the Euler-Lagrange equations vanish independently.
- [Ammann: Are all Dirac-harmonic maps uncoupled? (arXiv:2209.03074)](https://arxiv.org/pdf/2209.03074)（2022）：到 2022 年，闭流形上耦合解是否存在仍不清楚。
  > It thus remains questionable whether coupled Dirac-harmonic maps with closed domain actually exist.
- [Jost, Zhu: A complete existence criterion for coupled Dirac-harmonic maps from tori to surfaces (arXiv:2611.38279)](https://arxiv.org/abs/2611.38279)（2026）：环面到闭定向曲面情形的耦合解存在判据（2026-11-27 预印本）。
  > each such class contains sequences of solutions with unbounded map energies. For targets of genus at least two, both conditions are automatic, so every homotopy class occurs.
- [Jost, Zhu: Coupled Dirac-harmonic maps from closed spin tori (arXiv:2610.09754)](https://arxiv.org/pdf/2610.09754)（2026）：闭环面上耦合解的构造（2026 年 10 月预印本）。
  > We prove general existence results for coupled Dirac-harmonic maps from closed spin tori.
- [Chen, Jost, Sun, Zhu: Estimates for solutions of Dirac equations and an application to a geometric elliptic-parabolic problem (arXiv:1707.03151)](https://arxiv.org/abs/1707.03151)（2017）：原文作者参与的线性边值问题估计与存在唯一性。
  > we derive a general existence, uniqueness and regularity theorem for solutions of Dirac equations with such boundary conditions.
- [Yang, Li: On coupled Dirac systems under boundary condition (arXiv:2201.09426)](https://arxiv.org/abs/2201.09426)（2022）：非线性边值问题在特定增长条件下的存在性。
  > the solutions existence results of the coupled Dirac systems are obtained for nonlinearity with superquadratic growth rates.
- [Ding, Wei: Stationary states of nonlinear Dirac equations with general potentials (Rev. Math. Phys. 2008)](https://doi.org/10.1142/s0129055x0800350x)（2008）：问题 1 的成书前基线：欧氏空间上一般位势的定态存在性。
  > both without periodicity assumptions, via variational methods.
- [Borrelli: Symmetric solutions for a 2D critical Dirac equation (arXiv:2010.04630)](https://arxiv.org/pdf/2010.04630)（2021）：非紧情形的具体进展。
  > In this paper we prove the existence of infinitely many (distinct) symmetric solutions, using variational methods
- [Chen, Ding, Guo: Existence and nonrelativistic limit of ground states to nonlinear Dirac equation (arXiv:2507.11203)](https://arxiv.org/abs/2507.11203)（2025）：非紧情形的近年进展：三维幂次型方程的能量基态。
  > We establish the existence of energy ground states and demonstrate that as the speed of light approaches infinity

备注：记 direction 的理由：三个「问题」要的都是「一般」存在性结果，原文没有限定非线性项、空间或同伦类，定不出完成判据。最容易被反对的是问题 3，它写出了具体方程组 (3)；但原文只说要「一般存在性定理」，没有说在哪类 M、N、哪个同伦类里存在，而且旋量取零、映射取调和映射就是平凡解，非平凡解原文自己说已有一批。若把问题 3 当具体问题，它是 unsolved，整篇随之变 unsolved。Jost–Zhu 的环面判据只覆盖源为环面、靶为闭定向曲面的情形，又是几周前的预印本，写进进展，不当作问题 3 已解决。
基线：Ding–Wei 2008 只读到摘要，摘要说的是位势不要求周期性，没有说解是否有空间对称性，所以不能据此说问题 1 成书前已有答案。Wen–Zhao 2024 年关于手征边界条件的论文（J. Geom. Anal.）因 Springer 返回 503 没有读到，没有引用。彭罗斯不等式、超对称 Yang–Mills 是背景，不单列。Chen–Jost–Sun–Zhu 2019 年发表于 JEMS，依据是检索到的题录。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/086.json`](../data/status/math/086.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
