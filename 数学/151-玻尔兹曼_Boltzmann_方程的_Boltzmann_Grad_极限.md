# 玻尔兹曼 (Boltzmann) 方程的 Boltzmann-Grad 极限

Boltzmann-Grad Limit for The Boltzmann Equation

《10000 个科学难题·数学卷》第 151 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 high）

气体里的分子按牛顿定律互相碰撞，这套规律在时间上可以倒放；描述稀薄气体整体行为的 Boltzmann 方程却只朝一个方向走。Boltzmann-Grad 极限问的是：让分子数趋于无穷、分子尺寸趋于零，能不能从前者严格推出后者。Lanford 1975 年只对极短的一段时间证明了这一点。原文列出的头一个难题是把它推广到大初值、长时间，这一条已经解决：Deng、Hani、Ma 证明，只要 Boltzmann 方程有正则解，推导在整个时间段上都成立，论文 2025 年 10 月被《数学年刊》接收，Bourbaki 讨论班有专门报告。原文列出的另外几种物理情形只做了一部分：分子间作用力程有限的情形和两种简单形状容器的情形已有短时间的证明；作用力伸到无穷远的情形仍完全开放；有外力的情形没有查到严格结果。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 大初值、长时间段的 Boltzmann-Grad 极限 | 已解决 | Deng、Hani、Ma 2024 年 8 月贴出、2025 年 10 月 31 日被《数学年刊》接收的论文证明：在全空间，对硬球系统，收敛在 Boltzmann 方程正则解存在的任意有限时间段上成立，初值不要求小。Bodineau、Gallagher、Saint-Raymond、Simonella 的 Bourbaki 讨论班报告把它当既成定理讲解。范围限制：时间长度受 Boltzmann 方程本身正则解的存在时间约束，一般大初值的解是否整体正则是另一个未解决的问题。 |
| 一般粒子相互作用位势的情形 | 部分解决 | 短程（力程有限）位势的情形已证：Gallagher、Saint-Raymond、Texier（2012 年贴出，2014 年出书）对一类排斥位势、Pulvirenti、Saffirio、Simonella（2014 年）对任意稳定的光滑短程位势，都得到与 Lanford 一样的短时间结论。长时间的推广有 2026 年的两份预印本。力程无限的位势仍完全开放。 |
| 具有外力的情形 | 未解决 | 没有查到针对非线性 Boltzmann 方程带外力项的严格推导。查到的带外场结果都是另一类模型：单个粒子在固定散射体之间运动（Lorentz 气体）、或只研究线性的 Boltzmann 方程本身。 |
| 具有物理边界条件的情形 | 部分解决 | 两种具体设定有了 Lanford 型的短时间定理：Le Bihan（2021 年贴出，2022 年发表）对两块平行壁之间的区域、方向随机的漫反射；Dolmaire（2021 年贴出，2023 年发表）对半空间、镜面反射。一般形状的区域、按壁温重新分配速度的反射条件，以及长时间的情形，没有查到结果。 |

**目前进展到哪一步**：（1）长时间、大初值：Deng–Hani–Ma 对全空间硬球完成，有效时间等于 Boltzmann 方程正则解的存在时间；他们 2025 年 3 月的预印本把结果推广到二维、三维周期箱，并接上流体方程的推导。（2）短程位势：短时间的证明在 2012–2014 年补全（此前只有 King 1975 年未发表、有缺口的博士论文）；长时间的有 Deng、Jiang、Wu 2026 年 11 月的预印本（一类排斥位势），该文还提到 OpenAI 2026 年 10 月 6 日发布的一份稿件对稳定的径向位势给出类似结论，都未经评审。（3）力程无限的位势：2026 年的 Bourbaki 报告称这在领域里仍完全开放，难点是碰撞截面不可积。（4）边界：平行壁之间的漫反射、半空间的镜面反射，都只到 Lanford 的短时间。（5）外力：没有查到非线性情形的严格推导。

**来源**

