# 玻尔兹曼 (Boltzmann) 方程的流体动力学极限

Fluid Dynamical Limits of The Boltzmann Equation

《10000 个科学难题·数学卷》第 152 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

气体既可以用分子的统计分布来描述（Boltzmann 方程），也可以当成连续的流体来描述（Euler、Navier-Stokes 方程）。当分子两次碰撞之间走的距离相对于容器小到可以忽略时，前一种描述应当变成后一种，难的是严格证明。原文说了两件没做到的事。第一，流体里出现激波、解不再光滑时，怎样证明 Boltzmann 方程的解趋于可压缩 Euler 方程的（满足熵条件的）弱解：一般情形仍未解决，已证的是一维、几个波按固定样式组合的情形；2026 年 12 月 22 日刚有一份预印本称证明了一维小幅扰动的一般情形。第二，壁面冷热不均会带动稀薄气体流动，这类普通流体方程解释不了的现象当时缺少严格理论：现在有了一部分，Esposito、Guo、Marra、Wu 对三维容器、壁温变化较小的情形严格证明了相应的「幽灵效应」方程，论文已正式发表。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 从 Boltzmann 方程到可压缩 Euler 方程满足熵条件的弱解的极限 | 未解决 | 一般弱解（高维、大幅度）仍开放。成书后证了一维 Riemann 问题的若干组合：Huang、Yi Wang、Yong Wang、Yang 2011 年贴出的论文处理稀疏波、接触间断和激波的叠加；Choe、Kang、Kim 2026 年 5 月的预印本处理一般的小强度组合，包括两个激波夹一个接触间断。Chen 与 Kim 2026 年 12 月 22 日的预印本称对一维、小全变差的一般初值证明了极限，包括激波的形成和相互作用；贴出只有 3 天，且只限一维小扰动。 |
| thermal creep flow 等经典流体方程不能描述的现象的严格数学理论 | 部分解决 | 已不再是空白。Esposito、Guo、Marra、Wu 证明：三维有界区域、壁面漫反射、壁温变化小但不随 Knudsen 数趋于零时，定常 Boltzmann 方程的解趋于带「幽灵」项的流体方程组，论文发表在 CPAM。此前原文作者与合作者在平板对称的特殊设定下给出过例子。壁温变化较大、非凸区域的边界层等仍未解决。 |

**目前进展到哪一步**：（1）带激波的 Euler 极限：一维 Riemann 解的组合逐步证完；Chen–Kim 2026 年 12 月 22 日的预印本称解决了 Golse 明确提出过的一维小全变差初值的问题，若经同行确认，是这条路上最大的一步，但高维和大幅度仍不在内。（2）光滑的 Euler 解：激波形成之前的极限成书前后都有结果。（3）thermal creep 与幽灵效应：Esposito 等人对三维有界区域、小壁温变化给出严格证明；I-Kun Chen 与 Kai-Li Wang 2026 年 2 月的预印本在有界凸区域里证明气体总流量指向热端。（4）从分子动力学直接到流体方程：Deng、Hani、Ma 2025 年 3 月的预印本从硬球系统出发，经 Boltzmann 方程推出可压缩 Euler 和不可压缩 Navier-Stokes-Fourier 方程，限于流体方程解正则的情形。

**来源**

