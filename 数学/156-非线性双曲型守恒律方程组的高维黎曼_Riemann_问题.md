# 非线性双曲型守恒律方程组的高维黎曼 (Riemann) 问题

Multi-dimensional Riemann Problems of Nonlinear Hyperbolic Systems of Conservation Laws

《10000 个科学难题·数学卷》第 156 篇。原文不在本仓库，下面是核查记录。

> **现状**：开放方向（无明确判据）（核查日期 2026-12-25，把握 high）

守恒律方程组描述气体、水流这类质量和动量守恒的运动。最简单的起始情形是：空间分成几块，每块里各量取常数，块与块之间突然跳变，看之后怎样演化，这叫黎曼问题。一维情形在 20 世纪 50 年代就有了基本答案，原文介绍的是二维和更高维的情形为什么难、为什么值得研究，没有提出一个能判对错的具体问题，所以记开放方向。成书后在简化的位势流模型上有实质进展：平面激波被斜坡反射、四道激波相互作用等几类二维问题证出了整体解。完整的气体动力学方程组几乎全未解决，三维以上全部开放。

**目前进展到哪一步**：（1）平面激波被斜坡反射（原文举的例子之一）：Chen 与 Feldman 2007 年已贴出大角度楔形的整体解，属成书前的基线；后来 Chen、Feldman、Xiang 2019 年给出了规则反射解在位势流方程的适当解类里的唯一性和对楔角的稳定性。（2）四道激波相互作用的二维黎曼问题：Chen、Cliffe、Huang、Liu、Wang 2023 年对位势流方程构造了整体解，并弄清了全部构型。（3）楔形气体向真空膨胀（与原文说的角状区域水坝坍塌同类）：2022 年的综述称Li 与 Zheng 已对等熵欧拉方程解决。（4）等熵欧拉方程组：Chen、Feldman、Xiang 2025 年证明，这几类问题的自模解在亚音速区里速度一般没有一阶平方可积的导数，结构比位势流复杂得多。（5）唯一性出了新问题：二维等熵欧拉方程组中，从一维间断初值出发的熵容许弱解可以不唯一；2025 年发表的结果对特制的压力律证明，单个接触间断也会这样。（6）还剩什么：2022 年的综述写明，其他类型的二维黎曼问题连典型方程组都“仍然完全开放”，完整欧拉方程组的二维黎曼问题几乎都没有解决，三维以上都还开放。

**来源**

- [Gui-Qiang G. Chen: Two-Dimensional Riemann Problems: Transonic Shock Waves and Free Boundary Problems（综述，arXiv:2204.00692）](https://arxiv.org/pdf/2204.00692)（2022）：完整欧拉方程组的二维黎曼问题几乎都未解决。
  > Almost all of these Riemann problems for the full Euler equations (2.1) with (2.3) are still unsolved.
- [Gui-Qiang G. Chen: Two-Dimensional Riemann Problems: Transonic Shock Waves and Free Boundary Problems（综述，arXiv:2204.00692）](https://arxiv.org/pdf/2204.00692)（2022）：二维其他类型仍完全开放；下文说三维以上也都开放。
  > The other types of 2-D Riemann problems are still wide open, even for the prototypes of hyperbolic systems of conservation laws as discussed in this paper.
- [Gui-Qiang G. Chen: Two-Dimensional Riemann Problems: Transonic Shock Waves and Free Boundary Problems（综述，arXiv:2204.00692）](https://arxiv.org/pdf/2204.00692)（2022）：楔形气体向真空膨胀的情形已解决（综述的说法，指 Li–Zheng 的两篇论文）。
  > another 2-D Riemann problem including the classical problem of the expansion of a wedge of gas into a vacuum for the isentropic Euler equations has also been solved
- [Chen, Cliffe, Huang, Liu, Wang: Global Solutions of the Two-Dimensional Riemann Problem with Four-Shock Interactions for the Euler Equations for Potential Flow (arXiv:2305.15224)](https://arxiv.org/abs/2305.15224)（2023）：位势流方程四激波情形的整体解。
  > We present a rigorous approach and related techniques to construct global solutions of the 2-D Riemann problem with four-shock interactions for the Euler equations for potential flow.
- [Chen, Feldman, Xiang: Uniqueness and Stability for the Shock Reflection-Diffraction Problem for Potential Flow (arXiv:1904.00114)](https://arxiv.org/abs/1904.00114)（2019）：规则反射解的唯一性与稳定性（位势流）。
  > we present our recent results of the uniqueness and stability of regular shock reflection-diffraction configurations governed by the potential flow equation in an appropriate class of solutions.
- [Chen, Feldman: Global Solutions of Shock Reflection by Large-Angle Wedges for Potential Flow (arXiv:0708.2540)](https://arxiv.org/abs/0708.2540)（2007）：成书前的基线：大角度楔形的整体解已于 2007 年贴出，当时多数基本问题还不清楚。
  > most of the fundamental issues for shock reflection have not been understood, including the global structure, stability, and transition of the different patterns of shock reflection.
- [Chen, Feldman, Xiang: Low Regularity of Self-Similar Solutions of Two-Dimensional Riemann problems with Shocks for the Isentropic Euler system (arXiv:2504.07034)](https://arxiv.org/abs/2504.07034)（2025）：等熵欧拉方程组的自模解结构比位势流复杂得多。
  > This indicates that the self-similar solutions of the Riemann problems with shocks for the isentropic Euler system are of much more complicated structure than those for the Euler system for potential flow
- [Březina, Chiodaroli, Kreml: On contact discontinuities in multi-dimensional isentropic Euler equations (arXiv:1707.00473)](https://arxiv.org/abs/1707.00473)（2017）：二维等熵欧拉方程黎曼初值的容许弱解不唯一。
  > We prove nonuniqueness of admissible weak solutions that start from the Riemann initial data allowing a contact discontinuity to emerge.
- [Krupa, Székelyhidi: Contact discontinuities for 2-D isentropic Euler are unique in 1-D but wildly non-unique otherwise (arXiv:2409.11296；Comm. Math. Phys. 406 (2025) No. 109)](https://arxiv.org/abs/2409.11296)（2024）：特制压力律下接触间断本身也不唯一；接触间断的稳定性仍是重大未决问题。
  > in this paper we present the most delicate result of our method: non-uniqueness of the contact discontinuity.

备注：为什么记方向：全文没有一句说某个具体命题“尚未证明”或“还不知道”，只说高维情形会变成带间断的混合型方程边值问题，“问题就变得十分复杂”，再讲研究它的意义；没有限定方程组、初值或要证的结论，定不出哪一天算做完。所以没有立子问题，后来的结果都写成里程碑。
最容易被反对的一点：题名是一类问题，若把“二维黎曼问题整体解的存在性”当作隐含的未决问题，整篇会变成 question，按综述的说法是 unsolved 或 partially_solved；原文没有这样的句子，规程要求 posed 有原文可抄，所以不这样记。
水坝坍塌和激波被斜坡反射是原文举的特例，不单列。文献 [7] 的张同–郑玉玺猜想只列在参考文献里，正文没有提到，没有单独核查。
基线：Chen–Feldman 的大角度激波反射结果 2007 年 8 月贴出，早于成书；Li–Zheng 的论文没有逐篇核对年月，很可能与成书同时或稍晚，这里只引综述的说法。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/156.json`](../data/status/math/156.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
