# 冯·诺伊曼 (Von Neumann) 悖论

Von Neumann Paradox

《10000 个科学难题·数学卷》第 158 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

冲击波斜着撞上墙会反射，反射有两种样子：入射波和反射波的交点贴在墙上，叫正则反射；交点离开墙面、另有一道短激波把它和墙连起来，叫 Mach 反射。入射角逐渐变大时，前一种会在什么时候变成后一种？这是原文的第一个问题。第二个是「冯·诺伊曼悖论」：激波很弱时，经典理论说两种反射都不可能，实验里却看到像 Mach 反射的图形，它到底是什么结构？到 2026 年两个问题都没有公认的完整答案。数学上最大的进展，是在简化的「势流」模型里证明了正则反射一直存在到脱离角附近；完整的欧拉方程、Mach 反射的整体存在性都还没有定理。弱激波这边，Guderley 提出的带膨胀波和小片超声速区的结构得到实验和计算支持，但综述的说法不一。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 正则反射何时转变为 Mach 反射 | 未解决 | 没有普遍成立的判据。势流模型下正则反射的存在性已证到脱离角（弱入射激波）或临界角；但 Elling 证明音速准则、脱离准则都有反例。欧拉方程组下的整体存在性、Mach 反射的整体存在性仍未解决；实验确认了滞后，说明结果还依赖过程和扰动。 |
| 冯·诺伊曼悖论：弱激波类 Mach 反射的结构 | 未解决 | 成书前主要答案已经提出：2005 年的实验看到了 Guderley 设想的膨胀波，2008 年有解析重算；成书后的计算沿用并细化这一结构。但综述说法不一（有的说已了结，有的说仍未解释），也没有查到严格的数学证明，按说法不一记未解决。 |

**目前进展到哪一步**：（1）转变准则，数学方面：Chen 与 Feldman 在势流方程下证明，入射激波较弱（u₁≤c₁）时正则反射对脱离角以上的一切楔角都存在，较强时存在到某个临界角（2018 年专著），这就是文献里说的冯·诺伊曼音速猜想和脱离猜想的存在性部分；Chen、Feldman、Xiang 又在激波为凸的解中证明了唯一性和稳定性。另一方面 Elling 证明音速准则（2008 年预印）和脱离准则（2009 年 8 月预印）都有反例，都不是普遍正确的。欧拉方程组下整体反射解的存在性、Mach 反射的先验估计，2021 年 Feldman 仍列为公开问题；Mach 结构只有局部稳定性结果，由本文撰稿人陈恕行开创，2026 年仍在推进。（2）转变准则，实验和计算方面：定常流里脱离条件与冯·诺伊曼条件之间两种反射都可能出现，实际出现哪一种取决于历史（滞后）和扰动；2025 年 J. Fluid Mech. 首次报道了由改变马赫数引起的滞后实验，2026 年仍有论文研究双解区里哪一种稳定。（3）冯·诺伊曼悖论：Skews 与 Ashworth 2005 年用特制激波管看到反射波后的膨胀波和小片超声速区，支持 Guderley 的四波结构；Vasilev、Elperin、Ben-Dor 2008 年给出解析重算；此后的计算都沿用 Guderley 结构，2026 年的研究还在定量比较它与完整欧拉方程的高阶差别。2016 年的一篇综述却仍说悖论「没有得到解释」。这一结构由方程严格推出的证明没有查到。

**来源**