- [Deng, Hani, Ma: Long time derivation of the Boltzmann equation from hard sphere dynamics（Ann. of Math.，待刊；2025-10-31 接收）](https://annals.math.princeton.edu/articles/22284)（2025）：第一条的一手来源，已被评审刊物接收。
  > which is valid for arbitrarily long times, as long as the (regular) solution to the Boltzmann equation exists.
- [Bodineau, Gallagher, Saint-Raymond, Simonella: Derivation of the Boltzmann equation from hard-sphere dynamics (after Y. Deng, Z. Hani, and X. Ma)（Bourbaki 讨论班报告 1247；arXiv:2602.04407，2026-02）](https://arxiv.org/pdf/2602.04407)（2026）：作者以外的领域专家在综述报告里把它当既成结果。
  > to prove the long-awaited result that the convergence of the hard-sphere dynamics holds up to any time for which the Boltzmann equation has a smooth solution
- [Bodineau 等（同上，第 5 节）](https://arxiv.org/pdf/2602.04407)（2026）：力程无限的位势仍完全开放。
  > Another important problem, which remains fully open in the field, is the low-density limit of microscopic systems in which the interaction potential is not compactly sup- ported
- [Bodineau 等（同上，定理 4.1 之后的注）](https://arxiv.org/pdf/2602.04407)（2026）：周期箱的推广。
  > In a recent preprint (Deng, Hani, and Ma, 2025), the authors derive an extension of Theorem 4.1 to the torus setting.
- [Gallagher, Saint-Raymond, Texier: From Newton to Boltzmann: hard spheres and short-range potentials（EMS 2014；读的是 arXiv:1208.5753）](https://arxiv.org/pdf/1208.5753)（2013）：短程位势的完整证明在成书后，基线是 1975 年有缺口的博士论文。
  > It basically follows King’s thesis [30], filling in some gaps.
- [Pulvirenti, Saffirio, Simonella: On the validity of the Boltzmann equation for short range potentials（Rev. Math. Phys. 26 (2014)；arXiv:1301.2514）](https://arxiv.org/pdf/1301.2514)（2013）：对一般的稳定光滑短程位势成立，短时间。
  > Our analysis applies to any stable and smooth potential.
- [Deng, Jiang, Wu: Long time derivation of the Boltzmann equation from dynamics of short-range potentials（arXiv:2611.20208，2026-11-15）](https://arxiv.org/abs/2611.20208)（2026）：短程位势的长时间推广，预印本。
  > We derive the Boltzmann equation from the Newtonian dynamics of particles interacting through a short-range repulsive potential for arbitrarily long times, in the Boltzmann--Grad limit.
- [Deng, Jiang, Wu（同上，注 1.10）](https://arxiv.org/pdf/2611.20208)（2026）：转述 OpenAI 2026 年 10 月 6 日发布的稿件的范围。
  > for stable radial potentials, a class that allows attractive parts
- [Le Bihan: Boltzmann-Grad limit of a hard sphere system in a box with diffusive boundary conditions（Discrete Contin. Dyn. Syst. 2022；arXiv:2104.04354）](https://arxiv.org/abs/2104.04354)（2021）：有边界、漫反射的情形，短时间。
  > to the solution of the Boltzmann equation, with the same short time restriction of Lanford's classical theorem
- [Dolmaire: About Lanford's theorem in the half-space with specular reflection（Kinet. Relat. Models 2023；arXiv:2102.05513）](https://arxiv.org/abs/2102.05513)（2021）：半空间、镜面反射的情形。
  > We show an analog of the Lanford's theorem in this domain, with specular reflection boundary condition

备注：第一条记已解决的依据：论文已被《数学年刊》接收（待刊），作者以外的四位领域专家在 Bourbaki 报告里当既成定理讲解；论文正文没有通读，读的是期刊页的摘要和 Bourbaki 报告对定理 4.1 的陈述。
最容易被反对的一点：「大的时间段」若理解为对任意大初值无限长时间都成立，则还受限于 Boltzmann 方程正则解能存在多久，那是方程本身的问题，不是极限的问题。
整篇的部分解决不只靠一条：第一条已解决，另外两条有部分结果。即使把位势和边界两条都从严记未解决，整篇仍是部分解决。
位势一条为什么记部分解决：「短程位势」在文献里是固定的情形名称，原文点名的「一般的粒子相互作用位势」包含它。基线：King 1975 年的博士论文已经处理过正的短程位势，但没有发表，Gallagher 等说补上了其中的缺口，Pulvirenti 等说此前文献没有讨论的困难也在那时解决；完整并经评审的证明是成书后的。若认为 King 的论文已算成书前的答案，这一条的新内容就只剩允许有吸引部分的稳定位势。
边界一条为什么记部分解决：原文点名「具有物理边界条件的情形」，成书后有两个这种情形的 Lanford 型定理发表；但都是简单几何形状，若把它们看成「只对某一类区域成立」，这一条应记未解决。
外力一条只能说没有查到，不等于没有人做过。
原文讲到的「分子混沌传播的模式」是同一个极限的另一个关键点，不单列。原文没有别的未决句子。
Gao 2025 年 4 月的短文（arXiv:2504.06297）批评 Deng–Hani–Ma 关于流体方程的后续论文的物理意义，自己写明数学上是严格的，不涉及本条。
OpenAI 的稿件只从 Deng–Jiang–Wu 的注里读到转述，没有打开原稿，不影响判档。
Deng–Hani–Ma 周期箱论文只从 Bourbaki 报告读到转述和 arXiv 摘要。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/151.json`](../data/status/math/151.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
