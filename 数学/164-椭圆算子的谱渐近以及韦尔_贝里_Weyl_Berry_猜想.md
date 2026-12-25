# 椭圆算子的谱渐近以及韦尔-贝里 (Weyl-Berry) 猜想

Spectral Asymptotics of Elliptic Operators and The Weyl-Berry Conjecture

《10000 个科学难题·数学卷》第 164 篇。原文不在本仓库，下面是核查记录。

> **现状**：未解决（核查日期 2026-12-25，把握 medium）

一面鼓能发出的全部音高（数学上叫「谱」）里，藏着鼓面形状的多少信息？韦尔证明了音高的分布能读出鼓面面积，并猜想下一项能读出边界长度；贝里把猜想推广到边界是分形的鼓。原文问：有没有容易验证的条件保证韦尔猜想成立、充要条件是什么；还有哪些几何量能从谱读出；对分形边界，有没有一种合适的「测度」让猜想成立。到 2026 年 9 月，专家综述仍说韦尔的两项公式对一般光滑区域是否成立「是个谜」。2026 年 12 月中旬两个小组贴出稿件，声称光滑边界就足够（其中一组只做平面）；稿件太新，还没有得到确认。分形边界的一般问题没有解决，同月又有一份预印本给出单连通平面区域上的新反例。

| 子问题 | 状态 | 进展 |
|---|---|---|
| 问题 1（前半）：可直接验证的充分条件 | 未解决 | 成书前已有部分答案：严格凸的解析边界、多边形等几类区域已验证满足 Ivrii 条件；对一般光滑区域仍是猜想。2026 年 12 月 Peng 与 Wu（任意维）、Hu 与 Huang 与 Zou（平面）的稿件声称边界光滑就够，贴出一到两周，未经评审；前者的形式化不含推出两项公式的一步，命题文件也没能读到，所以不记声称。 |
| 问题 1（后半）：充分必要条件 | 未解决 | 没有查到充要条件。2026 年 12 月的两份稿件只涉及光滑边界，即使成立也只是充分条件。 |
| 问题 2：还有哪些几何量是谱不变量 | 开放方向（无明确判据） | 陆续找到一些：平面区域有没有角可由谱判定；小偏心率椭圆由谱唯一确定。问的是「哪些」，没有完成的标准。 |
| 问题 3：使 Weyl-Berry 猜想成立的分形框架 | 未解决 | 没有查到这样的框架。反面证据增加：2026 年 12 月的预印本称，在单连通平面区域上，Minkowski 维数和容度相同的两个区域第二项系数仍可不同。 |
| 注解 3：区域本身是分形的情形 | 开放方向（无明确判据） | 对一类自相似集（p.c.f.）中的区域已得到计数函数的第二项；一般分形没有统一结果，原文也没有限定分形的类。 |

**目前进展到哪一步**：（1）韦尔两项公式：1980 年的定理要求「周期台球轨道的测度为零」，这个条件被猜想对所有欧氏光滑区域都成立（Ivrii 猜想），但 Krejčiřík 2026 年 9 月的综述说只对凸解析区域、多边形等少数几类验证过。2026 年 12 月 15 日 Peng 与 Wu 在 Hexagon 平台贴出 105 页稿件，声称对二维及以上所有有界光滑区域证明了 Ivrii 猜想，附 Lean 形式化；12 月 18 日 Hu、Huang、Zou 的预印本（自称初步版本）用不同方法声称证明了平面情形，并写出平面光滑区域的两项公式。如果成立，「边界光滑」就是一个可直接验证的充分条件。还缺：独立专家核对或评审；Peng 与 Wu 的论文写明，形式化没有覆盖与连续时间流的对应，也没有覆盖由此推出两项韦尔公式的谱论步骤；两人 12 月 19 日的后续稿件讨论这一步，但配套的形式化以十二条假设为前提。（2）充要条件：没有查到。Frank 与 Larson 2020 年的预印本证明，在利普希茨区域类里，热核迹的误差项不能定量地好于第二项的小 o。（3）其他谱不变量：Lu 与 Rowlett 2016 年证明平面区域有没有角可以由谱听出；Hezari 与 Zelditch 2019 年的预印本（2022 年修订）证明偏心率很小的椭圆在所有光滑区域中由谱唯一确定。完整的清单没有。（4）分形边界：Endo 2026 年 12 月 10 日的预印本造出两个等面积的平面若尔当区域，边界的 Minkowski 维数和容度都相同，而第二项系数不同，说明只靠 Minkowski 框架在单连通平面区域上也不行；Lapidus 等人的「复分形维数」理论是一条相关路线，但他在 2018 年的综述里仍说，高维的修正猜想本身还需要再修改；没有查到有人给出能使猜想普遍成立的另一种分形框架。（5）区域本身是分形：Gu 与 Qiu 2025 年的预印本对一类自相似集里的区域得到了计数函数明确的第二项。