- [Feldman: Shock reflection problems: existence, stability and regularity of global solutions（ICERM 报告幻灯，2021 年 5 月 18 日）](https://app.icerm.brown.edu/assets/341/2682/2682_2842_Feldman_051820211430_Slides.pdf)（2021）：欧拉方程组下整体反射解的存在性仍未解决。
  > Global existence of shock reflection solutions in the framework of compressible Euler system is an open problem.
- [同上，Open problems 一节](https://app.icerm.brown.edu/assets/341/2682/2682_2842_Feldman_051820211430_Slides.pdf)（2021）：Mach 反射在公开问题清单里，连先验估计都还没有。
  > Mach reflection: develop apriori estimates.
- [Chen, Feldman, Xiang: Uniqueness and Stability for the Shock Reflection-Diffraction Problem for Potential Flow（arXiv:1904.00114）](https://arxiv.org/pdf/1904.00114)（2019）：势流模型下正则反射存在性的范围；作者一方的话。
  > the existence of regular shock reflection- diffraction configurations has been established up to the detachment wedge an- gle or the critical angle for potential flow
- [Chen, Feldman: The Mathematics of Shock Reflection-Diffraction and von Neumann’s Conjectures（普林斯顿大学出版社 2018，出版社页面）](https://press.princeton.edu/books/paperback/9780691160559/the-mathematics-of-shock-reflection-diffraction-and-von-neumanns)（2018）：势流情形的证明已以专著发表。
  > a detailed presentation of original mathematical proofs of von Neumann’s conjectures for potential flow
- [Elling: Instability of strong regular reflection and counterexamples to the detachment criterion（arXiv:0908.0106，2009 年 8 月）](https://arxiv.org/abs/0908.0106)（2009）：脱离、音速、冯·诺伊曼三种经典准则都不是普遍正确的判据（成书后三个月贴出）。
  > Combined with earlier work we have shown that none of the classical criteria for RR-MR transition is universally correct.
- [Elling: Counterexamples to the sonic criterion（arXiv:0810.2137，2008 年 10 月）](https://arxiv.org/abs/0810.2137)（2008）：成书时的基线：何时为正则反射是公开问题，三种准则互相冲突；该文给出音速准则的反例。
  > it has been an open problem to predict precisely for what parameters the reflection is regular
- [Chen Jun, Deng, You: Local stability of direct Mach configurations（arXiv:2609.35365v2，2026 年 11 月，预印本）](https://arxiv.org/pdf/2609.35365)（2026）：2026 年 Mach 结构仍只有局部稳定性结果。
  > every sufficiently small perturbation of the incoming flow gives rise to a Mach configuration that is a small perturbation of the background one
- [Experimental regular and Mach reflection transition hysteresis induced by Mach number variation and free-stream disturbances（J. Fluid Mech. 2025，doi:10.1017/jfm.2025.10803）](https://cambridge.org/core/services/aop-cambridge-core/content/view/DC15A691CF871E089F1A64535164E372/S0022112025108033a.pdf/div-class-title-experimental-regular-and-mach-reflection-transition-hysteresis-induced-by-mach-number-variation-and-free-stream-disturbances-div.pdf)（2025）：双解区的滞后现象有了新的实验证实。
  > This work presents the first successful experimental demonstration of Mach-number-variation- induced hysteresis.
- [Dual-solution stability gap and dynamic transition from steady regular reflection to unstable Mach reflection（J. Fluid Mech. 2026，doi:10.1017/jfm.2026.11335）](https://cambridge.org/core/services/aop-cambridge-core/content/view/3FC8466030FC2A9FA3B01CB540BE7152/S0022112026113354a.pdf/dualsolution_stability_gap_and_dynamic_transition_from_steady_regular_reflection_to_unstable_mach_reflection.pdf)（2026）：定常流的双解区里两种反射都可能，2026 年仍在研究哪一种稳定。
  > both RR and MR are possible.
- [Skews, Ashworth: The physical nature of weak shock wave reflection（J. Fluid Mech. 2005）](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/physical-nature-of-weak-shock-wave-reflection/C34BBC3BACE6DB08479DE940EF839536)（2005）：成书前的基线：专门的实验检验 Guderley 设想的结构。
  > This disagreement is referred to as the von Neumann paradox, and the reflection pattern as von Neumann reflection (vNR).
- [Bulat: The history of the study of shock wave’s Mach reflection from the wedge（2016，综述）](https://www.iejme.com/download/the-history-of-the-study-of-shock-waves-mach-reflection-from-the-wedge.pdf)（2016）：综述之一：悖论仍未解释。
  > Nevertheless, an unexplained Neumann paradox remains
- [G.-Q. Chen: Morawetz’s contributions to the mathematical theory of transonic flows, shock waves, and PDEs of mixed type（Bull. AMS 61 (2024)）](https://ams.org/journals/bull/2024-61-01/S0273-0979-2023-01816-8/viewer)（2023）：综述之二：说 Morawetz 1994 年的渐近分析已了结悖论，与上一条说法不一。
  > (which settled the von Neumann paradox)
- [Hew: Finite-Strength Sensitivity and Euler–UTSD Correspondence for Guderley–Mach Reflection（arXiv:2608.15704，2026 年 8 月，预印本）](https://arxiv.org/pdf/2608.15704)（2026）：近年的研究把 Guderley 型结构当作弱激波反射的实际图形，仍在细化。
  > experiments and high-resolution computations instead reveal a weak or Guderley–von Neumann reflection with a curved compression structure and a mixed subsonic–supersonic interaction region

备注：另一种读法会把整篇记成部分解决：把「势流模型下的冯·诺伊曼脱离猜想」单列（文献里有自己的名字，原文提到脱离准则、音速准则，但没有点名这条猜想，也没有提势流模型），它的存在性部分 2018 年已由 Chen–Feldman 以专著发表。没有这样做的理由：它只说正则反射在哪些角度可以存在，没有回答双解区里实际出现哪一种；入射激波较强（u₁>c₁）时只证到某个临界角；Elling 说明准则本身并不普遍成立；作者以外的确认只见到检索摘录（Dafermos 专著第 18 章，2026 年版，写该工作「confirmed von Neumann’s conjecture」），Springer 页面 503 没有读到，不作证据。这是最可能被反对的一点。
基线：Chen–Feldman 对接近直角的楔的存在性在成书前已宣布，Ann. Math. 2010 年发表；2009 年 6 月 6 日贴出的综述 arXiv:0906.1277 已写有到音速角为止的定理（u₁≤c₁），与成书几乎同时；到脱离角的结果是 2018 年专著。原文没有提这些工作。
冯·诺伊曼悖论一条接近「成书前已有答案」：Guderley 结构的实验（2005）和重算（2008）都在成书前，原文只说「还在探讨中」。若按今天多数专题论文的用法把 Guderley 结构当作公认答案，这一条会是已解决，整篇会变成部分解决；因为综述说法不一，取严的一档。Bulat 的综述发在数学教育类期刊，分量有限；Morawetz 综述里「settled」一句指 1994 年的渐近分析，只针对弱激波、小楔角的极限，也不等于公认。
原文第二段「究竟哪种反射现象会现实地出现」与第三段「究竟何时发生转变」是同一个问题的两种问法，并成一条。开头「激波反射的转换问题……长期未解决」是总述，不单列。
检索中见到 Graham 2026 年 12 月 24 日的稿件（hexagon:2612.07383，讨论 Chen–Feldman 临界角是否高于脱离角），平台标注主要由 AI 生成、只有部分经人理解、未经专家审阅，用过 OpenAI 和 Anthropic 的模型（核查者是 Claude，特此说明），只贴出一天，不作依据。
没读到的页面：link.springer.com（Tesdall 等 2015、Dafermos 2026，503）、academia.edu（403）。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/158.json`](../data/status/math/158.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
