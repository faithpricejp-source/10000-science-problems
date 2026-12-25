# Navier-Stokes 方程和 Euler 方程的与自然灾害相关的环流解

Circulation Solutions Related to Natural Disasters for the Navier-Stokes and Euler Equations

《10000 个科学难题·物理学卷》第 89 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

这篇问的是：怎样从流体运动的基本方程（Navier-Stokes 方程和忽略黏性的 Euler 方程）里直接求出台风、龙卷风这类异常环流的解。成书后有进展，但没有做到。撰稿人楼森岳等 2012 年在一个简化的旋转流体模型里写出了一个精确解，能定性地画出飓风的三维螺旋结构，但那个模型本质上还是一层层的二维流动，不是完整的三维方程。考虑地球自转的位涡方程，成书后得到了更多的精确涡旋解（算例主要是海洋涡），没有查到能定量描述真实台风或旱涝环流的。2025 年的专题会议报告仍说台风眼的成因所知甚少。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 具有三维台风基本特征的三维 Euler 方程解 | 未解决 | 最接近的是撰稿人楼森岳、黄菲等 2012 年的论文：在一个旋转、分层的流体模型里得到精确解，低层逆时针、高层转为顺时针，空气螺旋上升，作者称可以「定性地」描述飓风的三维结构。但该模型的水平运动自成一个封闭的子系统，高度只作为参数出现，作者自己说它在某种意义上是退化的，其相容条件就是二维 Euler 方程。所以它不是完整三维 Euler 方程的解。没有查到完整三维 Euler 方程的这类解。 |
| 正压和斜压位涡方程的环流解 | 未解决 | 精确解已经有了不少。正压：Bihlo 与 Popovych 2009 年系统地给出大类精确解，包含 Rossby 波。斜压：2010 年黄菲（本文撰稿人之一）参与的论文从对应的二维正压方程出发得到斜压位涡方程的一些显式解；2026 年 Koval、Bihlo、Popovych 对任意层数的准地转模型给出大族精确解，包括斜压涡旋和偶极涡，其中一部分是已知解的重新发现，算例用的是三层海洋的数据。Crowe 2026 年给出有垂直切变背景流时偶极涡的半解析求法。2010 年那篇的摘要说，还画图讨论了这些解在大气环流上「可能的物理意义」。没有查到用这些解定量描述真实台风或旱涝环流的工作，也没有来源说这个问题已经解决。 |
| 用 Navier-Stokes / Euler 方程的环流解描述各种灾害性天气 | 未解决 | 数值上，用简化的旋转对流方程已能算出带眼的类飓风涡旋（Dormy、Oruba、Emanuel 等，2017–2024 年），但报告人仍说台风眼的成因所知甚少，模型还是不含水汽凝结的干模型。理论上，Klein 等用三层渐近展开解释了热带风暴的若干观测特征，属理想化的轴对称近似。没有得到一般的解析解。 |

**目前进展到哪一步**：（1）三维台风解：2012 年有了简化旋转分层模型里的精确解，只能定性描述飓风，完整三维 Euler 方程的这类解没有查到。（2）位涡方程：精确解从正压（2009 年）、连续分层的斜压（2010 年）扩展到任意层数的多层模型（2026 年），能表示斜压涡旋和偶极涡，但多层模型的算例是海洋；斜压解只讨论了对大气环流「可能的物理意义」，没有查到定量对上真实台风的。（3）数值与近似理论：旋转对流的干模型能长出台风眼，渐近理论能解释边界层里的超梯度风，水汽凝结的作用还没有纳入前一类模型。还缺：完整三维方程的、定量对得上真实台风的解。

**来源**