**来源**

- [Krejčiřík: Spectral geometry: old questions and new answers（综述，arXiv:2609.28602，2026-09）](https://arxiv.org/pdf/2609.28602)（2026）：2026 年 9 月的综述：两项公式对一般光滑区域仍未知。
  > The validity of this two-term Weyl’s law remains a mystery.
- [Krejčiřík（同上）](https://arxiv.org/pdf/2609.28602)（2026）：Ivrii 条件只对几类区域验证过。
  > it has been verified only for a few classes only, namely convex analytic domains and polygons
- [Hu, Huang, Zou: Ivrii’s conjecture and the two-term Weyl law in the plane（初步版本，arXiv:2612.30032，2026-12-18，引言）](https://arxiv.org/pdf/2612.30032)（2026）：严格凸解析边界的平面区域早已由 Vasil’ev 得到测度为零的结论。
  > obtained the measure-zero conclusion for every period
- [Hu, Huang, Zou（同上，摘要）](https://arxiv.org/abs/2612.30032)（2026）：平面光滑区域两项公式的声称。
  > we obtain the two-term Weyl law for both the Dirichlet and Neumann eigenvalue counting functions
- [Hu, Huang, Zou（同上，首页说明）](https://arxiv.org/pdf/2612.30032)（2026）：作者自己写明是初步版本。
  > This is NOT the version we had intended to share.
- [Peng, Wu: Finite-Order Nondegeneracy and Measure-Zero Periodic Trajectories for Smooth Euclidean Billiards（hexagon:2612.02351v1，2026-12-15）](https://hexagonmath.org/2612.02351v1)（2026）：所有维数的 Ivrii 猜想的声称。
  > implies Ivrii's measure-zero conjecture
- [Peng, Wu（同上，TeX 源文件，形式化范围）](https://raw.githubusercontent.com/zxcipo753/ivrii-conjecture-smooth-euclidean-billiards/main/main.tex)（2026）：形式化不含推出两项韦尔公式的一步。
  > the spectral deduction of the two-term Weyl law are outside these results
- [Frank, Larson: On the error in the two-term Weyl formula for the Dirichlet Laplacian (arXiv:2001.01876)](https://arxiv.org/abs/2001.01876)（2020）：利普希茨区域类里误差项的最优性。
  > the error term cannot be made quantitatively better than little-$o$ of the second term
- [Mårdby, Rowlett: 112 years of listening to Riemannian manifolds（综述，arXiv:2406.18369）](https://arxiv.org/pdf/2406.18369)（2024）：新的谱不变量：角。
  > Lu and Rowlett showed that corners of domains in the Euclidean plane are determined by the spectrum
- [Hezari, Zelditch: One can hear the shape of ellipses of small eccentricity (arXiv:1907.03882v2)](https://arxiv.org/abs/1907.03882)（2022）：小偏心率椭圆由谱唯一确定。
  > up to isometries it is spectrally unique among all smooth domains
- [Endo: Counterexamples to the modified Weyl-Berry conjecture on simply connected fractal drums (arXiv:2612.17027v2)](https://arxiv.org/abs/2612.17027)（2026）：Minkowski 框架在单连通平面区域上的新反例。
  > We disprove the universal second-term formula of the modified Weyl-Berry conjecture for simply connected planar domains
- [Kombrink, Schmidt: On bounds for the remainder term of counting functions of the Neumann Laplacian on domains with fractal boundary (arXiv:2312.12308)](https://arxiv.org/pdf/2312.12308)（2023）：高维一般不成立是成书前已有的结论。
  > Moreover, they showed that the analogue is incorrect in higher dimensions in general
- [Gu, Qiu: BGD domains in p.c.f. self-similar sets II: spectral asymptotics for Laplacians (arXiv:2507.14858)](https://arxiv.org/abs/2507.14858)（2025）：分形集内区域的第二项渐近。
  > has an explicit second term as $x\to +\infty$, beyond the dominant Weyl term
- [Peng, Wu: Quantitative Two-Term Weyl Laws on Smooth Bounded Euclidean Domains（hexagon:2612.04269v1，2026-12-19，作者说明）](https://hexagonmath.org/2612.04269v1)（2026）：两项公式那一步的形式化是有条件的，作者自己写明。
  > not an unconditional verification of the prose manuscript
- [Lapidus: An overview of complex fractal dimensions (arXiv:1803.10399，脚注 38)](https://arxiv.org/pdf/1803.10399)（2018）：提出修正猜想的 Lapidus 自己说，高维情形猜想本身还要再修改。
  > the MWB conjecture itself needs to be further modified

备注：问题 1 前半为什么不记 claimed：Peng 与 Wu 的稿件附 Lean 形式化，但仓库里的 Lean 源文件只以压缩包提供，检索工具读不了，主定理 Ivrii.Formal.Uniform.all_spec 的陈述没能读到；论文自己写明，与连续时间流的对应、由测度为零推出两项韦尔公式的一步都不在形式化之内；两人的后续稿件 2612.04269 附有另一份形式化，作者说明写着它以十二条分析和几何假设为前提，不是对正文的无条件验证，所以两项公式本身没有完整形式化。Hexagon 页面标注作者对内容「部分理解」（Human understanding: some parts）。Hu、Huang、Zou 只有文字稿，贴出 7 天，自称初步版本，并写明借助 ChatGPT 写成。按规程，近几周的稿件写进进展，取严的一档。另一种读法：若认可这份形式化，再加上 Ivrii 1980 年的定理，这一条应记 claimed，整篇仍是 unsolved。哪一份经评审发表并被引用，这一条应改记 solved，整篇随之变成部分解决。
若按今天有没有公认答案判：问题 1 前半只问「是否可以找到」，凸解析区域、多边形这些成书前已验证的类照字面就算答案，这一条会是「成书前已解决」，整篇变成部分解决。原文作者显然知道这些工作（引了 Vassiliev 1986），要的是更一般的条件，所以仍按未解决记。
问题 3 的「分形框架」原文没有定义，也可以读成研究方向；因为它是有明确对象的「是否存在」的问题，记 unsolved。整篇状态不变。
Endo 的反例针对原文已经放弃的 Minkowski 框架：Lapidus 与 Pomerance 1996 年已否定一般情形（其反例不连通或非单连通），单连通情形是他们留下的问题，原文未点名，不单列；预印本贴出 15 天，只写进进展。
Kac 的「连通分支数」一句是引出问题 2 的实例，注解 1、2 是历史，不单列。注解 3 虽是注解，但说明了未做到的事，单列为方向。
来源说明：Lu–Rowlett 的论文没有打开，依据 2024 年综述的转述。Hu–Huang–Zou 引言说的 Vasil’ev 的结果在上世纪八十年代（年份凭记忆）。为找主定理，检索工具把压缩包当网页读了一次，缓存里留下一份乱码，没有引用。
Peng 与 Wu 使用谷歌的 Antigravity，Hu、Huang、Zou 使用 OpenAI 的 ChatGPT；核查者是 Claude（Anthropic），有竞争关系。

---

本记录由 AI 起草，未经领域专家逐条核对，结论以所引的原始文献为准。

记录文件：[`data/status/math/164.json`](../data/status/math/164.json)。发现错误或有新进展，请提 issue 或直接改记录文件发 PR，见 [CONTRIBUTING.md](../CONTRIBUTING.md)。