- [Chen, Kim: Gas Dynamics from the Boltzmann Equation（arXiv:2612.37304，2026-12-22，引言）](https://arxiv.org/pdf/2612.37304)（2026）：带激波的极限在 2026 年 12 月之前仍被当作公开问题，连一维小全变差的情形也是。
  > The derivation of global small-BV solutions of the compressible Euler equations from the Boltzmann equation was explicitly posed as an open problem by Golse
- [Chen, Kim（同上）](https://arxiv.org/pdf/2612.37304)（2026）：该稿声称的范围：只限一维、小全变差。
  > The present work answers these questions in the affirmative within the one-dimensional small- BV regime.
- [Choe, Kang, Kim: Hydrodynamic Limit of the Boltzmann Equation toward Generic Riemann Solutions with Shocks（arXiv:2605.24392，2026-05-23，第 2 版 08-19）](https://arxiv.org/abs/2605.24392)（2026）：一维 Riemann 解的情形，预印本。
  > To the best of our knowledge, this is the first rigorous result on the hydrodynamic limit towards generic Riemann solutions containing shocks
- [Huang, Wang, Wang, Yang: The Limit of the Boltzmann Equation to the Euler Equations for Riemann Problems（arXiv:1109.6751）](https://arxiv.org/abs/1109.6751)（2011）：这一句说的就是 Knudsen 数趋于零时 Boltzmann 方程到可压缩 Euler 方程的收敛；论文在 Riemann 解的设定下证明了激波、稀疏波、接触间断叠加的情形。原文作者是作者之一。
  > has been a long standing open problem in the kinetic theory
- [Esposito, Guo, Marra, Wu: Ghost effect from Boltzmann theory（Comm. Pure Appl. Math.，2025 年在线，79 (2026) 558–675；摘要）](https://doi.org/10.1002/cpa.70017)（2025）：经评审的主要结果；上一句说幽灵效应的数学有效性一直是公开问题。
  > We settle this open question in affirmative if the temperature variation is small but finite
- [Esposito, Guo, Marra, Wu（同上，预印本正文）](https://arxiv.org/pdf/2301.09427)（2023）：幽灵效应与原文点名的 thermal creep 是同一个壁面滑移机制引出的。
  > This boundary condition also predicts and explains that a dilute gas slips from colder to hotter regions (the thermal transpiration or thermal creep phenomenon) at the boundary.
- [Chen, Kim（同上，1.2 节）](https://arxiv.org/pdf/2612.37304)（2026）：作者以外的人把 Esposito 等人的结果当既成结果引用。
  > the ghost effect in non-isothermal stationary flows was rigorously justified in [33, 34]
- [Huang: Thermal creep flow for the Boltzmann equation（Chin. Ann. Math. Ser. B 36 (2015) 855–870；摘要）](https://journal.hep.com.cn/caoms/EN/10.1007/s11401-015-0980-y)（2015）：特殊设定下 thermal creep 的严格例子，来自与原文作者一方的合作。
  > The author gives an example to show this phenomenon rigorously in a special setting. This paper is completely based on the author’s recent work, jointly with Wang and Yang.
- [Chen, Chen, Liu, Sone: Thermal transpiration for the linearized Boltzmann equation（Comm. Pure Appl. Math. 60 (2007)；摘要）](https://doi.org/10.1002/cpa.20167)（2006）：基线：成书前已有线性化方程、高度稀薄气体的严格结果。
  > The phenomena of thermal transpiration due to the boundary temperature gradient is studied on the level of the linearized Boltzmann equation for the hard‐sphere model.
- [Wang, Chen: On thermal transpiration and thermomolecular pressure difference（arXiv:2602.21079，2026-02）](https://arxiv.org/abs/2602.21079)（2026）：近期进展，预印本。
  > In this article, we demonstrate the phenomenon of thermal transpiration in a bounded convex domain.
- [Deng, Hani, Ma: Hilbert's sixth problem: derivation of fluid equations via Boltzmann's kinetic theory（arXiv:2503.01800）](https://arxiv.org/abs/2503.01800)（2025）：从分子动力学到流体方程的整条推导。
  > we rigorously derive the fundamental PDEs of fluid mechanics, such as the compressible Euler and incompressible Navier-Stokes-Fourier equations, starting from the hard sphere particle systems undergoing elastic collisions

备注：整篇的部分解决只靠第二条撑着。它为什么算原文自己提出的未决问题：原文第（3）点整点讲的就是这些现象，并说其严格数学理论「至今完全是一个空白」，是原文列出的三个方面之一。记部分解决的依据是一个具体命题成了定理：幽灵效应方程在小壁温变化下的有效性，该论文称它此前是公开问题，后来的文献当既成结果引用。
最容易被反对的两点：一是「严格的数学理论」没有明确的完成判据，也可以把第二条看成研究方向，那样整篇变成未解决；二是 Esposito 等人处理的是整体的幽灵效应，与原文点名的 thermal creep flow 出自同一机制，但不是逐字同一个命题。
第二条的基线：原文「完全是一个空白」说得过满。Chen–Chen–Liu–Sone 2007 年已在线性化方程、高度稀薄的情形严格构造了这种流动，Esposito 等人的引言还提到几项一维的幽灵效应结果；它们都是特例，没有覆盖 Knudsen 数趋于零的三维问题，所以成书后的结果算成书后的进展。
第一条：Chen–Kim 的预印本只贴出 3 天、没有形式化，按规程只写进进展；而且即使成立也只是一维小扰动，原文没有点名这个情形，原文问的是一般弱解。Golse 把一维小全变差的情形单独列为公开问题，若将来经评审确认，可以考虑把第一条改记部分解决。Huang 等人 2011 年与 Choe 等人 2026 年都自称首次或成功处理一般组合，两者对初值和收敛方式的要求不同（后者强调不挖去初始时刻和激波附近的区域）。
成书前的特殊情形（Caflisch、Nishida、Ukai–Asano 的光滑解，Yu 2004 年的分片光滑激波解）原文已列。
没有单列的句子：第（2）点末尾「即便如此, 该解的唯一性和正则性还是一个大的公开问题」是让步从句，指的是不可压缩 Navier-Stokes 方程本身的问题，本卷第 153 篇专讲这个方程，这里没有核查；开头「对这些流体力学方程基本的适定性与正则性结果都仍旧没有解决」是说明为什么难。若把前一句单列，它只会多一条，不改变整篇状态（除非该问题已解决，那也仍是部分解决）。
Esposito 等人的论文只读了摘要和预印本引言；CPAM 的卷页来自 Chen–Kim 的文献表。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/152.json`](../data/status/math/152.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