- [Lou, Jia, Huang, Tang: Potential Symmetry Studies on a Rotating Fluid System (Int. J. Math. Math. Sci. 2012, 163689)](https://onlinelibrary.wiley.com/doi/abs/10.1155/2012/163689)（2012）：撰稿人自己的后续：简化旋转模型的精确解能定性描述飓风三维结构。
  > One of exact solutions can be used to qualitatively
describe the three-dimensional structure of hurricanes.
- [Lou, Jia, Huang, Tang: Potential Symmetry Studies on a Rotating Fluid System (Int. J. Math. Math. Sci. 2012, 163689)](https://onlinelibrary.wiley.com/doi/abs/10.1155/2012/163689)（2012）：该模型是退化的，高度只是参数，不是完整三维 Euler 方程。
  > All results of the paper in fact are based on the fact that system (1.1)–(1.5) is degenerate in certain sense. Namely, subsystem (1.1)–(1.3) involves the independent variable *z* as a parameter.
- [Bihlo, Popovych: Lie symmetries and exact solutions of the barotropic vorticity equation (J. Math. Phys. 50, 123102)](https://arxiv.org/abs/0902.4099)（2009）：正压涡度方程的大类精确解（与成书同期）。
  > This provides large classes of exact solutions, which include both Rossby and Rossby--Haurwitz waves as special cases.
- [Hu, Chen, Huang: Symmetry analysis and explicit solutions of the (3+1)-dimensional baroclinic potential vorticity equation (Chinese Physics B 19, 080203)](https://iopscience.iop.org/article/10.1088/1674-1056/19/8/080203/meta)（2010）：撰稿人之一黄菲参与：斜压位涡方程的显式解，由对应的二维正压方程的解得到。
  > some exact explicit solutions are obtained from the corresponding (2+1)-dimensional equation, the inviscid barotropic nondivergent vorticy equation.
- [Hu, Chen, Huang: Symmetry analysis and explicit solutions of the (3+1)-dimensional baroclinic potential vorticity equation (Chinese Physics B 19, 080203)](https://iopscience.iop.org/article/10.1088/1674-1056/19/8/080203/meta)（2010）：作者把这些解与大气环流联系起来，但用词是「可能的物理意义」。
  > some plots as well as their possible physical meanings of the atmospheric circulation are given.
- [Koval, Bihlo, Popovych: Symmetry analysis and exact solutions of multi-layer quasi-geostrophic problem (J. Nonlinear Sci. 36, 113)](https://arxiv.org/abs/2603.26959)（2026）：多层准地转模型的精确涡旋解；含重新发现的已知解，算例为海洋。
  > we construct wide families of exact solutions, including rediscovered representations of stationary and travelling baroclinic Rossby waves, coherent baroclinic eddies, hetons and localized dipolar vortices. We illustrate the physical relevance of obtained solutions using real-world geophysical data for a three-layer ocean model.
- [Crowe: N-Layer quasi-geostrophic modons in a vertically sheared flow](https://arxiv.org/abs/2611.12433)（2026）：2026 年仍在推进多层位涡方程的偶极涡解，方法是半解析的。
  > we present a semi-analytical method for finding modon solutions in a vertically-sheared background flow using the multi-layer quasi-geostrophic framework.
- [Mathematical Advances in Geophysical Fluid Dynamics (Oberwolfach Report 24/2025)，Dormy 的报告 Eye formation in tropical cyclones](https://ems.press/content/serial-article-files/51855)（2025）：台风最显著的环流特征，成因仍所知甚少。
  > The eye is probably the most striking property of a hurricane, yet its origin is poorly understood.
- [Mathematical Advances in Geophysical Fluid Dynamics (Oberwolfach Report 24/2025)，Klein 的报告](https://ems.press/content/serial-article-files/51855)（2025）：渐近理论能解释热带风暴的部分观测特征。
  > sion for vortices in gradient wind balance enables the theoretical explanation of several important observational features of tropical storms and incipient hurri- canes and typhoons.

备注：1) 没有来源直接说「这个问题仍未解决」；判未解决主要靠：最接近的结果达不到原文要求，且没有查到完整的解。这是推断，所以把握记中。2) 最难判的是位涡方程一条。若只按字面「尚未得到任何环流解」理解，成书后（甚至成书前，如 1976 年的 Larichev–Reznik 偶极涡）已有精确涡旋解，可以记已解决，整篇就成了部分解决；Hu、Chen、Huang 2010 年的论文给出斜压位涡方程的显式解，撰稿人之一就是作者，字面上最接近「得到了」。仍记未解决的理由：上下文要的是能描述台风、旱涝一类异常环流的解，而该文摘要只说「可能的物理意义」；没有查到别人把它当作这个问题的解决来引用；拿不准按规程记未解决。二审若按字面读，这里是唯一可能改档的地方。3) 楼森岳等 2012 年的解不记「有解决声称」：作者只说定性描述，方程也不是完整三维 Euler 方程。4) Hu、Chen、Huang 2010 年的论文只读到摘要，没有读到正文；没有核实其中的解是否呈涡旋。Jia、Lou、Huang 2012 年（Chin. Ann. Math. B）另有旋转分层流的精确解，Springer 页面 503，只见检索摘要。5) 原文提到 Navier-Stokes 方程的千禧年问题，在「虽然……」的让步从句里，是背景，不单列；2026 年有关于有限时间爆破的声称，不属本篇的环流解，没有核查。7) 2012 年论文的网页版没有显示公式，方程的性质取自正文的文字说明。8) 楼森岳等 2012 年的正文说，二维涡旋解曾用于 2005 年飓风卡特里娜，那是成书前的二维结果（即原文文献 [3] 一类）。9) Oberwolfach 报告的引文在全文 PDF 里，所以用了全文地址，期刊页是 https://ems.press/journals/owr/articles/14299287。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/physics/089.json`](../data/status/physics/089.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
