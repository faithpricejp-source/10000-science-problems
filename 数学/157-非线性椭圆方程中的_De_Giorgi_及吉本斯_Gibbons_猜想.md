# 非线性椭圆方程中的 De Giorgi 及吉本斯 (Gibbons) 猜想

De Giorgi and Gibbons Conjectures in Nonlinear Elliptic Equations

《10000 个科学难题·数学卷》第 157 篇。原文不在本仓库，下面是核查记录。

> **现状**：部分解决（核查日期 2026-12-25，把握 medium）

两种物质相混时，中间会有一层过渡带，Allen–Cahn 方程描写这种过渡。De Giorgi 1978 年猜：如果解沿某个方向一直增大，那么在不超过 8 维的空间里，过渡层必定是平的。成书时 2、3 维已证，4 到 8 维只在加一个极限条件时已证。原文提了三个问题。问题 1（去掉附加条件，4 到 8 维是否成立）：4 维在 2026 年 9 月有两组学者各自贴出证明，未经评审，记「声称已解决」；5 到 8 维只有 OpenAI 一份机构署名、没有具名负责人也没有形式化的稿件，仍记未解决。问题 2（9 维以上能否造出更多反例）：能，刘勇、王克磊、魏军城 2017 年发表了一大批新反例。问题 3（另一个方程，即非线性薛定谔方程，只有「两个末端」的解是否必为周期解）：一般情形仍未解决，2026 年 12 月刚有平面立方情形的预印本。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1 的四维情形（N=4；原文未单独点名） | 有解决声称，待确认 | 声称肯定的解决。两组作者在 2026 年 9 月各自贴出预印本，证明 R³ 中有界稳定解都是一维的，再由已知的归约得到 4 维单调解的猜想。均为具名作者负责的完整稿件，尚未评审发表。 |
| 问题 1 的其余情形（5≤N≤8） | 未解决 | 没有得到确认的解决。已知的归约是：只要证明 N−1 维的稳定解都是一维的即可。OpenAI 2026 年 9 月 26 日的稿件声称 7 维稳定解的分类和 8 维猜想成立，但没有具名的人负责、没有形式化，也没有查到别人核对过或当作定理沿用，不够「声称已解决」的门槛。 |
| 问题 2：九维以上更多的反例 | 已解决 | 肯定的解决。Liu、Wang、Wei（J. Math. Pures Appl. 2017）对 i+j≥9，或 i+j=8 且 \|i−j\|≤4，造出零点集趋于 Lawson 锥的全局极小解；再用 Jerison–Monneau 2004 年的定理，在 i+j+1 维得到一族带 O(i)×O(j) 对称的单调而非一维的解，与原有反例不同。 |
| 问题 3：非线性薛定谔方程的 Gibbons 猜想 | 未解决 | 一般的 p 和 N 没有解决。平面情形成书后有对称性的部分结果；平面立方情形（N=2、p=3）的完整分类在 2026 年 12 月 10 日才以预印本贴出，作者之一就是本文撰稿人。周期性这一半在更高维没有查到定理。 |

**目前进展到哪一步**：（1）De Giorgi 猜想，4 维：Liu、Luo、Wang、Wei、Wei、Wu（2026 年 9 月 18 日）和 Chan、Fernández-Real、Figalli、Florit-Simon、Serra（9 月 24 日）两份预印本都证明三维稳定解是一维的，从而 4 维单调解的猜想成立。此前 Chan、Fernández-Real、Figalli、Serra 2025 年先做成了自由边界版本。还缺：评审发表，或评审论文、综述把它当定理引用；达到即可改记已解决。（2）5 到 8 维：OpenAI 2026 年 9 月 26 日的稿件声称 8 维成立，并称 7 维一切稳定解都是一维的；8 维成立就含有更低维的情形。稿件只署公司名，没有形式化，仓库自己说未形式化的结果可能有问题。Gui 等六人 12 月 18 日的预印本提到它时只说「报告了」这个结果，他们自己证的是分数阶（1/2≤s<1）的 8 维版本，不是原方程。还缺：具名专家核对全文、形式化或评审发表。（3）9 维以上的反例：del Pino–Kowalczyk–Wei 的反例（成书前预印，2011 年发表）之外，Liu–Wang–Wei 2017 年从一类面积极小的 Lawson 锥出发得到许多新的反例，带有各种旋转对称。（4）问题 3：满足同类衰减条件的平面解，Gui–Malchiodi–Xu 证明在哈密顿量不为零或关于 y 为偶时关于一条直线对称；Farina–Malchiodi–Rizzi 证明周期解必关于衰减方向径向对称。Wei 与 Yang 2026 年 12 月 10 日的预印本对平面、p=3 给出完整分类：只有径向基态、一维基态和 Dancer 的周期解三类。其他指数 p、更高维数没有查到完整分类；对别的非线性项，Poláčik–Valdebenito 已造出衰减但只是拟周期的正解，说明周期性不是自动成立的。

**来源**

- [Liu, Luo, Wang, Wei, Wei (, Wu): Stable De Giorgi conjecture of the Allen–Cahn equation in R^3（arXiv:2609.21680，预印本）](https://arxiv.org/abs/2609.21680)（2026）：一手来源：四维情形的声称（第一组）。
  > As a consequence, the full De Giorgi conjecture in $\mathbb{R}^4$ is true.
- [Chan, Fernández-Real, Figalli, Florit-Simon, Serra: Stable solutions of the Allen–Cahn equation in dimension three are one-dimensional（arXiv:2609.30194，预印本）](https://arxiv.org/abs/2609.30194)（2026）：一手来源：四维情形的声称（第二组，独立作者）。
  > As a consequence, this shows the validity of De Giorgi's conjecture for monotone solutions in dimension four.
- [Chan, Fernández-Real, Figalli, Serra: Global Stable Solutions to the Free Boundary Allen–Cahn and Bernoulli Problems in 3D are One-Dimensional（arXiv:2503.21245）](https://arxiv.org/abs/2503.21245)（2025）：2025 年 3 月时 4 到 8 维（文中 n+1 维）全部未解决；也是自由边界版本的进展。
  > To this date, both conjectures remain open for $3 \leq n \leq 7$.
- [OpenAI: A positive resolution of De Giorgi’s conjecture in dimension eight（2026 年 9 月 26 日，机构署名稿件）](https://raw.githubusercontent.com/openai/math/main/preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf)（2026）：八维情形的声称；没有具名作者。
  > We resolve De Giorgi’s conjecture positively in dimension eight:
- [openai/math 仓库说明](https://raw.githubusercontent.com/openai/math/main/README.md)（2026）：仓库自己说明未形式化的结果可能有问题；目录第 375 族没有 Lean 链接。
  > Some of the unformalized results could have issues.
- [Gui, Jin, Li, Xie, Yang, Zhao: The fractional De Giorgi conjecture in dimension eight for 1/2≤s<1（arXiv:2612.31096v1，2026 年 12 月 18 日，预印本）](https://arxiv.org/pdf/2612.31096)（2026）：别人对 OpenAI 稿件只是转述，没有当定理用；本文证的是分数阶版本。
  > The preprint [55] by OpenAI reports two results for the classical equation.
- [Liu, Wang, Wei: Global minimizers of the Allen-Cahn equation in dimension n≥8（arXiv:1606.05315；J. Math. Pures Appl. 108 (2017) 818–840）](https://arxiv.org/abs/1606.05315)（2016）：一手来源：问题 2 的肯定答案。
  > we establish the existence of many counter-examples to the De Giorgi's conjecture different from the Bombierie-De Giorgi-Giusti minimal graph.
- [同上，推论 2 前](https://arxiv.org/pdf/1606.05315)（2016）：由全局极小解到反例这一步用的是 Jerison–Monneau 2004 年的定理，不是作者自己的。
  > implies the existence of a family of counter-examples for the De Giorgi conjecture in R9
- [Cabré, Poggesi: Stable solutions to some elliptic problems: minimal cones, the Allen–Cahn equation, and blow-up solutions（讲义性综述，Springer Lecture Notes in Math. 2018）](https://arxiv.org/pdf/1802.01992)（2018）：作者以外的综述把 Liu–Wang–Wei 的主定理当作既成事实。主语是 Liu, Wang, and Wei [31]。
  > have shown the existence of a minimizer in R8 whose level sets are not hyperplanes.
- [Florit-Simon: Phase transitions with bounded index: Parallels to De Giorgi’s conjecture（arXiv:2602.03136，预印本）](https://arxiv.org/pdf/2602.03136)（2026）：另一位作者同样把这项结果当既成事实。
  > The negative counterpart to the rigidity of minimisers in dimension 8 was established by Pacard–Wei and Liu–Wang–Wei
- [Wei, Yang: Classification of positive solutions of the planar cubic Schrödinger equation decaying in one direction（arXiv:2612.16302，2026 年 12 月 10 日，预印本）](https://arxiv.org/abs/2612.16302)（2026）：问题 3 在 N=2、p=3 时的完整分类（径向基态、一维基态、Dancer 周期解）。
  > Every such solution is, up to translation in
- [同上，引言](https://arxiv.org/pdf/2612.16302)（2026）：说的是平面情形：在此之前周期性是否必然成立仍未解决。
  > leaving open whether any nonperiodic positive solutions exist besides translates of Q
- [同上，引言](https://arxiv.org/pdf/2612.16302)（2026）：主语是 Poláčik 与 Valdebenito：他们对别的非线性项造出一致衰减而沿 y 只是拟周期的整体解。
  > first in heterogeneous equations [18] and later in autonomous equations in
- [Farina, Malchiodi, Rizzi: Symmetry properties of some solutions to some semilinear elliptic equations（arXiv:1409.6113）](https://arxiv.org/abs/1409.6113)（2014）：问题 3 对称性一半的部分结果。
  > we give some sufficient conditions for them to be radially symmetric with respect to those variables, such as periodicity or the pointwise decay of some derivatives.

备注：整篇的部分解决只靠问题 2 一条撑着：它是原文编了号的三个问题之一，不是背景。记已解决的依据：论文已在 J. Math. Pures Appl. 发表；撰稿人魏军城是作者之一，所以另找了别家的话——Cabré–Poggesi 的综述把主定理（八维非平凡极小解）当既成事实。最容易被反对的一点：别家引用的是极小解的存在，不是「更多反例」这句推论；推论这一步用的是另一组人（Jerison–Monneau，2004 年）已发表的定理，所以仍记已解决。若坚持别家必须逐字复述推论，本条降为有解决声称，整篇变成未解决。成书时的基线：只有 del Pino–Kowalczyk–Wei 2008 年的一族反例。
问题 1 拆成四维和其余维数两条：四维情形在文献里有自己的名字（De Giorgi’s conjecture in dimension four），原文未点名；若不拆，问题 1 整条是未解决，整篇判定不变。四维两份预印本都已贴出三个月；Chan 等人声明一个关键估计的初稿由 ChatGPT 6 Pro 提出，最后的证明由作者重写并负责。两份稿件只读了引言，没有逐步核对。
OpenAI 八维稿件不记有解决声称，照 093 的先例：只署机构名、没有具名的人声明核对过全文；目录第 375 族没有 Lean 链接；Gui 等人的预印本只说它「reports」，没有当定理用，而且只贴出一周。来源是公司公开的论文形式稿件，不是公告。
Wei–Yang 的平面立方分类只贴出两周，又只管 N=2、p=3，写进进展，不立子问题；作者声明用 ChatGPT 6.2 探索证明。
问题 3 照字面读不成立：径向基态和只依赖 x_N 的一维基态都满足条件 (6)，但不是 x_N 的周期函数（Wei–Yang 列出的三类解里就有这两类；基态是成书前就知道的，原文自己也提到）。这里按原文「只有两个末端」「Delaunay 曲面的对应」来理解，并把上述两个平凡情形排除在外。posed 取的是问题 3 的题头，猜想的结论在公式之后另起一行。

原文「一个基本的问题是对 (I) 和 (II) 的解进行分类」是引出三个问题的总问，不单列。Gibbons 猜想（方程 II）成书前已证，是背景。
没读到的页面：ams.org 的 Gui–Malchiodi–Xu 论文 PDF（403）、link.springer.com 上 Jerison–Monneau 与 Chan–Wei 综述（503）、pnas.org（被拦），内容都转引自 Wei–Yang 和 Liu–Wang–Wei 的引言。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/157.json`](../data/status/math/157.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
